package io.github.jkusa87art.security;

import java.io.*;
import java.nio.file.*;
import java.nio.charset.StandardCharsets;
import java.security.*;
import java.security.spec.ECGenParameterSpec;
import java.util.*;
import java.util.concurrent.atomic.AtomicBoolean;

public final class SignedHashFeedTest {
    private static final long NOW=1800000000L;
    private static int checks=0;
    private static byte[] payload(String label){return ("a".repeat(64)+"\t"+label+"\n").getBytes(StandardCharsets.UTF_8);}
    private static AtomicBoolean token(){return new AtomicBoolean();}
    private interface Checked{void run()throws Exception;}
    private static void check(boolean yes)throws Exception{if(!yes)throw new AssertionError("signed_feed_"+checks);checks++;}
    private static void reject(Checked action)throws Exception {
        try{action.run();}catch(Exception e){checks++;return;}throw new AssertionError("expected rejection "+checks);
    }
    static byte[] signed(KeyPair pair,long sequence,long issued,long expires,byte[] payload)throws Exception{
        ByteArrayOutputStream body=new ByteArrayOutputStream();DataOutputStream out=new DataOutputStream(body);
        out.writeInt(SignedHashFeed.MAGIC);out.writeLong(sequence);out.writeLong(issued);out.writeLong(expires);out.writeInt(payload.length);out.write(payload);
        Signature signature=Signature.getInstance("SHA256withECDSA");signature.initSign(pair.getPrivate());signature.update(body.toByteArray());
        byte[] sig=signature.sign();out.writeShort(sig.length);out.write(sig);return body.toByteArray();
    }
    private static KeyPair key(String curve)throws Exception {
        KeyPairGenerator gen=KeyPairGenerator.getInstance("EC");gen.initialize(new ECGenParameterSpec(curve));return gen.generateKeyPair();
    }
    public static void main(String[] args)throws Exception {
        Path dir=Files.createTempDirectory("paker-signed-test");
        try {
            KeyPair pair=key("secp256r1"),wrong=key("secp256r1");
            byte[] pk=pair.getPublic().getEncoded();
            SignedHashFeed store=new SignedHashFeed(dir.toFile(),pk,2);
            check(store.load()==null);
            reject(()->new SignedHashFeed(dir.toFile(),key("secp384r1").getPublic().getEncoded(),1));
            reject(()->new SignedHashFeed(dir.toFile(),pk,0));
            byte[] first=signed(pair,2,NOW-5,NOW+3600,payload("first"));
            check(store.install(first,NOW,token()).sequence==2);
            check(store.load().hashes.get("a".repeat(64)).equals("first"));
            byte[] original=Files.readAllBytes(store.file);
            check(store.install(first,NOW,token()).sequence==2);
            check(Arrays.equals(original,Files.readAllBytes(store.file)));
            reject(()->store.install(signed(pair,2,NOW-5,NOW+3600,payload("conflict")),NOW,token()));
            reject(()->store.install(signed(pair,1,NOW-5,NOW+3600,payload("old")),NOW,token()));
            reject(()->store.install(signed(wrong,3,NOW-5,NOW+3600,payload("wrong signer")),NOW,token()));
            reject(()->store.install(signed(pair,3,NOW-10,NOW,payload("expired")),NOW,token()));
            reject(()->store.install(signed(pair,3,NOW+1,NOW+3600,payload("future")),NOW,token()));
            reject(()->store.install(signed(pair,3,NOW,NOW+SignedHashFeed.MAX_LIFETIME+1,payload("long")),NOW,token()));
            reject(()->store.install(signed(pair,3,NOW-5,NOW+3600,new byte[0]),NOW,token()));
            reject(()->store.install(signed(pair,3,NOW-5,NOW+3600,"not-a-hash\tbad\n".getBytes()),NOW,token()));
            byte[] tampered=first.clone();tampered[SignedHashFeed.HEADER+2]^=1;
            reject(()->store.install(tampered,NOW,token()));
            reject(()->store.install(Arrays.copyOf(first,first.length+1),NOW,token()));
            reject(()->store.install(Arrays.copyOf(first,first.length-1),NOW,token()));
            check(Arrays.equals(original,Files.readAllBytes(store.file)));
            byte[] next=signed(pair,3,NOW-5,NOW+3600,payload("replacement"));
            reject(()->store.install(next,NOW,new AtomicBoolean(true)));
            check(Arrays.equals(original,Files.readAllBytes(store.file)));
            check(store.install(next,NOW,token()).sequence==3);
            check(!store.load().active(NOW+3600));
            reject(()->store.install(first,NOW,token()));
            Files.write(store.file,tampered);
            reject(()->store.load());
            reject(()->store.install(next,NOW,token()));
            check(Arrays.equals(tampered,Files.readAllBytes(store.file)));
            reject(()->SignedHashFeed.readBounded(new ByteArrayInputStream(new byte[SignedHashFeed.MAX_BYTES+1]),token()));
            check(!SignedFeedPolicy.configured());
            reject(()->SignedFeedPolicy.open(dir.toFile()));
            if(args.length==2){
                SignedHashFeed interoperable=new SignedHashFeed(dir.toFile(),Files.readAllBytes(Path.of(args[0])),1);
                check(interoperable.verify(Files.readAllBytes(Path.of(args[1])),token()).sequence==7);
            }
            System.out.println("PAKER_SIGNED_FEED_PASS: "+checks+" checks");
        }finally{
            try(java.util.stream.Stream<Path> paths=Files.walk(dir)){
                for(Path p:paths.sorted(Comparator.reverseOrder()).toArray(Path[]::new))Files.deleteIfExists(p);
            }
        }
    }
}
