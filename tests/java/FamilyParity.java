package io.github.jkusa87art.security;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
public final class FamilyParity {
    public static void main(String[] args) throws Exception {
        BufferedReader reader=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        String line;
        while((line=reader.readLine())!=null){
            try{
                if(line.startsWith("A:")){
                    System.out.println(FamilySafety.checklist(line.substring(2).split(",",-1)));
                }else if(line.startsWith("P:")){
                    String phone=new String(Base64.getDecoder().decode(line.substring(2)),StandardCharsets.UTF_8);
                    System.out.println(FamilySafety.normalizePhone(phone));
                }else throw new IllegalArgumentException("bad_fixture");
            }catch(IllegalArgumentException ex){System.out.println("invalid");}
        }
    }
}
