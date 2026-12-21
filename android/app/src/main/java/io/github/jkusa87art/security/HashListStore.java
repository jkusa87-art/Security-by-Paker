// GPL-3.0-only. App-private storage of explicitly imported, UNTRUSTED indicators.
package io.github.jkusa87art.security;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.security.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicBoolean;

final class HashListStore {
    private static final int MAGIC=0x50484c31; // PHL1
    private static final Object LOCK=new Object();
    private final Path file;

    HashListStore(File privateDirectory) {
        file=privateDirectory.toPath().resolve("manual-hashes-v1.bin");
    }

    // Distinguish a missing list (normal) from broken or unreadable local state.
    Map<String,String> load() throws Exception {
        synchronized(LOCK) {
            try(DataInputStream in=new DataInputStream(new BufferedInputStream(Files.newInputStream(file)))) {
                if(in.readInt()!=MAGIC)throw new IOException("local_list_format");
                int size=in.readInt();
                if(size<0||size>HashScanner.LIST_LIMIT)throw new IOException("local_list_limit");
                byte[] sum=new byte[32], payload=new byte[size];
                in.readFully(sum);in.readFully(payload);
                if(in.read()!=-1||!MessageDigest.isEqual(sum,digest(payload)))throw new IOException("local_list_integrity");
                return Collections.unmodifiableMap(HashScanner.readList(new ByteArrayInputStream(payload),new AtomicBoolean()));
            } catch(NoSuchFileException absent) {return Collections.emptyMap();}
        }
    }

    // Manual replacement, including an explicit empty list for clearing.
    // Canonical data only; never retain source paths, comments, or file contents.
    void replace(Map<String,String> hashes,AtomicBoolean stop) throws Exception {
        synchronized(LOCK) {
            check(stop);
            if(hashes.size()>HashScanner.MAX_ROWS)throw new IOException("list_limit");
            ByteArrayOutputStream data=new ByteArrayOutputStream();
            for(Map.Entry<String,String> entry:new TreeMap<>(hashes).entrySet()) {
                check(stop);
                byte[] line=(entry.getKey()+"\t"+entry.getValue()+"\n").getBytes(StandardCharsets.UTF_8);
                if(data.size()+line.length>HashScanner.LIST_LIMIT)throw new IOException("list_limit");
                data.write(line);
            }
            byte[] payload=data.toByteArray();
            if(!HashScanner.readList(new ByteArrayInputStream(payload),stop).equals(hashes))throw new IOException("local_list_format");
            Path temp=Files.createTempFile(file.getParent(),"manual-hashes-",".tmp");
            boolean committed=false;
            try {
                try(FileOutputStream output=new FileOutputStream(temp.toFile());
                    DataOutputStream out=new DataOutputStream(new BufferedOutputStream(output))) {
                    out.writeInt(MAGIC);out.writeInt(payload.length);out.write(digest(payload));out.write(payload);
                    out.flush();output.getFD().sync();
                }
                check(stop);
                // No non-atomic fallback: previous valid state survives a failed update.
                Files.move(temp,file,StandardCopyOption.ATOMIC_MOVE,StandardCopyOption.REPLACE_EXISTING);
                committed=true;
                // Commit point. Caller must report success even if cancelled just after commit.
            } finally {if(!committed)Files.deleteIfExists(temp);}
        }
    }

    private static byte[] digest(byte[] raw)throws GeneralSecurityException {
        return MessageDigest.getInstance("SHA-256").digest(raw);
    }
    private static void check(AtomicBoolean stop)throws InterruptedException {
        if(stop.get()||Thread.currentThread().isInterrupted())throw new InterruptedException();
    }
}
