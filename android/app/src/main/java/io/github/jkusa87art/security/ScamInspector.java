// GPL-3.0-only. Local contextual rules, no message collection or networking.
package io.github.jkusa87art.security;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;
import java.util.regex.Pattern;
final class ScamInspector {
    static final int LIMIT=GeneratedScamRules.LIMIT;
    private static final Pattern BLANK=Pattern.compile(GeneratedScamRules.BLANK);
    private static final Pattern FORMATTING=Pattern.compile("[\\p{Mn}\\p{Cf}]");
    private static final Pattern NON_ASCII=Pattern.compile("[^a-z0-9]+");
    private static final Pattern[] COMPILED=compileRules();
    private static Pattern[] compileRules(){
        Pattern[] out=new Pattern[GeneratedScamRules.RULES.length];
        for(int i=0;i<out.length;i++)out[i]=Pattern.compile(GeneratedScamRules.RULES[i][1]);
        return out;
    }
    private static List<String> actionKeys(List<String> p){
        ArrayList<String> a=new ArrayList<>();
        for(String[] r:GeneratedScamRules.ACTIONS)for(String id:r[1].split(","))if(p.contains(id)){a.add(r[0]);break;}
        return a;
    }
    static final class Result {
        final String status;
        final List<String> patterns;
        final Set<String> signals;
        final List<String> actions;
        Result(String s,List<String> p,Set<String> f){
            actions=Collections.unmodifiableList(actionKeys(p));
            status=s;patterns=Collections.unmodifiableList(p);signals=Collections.unmodifiableSet(f);
        }
    }
    private static boolean all(Set<String> f,String... n){for(String k:n)if(!f.contains(k))return false;return true;}
    private static boolean any(Set<String> f,String... n){for(String k:n)if(f.contains(k))return true;return false;}
    private static List<String> match(Set<String> f,String[][] rules){
        List<String> out=new ArrayList<>();
        for(String[] r:rules){
            if(all(f,r[1].split(","))&&(r[2].isEmpty()||any(f,r[2].split(",")))&&!out.contains(r[0]))out.add(r[0]);
        }
        return out;
    }
    static Result inspect(String text) {
        if(text==null||text.length()>LIMIT||BLANK.matcher(text).matches())throw new IllegalArgumentException("unsupported_message");
        String norm=Normalizer.normalize(text.toLowerCase(Locale.ROOT).replace('ł','l'),Normalizer.Form.NFKD);
        String c=NON_ASCII.matcher(FORMATTING.matcher(norm).replaceAll("")).replaceAll(" ").trim();
        Set<String> f=new HashSet<>();
        for(int i=0;i<COMPILED.length;i++)if(COMPILED[i].matcher(c).find())f.add(GeneratedScamRules.RULES[i][0]);
        List<String> p=match(f,GeneratedScamRules.STRONG);
        boolean strong=!p.isEmpty();
        List<String> review=match(f,GeneratedScamRules.REVIEW);
        if(!strong)p=review;
        else{
            Set<String> covered=new HashSet<>(actionKeys(p));
            for(String candidate:review){
                if(p.contains(candidate))continue;
                List<String> extra=actionKeys(Collections.singletonList(candidate));
                extra.removeAll(covered);
                if(!extra.isEmpty()){p.add(candidate);covered.addAll(extra);}
            }
        }
        return new Result(strong?"strong_signals":p.isEmpty()?"no_pattern":"review",p,f);
    }
}
