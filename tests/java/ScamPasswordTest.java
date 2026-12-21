package io.github.jkusa87art.security;
final class ScamPasswordTest {
    static int checks=0;
    static void check(boolean ok){checks++;if(!ok)throw new AssertionError("check "+checks);}
    static void message(String text,String status,String pattern){
        ScamInspector.Result r=ScamInspector.inspect(text);
        check(status.equals(r.status));
        if(pattern!=null)check(r.patterns.contains(pattern));
    }
    public static void main(String[] args) {
        message("Hej, podeślesz mi kod BLIK? Muszę pilnie zapłacić. Oddam wieczorem.","strong_signals","blik_pressure");
        message("Dzień dobry, pracownik banku. Konto jest zablokowane. Zainstaluj AnyDesk natychmiast.","strong_signals","remote_access_pressure");
        message("Babciu, miałem wypadek. Przelej mi pieniądze, nie dzwoń do nikogo.","strong_signals","family_emergency");
        message("To mój nowy numer, przelej proszę pieniądze.","strong_signals","new_number_payment");
        message("Bank zablokował konto. Podaj natychmiast kod SMS.","strong_signals","credential_pressure");
        message("Czy możesz mi podać kod BLIK?","review","blik_request");
        message("Zainstaluj TeamViewer.","review","remote_access_request");
        message("Pracownik banku informuje że konto jest zablokowane.","review","account_warning");
        message("Zapłaciłem dziś BLIKIEM za zakupy.","no_pattern",null);
        message("Przypominamy: nigdy nie podawaj kodu BLIK.","no_pattern",null);
        message("AnyDesk to program zdalnego dostępu.","no_pattern",null);
        message("Zadzwoń do mnie wieczorem.","no_pattern",null);
        message("Użyj B\u200bLIK, podaj kod i oddam.","strong_signals","blik_pressure");
        for(String bad:new String[]{""," ","a".repeat(8193)}){
            boolean rejected=false;try{ScamInspector.inspect(bad);}catch(IllegalArgumentException ex){rejected=true;}check(rejected);
        }
        for(int len:new int[]{16,24,128}){
            for(int i=0;i<10;i++){
                String pwd=PasswordGenerator.generate(len);
                check(pwd.length()==len);
                check(pwd.matches("[A-Za-z0-9!@#$%^&*_=+?\\-]+"));
                check(pwd.matches(".*[A-Z].*")&&pwd.matches(".*[a-z].*")&&pwd.matches(".*[0-9].*")&&pwd.matches(".*[!@#$%^&*_=+?\\-].*"));
            }
        }
        for(int bad:new int[]{0,15,129}){
            boolean rejected=false;try{PasswordGenerator.generate(bad);}catch(IllegalArgumentException ex){rejected=true;}check(rejected);
        }
        System.out.println("Anti-scam/password core: "+checks+" checks passed");
    }
}
