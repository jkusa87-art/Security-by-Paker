package io.github.jkusa87art.security;
import javax.net.ssl.HttpsURLConnection;
import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.security.cert.Certificate;
import java.util.*;

public final class CertWarningListTest {
    private static int checks=0;
    private static void expect(boolean v){checks++;if(!v)throw new AssertionError("check "+checks);}
    private static void fail(Throwing task)throws Exception{checks++;try{task.run();}catch(IOException|IllegalArgumentException ex){return;}throw new AssertionError("expected rejection "+checks);}
    interface Throwing{void run()throws Exception;}
    static CertWarningList.Snapshot load(String text,long length)throws Exception{
        return CertWarningList.parse(new ByteArrayInputStream(text.getBytes(StandardCharsets.UTF_8)),100,()->false,length);
    }
    static class Mock extends HttpsURLConnection {
        final byte[] body="bad.example\n".getBytes(StandardCharsets.UTF_8);
        final Map<String,List<String>> headers=new HashMap<>();
        boolean disconnected=false,read=false;
        int code=200;
        Mock()throws Exception{super(new URL(CertHttpsDownload.SOURCE));headers.put("Content-Length",List.of(Integer.toString(body.length)));}
        public void disconnect(){disconnected=true;}
        public boolean usingProxy(){return false;}
        public void connect(){}
        public String getCipherSuite(){return "test";}
        public Certificate[] getLocalCertificates(){return null;}
        public Certificate[] getServerCertificates(){return null;}
        public int getResponseCode(){return code;}
        public Map<String,List<String>> getHeaderFields(){return headers;}
        public InputStream getInputStream(){read=true;return new ByteArrayInputStream(body);}
    }
    public static void main(String[] args)throws Exception{
        var s=load("BAD.example.\r\nxn--test.example\nbad.example\n",-1);
        expect(s.size()==2);expect(s.fresh(100));expect(s.fresh(300099));expect(!s.fresh(300100));expect(!s.fresh(99));
        for(String url:List.of("https://bad.example","http://sub.bad.example/path","https://BAD.EXAMPLE./","https://xn--test.example/a"))
            expect(s.check(url,100).equals("match"));
        for(String url:List.of("https://notbad.example","https://bad.example.other","https://other.example/bad.example","https://other.example/?next=bad.example"))
            expect(s.check(url,100).equals("no_match"));
        for(String url:List.of("https://192.0.2.1","https://bad.example@other.example","https://bad.example..","https://b\u0105d.example","file://bad.example","https://%62ad.example"))
            expect(s.check(url,100).equals("not_applicable"));
        expect(s.check("https://bad.example",300100).equals("stale"));
        for(String bad:List.of("","\n","bad.example\n\n","*.bad.example\n","https://bad.example\n","bad.example:443","8.8.8.8","foo.0xff","bad..example","bad.example\r","bad.example\n#comment","bad.\u0105"," bad.example","bad.example\u0000","a".repeat(254)))
            fail(()->load(bad,-1));
        fail(()->load("bad.example",999));
        fail(()->load("bad.example\n".repeat(CertWarningList.MAX_ROWS+1),-1));
        fail(()->load(("a".repeat(63)+"."+"b".repeat(63)+".example\n").repeat(130_000),-1));
        fail(()->CertWarningList.parse(new ByteArrayInputStream(new byte[]{1}),100,()->true,-1));
        var m=CertWarningList.message("Hej https://bad.example! https://ok.example https://192.0.2.1",s,true,100);
        expect(m.matches==1&&m.checked==2&&m.unsupported==1&&!m.truncated&&m.state.equals("active"));
        expect(CertWarningList.message("https://bad.example ".repeat(21),s,true,100).truncated);
        expect(CertWarningList.message("https://bad.example",s,false,100).state.equals("off"));
        expect(CertWarningList.message("https://bad.example",null,true,100).state.equals("unavailable"));
        expect(CertWarningList.message("https://bad.example",s,true,300100).state.equals("stale"));
        Mock ok=new Mock();expect(new CertHttpsDownload().fetch(()->100,()->ok).size()==1);
        expect(ok.disconnected&&ok.read&&!ok.getInstanceFollowRedirects()&&!ok.getUseCaches()&&"GET".equals(ok.getRequestMethod()));
        expect("identity".equals(ok.getRequestProperty("Accept-Encoding")));
        Mock redirect=new Mock();redirect.code=302;fail(()->new CertHttpsDownload().fetch(()->100,()->redirect));expect(redirect.disconnected&&!redirect.read);
        Mock compressed=new Mock();compressed.headers.put("Content-Encoding",List.of("gzip"));fail(()->new CertHttpsDownload().fetch(()->100,()->compressed));expect(!compressed.read);
        Mock repeated=new Mock();repeated.headers.put("content-length",List.of("12"));fail(()->new CertHttpsDownload().fetch(()->100,()->repeated));expect(!repeated.read);
        Mock mixed=new Mock();mixed.headers.put("Transfer-Encoding",List.of("chunked"));fail(()->new CertHttpsDownload().fetch(()->100,()->mixed));expect(!mixed.read);
        Mock unframed=new Mock();unframed.headers.clear();fail(()->new CertHttpsDownload().fetch(()->100,()->unframed));expect(!unframed.read);
        Mock chunked=new Mock();chunked.headers.clear();chunked.headers.put("Transfer-Encoding",List.of("chunked"));expect(new CertHttpsDownload().fetch(()->100,()->chunked).size()==1);
        Mock tooLarge=new Mock();tooLarge.headers.put("Content-Length",List.of("999999999"));fail(()->new CertHttpsDownload().fetch(()->100,()->tooLarge));expect(!tooLarge.read);
        Mock truncated=new Mock();truncated.headers.put("Content-Length",List.of("55"));fail(()->new CertHttpsDownload().fetch(()->100,()->truncated));expect(truncated.disconnected);
        CertHttpsDownload cancelled=new CertHttpsDownload();cancelled.cancel();fail(()->cancelled.fetch(()->100,()->{throw new AssertionError("network after cancellation");}));
        System.out.println("CERT Android portable checks: "+checks+" passed");
    }
}
