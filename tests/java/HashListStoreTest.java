package io.github.jkusa87art.security;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicBoolean;

public final class HashListStoreTest {
    private static int checks=0;
    private static void check(boolean yes){if(!yes)throw new AssertionError("case "+(checks+1));checks++;}
    interface Operation {void run()throws Exception;}
    static void refuses(Operation op)throws Exception {
        try{op.run();throw new AssertionError("expected rejection");}
        catch(IOException|InterruptedException expected){checks++;}
    }
    static ByteArrayInputStream stream(String s){return new ByteArrayInputStream(s.getBytes(StandardCharsets.UTF_8));}
    public static void main(String[] args)throws Exception{
        Path dir=Files.createTempDirectory("paker-list-test");
        Path path=dir.resolve("manual-hashes-v1.bin");
        AtomicBoolean stop=new AtomicBoolean();
        String a="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";
        String b="0000000000000000000000000000000000000000000000000000000000000000";
        Map<String,String> one=Collections.singletonMap(a,"Fixture");
        Map<String,String> two=Collections.singletonMap(b,"Other");
        try {
            HashListStore store=new HashListStore(dir.toFile());
            check(store.load().isEmpty());
            check(HashScanner.readList(stream("\uFEFF# comment\r\n"+a+"\tFixture\r\n"),stop).equals(one));
            store.replace(one,stop);
            check(new HashListStore(dir.toFile()).load().equals(one));
            check(HashScanner.scan(stream("abc"),store.load(),stop).state.equals("review"));
            byte[] baseline=Files.readAllBytes(path);
            stop.set(true);
            refuses(()->store.replace(two,stop));
            check(Arrays.equals(baseline,Files.readAllBytes(path)));
            stop.set(false);
            refuses(()->store.replace(Collections.singletonMap(b,"invalid\tlabel"),stop));
            check(store.load().equals(one));
            refuses(()->HashScanner.readList(stream(b+"\tbad\u202e"),stop));
            refuses(()->HashScanner.readList(stream("#"+"x".repeat(1025)),stop));
            refuses(()->HashScanner.readList(stream("\n".repeat(101001)),stop));
            refuses(()->HashScanner.readList(stream(a+"\tA\r"+b+"\tB"),stop));
            refuses(()->HashScanner.readList(new ByteArrayInputStream(new byte[]{(byte)0xc3,(byte)0x28}),stop));
            store.replace(two,stop);
            check(store.load().equals(two)&&!store.load().containsKey(a));
            check(HashScanner.scan(stream("abc"),store.load(),stop).state.equals("unknown"));
            byte[] damaged=Files.readAllBytes(path);
            damaged[damaged.length-1]^=1;Files.write(path,damaged);
            refuses(store::load);
            store.replace(one,stop);
            check(store.load().equals(one));
            Files.write(path,new byte[]{1,2,3});
            refuses(store::load);
            store.replace(Collections.emptyMap(),stop);
            check(store.load().isEmpty());
            try(java.util.stream.Stream<Path> files=Files.list(dir)){check(files.count()==1);}
        } finally {Files.deleteIfExists(path);Files.deleteIfExists(dir);}
        System.out.println("Java private hash store: "+checks+" checks passed");
    }
}
