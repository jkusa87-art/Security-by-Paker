// GPL-3.0-only. Manual, user-controlled assistance; no monitoring or auto-send.
package io.github.jkusa87art.security;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Bundle;
import android.text.InputType;
import android.view.View;
import android.view.WindowManager;
import android.view.inputmethod.EditorInfo;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import java.util.Arrays;

public final class SeniorActivity extends PakerActivity {
    private static final String PREFS="family_local";
    private static final String TRUSTED="trusted_number";
    private final String[] answers=new String[FamilySafety.COUNT];
    private int step=0;
    private SharedPreferences prefs;
    private ScrollView scroll;
    private LinearLayout layout,checkPanel;
    private TextView progress,question,outcome,savedNumber;
    private EditText number;
    private Button yes,no,unknown,previous,reset,dial,sms,forget;

    private TextView text(LinearLayout parent,int resource,int sp){
        TextView t=new TextView(this);if(resource!=0)t.setText(resource);
        t.setTextSize(sp);t.setPadding(0,dp(6),0,dp(6));parent.addView(t);
        t.setSaveEnabled(false);return t;
    }
    private Button button(LinearLayout parent,int resource,View.OnClickListener action){
        Button b=new Button(this);b.setText(resource);styleButton(b,resource==R.string.family_message_title||resource==R.string.family_call);b.setTextSize(20);
        b.setMinHeight(dp(56));b.setPadding(dp(12),dp(10),dp(12),dp(10));
        b.setOnClickListener(action);parent.addView(b);return b;
    }
    private void heading(LinearLayout parent,int resource){
        TextView t=text(parent,resource,25);t.setTypeface(null,android.graphics.Typeface.BOLD);
        if(android.os.Build.VERSION.SDK_INT>=28)t.setAccessibilityHeading(true);
    }
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_SECURE);
        setTitle(R.string.family_title);
        prefs=getSharedPreferences(PREFS,MODE_PRIVATE);
        scroll=new ScrollView(this);
        layout=new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        layout.setPadding(dp(18),dp(16),dp(18),dp(22));
        scroll.addView(layout);layout.setBackgroundColor(background());
        applyContentInsets(scroll);
        heading(layout,R.string.family_title);
        text(layout,R.string.family_intro,19);
        button(layout,R.string.family_message_title,v->{
            Intent i=new Intent(this,ScamActivity.class);
            i.putExtra("senior_mode",true);
            startActivity(i);
        });
        button(layout,R.string.family_call,v->jumpToChecklist());
        heading(layout,R.string.family_contact);
        savedNumber=text(layout,0,20);
        text(layout,R.string.family_contact_hint,17);
        number=new EditText(this);
        number.setTextSize(20);number.setSingleLine(true);number.setHint(R.string.family_number);
        number.setInputType(InputType.TYPE_CLASS_PHONE);
        number.setImeOptions(EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING);
        number.setImportantForAutofill(View.IMPORTANT_FOR_AUTOFILL_NO);
        number.setSaveEnabled(false);styleInput(number);layout.addView(number);
        button(layout,R.string.family_save_number,v->saveContact());
        forget=button(layout,R.string.family_forget_number,v->forgetContact());
        dial=button(layout,R.string.family_dial,v->prepareHelp(false));
        sms=button(layout,R.string.family_sms,v->prepareHelp(true));
        text(layout,R.string.family_sms_local,17);
        heading(layout,R.string.family_call);
        text(layout,R.string.family_call_intro,18);
        checkPanel=new LinearLayout(this);checkPanel.setOrientation(LinearLayout.VERTICAL);layout.addView(checkPanel);
        progress=text(checkPanel,0,19);
        question=text(checkPanel,0,24);
        question.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_POLITE);
        yes=button(checkPanel,R.string.family_yes,v->answer("yes"));
        no=button(checkPanel,R.string.family_no,v->answer("no"));
        unknown=button(checkPanel,R.string.family_unknown,v->answer("unknown"));
        previous=button(checkPanel,R.string.family_back,v->{if(step>0){step--;render();jumpToChecklist();}});
        reset=button(checkPanel,R.string.family_reset,v->{Arrays.fill(answers,null);step=0;render();jumpToChecklist();});
        outcome=text(checkPanel,0,24);
        outcome.setTypeface(null,android.graphics.Typeface.BOLD);
        outcome.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_POLITE);
        text(checkPanel,R.string.family_advice,19);
        setContentView(scroll);
        updateContact();
        render();
    }

    private void answer(String value){
        if(step>=answers.length)return;
        answers[step]=value;step++;render();jumpToChecklist();
    }
    private void jumpToChecklist(){
        if(checkPanel!=null)scroll.post(()->scroll.smoothScrollTo(0,checkPanel.getTop()));
    }
    private void render(){
        boolean finished=step==answers.length;
        progress.setText(getString(R.string.family_question_number,Math.min(step+1,answers.length),answers.length));
        if(finished){
            question.setText("");
            outcome.setText(getResources().getIdentifier("family_"+FamilySafety.checklist(answers),"string",getPackageName()));
        }else{
            int id=getResources().getIdentifier("family_question_"+FamilySafety.question(step),"string",getPackageName());
            question.setText(id);outcome.setText("");
        }
        yes.setVisibility(finished?View.GONE:View.VISIBLE);
        no.setVisibility(finished?View.GONE:View.VISIBLE);
        unknown.setVisibility(finished?View.GONE:View.VISIBLE);
        previous.setEnabled(step>0);
        // Keep the current question/answer section accessible after layout changes.
    }

    private String trusted(){
        try{
            String saved=prefs.getString(TRUSTED,"");
            if(saved==null||saved.isEmpty())return "";
            return FamilySafety.normalizePhone(saved);
        }catch(RuntimeException e){return "";}
    }
    private void updateContact(){
        String phone=trusted();
        if(phone.isEmpty())savedNumber.setText(R.string.family_empty);else savedNumber.setText(phone);
        forget.setEnabled(!phone.isEmpty());dial.setEnabled(!phone.isEmpty());sms.setEnabled(!phone.isEmpty());
    }
    private void notice(int resource){
        new AlertDialog.Builder(this).setMessage(resource).setPositiveButton(android.R.string.ok,null).show();
    }
    private void saveContact(){
        final String phone;
        try{phone=FamilySafety.normalizePhone(number.getText().toString());}
        catch(IllegalArgumentException ex){notice(R.string.family_number_invalid);return;}
        new AlertDialog.Builder(this).setTitle(R.string.family_contact)
            .setMessage(getString(R.string.family_number_confirm)+"\n\n"+phone)
            .setNegativeButton(R.string.cancel,null)
            .setPositiveButton(R.string.family_save_number,(d,w)->{
                if(prefs.edit().putString(TRUSTED,phone).commit()){
                    number.setText("");updateContact();notice(R.string.family_number_saved);
                }else{updateContact();notice(R.string.family_contact_write_failed);}
            }).show();
    }
    private void forgetContact(){
        new AlertDialog.Builder(this).setTitle(R.string.family_contact)
            .setMessage(R.string.family_remove_confirm)
            .setNegativeButton(R.string.cancel,null)
            .setPositiveButton(R.string.family_forget_number,(d,w)->{
                if(prefs.edit().remove(TRUSTED).commit()){
                    number.setText("");updateContact();notice(R.string.family_number_removed);
                }else{updateContact();notice(R.string.family_contact_write_failed);}
            }).show();
    }
    private void prepareHelp(boolean asSms){
        final String phone=trusted();
        if(phone.isEmpty()){notice(R.string.family_number_required);return;}
        // Fixed translated text only. No original message, checklist, or metadata.
        final String fixed=getString(R.string.family_help_text);
        final String preview=phone+"\n\n"+getString(asSms?R.string.family_sms_confirm:R.string.family_dial_confirm)
                +(asSms?"\n\n"+fixed:"");
        new AlertDialog.Builder(this).setTitle(R.string.family_help)
            .setMessage(preview).setNegativeButton(R.string.cancel,null)
            .setPositiveButton(asSms?R.string.family_sms:R.string.family_dial,(d,w)->{
                // Recheck local value: never use a stale or changed recipient.
                if(!phone.equals(trusted())){notice(R.string.family_number_required);return;}
                Intent i=new Intent(asSms?Intent.ACTION_SENDTO:Intent.ACTION_DIAL,
                    Uri.parse((asSms?"smsto:":"tel:")+phone));
                if(asSms)i.putExtra("sms_body",fixed);
                try{startActivity(i);}
                catch(ActivityNotFoundException|SecurityException ex){notice(R.string.family_no_app);}
            }).show();
    }
    @Override protected void onDestroy(){
        Arrays.fill(answers,null);
        if(number!=null)number.setText("");
        super.onDestroy();
    }
}
