// GPL-3.0-only. Offline ASCII HTTP(S) lexical classifier; no network or URL logging.
package io.github.jkusa87art.security;
import java.net.URI;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Locale;

final class UrlInspector {
    static final int MAX_URL=4096;
    static final class Result {
        final String status;
        final double score;
        final List<String> observations;
        Result(String status,double score,List<String> observations) {
            this.status=status; this.score=score; this.observations=Collections.unmodifiableList(observations);
        }
    }
    static double loglen(String s) { return Math.log1p(s.length()); }
    static int count(String s,char ch) { int n=0; for(int i=0;i<s.length();i++) if(s.charAt(i)==ch)n++; return n; }
    static boolean digit(char c) { return c>='0'&&c<='9'; }
    static boolean letter(char c) { return c>='a'&&c<='z'||c>='A'&&c<='Z'; }
    static double ratio(String s,int mode) {
        int n=0;
        for(int i=0;i<s.length();i++){
            char c=s.charAt(i);
            if(mode==0?digit(c):mode==1?letter(c):!digit(c)&&!letter(c))n++;
        }
        return (double)n/Math.max(1,s.length());
    }
    static Result inspect(String raw) {
        if(raw==null||raw.length()<1||raw.length()>MAX_URL)throw new IllegalArgumentException("unsupported_url");
        // Conservative subset: only printable ASCII. Paste Punycode rather
        // than raw Unicode on Android. No DNS resolution, even for IP tests.
        for(int i=0;i<raw.length();i++){
            char c=raw.charAt(i);
            if(c<=32||c>=127||c=='\\') throw new IllegalArgumentException("unsupported_url");
        }
        URI u;
        try { u=new URI(raw); } catch(Exception e) { throw new IllegalArgumentException("unsupported_url"); }
        String scheme=u.getScheme(),a=u.getRawAuthority();
        if(scheme==null||a==null||a.isEmpty())throw new IllegalArgumentException("unsupported_url");
        scheme=scheme.toLowerCase(Locale.ROOT);
        if(!scheme.equals("https")&&!scheme.equals("http"))throw new IllegalArgumentException("unsupported_url");
        // Decline IPv6 (no network-based address parsing); allow strict IPv4.
        if(count(a,'@')>1)throw new IllegalArgumentException("unsupported_url");
        int at=a.indexOf('@'); boolean credentials=at>=0;
        String hostport=a.substring(at+1); String host=hostport;
        int port=-1;
        if(count(hostport,':')>1||hostport.contains("[")||hostport.contains("]"))throw new IllegalArgumentException("unsupported_url");
        int colon=hostport.indexOf(':');
        if(colon>=0){
            host=hostport.substring(0,colon); String part=hostport.substring(colon+1);
            if(!part.matches("[0-9]{1,5}"))throw new IllegalArgumentException("unsupported_url");
            port=Integer.parseInt(part); if(port>65535)throw new IllegalArgumentException("unsupported_url");
        }
        host=host.toLowerCase(Locale.ROOT).replaceFirst("\\.+$","");
        if(host.length()==0||host.length()>253)throw new IllegalArgumentException("unsupported_url");
        String[] labels=host.split("\\.",-1); boolean ipv4=host.matches("[0-9.]+");
        boolean puny=false; int maxLabel=0;
        for(String l:labels){
            if(!l.matches("[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"))throw new IllegalArgumentException("unsupported_url");
            if(ipv4 && (!l.matches("(?:0|[1-9][0-9]{0,2})")||Integer.parseInt(l)>255))throw new IllegalArgumentException("unsupported_url");
            if(l.startsWith("xn--"))puny=true;
            maxLabel=Math.max(maxLabel,l.length());
        }
        if(ipv4 && labels.length!=4 || !ipv4 && labels[labels.length-1].matches("(?:[0-9]+|0x[0-9a-f]+)"))throw new IllegalArgumentException("unsupported_url");
        String path=u.getRawPath(); if(path==null)path="";
        String query=u.getRawQuery(),frag=u.getRawFragment();
        boolean q=query!=null,f=frag!=null;
        if(!q)query=""; if(!f)frag="";
        String url=scheme+"://"+(credentials?a.substring(0,at+1):"")+host+(port>=0?":"+port:"")+path+(q?"?"+query:"")+(f?"#"+frag:"");
        if(url.length()>MAX_URL)throw new IllegalArgumentException("unsupported_url");
        int depth=0; for(String part:path.split("/"))if(!part.isEmpty())depth++;
        // Remove www for the hostname morphology model.
        if(host.startsWith("www.")&&labels.length>2){host=host.substring(4); labels=host.split("\\.",-1);}
        maxLabel=0; for(String l:labels)maxLabel=Math.max(maxLabel,l.length());
        double entropy=0;
        int[] counts=new int[128];
        for(int i=0;i<host.length();i++)counts[host.charAt(i)]++;
        for(int n:counts) if(n>0){double v=(double)n/host.length(); entropy-=v*Math.log(v)/Math.log(2);}
        double[] x={loglen(url),loglen(host),loglen(path),loglen(query),loglen(frag),
            Math.log1p(labels.length),ratio(host,0),Math.log1p(count(host,'-')),Math.log1p(maxLabel),
            ratio(url,0),Math.log1p(count(url,'%')),Math.log1p(count(url,'@')),Math.log1p(count(url,'=')),
            Math.log1p(count(url,'&')),Math.log1p(depth),Math.log1p(count(url,'-')),Math.log1p(count(url,'_')),
            scheme.equals("https")?1:0,ipv4?1:0,puny?1:0,credentials?1:0,port>=0?1:0,
            q?1:0,f?1:0,!path.isEmpty()&&!path.equals("/")?1:0,host.startsWith("www.")?1:0,
            ratio(url,1),ratio(url,2),entropy};
        if(x.length!=GeneratedUrl.W.length)throw new IllegalStateException("model_mismatch");
        double z=GeneratedUrl.BIAS;
        for(int i=0;i<x.length;i++)z+=GeneratedUrl.W[i]*x[i];
        double e=Math.exp(-Math.abs(z)),score=z>=0?1/(1+e):e/(1+e);
        ArrayList<String> obs=new ArrayList<>();
        if(credentials)obs.add("credentials");
        if(ipv4)obs.add("ip_literal");
        if(puny)obs.add("host_punycode");
        if(port>=0)obs.add("explicit_port");
        String status=score>=GeneratedUrl.HIGH?"high_signal":score>=GeneratedUrl.REVIEW||!obs.isEmpty()?"review":"low_signal";
        return new Result(status,score,obs);
    }
}
