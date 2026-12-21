// GPL-3.0-only. Local synthetic profile inference, never a security verdict.
package io.github.jkusa87art.security;

public final class ProfileModel {
    public static final long LIMIT = 8L * 1024 * 1024;
    public static final long MIN_BYTES = 64;
    public static final class Analysis {
        public final String modelId = GeneratedProfile.MODEL_ID;
        public final String task = "synthetic-profile";
        public final boolean validatedForMalware = false;
        public final String status, code;
        public final Double score, entropyBits;
        public final long bytesAnalyzed;
        Analysis(String status,String code,Double score,Double entropy,long n) {
            this.status=status; this.code=code; this.score=score; this.entropyBits=entropy; this.bytesAnalyzed=n;
        }
    }

    public static Analysis evaluate(long[] counts,long size) {
        if(counts==null || size>LIMIT) return new Analysis("skipped","size_limit",null,null,0);
        if(size<MIN_BYTES) return new Analysis("skipped","too_small",null,null,0);
        if(counts.length!=256) return new Analysis("incomplete","invalid_features",null,null,0);
        long total=0;
        for(long n:counts) {
            if(n<0 || n>LIMIT) return new Analysis("incomplete","invalid_features",null,null,0);
            total+=n;
        }
        if(total!=size) return new Analysis("incomplete","histogram_mismatch",null,null,0);
        double[] x=new double[20];
        double entropy=0;
        for(int i=0;i<256;i++) {
            double p=(double)counts[i]/size;
            x[i/16]+=p;
            if(p>0) entropy-=p*(Math.log(p)/Math.log(2));
            if(i>=32 && i<127) x[17]+=p;
            if(i==0) x[18]=p;
            x[19]=Math.max(x[19],p);
        }
        x[16]=entropy/8;
        double z=GeneratedProfile.BIAS;
        for(int i=0;i<x.length;i++) z+=x[i]*GeneratedProfile.WEIGHTS[i];
        double e=Math.exp(-Math.abs(z));
        double score=z>=0?1/(1+e):e/(1+e);
        return new Analysis("experimental","not_a_verdict",score,entropy,size);
    }
    private ProfileModel() {}
}
