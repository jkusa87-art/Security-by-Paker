// GPL-3.0-only. Fixed public HTTPS GET; never includes inspected hashes or files.
package io.github.jkusa87art.security;
import javax.net.ssl.HttpsURLConnection;
import java.io.*;
import java.net.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.function.LongSupplier;

final class SignedFeedDownload {
    interface Factory {HttpsURLConnection connect()throws IOException;}
    private final AtomicBoolean stop=new AtomicBoolean();
    private volatile HttpsURLConnection active;
    void cancel(){
        stop.set(true);
        HttpsURLConnection c=active;
        if(c!=null)new Thread(c::disconnect,"paker-signed-feed-cancel").start();
    }
    AtomicBoolean token(){return stop;}
    byte[] fetch(LongSupplier clock)throws Exception {
        if(!SignedFeedPolicy.configured())throw new IOException("feed_unconfigured");
        return fetch(clock,()->(HttpsURLConnection)new URL(SignedFeedPolicy.SOURCE).openConnection(Proxy.NO_PROXY));
    }
    // Package-private seam for synthetic transport tests; production has no dynamic endpoint.
    byte[] fetch(LongSupplier clock,Factory factory)throws Exception {
        if(stop.get())throw new InterruptedException();
        long started=clock.getAsLong();
        HttpsURLConnection c=factory.connect();active=c;
        try {
            if(stop.get())throw new InterruptedException();
            c.setInstanceFollowRedirects(false);c.setConnectTimeout(6000);c.setReadTimeout(6000);
            c.setUseCaches(false);c.setRequestMethod("GET");
            c.setRequestProperty("Accept-Encoding","identity");
            c.setRequestProperty("Accept","application/octet-stream");
            if(c.getResponseCode()!=200)throw new IOException("feed_http");
            List<String> enc=header(c,"Content-Encoding");
            if(enc.size()>1||!enc.isEmpty()&&!"identity".equalsIgnoreCase(enc.get(0)))throw new IOException("feed_encoding");
            List<String> lengths=header(c,"Content-Length"),transfers=header(c,"Transfer-Encoding");
            if(lengths.size()>1||transfers.size()>1||lengths.isEmpty()&&transfers.isEmpty()||
                !lengths.isEmpty()&&!transfers.isEmpty()||!transfers.isEmpty()&&!"chunked".equalsIgnoreCase(transfers.get(0)))
                throw new IOException("feed_framing");
            long declared=-1;
            if(!lengths.isEmpty()){
                if(!lengths.get(0).matches("[0-9]{1,9}"))throw new IOException("feed_length");
                declared=Long.parseLong(lengths.get(0));
                if(declared<1||declared>SignedHashFeed.MAX_BYTES)throw new IOException("feed_length");
            }
            try(InputStream in=new FilterInputStream(c.getInputStream()){
                private void deadline()throws IOException {
                    if(stop.get()||clock.getAsLong()-started>=30_000)throw new IOException("feed_cancel_or_timeout");
                }
                @Override public int read(byte[] b,int off,int len)throws IOException{deadline();int n=super.read(b,off,len);deadline();return n;}
                @Override public int read()throws IOException{deadline();int n=super.read();deadline();return n;}
            }){
                byte[] result=SignedHashFeed.readBounded(in,stop);
                if(declared>=0&&result.length!=declared)throw new IOException("feed_length");
                return result;
            }
        }finally{active=null;c.disconnect();}
    }
    private static List<String> header(HttpsURLConnection c,String name){
        List<String> out=new ArrayList<>();
        for(Map.Entry<String,List<String>> h:c.getHeaderFields().entrySet())
            if(name.equalsIgnoreCase(h.getKey()))out.addAll(h.getValue());
        return out;
    }
}
