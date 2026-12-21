package io.github.jkusa87art.security;

import android.app.Activity;
import android.app.Instrumentation;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.widget.LinearLayout;
import java.io.ByteArrayInputStream;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;
import android.net.Uri;
import android.os.Bundle;
import android.os.SystemClock;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.atomic.AtomicBoolean;
import java.util.concurrent.atomic.AtomicReference;

// Instrumentation has no extra app permissions and handles only synthetic inputs.
// It is included in the test APK, not in the production application.
public class RegressionInstrumentation extends Instrumentation {
    private int checks=0;
    @Override public void onCreate(Bundle arguments) {
        super.onCreate(arguments);
        start();
    }
    private void check(boolean ok,String label) {
        if(!ok) throw new AssertionError(label);
        checks++;
    }
    private void ui(Runnable action) {
        AtomicReference<Throwable> error=new AtomicReference<>();
        runOnMainSync(()->{try{action.run();}catch(Throwable t){error.set(t);}});
        if(error.get() instanceof AssertionError)throw (AssertionError)error.get();
        if(error.get()!=null)throw new AssertionError("ui_exception");
    }
    private static void collect(View view,List<View> out) {
        out.add(view);
        if(view instanceof ViewGroup){
            ViewGroup group=(ViewGroup)view;
            for(int i=0;i<group.getChildCount();i++)collect(group.getChildAt(i),out);
        }
    }
    private static List<View> views(Activity a) {
        List<View> result=new ArrayList<>();
        collect(a.getWindow().getDecorView(),result);
        return result;
    }
    private static Button button(Activity a,int resource) {
        String text=a.getString(resource);
        for(View v:views(a)) if(v instanceof Button &&
            ((Button)v).getText().toString().equalsIgnoreCase(text))return (Button)v;
        throw new AssertionError("button_missing_"+resource);
    }
    private static EditText input(Activity a) {
        for(View v:views(a)) if(v instanceof EditText)return (EditText)v;
        throw new AssertionError("input_missing");
    }
    private static boolean contains(Activity a,String part) {
        for(View v:views(a))if(v instanceof TextView &&
            ((TextView)v).getText().toString().contains(part))return true;
        return false;
    }
    private void awaitText(Activity a,String part,String label) {
        long deadline=SystemClock.elapsedRealtime()+12000;
        while(SystemClock.elapsedRealtime()<deadline){
            AtomicBoolean found=new AtomicBoolean();
            ui(()->found.set(contains(a,part)));
            if(found.get()){check(true,label);return;}
            SystemClock.sleep(100);
        }
        check(false,label);
    }
    private Activity launch(Class<? extends Activity> cls) {
        return startActivitySync(new Intent(getTargetContext(),cls).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
    }
    private void finishActivity(Activity a){ui(a::finish);waitForIdleSync();}
    private void mainScan() throws Exception {
        MainActivity a=(MainActivity)launch(MainActivity.class);
        File file=new File(getTargetContext().getCacheDir(),"paker-instrumentation-fixture.txt");
        byte[] harmless="Paker harmless Android test".getBytes(StandardCharsets.UTF_8);
        Files.write(file.toPath(),harmless);
        try {
            awaitText(a,a.getString(R.string.mobile_ready),"hash_store_startup");
            ui(()->{
                check(contains(a,a.getString(R.string.app_name)),"main_title");
                check(button(a,R.string.mobile_scan).isSelected(),"scan_nav_selected");
                check(button(a,R.string.files).isShown(),"scan_visible");
                check(!button(a,R.string.cancel).isShown(),"idle_cancel_hidden");
                button(a,R.string.mobile_bases).performClick();
                check(button(a,R.string.mobile_bases).isSelected()&&button(a,R.string.cert_enable).isShown(),"bases_cert_visible");
                check(button(a,R.string.hashes).isShown(),"hash_import_visible");
                check(contains(a,a.getString(R.string.hash_db_count,51,0)),"historical_hash_count");
                check(contains(a,a.getString(R.string.hash_db_historical)),"historical_hash_caveat");
                check(button(a,R.string.hash_db_source).isShown(),"hash_provenance_visible");
                check(contains(a,a.getString(R.string.signed_feed_unconfigured)),"signed_policy_closed");
                check(!button(a,R.string.signed_feed_enable).isEnabled(),"signed_enable_closed");
                check(!button(a,R.string.signed_feed_refresh).isEnabled(),"signed_refresh_closed");
                check(!button(a,R.string.files).isShown(),"scan_hidden_in_bases");
                button(a,R.string.mobile_tools).performClick();
                check(button(a,R.string.mobile_tools).isSelected()&&button(a,R.string.password_generate).isShown(),"tools_visible");
                a.onBackPressed();
                check(button(a,R.string.files).isShown()&&button(a,R.string.mobile_scan).isSelected(),"back_to_scan");
                // Exercise the real selected-file callback using an app-owned
                // temporary file; no actual user file, no broad storage grant.
                a.onActivityResult(11,Activity.RESULT_OK,new Intent().setData(Uri.fromFile(file)));
            });
            awaitText(a,a.getString(R.string.unknown),"local_scan_unknown");
            StringBuilder hash=new StringBuilder();
            for(byte b:MessageDigest.getInstance("SHA-256").digest(harmless))
                hash.append(String.format(Locale.ROOT,"%02x",b&255));
            awaitText(a,hash.toString(),"local_scan_sha256");
            ui(()->{
                check(contains(a,a.getString(R.string.mobile_unknown)),"unknown_caveat");
                button(a,R.string.mobile_bases).performClick();button(a,R.string.mobile_scan).performClick();
                check(contains(a,hash.toString()),"result_preserved_on_navigation");
            });
        }finally{finishActivity(a);Files.deleteIfExists(file.toPath());}
    }
    private void storedHashes() throws Exception {
        Context c=getTargetContext();
        HashListStore store=new HashListStore(c.getNoBackupFilesDir());
        File data=new File(c.getCacheDir(),"paker-list-payload.txt");
        File list=new File(c.getCacheDir(),"paker-list-input.tsv");
        byte[] harmless="abc".getBytes(StandardCharsets.UTF_8);
        String digest="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";
        Files.write(data.toPath(),harmless);
        Files.write(list.toPath(),(digest+"\tFixture\n").getBytes(StandardCharsets.UTF_8));
        MainActivity a=(MainActivity)launch(MainActivity.class);
        try{
            awaitText(a,a.getString(R.string.mobile_ready),"hash_store_initial_ready");
            ui(()->a.onActivityResult(12,Activity.RESULT_OK,new Intent().setData(Uri.fromFile(list))));
            awaitText(a,a.getString(R.string.hash_db_saved),"manual_list_saved");
            check(store.load().size()==1,"manual_list_saved_on_disk");
            Files.write(list.toPath(),"malformed".getBytes(StandardCharsets.UTF_8));
            ui(()->a.onActivityResult(12,Activity.RESULT_OK,new Intent().setData(Uri.fromFile(list))));
            awaitText(a,"IOException","malformed_list_rejected");
            check(store.load().containsKey(digest),"failed_import_keeps_old_list");
        }finally{finishActivity(a);}
        MainActivity reopened=(MainActivity)launch(MainActivity.class);
        try {
            awaitText(reopened,reopened.getString(R.string.mobile_ready),"hash_store_relaunch_ready");
            ui(()->{
                button(reopened,R.string.mobile_bases).performClick();
                check(contains(reopened,reopened.getString(R.string.hash_db_count,51,1)),"manual_list_count_after_restart");
                check(button(reopened,R.string.hash_db_clear).isEnabled(),"manual_list_clear_enabled");
                button(reopened,R.string.mobile_scan).performClick();
                reopened.onActivityResult(11,Activity.RESULT_OK,new Intent().setData(Uri.fromFile(data)));
            });
            awaitText(reopened,"Fixture","restored_indicators_match");
            ui(()->check(contains(reopened,reopened.getString(R.string.review)),"restored_match_review"));
        }finally{finishActivity(reopened);}
        Files.write(new File(c.getNoBackupFilesDir(),"manual-hashes-v1.bin").toPath(),new byte[]{0,1});
        MainActivity damaged=(MainActivity)launch(MainActivity.class);
        try {
            awaitText(damaged,damaged.getString(R.string.mobile_ready),"corrupt_store_ready");
            ui(()->{
                boolean visible=false;
                for(View v:views(damaged))if(v instanceof TextView&&v.isShown()&&((TextView)v).getText().toString().equals(damaged.getString(R.string.hash_db_local_error)))visible=true;
                check(visible,"corrupt_store_warning_visible");
                button(damaged,R.string.mobile_bases).performClick();
                check(button(damaged,R.string.hash_db_clear).isEnabled(),"corrupt_store_clear_enabled");
            });
        }finally{
            finishActivity(damaged);store.replace(java.util.Collections.emptyMap(),new AtomicBoolean());
            Files.deleteIfExists(data.toPath());Files.deleteIfExists(list.toPath());
        }
        check(store.load().isEmpty(),"manual_list_cleared_on_disk");
    }
    private void scam() {
        Activity a=launch(ScamActivity.class);
        try{
            ui(()->{
                input(a).setText("Hej, wyślij mi pilnie kod BLIK, zaraz oddam");
                check(button(a,R.string.scam_check).isEnabled(),"scam_input_enabled");
                button(a,R.string.scam_check).performClick();
                check(contains(a,a.getString(R.string.scam_strong_signals)), "scam_warning");
                check(input(a).length()==0,"scam_input_erased");
                button(a,R.string.scam_clear).performClick();
                check(!contains(a,a.getString(R.string.scam_strong_signals)),"scam_result_cleared");
            });
        }finally{finishActivity(a);}
    }
    private void senior() {
        Activity a=launch(SeniorActivity.class);
        try{
            ui(()->{
                check(contains(a,a.getString(R.string.family_title)),"senior_title");
                check(!button(a,R.string.family_dial).isEnabled(),"no_unconfigured_call");
                for(int i=0;i<FamilySafety.COUNT;i++)button(a,R.string.family_yes).performClick();
                check(contains(a,a.getString(R.string.family_pause)),"senior_pause");
            });
        }finally{finishActivity(a);}
    }
    private void password() {
        Activity a=launch(PasswordActivity.class);
        try{
            ui(()->{
                button(a,R.string.password_generate).performClick();
                boolean found=false;
                for(View v:views(a))if(v instanceof TextView&&!(v instanceof EditText)&&!(v instanceof Button)){
                    String value=((TextView)v).getText().toString();
                    if(value.length()==PasswordGenerator.DEFAULT && value.matches("[A-Za-z0-9!@#$%^&*_+=?\\-]+"))found=true;
                }
                check(found,"password_generated_not_logged");
                button(a,R.string.password_clear).performClick();
                for(View v:views(a))if(v instanceof TextView&&!(v instanceof EditText)&&!(v instanceof Button))
                    check(!((TextView)v).getText().toString().matches("[A-Za-z0-9!@#$%^&*_+=?\\-]{24}"),"password_erased");
            });
        }finally{finishActivity(a);}
    }
    private void certConsent() throws Exception {
        Activity a=launch(MainActivity.class);
        SharedPreferences prefs=getTargetContext().getSharedPreferences("cert-instrumentation-only",Context.MODE_PRIVATE);
        prefs.edit().clear().commit();
        AtomicInteger downloads=new AtomicInteger(), cancelled=new AtomicInteger();
        CertSessionView.Session session=new CertSessionView.Session(prefs,()->new CertSessionView.Download(){
            public CertWarningList.Snapshot fetch()throws java.io.IOException{
                downloads.incrementAndGet();
                byte[] fixture="warning.example\n".getBytes(StandardCharsets.US_ASCII);
                return CertWarningList.parse(new ByteArrayInputStream(fixture),SystemClock.elapsedRealtime(),()->false,fixture.length);
            }
            public void cancel(){cancelled.incrementAndGet();}
        });
        CertSessionView[] v=new CertSessionView[3];
        try{
            ui(()->{
                check(!session.enabled&&!session.offered(),"cert_default_off");
                v[0]=new CertSessionView(a,new LinearLayout(a),session);v[0].start();
                check(downloads.get()==0&&session.task==null,"cert_no_request_without_consent");
                // Offer first-run dialog and dismiss without accepting; no request.
                v[0].offerOnce();check(session.offered()&&!session.enabled,"cert_offer_not_consent");
                v[0].hide();check(!session.enabled&&downloads.get()==0,"cert_dismiss_no_request");
                v[0].start();v[0].offerOnce();check(session.task==null,"cert_no_repeated_offer");
                check(session.setConsent(true)&&prefs.getBoolean(CertSessionView.ENABLED,false),"cert_consent_saved");
            });
            long deadline=SystemClock.elapsedRealtime()+5000;
            AtomicBoolean loaded=new AtomicBoolean();
            while(SystemClock.elapsedRealtime()<deadline&&!loaded.get()){
                ui(()->loaded.set(session.fresh()));if(!loaded.get())SystemClock.sleep(50);
            }
            check(loaded.get(),"cert_fixture_loaded");
            ui(()->{
                check(v[0].check("https://warning.example/").equals("match"),"cert_local_match");
                v[1]=new CertSessionView(a,new LinearLayout(a),session);v[1].start();v[0].hide();
                check(v[1].check("https://warning.example/").equals("match")&&downloads.get()==1,"cert_shared_across_screens");
                v[1].hide();check(session.views.isEmpty()&&session.task==null&&!session.ui.hasCallbacks(session.refresh),"cert_no_background_refresh");
                CertSessionView.Session reopened=new CertSessionView.Session(prefs,()->{throw new AssertionError("network_without_view");});
                check(reopened.enabled&&reopened.task==null,"cert_consent_reloaded_without_download");reopened.worker.shutdownNow();
                v[2]=new CertSessionView(a,new LinearLayout(a),session);v[2].start();
                check(v[2].check("https://warning.example/").equals("match")&&downloads.get()==1,"cert_fresh_reused_on_return");
                check(session.setConsent(false)&&!prefs.getBoolean(CertSessionView.ENABLED,true),"cert_revocation_saved");
                check(session.snapshot==null&&session.task==null&&v[2].check("https://warning.example/").equals("off"),"cert_revocation_clears_data");
            });
            // Deliberately late mocked response after hiding must not activate protection.
            CountDownLatch started=new CountDownLatch(1),release=new CountDownLatch(1),done=new CountDownLatch(1);
            CertSessionView.Session late=new CertSessionView.Session(prefs,()->new CertSessionView.Download(){
                public CertWarningList.Snapshot fetch()throws java.io.IOException{
                    started.countDown();try{release.await(5,TimeUnit.SECONDS);}catch(InterruptedException ignored){}
                    byte[] fixture="late.example\n".getBytes(StandardCharsets.US_ASCII);
                    try{return CertWarningList.parse(new ByteArrayInputStream(fixture),SystemClock.elapsedRealtime(),()->false,fixture.length);}finally{done.countDown();}
                }
                public void cancel(){cancelled.incrementAndGet();}
            });
            CertSessionView[] pending=new CertSessionView[1];
            try{
                ui(()->{pending[0]=new CertSessionView(a,new LinearLayout(a),late);pending[0].start();late.setConsent(true);});
                check(started.await(5,TimeUnit.SECONDS),"cert_mock_request_started");
                ui(()->{pending[0].hide();check(late.task==null&&late.views.isEmpty()&&cancelled.get()==1,"cert_cancelled_on_last_screen_exit");});
                release.countDown();check(done.await(5,TimeUnit.SECONDS),"cert_late_response_completed");
                late.worker.shutdown();check(late.worker.awaitTermination(5,TimeUnit.SECONDS),"cert_worker_done");waitForIdleSync();
                ui(()->check(late.snapshot==null,"cert_late_response_rejected"));
            }finally{release.countDown();ui(()->{if(pending[0]!=null)pending[0].close();late.setConsent(false);});late.worker.shutdownNow();}
        }finally{
            ui(()->{for(CertSessionView item:v)if(item!=null)item.close();session.setConsent(false);});session.worker.shutdownNow();prefs.edit().clear().commit();finishActivity(a);
        }
    }
    private void signedFeed() throws Exception {
        java.security.KeyPairGenerator gen=java.security.KeyPairGenerator.getInstance("EC");
        gen.initialize(new java.security.spec.ECGenParameterSpec("secp256r1"));
        java.security.KeyPair pair=gen.generateKeyPair();
        java.nio.file.Path dir=Files.createTempDirectory(getTargetContext().getCacheDir().toPath(),"signed-fixture-");
        try {
            byte[] harmless="Paker signed-feed fixture".getBytes(StandardCharsets.UTF_8);
            StringBuilder hash=new StringBuilder();
            for(byte b:MessageDigest.getInstance("SHA-256").digest(harmless))hash.append(String.format(Locale.ROOT,"%02x",b&255));
            byte[] payload=(hash+"\tVerified fixture\n").getBytes(StandardCharsets.UTF_8);
            long now=System.currentTimeMillis()/1000;
            java.io.ByteArrayOutputStream body=new java.io.ByteArrayOutputStream();
            java.io.DataOutputStream out=new java.io.DataOutputStream(body);
            out.writeInt(SignedHashFeed.MAGIC);out.writeLong(7);out.writeLong(now-10);out.writeLong(now+3600);
            out.writeInt(payload.length);out.write(payload);
            java.security.Signature signer=java.security.Signature.getInstance("SHA256withECDSA");
            signer.initSign(pair.getPrivate());signer.update(body.toByteArray());
            byte[] sig=signer.sign();out.writeShort(sig.length);out.write(sig);
            byte[] raw=body.toByteArray();
            SignedHashFeed store=new SignedHashFeed(dir.toFile(),pair.getPublic().getEncoded(),1);
            check(store.load()==null,"signed_initial_absent");
            check(store.install(raw,now,new AtomicBoolean()).sequence==7,"signed_install");
            SignedHashFeed.Snapshot snapshot=store.load();
            check(snapshot.active(now)&&snapshot.hashes.size()==1,"signed_reloaded");
            HashScanner.Result result=HashScanner.scan(new ByteArrayInputStream(harmless),java.util.Collections.singletonMap(hash.toString(),"Manual fixture"),snapshot.hashes,new AtomicBoolean(),false);
            check(result.state.equals("review")&&result.detail.equals("Verified fixture"),"signed_precedence");
            check(!snapshot.active(now+3600),"signed_expiry");
            byte[] damaged=raw.clone();damaged[SignedHashFeed.HEADER+2]^=1;
            boolean rejected=false;
            try{store.install(damaged,now,new AtomicBoolean());}catch(Exception ex){rejected=true;}
            check(rejected,"signed_tamper");
            check(java.util.Arrays.equals(raw,Files.readAllBytes(store.file)),"signed_preserved");
        }finally{
            try(java.util.stream.Stream<java.nio.file.Path> paths=Files.walk(dir)){
                for(java.nio.file.Path p:paths.sorted(java.util.Comparator.reverseOrder()).toArray(java.nio.file.Path[]::new))Files.deleteIfExists(p);
            }
        }
    }

    @Override public void onStart(){
        Bundle result=new Bundle();
        try{
            Context c=getTargetContext();
            // Disposable CI only, force Polish + dark UI and test English startup afterward.
            c.getSharedPreferences("paker-presentation",Context.MODE_PRIVATE).edit().putString("language","pl").putString("theme","dark").commit();
            c.getSharedPreferences(CertSessionView.PREFERENCES,Context.MODE_PRIVATE).edit().clear().putBoolean(CertSessionView.OFFERED,true).commit();
            mainScan();storedHashes();signedFeed();scam();senior();password();certConsent();
            c.getSharedPreferences("paker-presentation",Context.MODE_PRIVATE).edit().putString("language","en").putString("theme","light").commit();
            mainScan();
            result.putString("stream","PAKER_ANDROID_UI_PASS: "+checks+" checks\n");
            finish(Activity.RESULT_OK,result);
        }catch(Throwable error){
            // Report only a fixed failure type or internal test label, never
            // dump content from views (including the synthetic password).
            String label=error.getMessage();
            result.putString("stream","PAKER_ANDROID_UI_FAIL: "+error.getClass().getSimpleName()+(label!=null&&label.matches("[a-z0-9_]+")?": "+label:"")+"\n");
            finish(Activity.RESULT_CANCELED,result);
        }
    }
}
