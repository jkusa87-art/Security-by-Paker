// GPL-3.0-only. Explicit paste/share workflow; no background message permissions.
package io.github.jkusa87art.security;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.os.Bundle;
import android.text.InputType;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.View;
import android.view.WindowManager;
import android.view.inputmethod.EditorInfo;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

public final class ScamActivity extends PakerActivity {
    private EditText message;
    private TextView result;
    private TextView inputCount;
    private Button analyze;
    private boolean clearing=false;
    private CertSessionView cert;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_SECURE);
        setTitle(R.string.module_scam);
        boolean senior=false;
        try{senior=getIntent()!=null&&getIntent().getBooleanExtra("senior_mode",false);}
        catch(RuntimeException ignored){/* malformed external share extras */}
        ScrollView scroll=new ScrollView(this);
        LinearLayout layout=new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        int p=(int)(20*getResources().getDisplayMetrics().density);layout.setPadding(p,p,p,p);
        scroll.addView(layout);layout.setBackgroundColor(background());
        TextView title=new TextView(this);title.setText(R.string.module_scam);title.setTextSize(27);layout.addView(title);
        TextView intro=new TextView(this);intro.setText(R.string.scam_intro);intro.setTextSize(senior?21:17);layout.addView(intro);
        LinearLayout certCard=card(layout);
        cert=new CertSessionView(this,certCard);
        LinearLayout reviewCard=card(layout);
        message=new EditText(this);message.setMinLines(4);message.setMaxLines(8);message.setTextSize(senior?23:18);
        message.setInputType(InputType.TYPE_CLASS_TEXT|InputType.TYPE_TEXT_FLAG_MULTI_LINE|InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        message.setImeOptions(EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING);
        message.setImportantForAutofill(View.IMPORTANT_FOR_AUTOFILL_NO);
        message.setSaveEnabled(false);message.setHint(R.string.scam_prompt);styleInput(message);reviewCard.addView(message);
        inputCount=new TextView(this);inputCount.setTextSize(senior?18:14);reviewCard.addView(inputCount);
        analyze=new Button(this);analyze.setText(R.string.scam_check);styleButton(analyze,true);analyze.setTextSize(senior?23:18);reviewCard.addView(analyze);
        result=new TextView(this);result.setTextSize(senior?24:20);result.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_POLITE);
        result.setSaveEnabled(false);reviewCard.addView(result);
        Button clear=new Button(this);clear.setText(R.string.scam_clear);styleButton(clear,false);reviewCard.addView(clear);
        clear.setOnClickListener(v->clearReview());
        message.addTextChangedListener(new TextWatcher(){
            @Override public void beforeTextChanged(CharSequence s,int start,int count,int after){}
            @Override public void onTextChanged(CharSequence s,int start,int before,int count){
                if(!clearing)result.setText("");
                updateCount();
            }
            @Override public void afterTextChanged(Editable e){}
        });
        updateCount();
        Button help=new Button(this);help.setText(R.string.scam_share);styleButton(help,false);
        if(senior){help.setTextSize(21);help.setAllCaps(false);
            clear.setTextSize(21);clear.setAllCaps(false);clear.setMinHeight(Math.round(56*getResources().getDisplayMetrics().density));
            analyze.setAllCaps(false);help.setMinHeight(Math.round(56*getResources().getDisplayMetrics().density));
            analyze.setMinHeight(Math.round(56*getResources().getDisplayMetrics().density));}
        layout.addView(help);
        analyze.setOnClickListener(v->analyze());
        help.setOnClickListener(v->new AlertDialog.Builder(this).setTitle(R.string.scam_share)
            .setMessage(R.string.scam_share_text).setNegativeButton(R.string.cancel,null)
            .setPositiveButton(android.R.string.ok,(d,w)->{
                Intent out=new Intent(Intent.ACTION_SEND).setType("text/plain");
                out.putExtra(Intent.EXTRA_TEXT,getString(R.string.scam_share_text));
                // No original message, sender, phone number, code or analysis is sent.
                startActivity(Intent.createChooser(out,getString(R.string.scam_share)));
            }).show());
        applyContentInsets(scroll);
        setContentView(scroll);
        // Incoming shares are merely staged; no analysis until user taps.
        Intent incoming=getIntent();
        if(incoming!=null&&Intent.ACTION_SEND.equals(incoming.getAction())&&"text/plain".equals(incoming.getType())){
            try {
                CharSequence supplied=incoming.getCharSequenceExtra(Intent.EXTRA_TEXT);
                if(supplied!=null&&supplied.length()<=ScamInspector.LIMIT)message.setText(supplied.toString());
                else result.setText(supplied!=null?R.string.scam_oversized:R.string.scam_invalid);
            } catch(RuntimeException e) {result.setText(R.string.scam_invalid);}
        }
        setIntent(new Intent(this,ScamActivity.class));
    }
    private void updateCount(){
        int n=message.length();
        inputCount.setText(getString(R.string.scam_input_count)+": "+n+" / "+ScamInspector.LIMIT
            +(n>ScamInspector.LIMIT?"\n"+getString(R.string.scam_oversized):""));
        // Do not truncate silently: shortened messages could lose critical context.
        analyze.setEnabled(n>0&&n<=ScamInspector.LIMIT);
    }
    private void clearInput(){
        clearing=true;
        try{message.setText("");}finally{clearing=false;}
        updateCount();
    }
    private void clearReview(){clearInput();result.setText("");}
    private void analyze(){
        try{
            String raw=message.getText().toString();
            ScamInspector.Result r=ScamInspector.inspect(raw);
            CertWarningList.Counts c=cert.message(raw);
            int status=getResources().getIdentifier("scam_"+(c.matches>0?"strong_signals":r.status),"string",getPackageName());
            StringBuilder output=new StringBuilder(getString(status));
            for(String pattern:r.patterns){
                int id=getResources().getIdentifier("scam_"+pattern,"string",getPackageName());
                if(id!=0)output.append("\n• ").append(getString(id));
            }
            for(String action:r.actions){
                int id=getResources().getIdentifier("scam_action_"+action,"string",getPackageName());
                if(id!=0)output.append("\n\n").append(getString(id));
            }
            output.append("\n\n").append(cert.label(c.state));
            if("active".equals(c.state)){
                output.append("\n").append(getString(R.string.cert_counts,c.checked,c.matches,c.unsupported));
                if(c.matches>0)output.append("\n").append(getString(R.string.cert_match));
                if(c.truncated)output.append("\n").append(getString(R.string.cert_truncated));
            }
            output.append("\n\n").append(getString(R.string.scam_guidance));
            result.setText(output.toString());
        } catch(RuntimeException ex) {result.setText(R.string.scam_invalid);}
        finally {clearInput();}
    }
    @Override protected void onStart(){super.onStart();cert.start();}
    @Override protected void onStop(){cert.hide();if(message!=null&&result!=null)clearReview();super.onStop();}
    @Override protected void onDestroy(){cert.close();if(message!=null)message.setText("");if(result!=null)result.setText("");super.onDestroy();}
}
