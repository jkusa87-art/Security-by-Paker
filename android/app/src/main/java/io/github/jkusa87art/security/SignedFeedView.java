// GPL-3.0-only. Separate opt-in for public signed file indicators; no background service.
package io.github.jkusa87art.security;

import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.TextView;
import java.util.Collections;
import java.util.Map;

final class SignedFeedView {
    private static final long RETRY=6*3600L, REFRESH=24*3600L;
    private static final String PREFERENCES="paker-signed-feed-v1";
    private final PakerActivity activity;
    private final TextView state;
    private final Button toggle;
    private final Button refresh;
    private final SharedPreferences preferences;
    private final Handler ui=new Handler(Looper.getMainLooper());
    private final Runnable tick=this::ensure;
    private boolean visible=false,closed=false,loading=false,error=false,enabled=false,storageError=false;
    private long generation=0, nextElapsed=0;
    private SignedHashFeed store;
    private SignedHashFeed.Snapshot snapshot;
    private SignedFeedDownload job;
    private AlertDialog consent;
    SignedFeedView(PakerActivity activity,LinearLayout layout){
        this.activity=activity;
        preferences=activity.getSharedPreferences(PREFERENCES,Context.MODE_PRIVATE);
        toggle=activity.action(layout,R.string.signed_feed_enable,false,v->toggle());
        refresh=activity.action(layout,R.string.signed_feed_refresh,false,v->ensure());
        state=activity.label(layout,R.string.signed_feed_unconfigured,14,false);
        try {
            if(SignedFeedPolicy.configured()){
                store=SignedFeedPolicy.open(activity.getNoBackupFilesDir());
                enabled=preferences.getBoolean("enabled",false);
            }
        }catch(Exception e){storageError=true;store=null;}
        render();
    }
    private static long now(){return System.currentTimeMillis()/1000L;}
    private long lastAttempt(){
        try{return preferences.getLong("last_attempt",0);}catch(ClassCastException e){return Long.MAX_VALUE;}
    }
    private boolean due(){
        long wall=now(),last=lastAttempt();
        // Fail closed on a backward wall-clock jump, and use monotonic cooldown while running.
        return wall>=last&&wall-last>=(error||snapshot==null||!snapshot.active(wall)?RETRY:REFRESH)
            &&SystemClock.elapsedRealtime()>=nextElapsed;
    }
    void start(){
        if(closed||visible)return;visible=true;
        if(store==null){render();return;}
        loading=true;final long token=++generation;render();
        new Thread(()->{
            SignedHashFeed.Snapshot loaded=null;boolean failed=false;
            try{loaded=store.load();}catch(Exception e){failed=true;}
            final SignedHashFeed.Snapshot result=loaded;final boolean bad=failed;
            ui.post(()->{
                if(closed||!visible||token!=generation)return;
                snapshot=result;storageError=bad;loading=false;ensure();
            });
        },"paker-signed-feed-load").start();
    }
    void hide(){
        if(!visible)return;
        visible=false;invalidate();
        if(consent!=null)consent.dismiss();
    }
    void close(){hide();closed=true;}
    private void invalidate(){
        generation++;ui.removeCallbacks(tick);loading=false;
        if(job!=null){job.cancel();job=null;}
    }
    private void toggle(){
        if(!visible||closed||store==null||loading||storageError)return;
        if(enabled){
            enabled=false;invalidate();
            if(!preferences.edit().putBoolean("enabled",false).commit())notice();
            render();return;
        }
        if(consent!=null)return;
        consent=new AlertDialog.Builder(activity).setTitle(R.string.signed_feed_enable)
            .setMessage(R.string.signed_feed_consent).setNegativeButton(R.string.cancel,null)
            .setPositiveButton(R.string.signed_feed_enable,(d,w)->{
                if(!visible||closed)return;
                enabled=preferences.edit().putBoolean("enabled",true).commit();
                if(!enabled)notice();
                ensure();
            }).create();
        consent.setOnDismissListener(d->consent=null);consent.show();
    }
    private void notice(){
        new AlertDialog.Builder(activity).setMessage(R.string.cert_save_failed).setPositiveButton(android.R.string.ok,null).show();
    }
    private void ensure(){
        ui.removeCallbacks(tick);
        if(!visible||closed||!enabled||store==null||storageError||loading||job!=null){render();return;}
        if(!due()){render();ui.postDelayed(tick,60_000);return;}
        if(!preferences.edit().putLong("last_attempt",now()).commit()){
            error=true;nextElapsed=SystemClock.elapsedRealtime()+RETRY*1000;render();ui.postDelayed(tick,60_000);return;
        }
        nextElapsed=SystemClock.elapsedRealtime()+RETRY*1000;
        SignedFeedDownload request=new SignedFeedDownload();job=request;
        long token=++generation;render();
        new Thread(()->{
            SignedHashFeed.Snapshot result=null;
            try{
                byte[] raw=request.fetch(SystemClock::elapsedRealtime);
                result=store.install(raw,now(),request.token());
            }catch(Exception e){/* No analyzed input or endpoint error details in logs. */}
            final SignedHashFeed.Snapshot received=result;
            ui.post(()->{
                if(closed||!visible||!enabled||token!=generation||job!=request)return;
                job=null;error=received==null;
                if(received!=null)snapshot=received;
                render();ui.postDelayed(tick,60_000);
            });
        },"paker-signed-feed-download").start();
    }
    // Read only on the UI thread, freeze a current snapshot for a single scan.
    // Opt-out also disables use of the retained signed data. Retention protects its sequence floor.
    Map<String,String> activeHashes(){
        return enabled&&!storageError&&snapshot!=null&&snapshot.active(now())?snapshot.hashes:Collections.emptyMap();
    }
    private void render(){
        toggle.setText(enabled?R.string.signed_feed_disable:R.string.signed_feed_enable);
        toggle.setEnabled(store!=null&&!storageError&&!loading);
        refresh.setEnabled(store!=null&&!storageError&&enabled&&!loading&&job==null&&due());
        if(storageError)state.setText(R.string.signed_feed_storage_error);
        else if(store==null)state.setText(R.string.signed_feed_unconfigured);
        else if(!enabled)state.setText(R.string.signed_feed_off);
        else if(loading)state.setText(R.string.signed_feed_loading);
        else if(snapshot!=null&&snapshot.active(now())){
            state.setText(activity.getString(R.string.signed_feed_active,snapshot.sequence,snapshot.hashes.size())
                +(job!=null?"\n"+activity.getString(R.string.signed_feed_loading):error?"\n"+activity.getString(R.string.signed_feed_failed):""));
        }else state.setText(job!=null?R.string.signed_feed_loading:snapshot!=null?R.string.signed_feed_expired:R.string.signed_feed_unavailable);
    }
}
