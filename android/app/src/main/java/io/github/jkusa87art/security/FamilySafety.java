// GPL-3.0-only. No platform APIs or personal data persistence.
package io.github.jkusa87art.security;
import java.util.Arrays;
import java.util.regex.Pattern;
final class FamilySafety {
    static final int COUNT=GeneratedFamily.QUESTIONS.length;
    static String question(int index){
        if(index<0||index>=COUNT)throw new IllegalArgumentException("invalid_question");
        return GeneratedFamily.QUESTIONS[index];
    }
    static String checklist(String[] answers){
        if(answers==null||answers.length!=COUNT)throw new IllegalArgumentException("invalid_answers");
        boolean yes=false,unknown=false;
        for(String a:answers){
            if(!Arrays.asList(GeneratedFamily.ANSWERS).contains(a))throw new IllegalArgumentException("invalid_answers");
            yes|="yes".equals(a);unknown|="unknown".equals(a);
        }
        return yes?"pause":unknown?"uncertain":"no_selected_signals";
    }
    static String normalizePhone(String value){
        if(value==null||value.length()>40)throw new IllegalArgumentException("invalid_phone");
        String v=value.replaceAll("^ +| +$","");
        if(!Pattern.matches(GeneratedFamily.PHONE_INPUT,v))throw new IllegalArgumentException("invalid_phone");
        String normalized=v.replace(" ","").replace("-","");
        if(!Pattern.matches(GeneratedFamily.PHONE_CANONICAL,normalized))throw new IllegalArgumentException("invalid_phone");
        return normalized;
    }
}
