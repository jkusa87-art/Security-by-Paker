// GPL-3.0-only. Family presentation preferences only; never persists scan data.
package io.github.jkusa87art.security;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.Configuration;
import android.content.res.ColorStateList;
import android.graphics.Typeface;
import android.graphics.drawable.RippleDrawable;
import android.graphics.drawable.StateListDrawable;
import android.view.View;
import android.graphics.Color;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.os.Bundle;
import android.os.LocaleList;
import android.view.Gravity;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;
import java.util.Arrays;
import java.util.Locale;

abstract class PakerActivity extends Activity {
    private boolean darkMode;
    protected int background(){return darkMode?0xFF0B1120:0xFFF8FAFC;}
    protected int surface(){return darkMode?0xFF111827:0xFFFFFFFF;}
    protected int outline(){return darkMode?0xFF293548:0xFFE2E8F0;}
    protected int primaryText(){return darkMode?0xFFF8FAFC:0xFF0F172A;}
    protected int secondaryText(){return darkMode?0xFF94A3B8:0xFF475569;}
    protected int accent(){return 0xFFF97316;}
    protected int warningText(){return darkMode?0xFFFCD34D:0xFF92400E;}
    protected int warningSurface(){return darkMode?0xFF382919:0xFFFFF7E8;}
    private static final String PREFERENCES="paker-presentation";
    private static final String[] CODES={"system","en","pl","de","fr","es","it","pt","nl","cs","sk","uk","ru","tr","zh"};
    private static final String[] NAMES={"","English","Polski","Deutsch","Français","Español","Italiano","Português","Nederlands","Čeština","Slovenčina","Українська","Русский","Türkçe","中文"};
    private static final String[] THEMES={"system","light","dark"};
    private SharedPreferences presentation(){return getSharedPreferences(PREFERENCES,Context.MODE_PRIVATE);}
    private static String choice(SharedPreferences prefs,String key,String[] allowed){
        String value=prefs.getString(key,"system");
        return Arrays.asList(allowed).contains(value)?value:"system";
    }
    @Override protected void attachBaseContext(Context base){
        String lang=choice(base.getSharedPreferences(PREFERENCES,Context.MODE_PRIVATE),"language",CODES);
        if(!"system".equals(lang)){
            Configuration config=new Configuration(base.getResources().getConfiguration());
            config.setLocales(new LocaleList(Locale.forLanguageTag(lang),Locale.ENGLISH));
            base=base.createConfigurationContext(config);
        }
        super.attachBaseContext(base);
    }
    @Override protected void onCreate(Bundle state){
        String theme=choice(presentation(),"theme",THEMES);
        boolean systemDark=(getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK)==Configuration.UI_MODE_NIGHT_YES;
        darkMode="dark".equals(theme)||("system".equals(theme)&&systemDark);
        setTheme(darkMode?R.style.PakerDark:R.style.PakerLight);
        super.onCreate(state);
    }
    protected void applyContentInsets(android.view.View content){
        content.setOnApplyWindowInsetsListener((view,insets)->{
            if(android.os.Build.VERSION.SDK_INT>=30){
                android.graphics.Insets safe=insets.getInsets(android.view.WindowInsets.Type.systemBars()|android.view.WindowInsets.Type.displayCutout());
                view.setPadding(safe.left,safe.top,safe.right,safe.bottom);
            }else{
                view.setPadding(insets.getSystemWindowInsetLeft(),insets.getSystemWindowInsetTop(),
                    insets.getSystemWindowInsetRight(),insets.getSystemWindowInsetBottom());
            }
            return insets;
        });
        content.requestApplyInsets();
    }
    protected int dp(int value){return Math.round(value*getResources().getDisplayMetrics().density);}
    protected GradientDrawable rounded(int fill,int border,int radius){
        GradientDrawable shape=new GradientDrawable();shape.setColor(fill);shape.setCornerRadius(dp(radius));
        if(border!=0)shape.setStroke(dp(1),border);return shape;
    }
    protected LinearLayout card(LinearLayout parent){
        LinearLayout c=new LinearLayout(this);c.setOrientation(LinearLayout.VERTICAL);
        c.setPadding(dp(16),dp(14),dp(16),dp(14));c.setBackground(rounded(surface(),outline(),12));
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,-2);lp.bottomMargin=dp(12);parent.addView(c,lp);return c;
    }
    protected TextView label(LinearLayout parent,int resource,int sp,boolean heading){
        TextView t=new TextView(this);if(resource!=0)t.setText(resource);t.setTextSize(sp);
        t.setTextColor(heading?primaryText():secondaryText());
        if(heading){t.setTypeface(null,Typeface.BOLD);if(android.os.Build.VERSION.SDK_INT>=28)t.setAccessibilityHeading(true);}
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,-2);lp.bottomMargin=dp(6);parent.addView(t,lp);return t;
    }
    protected void styleButton(Button b,boolean primary){
        b.setAllCaps(false);b.setTextSize(15);b.setMinHeight(dp(48));b.setMinimumHeight(dp(48));
        b.setMinWidth(0);b.setMinimumWidth(0);b.setPadding(dp(12),dp(10),dp(12),dp(10));
        b.setTextColor(new ColorStateList(new int[][]{new int[]{-android.R.attr.state_enabled},new int[]{}},
                new int[]{secondaryText(),primary?0xFF16110C:primaryText()}));
        StateListDrawable states=new StateListDrawable();
        states.addState(new int[]{-android.R.attr.state_enabled},rounded(background(),outline(),8));
        states.addState(new int[]{},rounded(primary?accent():surface(),primary?0:outline(),8));
        b.setBackgroundTintList(null);
        b.setBackground(new RippleDrawable(ColorStateList.valueOf(0x337F7F7F),states,rounded(Color.WHITE,0,8)));
        b.setStateListAnimator(null);
    }
    protected Button action(LinearLayout parent,int resource,boolean primary,View.OnClickListener listener){
        Button b=new Button(this);b.setText(resource);styleButton(b,primary);b.setOnClickListener(listener);
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,-2);lp.topMargin=dp(6);parent.addView(b,lp);return b;
    }
    protected void styleInput(android.widget.EditText edit){
        edit.setTextColor(primaryText());edit.setHintTextColor(secondaryText());edit.setBackground(rounded(background(),outline(),8));
        edit.setPadding(dp(12),dp(12),dp(12),dp(12));
    }
    protected void warningStyle(TextView warning){
        warning.setTextColor(warningText());warning.setBackground(rounded(warningSurface(),0,8));
        warning.setPadding(dp(12),dp(10),dp(12),dp(10));
    }
    protected boolean presentationAllowed(){return true;}
    protected boolean presentationHasSession(){return false;}
    protected int presentationResetMessage(){return R.string.presentation_reset;}
    private String currentLanguage(){
        String value=choice(presentation(),"language",CODES);
        if("system".equals(value)){
            value=getResources().getConfiguration().getLocales().get(0).getLanguage();
            if(!Arrays.asList(CODES).contains(value))value="en";
        }
        return value;
    }
    private void savePreference(String key,String value){
        if(!presentationAllowed()||value.equals(presentation().getString(key,"system")))return;
        Runnable change=()->{presentation().edit().putString(key,value).apply();recreate();};
        if(presentationHasSession()){
            // A screen recreation intentionally does not retain private results.
            new AlertDialog.Builder(this).setTitle(R.string.settings)
                .setMessage(presentationResetMessage())
                .setNegativeButton(R.string.cancel,null)
                .setPositiveButton(android.R.string.ok,(d,w)->change.run()).show();
        }else change.run();
    }
    private void languages(){
        if(!presentationAllowed())return;
        String[] labels=NAMES.clone();
        labels[0]=getString(R.string.system_language);
        int selected=Arrays.asList(CODES).indexOf(choice(presentation(),"language",CODES));
        new AlertDialog.Builder(this).setTitle(R.string.language_label)
            .setSingleChoiceItems(labels,selected,(d,w)->{d.dismiss();savePreference("language",CODES[w]);})
            .setNegativeButton(R.string.cancel,null).show();
    }
    private void themes(){
        if(!presentationAllowed())return;
        String[] labels={getString(R.string.system),getString(R.string.light),getString(R.string.dark)};
        int selected=Arrays.asList(THEMES).indexOf(choice(presentation(),"theme",THEMES));
        new AlertDialog.Builder(this).setTitle(R.string.theme_label)
            .setSingleChoiceItems(labels,selected,(d,w)->{d.dismiss();savePreference("theme",THEMES[w]);})
            .setNegativeButton(R.string.cancel,null).show();
    }
    private void settings(){
        if(!presentationAllowed())return;
        String[] items={getString(R.string.language_label),getString(R.string.theme_label),getString(R.string.settings_site),getString(R.string.feedback)};
        new AlertDialog.Builder(this).setTitle(R.string.settings).setItems(items,(d,w)->{
            if(w==0)languages();else if(w==1)themes();
            else if(w==2)openExternal("https://pakersoft.com/ai-security/");
            else openExternal("https://pakersoft.com/feedback/index.html#app=security&version="+BuildConfig.VERSION_NAME+"&platform=Android&lang="+("pl".equals(currentLanguage())?"pl":"en"));
        }).setNegativeButton(R.string.cancel,null).show();
    }
    protected void openExternal(String fixed){
        try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(fixed)));}
        catch(android.content.ActivityNotFoundException e){new AlertDialog.Builder(this).setMessage(fixed).setPositiveButton(android.R.string.ok,null).show();}
    }
    private Button round(String text,int label,Runnable action){
        Button b=new Button(this);
        b.setText(text);b.setAllCaps(false);b.setTextColor(primaryText());b.setTextSize(15);b.setPadding(0,0,0,0);
        b.setMinWidth(0);b.setMinHeight(0);b.setMinimumWidth(0);b.setMinimumHeight(0);
        b.setContentDescription(getString(label));
        GradientDrawable shape=new GradientDrawable();
        shape.setShape(GradientDrawable.OVAL);shape.setColor(Color.TRANSPARENT);shape.setStroke(dp(1),outline());
        android.util.TypedValue highlight=new android.util.TypedValue();
        getTheme().resolveAttribute(android.R.attr.colorControlHighlight,highlight,true);
        b.setBackground(new android.graphics.drawable.RippleDrawable(android.content.res.ColorStateList.valueOf(highlight.data),shape,null));
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(dp(48),dp(48));lp.leftMargin=dp(3);b.setLayoutParams(lp);
        b.setOnClickListener(v->{if(presentationAllowed())action.run();});
        return b;
    }
    protected LinearLayout familyHeader(int title){
        LinearLayout bar=new LinearLayout(this);bar.setOrientation(LinearLayout.HORIZONTAL);bar.setGravity(Gravity.CENTER_VERTICAL);
        android.widget.ImageView logo=new android.widget.ImageView(this);
        logo.setImageResource(R.drawable.paker_mark);
        logo.setScaleType(android.widget.ImageView.ScaleType.FIT_CENTER);
        logo.setImportantForAccessibility(android.view.View.IMPORTANT_FOR_ACCESSIBILITY_NO);
        LinearLayout.LayoutParams mark=new LinearLayout.LayoutParams(dp(42),dp(42));mark.rightMargin=dp(8);
        bar.addView(logo,mark);
        TextView text=new TextView(this);text.setText(title);text.setTextSize(19);text.setTextColor(primaryText());text.setTypeface(null,Typeface.BOLD);
        bar.addView(text,new LinearLayout.LayoutParams(0,LinearLayout.LayoutParams.WRAP_CONTENT,1f));
        bar.addView(round(currentLanguage().toUpperCase(Locale.ROOT),R.string.language_label,this::languages));
        bar.addView(round("◐",R.string.theme_label,this::themes));
        bar.addView(round("⚙",R.string.settings,this::settings));
        return bar;
    }
    protected void familyFooter(LinearLayout layout){
        Button other=new Button(this);other.setAllCaps(false);other.setText(R.string.family_apps);
        styleButton(other,false);other.setOnClickListener(v->openExternal("https://pakersoft.com/"));layout.addView(other);
    }
}
