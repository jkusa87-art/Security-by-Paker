// GPL-3.0-only. Authenticated data-only Android indicator envelope (PHF1).
package io.github.jkusa87art.security;

import java.io.*;
import java.nio.file.*;
import java.security.*;
import java.security.interfaces.ECPublicKey;
import java.security.spec.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicBoolean;

final class SignedHashFeed {
    static final int MAGIC=0x50484631; // PHF1; signed domain separator + fixed format
    static final int HEADER=32, MAX_SIGNATURE=80, MAX_PAYLOAD=4*1024*1024, MAX_BYTES=HEADER+MAX_PAYLOAD+2+MAX_SIGNATURE;
    static final long MAX_LIFETIME=14*86400L;
    static final long MAX_TIME=4102444800L; // 2100-01-01 UTC
    private static final Object LOCK=new Object();
    final PublicKey key;
    final long floor;
    final Path file;
    SignedHashFeed(File privateDirectory,byte[] pinnedSPKI,long minimumSequence)throws Exception {
        if(pinnedSPKI.length>256||minimumSequence<1||minimumSequence>9007199254740991L)
            throw new GeneralSecurityException("feed_policy");
        PublicKey candidate=KeyFactory.getInstance("EC").generatePublic(new X509EncodedKeySpec(pinnedSPKI));
        if(!(candidate instanceof ECPublicKey))throw new GeneralSecurityException("feed_key");
        AlgorithmParameters parameters=AlgorithmParameters.getInstance("EC");
        parameters.init(new ECGenParameterSpec("secp256r1"));
        ECParameterSpec expected=parameters.getParameterSpec(ECParameterSpec.class), actual=((ECPublicKey)candidate).getParams();
        if(!expected.getCurve().equals(actual.getCurve())||!expected.getGenerator().equals(actual.getGenerator())||
            !expected.getOrder().equals(actual.getOrder())||expected.getCofactor()!=actual.getCofactor())
            throw new GeneralSecurityException("feed_curve");
        key=candidate;floor=minimumSequence;file=privateDirectory.toPath().resolve("signed-hashes-phf1.bin");
    }
    static final class Snapshot {
        final long sequence,issued,expires;
        final Map<String,String> hashes;
        Snapshot(long sequence,long issued,long expires,Map<String,String> hashes){
            this.sequence=sequence;this.issued=issued;this.expires=expires;this.hashes=Collections.unmodifiableMap(hashes);
        }
        boolean active(long now){return issued<=now&&now<expires;}
    }
    private static void check(AtomicBoolean stop)throws InterruptedException {
        if(stop.get()||Thread.currentThread().isInterrupted())throw new InterruptedException();
    }
    static byte[] readBounded(InputStream input,AtomicBoolean stop)throws Exception {
        ByteArrayOutputStream data=new ByteArrayOutputStream();
        byte[] chunk=new byte[16384];int n;
        while((n=input.read(chunk))!=-1) {
            check(stop);
            if(n==0||data.size()+n>MAX_BYTES)throw new IOException("feed_limit");
            data.write(chunk,0,n);
        }
        check(stop);return data.toByteArray();
    }
    Snapshot verify(byte[] envelope,AtomicBoolean stop)throws Exception {
        check(stop);
        if(envelope.length<HEADER+3||envelope.length>MAX_BYTES)throw new IOException("feed_size");
        DataInputStream in=new DataInputStream(new ByteArrayInputStream(envelope));
        if(in.readInt()!=MAGIC)throw new IOException("feed_format");
        long sequence=in.readLong(),issued=in.readLong(),expires=in.readLong();
        int size=in.readInt();
        if(sequence<floor||sequence>9007199254740991L||issued<=0||expires>MAX_TIME||
            expires<=issued||expires-issued>MAX_LIFETIME||size<1||size>MAX_PAYLOAD||
            size>envelope.length-HEADER-3)throw new IOException("feed_header");
        int signedLength=HEADER+size;
        int sigLength=((envelope[signedLength]&255)<<8)|(envelope[signedLength+1]&255);
        if(sigLength<8||sigLength>MAX_SIGNATURE||signedLength+2+sigLength!=envelope.length)
            throw new IOException("feed_signature_size");
        Signature verifier=Signature.getInstance("SHA256withECDSA");
        verifier.initVerify(key);verifier.update(envelope,0,signedLength);
        if(!verifier.verify(envelope,signedLength+2,sigLength))throw new SignatureException("feed_signature");
        // Verify signature before decoding or constructing indicator strings.
        check(stop);
        Map<String,String> hashes=HashScanner.readList(new ByteArrayInputStream(envelope,HEADER,size),stop);
        if(hashes.isEmpty())throw new IOException("feed_empty");
        return new Snapshot(sequence,issued,expires,hashes);
    }
    Snapshot load()throws Exception {
        synchronized(LOCK) {
            try(InputStream input=Files.newInputStream(file)){
                AtomicBoolean stop=new AtomicBoolean();
                return verify(readBounded(input,stop),stop);
            } catch(NoSuchFileException absent){return null;}
        }
    }
    // A corrupted retained envelope is not treated as an empty sequence floor.
    Snapshot install(byte[] envelope,long now,AtomicBoolean stop)throws Exception {
        synchronized(LOCK){
            Snapshot next=verify(envelope,stop);
            if(!next.active(now))throw new IOException("feed_not_current");
            Snapshot old=load();
            if(old!=null){
                if(next.sequence<old.sequence)throw new IOException("feed_rollback");
                if(next.sequence==old.sequence){
                    if(next.issued==old.issued&&next.expires==old.expires&&next.hashes.equals(old.hashes))return old;
                    throw new IOException("feed_conflict");
                }
            }
            check(stop);
            Path temp=Files.createTempFile(file.getParent(),"signed-hashes-",".tmp");
            boolean committed=false;
            try {
                try(FileOutputStream output=new FileOutputStream(temp.toFile())){
                    output.write(envelope);output.getFD().sync();
                }
                check(stop);
                Files.move(temp,file,StandardCopyOption.ATOMIC_MOVE,StandardCopyOption.REPLACE_EXISTING);
                committed=true;return next;
            }finally{if(!committed)Files.deleteIfExists(temp);}
        }
    }
}
