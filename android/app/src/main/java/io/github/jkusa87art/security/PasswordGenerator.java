// GPL-3.0-only. Cryptographic random generation only, no storage.
package io.github.jkusa87art.security;
import java.security.SecureRandom;
final class PasswordGenerator {
    static final int MIN=16,MAX=128,DEFAULT=24;
    private static final String[] GROUPS={"ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz","0123456789","!@#$%^&*_-+=?"};
    private static final String ALPHABET=String.join("",GROUPS);
    private static final SecureRandom RNG=new SecureRandom();
    static String generate(int len){
        if(len<MIN||len>MAX)throw new IllegalArgumentException("unsupported_length");
        while(true){
            StringBuilder s=new StringBuilder(len);
            for(int i=0;i<len;i++)s.append(ALPHABET.charAt(RNG.nextInt(ALPHABET.length())));
            boolean accepted=true;
            for(String group:GROUPS){
                boolean found=false;
                for(int i=0;i<s.length();i++)if(group.indexOf(s.charAt(i))>=0){found=true;break;}
                if(!found){accepted=false;break;}
            }
            if(accepted)return s.toString();
        }
    }
}
