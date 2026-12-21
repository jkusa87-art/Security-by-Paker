// GPL-3.0-only. Fixed public data-only HTTPS endpoint, no analyzed data in request.
package io.github.jkusa87art.security;
import javax.net.ssl.HttpsURLConnection;
import java.io.*;
import java.net.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.function.LongSupplier;

final class CertHttpsDownload {
    static final String SOURCE="https://hole.cert.pl/domains/v2/domains.txt";
    interface Factory { HttpsURLConnection connect() throws IOException; }
    private final AtomicBoolean cancelled=new AtomicBoolean();
    private volatile HttpsURLConnection active;
    void cancel(){
        cancelled.set(true);
        HttpsURLConnection c=active;
        if(c!=null)new Thread(c::disconnect,"paker-feed-cancel").start();
    }
    CertWarningList.Snapshot fetch(LongSupplier clock)throws IOException {
        return fetch(clock,()->(HttpsURLConnection)new URL(SOURCE).openConnection(Proxy.NO_PROXY));
    }
    CertWarningList.Snapshot fetch(LongSupplier clock,Factory factory)throws IOException {
        if(cancelled.get())throw new IOException("cancelled");
        long started=clock.getAsLong();
        HttpsURLConnection c=factory.connect();
        active=c;
        try {
            if(cancelled.get())throw new IOException("cancelled");
            c.setInstanceFollowRedirects(false);
            c.setConnectTimeout(6000);c.setReadTimeout(6000);
            c.setUseCaches(false);
            c.setRequestMethod("GET");
            c.setRequestProperty("Accept-Encoding","identity");
            c.setRequestProperty("Accept","text/plain");
            if(c.getResponseCode()!=200)throw new IOException("http_status");
            List<String> encodings=header(c,"Content-Encoding");
            if(encodings.size()>1||!encodings.isEmpty()&&!"identity".equalsIgnoreCase(encodings.get(0)))throw new IOException("encoding");
            List<String> lengths=header(c,"Content-Length"),transfers=header(c,"Transfer-Encoding");
            if(lengths.isEmpty()&&transfers.isEmpty()||lengths.size()>1||!lengths.isEmpty()&&!transfers.isEmpty()||transfers.size()>1||
                !transfers.isEmpty()&&!"chunked".equalsIgnoreCase(transfers.get(0)))throw new IOException("framing");
            long length=-1;
            if(!lengths.isEmpty()){
                String value=lengths.get(0);
                if(value==null||!value.matches("[0-9]{1,9}"))throw new IOException("length");
                length=Long.parseLong(value);
                if(length<1||length>CertWarningList.MAX_BYTES)throw new IOException("length");
            }
            try(InputStream in=c.getInputStream()){
                // Stamp before parsing; a slow transfer cannot extend the freshness window.
                long received=clock.getAsLong();
                return CertWarningList.parse(in,received,()->cancelled.get()||clock.getAsLong()-started>=30_000,length);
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
