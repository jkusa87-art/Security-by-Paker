package io.github.jkusa87art.security;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Base64;
import java.util.TreeSet;
public final class ScamParity {
    public static void main(String[] args) throws Exception {
        BufferedReader reader=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        String line;
        while((line=reader.readLine())!=null){
            try{
                String message=new String(Base64.getDecoder().decode(line),StandardCharsets.UTF_8);
                ScamInspector.Result r=ScamInspector.inspect(message);
                System.out.println(String.join("|",r.status,String.join(",",r.patterns),String.join(",",new TreeSet<>(r.signals)),String.join(",",r.actions)));
            } catch(IllegalArgumentException ex){System.out.println("invalid");}
        }
    }
}
