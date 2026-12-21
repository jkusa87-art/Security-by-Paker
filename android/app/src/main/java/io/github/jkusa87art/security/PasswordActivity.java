// GPL-3.0-only. Standalone generator, not a password vault.
package io.github.jkusa87art.security;
import android.app.Activity;
import android.os.Bundle;
import android.text.InputType;
import android.view.View;
import android.view.WindowManager;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;
import android.widget.ScrollView;

public final class PasswordActivity extends PakerActivity {
    private TextView output;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_SECURE);
        setTitle(R.string.module_password);
        ScrollView scroll=new ScrollView(this);
        LinearLayout l=new LinearLayout(this);l.setOrientation(LinearLayout.VERTICAL);
        int p=(int)(20*getResources().getDisplayMetrics().density);l.setPadding(p,p,p,p);
        scroll.addView(l);l.setBackgroundColor(background());
        label(l,R.string.module_password,24,true);
        LinearLayout panel=card(l);
        TextView notice=new TextView(this);notice.setText(R.string.password_notice);notice.setTextSize(17);panel.addView(notice);
        EditText length=new EditText(this);length.setInputType(InputType.TYPE_CLASS_NUMBER);
        length.setHint(R.string.password_length);length.setText(String.valueOf(PasswordGenerator.DEFAULT));styleInput(length);panel.addView(length);
        Button generate=new Button(this);generate.setText(R.string.password_generate);styleButton(generate,true);panel.addView(generate);
        output=new TextView(this);output.setTextSize(22);output.setTextIsSelectable(true);
        output.setSaveEnabled(false);output.setImportantForAutofill(View.IMPORTANT_FOR_AUTOFILL_NO);
        panel.addView(output);
        Button clear=new Button(this);clear.setText(R.string.password_clear);styleButton(clear,false);panel.addView(clear);
        generate.setOnClickListener(v->{
            output.setText("");
            try {output.setText(PasswordGenerator.generate(Integer.parseInt(length.getText().toString())));}
            catch(RuntimeException e){output.setText(R.string.password_invalid);}
        });
        clear.setOnClickListener(v->output.setText(""));
        applyContentInsets(scroll);
        setContentView(scroll);
    }
    @Override protected void onStop(){if(output!=null)output.setText("");super.onStop();}
    @Override protected void onDestroy(){if(output!=null)output.setText("");super.onDestroy();}
}
