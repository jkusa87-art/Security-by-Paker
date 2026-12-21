// GPL-3.0-only. Local read-only scanning of streams provided by Android's picker.
package io.github.jkusa87art.security;

import java.io.FilterInputStream;
import java.io.InputStreamReader;
import java.io.InputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Collections;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.atomic.AtomicBoolean;

public final class HashScanner {
    public static final long FILE_LIMIT = 512L * 1024 * 1024;
    static final int LIST_LIMIT = 16 * 1024 * 1024;
    static final int MAX_ROWS=100_000;
    private static final int MAX_LINES=MAX_ROWS+1000;
    static final String EICAR = "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f";

    // Historical research indicators, NOT a maintained threat feed.
    // NCSC, Hexed Noodle, 26 July 2021, metadata table; see docs/ANDROID_HASH_INDICATORS.md.
    private static final Map<String,String> BUNDLED_INDICATORS;
    static {
        Map<String,String> seed=new HashMap<>();
        seed.put("2365a48f7d6cf6dcc83195f06ea11b93c955c3a491c60b50ba42788917ba22e2","NCSC: Hexed Noodle (2021)");
        seed.put("98909e68fe603a86de5488b8f8860a33dafdace03eebf56f9d680a84c2b66521","NCSC: Hexed Noodle (2021)");
        // BEGIN GENERATED ESET RESEARCH HASHES
        seed.put("016c602caf1731d2d53e7f93dd41c04b26778a65c5c27e64a2f0c2c8d5fb87e0","ESET Research: Kamran");
        seed.put("05417b82e39c76b0d2582709ff2d643c348837d0434c842d6d80da31e816210a","ESET Research: NGate");
        seed.put("0cb41557841ff6f314c398250a165706e0b18f93674a7c12f4489018a1661673","ESET Research: AridSpy");
        seed.put("0ef295b8e4eeb1374d44f9fcf68e28815a7ec8eabb22e3d3ddb5b20d9dc1f4dd","ESET Research: NGate");
        seed.put("0fe1d40300ed1974391f9d4e15d5f0c95119c11160d096d6571efff8119bf072","ESET Research: NGate");
        seed.put("13d67a630b8536f27c95a0df268741a27fb08ff0ccd27bb5424a5eeeb0741f52","ESET Research: NGate");
        seed.put("162f8c6bafe0c343c37f173344c4f6880eaec0aea7b491565db874366b161784","ESET Research: NGate");
        seed.put("17a16f08108e25af1c8b058adbaca2cada6a93c2d38c9854148f9e9caac76ac3","ESET Research: NGate");
        seed.put("19df327e7c0ffe8bd883f044c3906424cefe893d50a0d5386e8445668d2dd1e4","ESET Research: AridSpy");
        seed.put("1b916c486ec621fb66bd4521dddad5df69bd35c4b76a980c0b924babf566cb84","ESET Research: NGate");
        seed.put("1d126e5904dde3b46175a4aae89eec1fb8a6b80e35b1f473878e5dd288f8aae6","ESET Research: NGate");
        seed.put("20505a62147fa01fd4e66fd9568725189899456083e17d9a895aeb8274290139","ESET Research: AridSpy");
        seed.put("22b8e11e8ec946800381942a33b8b317747d14e697cb32e426f3e6fbb5c8ab3b","ESET Research: NGate");
        seed.put("47430361b57ffdb0384353178e5a46af50595a4adb7474fa19951c7fb7a2868f","ESET Research: AridSpy");
        seed.put("4b524358dc37e7ffda77573bcee1c8ef9d3183f5cb67e5b19ae7e172bd60163f","ESET Research: GREF / BadBazaar");
        seed.put("4ebdfa738ef74945f6165e337050889dfa0aad61115b738672bbeda648a59dab","ESET Research: GravityRAT");
        seed.put("52ff338f0f85c32678e7f614f0ce9ceeeea9e7d9cf4ddc3abb4446a2935949f2","ESET Research: GREF / BadBazaar");
        seed.put("549d726fe2b775cfdd1304c2d689dfd779731336a3143225dc3c095440f69ed0","ESET Research: GREF / BadBazaar");
        seed.put("58ccc0f239241cbcd023a5eb0800786a20df9303854e6365ac66b99038c76d72","ESET Research: GREF / BadBazaar");
        seed.put("5c28134dee20ddff2f35385867cb77727da73183b0aea42ac42a5e32007625e8","ESET Research: NGate");
        seed.put("6290d860b12c4981180f1acba8277dcd6ff7c50b811c267b80044f32126f8055","ESET Research: AridSpy");
        seed.put("6a75ce2897a5ade56c4f7e5240cbefe7fc7fde599dd6f95949289a2640e3ad22","ESET Research: NGate");
        seed.put("6e3eea7fb31b8e81026021307247f6eecc5b7f97f35e900796f4786746cde3b8","ESET Research: NGate");
        seed.put("750886cf50faa37df1b9eb4ae48af1758d35badf8269242e310ec4db1ac1d6e5","ESET Research: AridSpy");
        seed.put("7aac86b914b56baebf002e4f4ab93f5145be77fe99fcba8bb2845b1058bb203e","ESET Research: AridSpy");
        seed.put("89ea177e5043876829228a5b5f736b43b8215480ab646592be808d2708f8c9b0","ESET Research: AridSpy");
        seed.put("8c93845d33f36a96a72deb5d0a07a9be93589461dd3bce8c87293d82d18459af","ESET Research: NGate");
        seed.put("914b290675a688bb63ff147104b170afffd1c20e602ede16c45e40d03381ea7d","ESET Research: AridSpy");
        seed.put("95d906dca5a3be5cf066268662b3c953860e54e9cdcfcd427faf0aaa9cb62bad","ESET Research: NGate");
        seed.put("9bad10b87be2a9b52ea5778036eef5a6fd43527e5140596d0e9b0481fec6b88d","ESET Research: NGate");
        seed.put("9d3f0d7a99c12c031b92f855c32971de7bd6bacdbff0b54482ecfe75497662d5","ESET Research: NGate");
        seed.put("a4e74f74e675a08fdf8e0b55d5da59af8f1c67a2820c97ba6c6790b29589663d","ESET Research: AridSpy");
        seed.put("b028c30f784919c53a74089b5eee6a554fb9b9c7dd914f2d0a434dd2aacf4a0a","ESET Research: NGate");
        seed.put("b13a41d094c4d26b413c3dc1c7d180a9e164f599964e114a78e2bb219c578f2e","ESET Research: NGate");
        seed.put("b696f443fa40dbbb775ade3645c9e7ab0976dc14d9b36d5ab0851ab39a20999e","ESET Research: AridSpy");
        seed.put("cace16a3ef7594ac9881a5a3baa3426b30a4d8c5f0f5caf378946f6ca72a4868","ESET Research: AridSpy");
        seed.put("caf0a39318cfc1e65eae773a28de62ce08b7cf1b9d4264e843576165411e2a84","ESET Research: GravityRAT");
        seed.put("d6140ef329f2a8f141a05055b1d583a40dc9f5b26b00c63c72c7ebd82fa3c7ec","ESET Research: AridSpy");
        seed.put("daf3d2cb6f1bbb7c8d1cfb5fc0db23afc304a622ebb24aa940228be691bcda2d","ESET Research: GREF / BadBazaar");
        seed.put("ddb91e692d0276684ac1a8af5f9ce5215fe53175c5918ce76906d45cfc2c7a03","ESET Research: AridSpy");
        seed.put("ddd9e5cfa9e1ddd8d849baef2b487a1608d1695f44c70f246c101de1275887dd","ESET Research: NGate");
        seed.put("e19a7c8e4994ea4ed680136c9e3a6fff7b82c72f5743952821a446b6cb830f06","ESET Research: NGate");
        seed.put("e494ce6af136876cba1adfe3f9d6e151f1dcf9a38059897cfb509e30e12b8c7b","ESET Research: NGate");
        seed.put("e9edf3dce24f4e5057f56a3a68c8f4bc3528158e4431be64c031b7a738b312ab","ESET Research: GravityRAT");
        seed.put("f19a8bd4ebd1ef6c60f3e83d04638beb5ef4a51b01fa6d5a68d565bdf0b46219","ESET Research: NGate");
        seed.put("f4ddfd426440829bcbbbe789cb0c18fa3a23798eb5643f1c88b7986390b3d648","ESET Research: AridSpy");
        seed.put("f4f39a97845c67f655e7fd69aa5bb1b1809054bdebc7cd06cec86345e93e1d65","ESET Research: NGate");
        seed.put("f56170fc141e2fce7449a01af9bda7b22b8909b6c8eaf698e5a149e3da75eeac","ESET Research: NGate");
        seed.put("f636a7a0c57061536c0c7ad6f02d9e3b1b1b91189b9bb8e6fc763d31e940c2b5","ESET Research: NGate");
        // END GENERATED ESET RESEARCH HASHES
        BUNDLED_INDICATORS=Collections.unmodifiableMap(seed);
    }
    public static int bundledCount() {return BUNDLED_INDICATORS.size();}
    // Manual imports cannot hide or relabel the built-in entries.
    static String indicatorLabel(String digest,Map<String,String> imported) {
        String official=BUNDLED_INDICATORS.get(digest);
        return official!=null?official:imported.get(digest);
    }

    public static final class Result {
        public final String sha256;
        public final long size;
        public final String state;
        public final String detail;
        public final ProfileModel.Analysis analysis;
        Result(String sha256,long size,String state,String detail) {
            this(sha256,size,state,detail,null);
        }
        Result(String sha256,long size,String state,String detail,ProfileModel.Analysis analysis) {
            this.sha256=sha256; this.size=size; this.state=state; this.detail=detail; this.analysis=analysis;
        }
    }

    private static void check(AtomicBoolean stop) throws InterruptedException {
        if (stop.get() || Thread.currentThread().isInterrupted()) throw new InterruptedException();
    }

    public static Result scan(InputStream file, Map<String,String> hashes, AtomicBoolean stop) throws Exception {
        return scan(file,hashes,stop,false);
    }

    public static Result scan(InputStream file, Map<String,String> hashes, AtomicBoolean stop, boolean aiLab) throws Exception {
        return scan(file,hashes,Collections.emptyMap(),stop,aiLab);
    }

    static Result scan(InputStream file, Map<String,String> hashes, Map<String,String> signed, AtomicBoolean stop, boolean aiLab) throws Exception {
        check(stop);
        long[] histogram=aiLab?new long[256]:null;
        MessageDigest sha = MessageDigest.getInstance("SHA-256");
        byte[] chunk = new byte[128 * 1024];
        int n;
        long size=0;
        while ((n=file.read(chunk)) != -1) {
            check(stop);
            size+=n;
            if(size>FILE_LIMIT) return new Result("",0,"skipped","size_limit");
            sha.update(chunk,0,n);
            if(histogram!=null && size<=ProfileModel.LIMIT) {
                for(int i=0;i<n;i++) histogram[chunk[i]&0xff]++;
            }
        }
        check(stop);
        StringBuilder out=new StringBuilder(64);
        for(byte b:sha.digest()) out.append(String.format(Locale.ROOT,"%02x",b & 0xff));
        String digest=out.toString();
        ProfileModel.Analysis analysis=aiLab?ProfileModel.evaluate(histogram,size):null;
        if(EICAR.equals(digest)) return new Result(digest,size,"test","eicar",analysis);
        String indicator=BUNDLED_INDICATORS.get(digest);
        if(indicator==null)indicator=signed.get(digest);
        if(indicator==null)indicator=hashes.get(digest);
        if(indicator!=null) return new Result(digest,size,"review",indicator,analysis);
        return new Result(digest,size,"unknown","no_hash_match",analysis);
    }

    public static Map<String,String> readList(InputStream in,AtomicBoolean stop) throws Exception {
        check(stop);
        // Stream within hard byte, line, and entry limits (avoid splitting a
        // hostile 16 MiB list into millions of temporary strings).
        InputStream bounded=new FilterInputStream(in) {
            private long total=0;
            private void count(int n)throws IOException {
                if(n>0&&(total+=n)>LIST_LIMIT)throw new IOException("list_limit");
            }
            @Override public int read(byte[] b,int off,int len)throws IOException {
                int n=super.read(b,off,len);count(n);return n;
            }
            @Override public int read()throws IOException {
                int n=super.read();if(n!=-1)count(1);return n;
            }
        };
        InputStreamReader reader=new InputStreamReader(bounded,StandardCharsets.UTF_8.newDecoder());
        Map<String,String> result=new HashMap<>();
        char[] chunk=new char[8192];
        StringBuilder line=new StringBuilder();
        boolean first=true, cr=false;
        int n, lines=0;
        while((n=reader.read(chunk))!=-1) {
            check(stop);
            for(int i=0;i<n;i++) {
                char c=chunk[i];
                if(first){first=false;if(c=='\uFEFF')continue;}
                if(cr&&c!='\n')throw new IOException("invalid_hash_list");
                if(c=='\r'){cr=true;continue;}
                if(c=='\n'){
                    cr=false;
                    if(++lines>MAX_LINES)throw new IOException("list_limit");
                    parseLine(line.toString(),result);line.setLength(0);
                } else {
                    if(line.length()>=1024)throw new IOException("list_limit");
                    line.append(c);
                }
            }
        }
        check(stop);
        if(cr)throw new IOException("invalid_hash_list");
        if(line.length()>0){
            if(++lines>MAX_LINES)throw new IOException("list_limit");
            parseLine(line.toString(),result);
        }
        return result;
    }

    private static void parseLine(String line,Map<String,String> result)throws IOException {
        if(line.trim().isEmpty()||line.trim().startsWith("#"))return;
        String[] parts=line.split("\\t",-1);
        String hash=parts[0].trim().toLowerCase(Locale.ROOT);
        if(parts.length!=2||!hash.matches("[0-9a-f]{64}")||parts[1].trim().isEmpty()
            ||parts[1].length()>160||parts[1].codePoints().anyMatch(c->Character.isISOControl(c)||Character.getType(c)==Character.FORMAT||Character.getType(c)==Character.LINE_SEPARATOR||Character.getType(c)==Character.PARAGRAPH_SEPARATOR))
            throw new IOException("invalid_hash_list");
        String label=parts[1].trim();
        if(result.containsKey(hash)&&!result.get(hash).equals(label))throw new IOException("duplicate_hash");
        if(!result.containsKey(hash)&&result.size()>=MAX_ROWS)throw new IOException("list_limit");
        result.put(hash,label);
    }
}
