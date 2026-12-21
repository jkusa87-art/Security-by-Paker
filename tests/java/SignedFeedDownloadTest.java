package io.github.jkusa87art.security;
import java.io.*;
import java.net.*;
import java.security.cert.Certificate;
import java.util.*;
import javax.net.ssl.HttpsURLConnection;
import java.util.function.LongSupplier;
import java.util.concurrent.atomic.AtomicLong;

public final class SignedFeedDownloadTest {
    private static int checks=0;
    private static void check(boolean yes){if(!yes)throw new AssertionError("download_"+checks);checks++;}
    private interface Checked {void run()throws Exception;}
    private static void reject(Checked action)throws Exception{
        try{action.run();}catch(Exception e){checks++;return;}throw new AssertionError("download_reject_"+checks);
    }
    private static final class Fake extends HttpsURLConnection {
        final int code;final byte[] data;final Map<String,List<String>> headers;boolean disconnected=false;
        Fake(int code,byte[] data,Map<String,List<String>> headers)throws Exception {
            super(new URL("https://example.invalid/fixture"));this.code=code;this.data=data;this.headers=headers;
        }
        @Override public int getResponseCode(){return code;}
        @Override public InputStream getInputStream(){return new ByteArrayInputStream(data);}
        @Override public Map<String,List<String>> getHeaderFields(){return headers;}
        @Override public void disconnect(){disconnected=true;}
        @Override public boolean usingProxy(){return false;}
        @Override public void connect(){}
        @Override public String getCipherSuite(){return "fixture";}
        @Override public Certificate[] getLocalCertificates(){return null;}
        @Override public Certificate[] getServerCertificates(){return null;}
    }
    private static Map<String,List<String>> length(String value){return Collections.singletonMap("Content-Length",Collections.singletonList(value));}
    private static void failure(int code,byte[] bytes,Map<String,List<String>> headers)throws Exception {
        Fake fake=new Fake(code,bytes,headers);reject(()->new SignedFeedDownload().fetch(()->0,()->fake));check(fake.disconnected);
    }
    public static void main(String[] args)throws Exception {
        byte[] fixture={1,2,3};
        Fake fake=new Fake(200,fixture,length("3"));
        check(Arrays.equals(fixture,new SignedFeedDownload().fetch(()->0,()->fake)));
        check(fake.disconnected&&!fake.getInstanceFollowRedirects()&&!fake.getDoOutput());
        check(fake.getRequestMethod().equals("GET")&&fake.getRequestProperty("Accept-Encoding").equals("identity"));
        failure(302,fixture,length("3"));failure(503,fixture,length("3"));failure(200,fixture,length("5"));
        failure(200,fixture,length("2"));failure(200,fixture,length(Integer.toString(SignedHashFeed.MAX_BYTES+1)));
        failure(200,fixture,Collections.emptyMap());
        Map<String,List<String>> malformed=new HashMap<>(length("3"));malformed.put("Transfer-Encoding",Collections.singletonList("chunked"));
        failure(200,fixture,malformed);
        malformed.remove("Transfer-Encoding");malformed.put("Content-Encoding",Collections.singletonList("gzip"));
        failure(200,fixture,malformed);
        Fake chunked=new Fake(200,fixture,Collections.singletonMap("Transfer-Encoding",Collections.singletonList("chunked")));
        check(Arrays.equals(fixture,new SignedFeedDownload().fetch(()->0,()->chunked)));
        SignedFeedDownload cancelled=new SignedFeedDownload();cancelled.cancel();
        reject(()->cancelled.fetch(()->0,()->{throw new AssertionError("never connect");}));
        AtomicLong clock=new AtomicLong();
        Fake slow=new Fake(200,fixture,length("3"));
        reject(()->new SignedFeedDownload().fetch(()->clock.getAndAdd(31_000),()->slow));
        check(slow.disconnected);
        reject(()->new SignedFeedDownload().fetch(()->0)); // production key absent: no request
        System.out.println("PAKER_SIGNED_DOWNLOAD_PASS: "+checks+" checks");
    }
}
