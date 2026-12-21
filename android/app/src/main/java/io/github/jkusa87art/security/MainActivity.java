// GPL-3.0-only. Native Android hash-scanner alpha, no broad storage permissions.
package io.github.jkusa87art.security;

import android.app.Activity;
import android.app.AlertDialog;
import android.text.InputType;
import android.widget.EditText;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.view.inputmethod.EditorInfo;
import android.widget.Button;
import android.widget.CheckBox;
import android.view.Gravity;
import java.util.Locale;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.ScrollView;
import android.widget.TextView;
import java.io.InputStream;
import java.util.Collections;
import java.util.Map;
import java.util.concurrent.atomic.AtomicBoolean;

public final class MainActivity extends PakerActivity {
    private static final int CHOOSE_FILE=11, CHOOSE_HASHES=12;
    private TextView status, details, database, emptyResults, resultCaveat, scanDatabaseWarning;
    private ScrollView scroll;
    private final LinearLayout[] pages=new LinearLayout[3];
    private final Button[] navigation=new Button[3];
    private int selectedPage;
    private Button scan, list, cancel, clearList;
    private CheckBox aiLab;
    private CertSessionView cert;
    private SignedFeedView signedFeed;
    private ProgressBar progress;
    private Map<String,String> hashes=Collections.emptyMap();
    private HashListStore hashStore;
    private boolean loading=true, hashStoreUnreadable=false;
    private AtomicBoolean stop=new AtomicBoolean();
    private volatile boolean busy=false;
    private volatile boolean destroyed=false;
    private volatile InputStream activeStream;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        LinearLayout root=new LinearLayout(this);root.setOrientation(LinearLayout.VERTICAL);root.setBackgroundColor(background());
        applyContentInsets(root);
        scroll=new ScrollView(this);scroll.setFillViewport(true);scroll.setClipToPadding(false);
        root.addView(scroll,new LinearLayout.LayoutParams(-1,0,1f));
        LinearLayout layout=new LinearLayout(this);layout.setOrientation(LinearLayout.VERTICAL);
        layout.setPadding(dp(16),dp(12),dp(16),dp(16));scroll.addView(layout);
        setTitle(R.string.app_name);
        layout.addView(familyHeader(R.string.app_name));
        label(layout,R.string.subtitle,14,false);
        TextView warning=label(layout,R.string.mobile_beta,13,false);warningStyle(warning);
        for(int i=0;i<pages.length;i++){
            pages[i]=new LinearLayout(this);pages[i].setOrientation(LinearLayout.VERTICAL);
            pages[i].setPadding(0,dp(8),0,0);layout.addView(pages[i]);
        }
        LinearLayout hero=card(pages[0]);
        status=label(hero,R.string.mobile_ready,23,true);
        status.setAccessibilityLiveRegion(View.ACCESSIBILITY_LIVE_REGION_POLITE);
        label(hero,R.string.engine_off,14,false);
        scanDatabaseWarning=label(hero,R.string.hash_db_local_error,14,false);warningStyle(scanDatabaseWarning);
        scan=action(hero,R.string.files,true,v->choose(CHOOSE_FILE));
        Button link=action(hero,R.string.url_check,false,v->checkLink());
        cancel=action(hero,R.string.cancel,false,v->cancelScan());
        progress=new ProgressBar(this,null,android.R.attr.progressBarStyleHorizontal);
        progress.setIndeterminate(true);hero.addView(progress,new LinearLayout.LayoutParams(-1,dp(8)));
        LinearLayout results=card(pages[0]);label(results,R.string.detail,18,true);
        emptyResults=label(results,R.string.mobile_empty,14,false);
        details=label(results,0,15,false);details.setTextColor(primaryText());details.setTextIsSelectable(true);details.setSaveEnabled(false);
        resultCaveat=label(results,R.string.mobile_unknown,14,false);warningStyle(resultCaveat);
        // Fraud and senior tools are prominent on the home screen and still grouped in their own page.
        LinearLayout quick=card(pages[0]);label(quick,R.string.module_scam,18,true);
        action(quick,R.string.scam_check,false,v->startActivity(new Intent(this,ScamActivity.class)));
        Button seniorHome=action(quick,R.string.family_senior,false,v->startActivity(new Intent(this,SeniorActivity.class)));
        seniorHome.setTextSize(17);seniorHome.setMinHeight(dp(56));

        LinearLayout engines=card(pages[1]);label(engines,R.string.module_threats,19,true);
        database=label(engines,0,14,false);
        label(engines,R.string.hash_db_historical,14,false);
        list=action(engines,R.string.hashes,false,v->choose(CHOOSE_HASHES));
        clearList=action(engines,R.string.hash_db_clear,false,v->confirmClearList());
        action(engines,R.string.hash_db_source,false,v->showHashSource());
        LinearLayout signed=card(pages[1]);label(signed,R.string.signed_feed_title,18,true);
        signedFeed=new SignedFeedView(this,signed);
        LinearLayout warnings=card(pages[1]);label(warnings,R.string.module_url,18,true);
        cert=new CertSessionView(this,warnings);
        LinearLayout laboratory=card(pages[1]);
        aiLab=new CheckBox(this);aiLab.setText(R.string.ai_lab);aiLab.setChecked(false);
        aiLab.setTextColor(primaryText());aiLab.setMinHeight(dp(48));laboratory.addView(aiLab);
        label(laboratory,R.string.ai_warning,14,false);

        LinearLayout protection=card(pages[2]);label(protection,R.string.module_scam,19,true);
        action(protection,R.string.scam_check,true,v->startActivity(new Intent(this,ScamActivity.class)));
        action(protection,R.string.url_check,false,v->checkLink());
        LinearLayout family=card(pages[2]);label(family,R.string.module_family,19,true);
        Button senior=action(family,R.string.family_senior,false,v->startActivity(new Intent(this,SeniorActivity.class)));
        senior.setTextSize(18);senior.setMinHeight(dp(56));
        LinearLayout passwordCard=card(pages[2]);label(passwordCard,R.string.module_password,19,true);
        action(passwordCard,R.string.password_generate,false,v->startActivity(new Intent(this,PasswordActivity.class)));
        TextView about=label(pages[2],0,13,false);about.setText(BuildConfig.VERSION_NAME+" · GPL-3.0 · PakerSoft.com");
        familyFooter(pages[2]);

        LinearLayout nav=new LinearLayout(this);nav.setOrientation(LinearLayout.HORIZONTAL);nav.setGravity(Gravity.CENTER);
        nav.setBackground(rounded(surface(),outline(),0));nav.setPadding(dp(6),dp(6),dp(6),dp(6));
        int[] titles={R.string.mobile_scan,R.string.mobile_bases,R.string.mobile_tools};
        for(int i=0;i<titles.length;i++){
            final int page=i;Button b=new Button(this);b.setText(titles[i]);
            b.setOnClickListener(v->selectPage(page));navigation[i]=b;
            LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(0,-2,1f);lp.setMargins(dp(2),0,dp(2),0);nav.addView(b,lp);
        }
        root.addView(nav,new LinearLayout.LayoutParams(-1,-2));
        setContentView(root);selectPage(0);
        hashStore=new HashListStore(getNoBackupFilesDir());
        loadStoredHashes();
    }
    private void selectPage(int page){
        if(busy&&page!=0)return;
        selectedPage=page;
        for(int i=0;i<pages.length;i++){
            pages[i].setVisibility(i==page?View.VISIBLE:View.GONE);
            navigation[i].setSelected(i==page);styleButton(navigation[i],i==page);
            navigation[i].setTextSize(14);navigation[i].setPadding(dp(4),dp(8),dp(4),dp(8));
        }
        scroll.post(()->scroll.scrollTo(0,0));
    }
    @Override public void onBackPressed(){if(selectedPage!=0&&!busy)selectPage(0);else super.onBackPressed();}
    @Override protected boolean presentationAllowed(){return !busy;}
    @Override protected boolean presentationHasSession(){return details!=null&&details.length()>0;}
    @Override protected int presentationResetMessage(){return R.string.hash_db_presentation_reset;}
    private void checkLink() {
        EditText field=new EditText(this);
        field.setSingleLine(true); field.setSaveEnabled(false);
        field.setInputType(InputType.TYPE_CLASS_TEXT|InputType.TYPE_TEXT_VARIATION_URI|InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        field.setImportantForAutofill(View.IMPORTANT_FOR_AUTOFILL_NO);
        field.setImeOptions(EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING);
        new AlertDialog.Builder(this).setTitle(R.string.url_check).setMessage(R.string.url_prompt).setView(field)
            .setNegativeButton(R.string.cancel,null).setPositiveButton(R.string.url_check,(d,w)->{
                try {
                    UrlInspector.Result r=UrlInspector.inspect(field.getText().toString());
                    String certState=cert.check(field.getText().toString());
                    int state=getResources().getIdentifier("url_"+("match".equals(certState)?"high_signal":r.status),"string",getPackageName());
                    StringBuilder m=new StringBuilder(getString(state)).append("\n").append(getString(R.string.url_score))
                        .append(": ").append(String.format(Locale.ROOT,"%.3f / 1",r.score));
                    for(String o:r.observations){
                        int id=getResources().getIdentifier("url_"+o,"string",getPackageName());
                        if(id!=0)m.append("\n").append(getString(id));
                    }
                    m.append("\n\n").append(cert.label(certState));
                    m.append("\n\n").append(getString(R.string.url_caveat));
                    new AlertDialog.Builder(this).setTitle(R.string.url_check).setMessage(m.toString())
                        .setPositiveButton(android.R.string.ok,null).show();
                } catch(RuntimeException e) {
                    new AlertDialog.Builder(this).setMessage(R.string.url_error).setPositiveButton(android.R.string.ok,null).show();
                } finally {field.setText("");}
            }).setOnDismissListener(d->field.setText("")).show();
    }
    private void showHashSource() {
        String attribution=getString(R.string.hash_db_attribution);
        try(InputStream in=getResources().openRawResource(R.raw.eset_ioc_license)) {
            java.io.ByteArrayOutputStream bytes=new java.io.ByteArrayOutputStream();
            byte[] buffer=new byte[2048];int n;
            while((n=in.read(buffer))!=-1)bytes.write(buffer,0,n);
            attribution+="\n\n"+new String(bytes.toByteArray(),java.nio.charset.StandardCharsets.UTF_8);
        } catch(java.io.IOException e){attribution+="\n\n"+getString(R.string.hash_db_license_error);}
        AlertDialog dialog=new AlertDialog.Builder(this).setTitle(R.string.hash_db_source)
            .setMessage(attribution).setPositiveButton(android.R.string.ok,null).show();
        TextView message=dialog.findViewById(android.R.id.message);
        // Fixed provenance URLs, copyable; no network request unless the user opens a URL.
        if(message!=null) message.setTextIsSelectable(true);
    }
    private void updateButtons() {
        aiLab.setEnabled(!busy);
        scan.setEnabled(!busy); list.setEnabled(!busy); clearList.setEnabled(!busy&&(!hashes.isEmpty()||hashStoreUnreadable));
        cancel.setEnabled(busy&&!loading);
        cancel.setVisibility(busy&&!loading?View.VISIBLE:View.GONE);
        for(int i=0;i<navigation.length;i++)navigation[i].setEnabled(!busy||i==0);
        boolean hasDetails=details.length()>0;
        details.setVisibility(hasDetails?View.VISIBLE:View.GONE);
        emptyResults.setVisibility(!busy&&!hasDetails?View.VISIBLE:View.GONE);
        boolean unknown=status.getText().toString().equals(getString(R.string.unknown));
        resultCaveat.setVisibility(unknown?View.VISIBLE:View.GONE);
        status.setTextColor(unknown||busy||status.getText().toString().equals(getString(R.string.incomplete))||status.getText().toString().equals(getString(R.string.review))?warningText():primaryText());
        progress.setVisibility(busy?View.VISIBLE:View.GONE);
        String dbState=loading?getString(R.string.hash_db_loading):getString(R.string.hash_db_count,HashScanner.bundledCount(),hashes.size());
        database.setText(getString(R.string.engine_off)+"\n"+dbState+(hashStoreUnreadable?"\n"+getString(R.string.hash_db_local_error):""));
        scanDatabaseWarning.setVisibility(hashStoreUnreadable?View.VISIBLE:View.GONE);
    }
    private void loadStoredHashes() {
        busy=true;loading=true;status.setText(R.string.hash_db_loading);updateButtons();
        new Thread(()->{
            Map<String,String> loaded=Collections.emptyMap();
            boolean failed=false;
            try {loaded=hashStore.load();}catch(Exception e){failed=true;}
            final Map<String,String> result=loaded;final boolean bad=failed;
            runOnUiThread(()->{
                if(destroyed)return;
                hashes=result;hashStoreUnreadable=bad;loading=false;busy=false;
                status.setText(R.string.mobile_ready);updateButtons();
            });
        },"paker-hash-load").start();
    }
    private void confirmClearList() {
        if(busy)return;
        new AlertDialog.Builder(this).setTitle(R.string.hash_db_clear)
            .setMessage(R.string.hash_db_clear_confirm).setNegativeButton(R.string.cancel,null)
            .setPositiveButton(android.R.string.ok,(d,w)->{
                if(busy)return;
                selectPage(0);busy=true;stop=new AtomicBoolean();final AtomicBoolean token=stop;
                status.setText(R.string.scanning);details.setText("");updateButtons();
                new Thread(()->{
                    boolean committed=false;
                    try{hashStore.replace(Collections.emptyMap(),token);committed=true;}catch(Exception e){/* No state change on failure. */}
                    final boolean saved=committed;
                    runOnUiThread(()->{
                        if(destroyed)return;busy=false;
                        if(saved){hashes=Collections.emptyMap();hashStoreUnreadable=false;status.setText(R.string.hash_db_removed);}
                        else status.setText(token.get()?R.string.cancelled:R.string.incomplete);
                        updateButtons();
                    });
                },"paker-hash-clear").start();
            }).show();
    }
    private void choose(int request) {
        if(busy) return;
        Intent intent=new Intent(Intent.ACTION_OPEN_DOCUMENT);
        intent.setType("*/*"); intent.addCategory(Intent.CATEGORY_OPENABLE);
        // No persistent URI permission or write access requested.
        intent.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
        startActivityForResult(intent,request);
    }
    @Override protected void onActivityResult(int request,int result,Intent data) {
        super.onActivityResult(request,result,data);
        if(result!=RESULT_OK || data==null || data.getData()==null || busy) return;
        if(request!=CHOOSE_FILE && request!=CHOOSE_HASHES) return;
        Uri uri=data.getData();
        selectPage(0);
        busy=true;
        stop=new AtomicBoolean();
        final AtomicBoolean token=stop;
        final boolean useAI=aiLab.isChecked();
        final Map<String,String> signedHashes=signedFeed.activeHashes();
        final String signedSummary=getString(R.string.signed_feed_scan_count,signedHashes.size());
        status.setText(R.string.scanning); details.setText(""); updateButtons();
        new Thread(()->{
            HashScanner.Result output=null;
            Map<String,String> imported=null;
            String error=null;
            try(InputStream input=getContentResolver().openInputStream(uri)) {
                if(input==null) throw new java.io.IOException("no_stream");
                activeStream=input;
                if(token.get()) throw new InterruptedException();
                if(request==CHOOSE_HASHES) {
                    Map<String,String> parsed=HashScanner.readList(input,token);
                    if(parsed.isEmpty())throw new java.io.IOException("empty_list");
                    hashStore.replace(parsed,token);
                    imported=Collections.unmodifiableMap(parsed);
                } else output=HashScanner.scan(input,hashes,signedHashes,token,useAI);
            } catch(Exception e) {
                error=e.getClass().getSimpleName();
            } finally { activeStream=null; }
            final HashScanner.Result finalOutput=output;
            final Map<String,String> finalImported=imported;
            final String finalError=error;
            runOnUiThread(()->{
                if(destroyed) return;
                busy=false;
                // Once the atomic replacement committed, report success even if
                // cancellation or lifecycle shutdown arrived just after commit.
                if(finalImported!=null) {
                    hashes=finalImported;hashStoreUnreadable=false;status.setText(R.string.hash_db_saved);
                } else if(token.get()) status.setText(R.string.cancelled);
                else if(finalError!=null) {
                    status.setText(R.string.incomplete); details.setText(finalError);
                } else if(finalOutput!=null) {
                    int id=getResources().getIdentifier(finalOutput.state,"string",getPackageName());
                    status.setText(id==0?R.string.incomplete:id);
                    details.setText("SHA-256: "+(finalOutput.sha256.isEmpty()?"—":finalOutput.sha256)
                        +"\n"+getString(R.string.size)+": "+finalOutput.size
                        +"\n"+finalOutput.detail+"\n"+signedSummary);
                    if(finalOutput.analysis!=null) {
                        ProfileModel.Analysis a=finalOutput.analysis;
                        details.append("\n\n"+getString(R.string.ai_warning)+"\n");
                        if(a.score!=null) details.append(getString(R.string.ai_score)+": "+String.format(Locale.ROOT,"%.3f / 1 · H=%.3f",a.score,a.entropyBits));
                        else details.append(getString(R.string.ai_unavailable)+" · "+a.code);
                    }
                }
                updateButtons();
            });
        },"paker-local-scan").start();
    }
    private void cancelScan() {
        stop.set(true);
        final InputStream stream=activeStream;
        if(stream!=null) new Thread(()->{try{stream.close();}catch(Exception ignored){}}).start();
    }
    @Override protected void onStart(){super.onStart();cert.start();cert.offerOnce();signedFeed.start();}
    @Override protected void onStop(){cert.hide();signedFeed.hide();super.onStop();}
    @Override protected void onDestroy() {
        signedFeed.close();cert.close();
        destroyed=true; cancelScan(); super.onDestroy();
    }
}
