package io.github.jkusa87art.security;
final class UrlInspectorTest {
    private static int n=0;
    static void check(boolean ok){n++;if(!ok)throw new AssertionError("URL check "+n);}
    static void golden(String url,double score,String status){
        UrlInspector.Result r=UrlInspector.inspect(url);
        check(Math.abs(r.score-score)<1e-10);
        check(r.status.equals(status));
    }
    public static void main(String[] args) {
        golden("https://example.com",0.21958973867682985,"low_signal");
        golden("https://example.com/",0.21958973867682985,"low_signal");
        golden("https://www.example.com/a?b=c",0.21958973867682985,"low_signal");
        golden("https://user@example.com/",0.21958973867682985,"review");
        golden("http://192.0.2.1/login",0.9999168421266789,"high_signal");
        golden("https://xn--bcher-kva.example/",0.9998293490965341,"high_signal");
        golden("https://a0b1c2d3e4f5g6h7.example/",0.9669033350598618,"high_signal");
        golden("https://www.example.org/page",0.21470124071579202,"low_signal");
        golden("https://EXAMPLE.COM./",0.21958973867682985,"low_signal");
        check(UrlInspector.inspect("https://user@example.org:8080/").observations.contains("credentials"));
        check(UrlInspector.inspect("https://user@example.org:8080/").observations.contains("explicit_port"));
        check(UrlInspector.inspect("http://192.0.2.1/").observations.contains("ip_literal"));
        check(UrlInspector.inspect("https://xn--bcher-kva.example/").observations.contains("host_punycode"));
        for(String bad:new String[]{"","example.org","file:///etc/passwd","https://","https://0x7f000001/","https://127.1/",
            "https://0177.0.0.1/","https://example.org:99999","https://a@b@example.org/","https://example..org",
            "https://bücher.example","https://[2001:db8::1]/","https://example.org/\\a","https://example.org/"+ "a".repeat(4096)}){
            boolean rejected=false;try{UrlInspector.inspect(bad);}catch(IllegalArgumentException ex){rejected=true;}
            check(rejected);
        }
        check(GeneratedUrl.SHA256.equals("121c7b35c84133cb4a7515180a1f9c9c0f131520b5dac7c68f901ca75aac28e4"));
        System.out.println("URL core checks passed: "+n);
    }
}
