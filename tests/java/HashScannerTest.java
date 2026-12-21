package io.github.jkusa87art.security;
import java.io.ByteArrayInputStream;
import java.nio.charset.StandardCharsets;
import java.util.Collections;
import java.util.Map;
import java.util.concurrent.atomic.AtomicBoolean;
public class HashScannerTest {
    static int n=0;
    static void check(boolean value) {
        if(!value) throw new AssertionError("case "+(n+1));
        n++;
    }
    static ByteArrayInputStream input(String value) {
        return new ByteArrayInputStream(value.getBytes(StandardCharsets.UTF_8));
    }
    public static void main(String[] args) throws Exception {
        AtomicBoolean stop=new AtomicBoolean();
        HashScanner.Result clean=HashScanner.scan(input("abc"),Collections.emptyMap(),stop);
        check(clean.sha256.equals("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"));
        check(clean.size==3);
        check(clean.state.equals("unknown"));
        Map<String,String> list=HashScanner.readList(input(clean.sha256+"\tFixture\n"),stop);
        check(list.size()==1);
        check(HashScanner.scan(input("abc"),list,stop).state.equals("review"));
        try { HashScanner.readList(input("oops\tbad"),stop); throw new AssertionError("accepted malformed"); }
        catch(java.io.IOException expected) { n++; }
        try { HashScanner.readList(input(clean.sha256+"\t1\n"+clean.sha256+"\t2"),stop); throw new AssertionError("conflict"); }
        catch(java.io.IOException expected) { n++; }
        // Match published fingerprints without downloading or running malware.
        String first="2365a48f7d6cf6dcc83195f06ea11b93c955c3a491c60b50ba42788917ba22e2";
        String second="98909e68fe603a86de5488b8f8860a33dafdace03eebf56f9d680a84c2b66521";
        check(HashScanner.bundledCount()==51);
        check(HashScanner.indicatorLabel("162f8c6bafe0c343c37f173344c4f6880eaec0aea7b491565db874366b161784",Collections.emptyMap()).equals("ESET Research: NGate"));
        check(first.matches("[0-9a-f]{64}")&&second.matches("[0-9a-f]{64}")&&!first.equals(second));
        check(HashScanner.indicatorLabel(first,Collections.emptyMap()).equals("NCSC: Hexed Noodle (2021)"));
        check(HashScanner.indicatorLabel(second,Collections.emptyMap()).equals("NCSC: Hexed Noodle (2021)"));
        check(HashScanner.indicatorLabel(first,Collections.singletonMap(first,"untrusted label")).equals("NCSC: Hexed Noodle (2021)"));
        check(HashScanner.indicatorLabel(clean.sha256,list).equals("Fixture"));
        check(HashScanner.indicatorLabel(clean.sha256,Collections.emptyMap())==null);
        // Golden values computed by the Python portable inference from the
        // same pinned model. Compare platform-neutral Android Java results.
        byte[] binary=new byte[2048];
        for(int i=0;i<binary.length;i++) binary[i]=(byte)i;
        HashScanner.Result ml=HashScanner.scan(new ByteArrayInputStream(binary),Collections.emptyMap(),stop,true);
        check(ml.state.equals("unknown"));
        check(!ml.analysis.validatedForMalware);
        check(ml.analysis.task.equals("synthetic-profile"));
        check(ml.analysis.status.equals("experimental"));
        check(Math.abs(ml.analysis.score-.996709)<.000001);
        check(Math.abs(ml.analysis.entropyBits-8.0)<1e-10);
        check(ml.analysis.bytesAnalyzed==2048);
        check(HashScanner.scan(new ByteArrayInputStream(binary),Collections.emptyMap(),stop).analysis==null);
        check(HashScanner.scan(new ByteArrayInputStream(binary),Collections.singletonMap(ml.sha256,"fixture"),stop,true).state.equals("review"));
        byte[] zero=new byte[128];
        HashScanner.Result padded=HashScanner.scan(new ByteArrayInputStream(zero),Collections.emptyMap(),stop,true);
        check(Math.abs(padded.analysis.score-.000007)<.000001);
        byte[] text="ordinary harmless words 12345\n".repeat(8).getBytes(StandardCharsets.UTF_8);
        HashScanner.Result prose=HashScanner.scan(new ByteArrayInputStream(text),Collections.emptyMap(),stop,true);
        check(Math.abs(prose.analysis.score-.000013)<.000001);
        check(HashScanner.scan(input("abc"),Collections.emptyMap(),stop,true).analysis.code.equals("too_small"));
        check(ProfileModel.evaluate(null,ProfileModel.LIMIT+1).code.equals("size_limit"));
        check(ProfileModel.evaluate(new long[256],128).code.equals("histogram_mismatch"));
        stop.set(true);
        try { HashScanner.scan(input("abc"),list,stop); throw new AssertionError("cancellation"); }
        catch(InterruptedException expected) { n++; }
        System.out.println("Java hash and ML core: "+n+" checks passed");
    }
}
