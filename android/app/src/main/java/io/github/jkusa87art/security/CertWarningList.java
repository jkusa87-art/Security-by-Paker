// GPL-3.0-only. Local lookup of the public CERT Polska v2 active-domain list.
package io.github.jkusa87art.security;
import java.io.*;
import java.net.URI;
import java.util.*;
import java.util.function.BooleanSupplier;
import java.util.regex.*;

final class CertWarningList {
    static final int MAX_BYTES=16*1024*1024, MAX_ROWS=250_000, LINK_LIMIT=20;
    static final long FRESH_MS=300_000;
    private static final Pattern LABEL=Pattern.compile("[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?");
    private static final Pattern NUMERIC=Pattern.compile("(?:[0-9]+|0x[0-9a-f]+)");
    private static final Pattern LINK=Pattern.compile("https?://[^\\s<>\"']+",Pattern.CASE_INSENSITIVE);
    static String domain(String raw) {
        if(raw==null||raw.length()<1||raw.length()>253)throw new IllegalArgumentException("domain");
        for(int i=0;i<raw.length();i++)if(raw.charAt(i)<=32||raw.charAt(i)>=127)throw new IllegalArgumentException("domain");
        String h=raw.toLowerCase(Locale.ROOT);
        if(h.endsWith("."))h=h.substring(0,h.length()-1);
        String[] labels=h.split("\\.",-1);
        if(labels.length<2||NUMERIC.matcher(labels[labels.length-1]).matches())throw new IllegalArgumentException("domain");
        for(String s:labels)if(!LABEL.matcher(s).matches())throw new IllegalArgumentException("domain");
        return h;
    }
    static final class Snapshot {
        private final Set<String> domains;
        final long received;
        private Snapshot(Set<String> domains,long received){this.domains=Collections.unmodifiableSet(domains);this.received=received;}
        int size(){return domains.size();}
        boolean fresh(long now){return now>=received&&now-received<FRESH_MS;}
        String check(String raw,long now) {
            if(!fresh(now))return "stale";
            String host;
            try {
                UrlInspector.inspect(raw);
                URI uri=new URI(raw);
                if(uri.getRawUserInfo()!=null)return "not_applicable";
                host=domain(uri.getHost());
            } catch(Exception e){return "not_applicable";}
            while(host.indexOf('.')>=0) {
                if(domains.contains(host))return "match";
                host=host.substring(host.indexOf('.')+1);
            }
            return "no_match";
        }
    }
    // No disk or raw-body copy. Bound row length, bytes and row count even for duplicates.
    static Snapshot parse(InputStream input,long received,BooleanSupplier cancelled,long expectedBytes)throws IOException {
        Set<String> domains=new HashSet<>();
        BufferedInputStream stream=new BufferedInputStream(input);
        StringBuilder row=new StringBuilder(254);
        int bytes=0,rows=0,c;
        while((c=stream.read())!=-1){
            if(++bytes>MAX_BYTES||(bytes&1023)==1&&cancelled.getAsBoolean())throw new IOException("limit_or_cancel");
            if(c=='\n'){
                if(row.length()>0&&row.charAt(row.length()-1)=='\r')row.setLength(row.length()-1);
                if(++rows>MAX_ROWS)throw new IOException("rows");
                add(domains,row); row.setLength(0);
            } else {
                if(row.length()>=254||c>=127||c<32&&c!='\r')throw new IOException("format");
                row.append((char)c);
            }
        }
        if(row.length()!=0){if(++rows>MAX_ROWS)throw new IOException("rows");add(domains,row);}
        if(cancelled.getAsBoolean()||domains.isEmpty()||expectedBytes>=0&&bytes!=expectedBytes)throw new IOException("incomplete");
        return new Snapshot(domains,received);
    }
    private static void add(Set<String> domains,StringBuilder row)throws IOException {
        try{domains.add(domain(row.toString()));}catch(IllegalArgumentException ex){throw new IOException("domain_format");}
    }
    static final class Counts {
        final String state; final int checked,matches,unsupported; final boolean truncated;
        Counts(String state,int checked,int matches,int unsupported,boolean truncated){
            this.state=state;this.checked=checked;this.matches=matches;this.unsupported=unsupported;this.truncated=truncated;
        }
    }
    static Counts message(String raw,Snapshot snapshot,boolean enabled,long now){
        if(!enabled)return new Counts("off",0,0,0,false);
        if(snapshot==null)return new Counts("unavailable",0,0,0,false);
        if(!snapshot.fresh(now))return new Counts("stale",0,0,0,false);
        if(raw==null||raw.length()>ScamInspector.LIMIT)return new Counts("not_applicable",0,0,0,false);
        Matcher links=LINK.matcher(raw);
        int n=0,matched=0,unsupported=0;
        while(links.find()){
            if(n+unsupported>=LINK_LIMIT)return new Counts("active",n,matched,unsupported,true);
            // Do not match a URL embedded directly in an ASCII word.
            if(links.start()>0&&Character.isLetterOrDigit(raw.charAt(links.start()-1)))continue;
            String candidate=links.group().replaceFirst("[.,;!?\\)\\]\\}]+$","");
            String state=snapshot.check(candidate,now);
            if("match".equals(state)){matched++;n++;}
            else if("no_match".equals(state))n++;
            else unsupported++;
        }
        return new Counts("active",n,matched,unsupported,false);
    }
}
