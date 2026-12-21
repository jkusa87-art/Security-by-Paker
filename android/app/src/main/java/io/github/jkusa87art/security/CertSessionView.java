// GPL-3.0-only. Explicit revocable consent; shared foreground-only warning list.
package io.github.jkusa87art.security;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.widget.*;
import java.io.IOException;
import java.util.HashSet;
import java.util.Set;
import java.util.concurrent.*;
import java.util.function.Supplier;

final class CertSessionView {
    static final String PREFERENCES="paker-cert-consent-v1", ENABLED="enabled", OFFERED="offered";
    private static Session shared;
    private final Activity activity;
    private final TextView status;
    private final Button toggle;
    private final Session session;
    private boolean closed=false,visible=false;
    private AlertDialog consentDialog;
    private static Session shared(Context context){
        if(shared==null)shared=new Session(context.getApplicationContext().getSharedPreferences(PREFERENCES,Context.MODE_PRIVATE),()->{
            CertHttpsDownload request=new CertHttpsDownload();
            return new Download(){
                public CertWarningList.Snapshot fetch()throws IOException{return request.fetch(SystemClock::elapsedRealtime);}
                public void cancel(){request.cancel();}
            };
        });
        return shared;
    }
    CertSessionView(Activity activity,LinearLayout layout){this(activity,layout,shared(activity));}
    CertSessionView(Activity activity,LinearLayout layout,Session session){
        this.activity=activity;this.session=session;
        toggle=new Button(activity);status=new TextView(activity);
        if(activity instanceof PakerActivity){
            PakerActivity p=(PakerActivity)activity;p.styleButton(toggle,false);status.setTextColor(p.secondaryText());
        }
        layout.addView(toggle);status.setPadding(0,8,0,0);layout.addView(status);
        toggle.setOnClickListener(v->{
            if(!visible||closed)return;
            if(session.enabled){
                if(!session.setConsent(false))notice();
            }else askConsent();
        });
        render();
    }
    private void notice(){new AlertDialog.Builder(activity).setMessage(R.string.cert_save_failed).setPositiveButton(android.R.string.ok,null).show();}
    private void askConsent(){
        if(!visible||closed||session.enabled||consentDialog!=null)return;
        consentDialog=new AlertDialog.Builder(activity).setTitle(R.string.cert_enable)
            .setMessage(R.string.cert_consent).setNegativeButton(R.string.cancel,null)
            .setPositiveButton(R.string.cert_enable,(d,w)->{
                if(visible&&!closed&&!session.enabled&&!session.setConsent(true))notice();
            }).create();
        consentDialog.setOnDismissListener(d->consentDialog=null);
        consentDialog.show();
    }
    // First launch of the main screen. Refusal leaves local analysis alone.
    void offerOnce(){
        if(visible&&!closed&&!session.enabled&&!session.offered()){
            session.markOffered();askConsent();
        }
    }
    void start(){if(closed||visible)return;visible=true;session.attach(this);}
    void hide(){
        if(!visible)return;
        visible=false;if(consentDialog!=null)consentDialog.dismiss();session.detach(this);
    }
    void close(){hide();closed=true;}
    void render(){
        toggle.setText(session.enabled?R.string.cert_disable:R.string.cert_enable);
        if(session.fresh())status.setText(activity.getString(R.string.cert_active_count,session.snapshot.size()));
        else status.setText(!session.enabled?R.string.cert_off:session.task!=null?R.string.cert_loading:
            session.snapshot!=null?R.string.cert_stale:R.string.cert_unavailable);
    }
    String check(String url){return !visible||!session.enabled?"off":session.snapshot==null?"unavailable":session.snapshot.check(url,SystemClock.elapsedRealtime());}
    CertWarningList.Counts message(String raw){return CertWarningList.message(raw,visible?session.snapshot:null,visible&&session.enabled,SystemClock.elapsedRealtime());}
    String label(String state){
        int id=activity.getResources().getIdentifier("cert_"+state,"string",activity.getPackageName());
        return activity.getString(id==0?R.string.cert_unavailable:id);
    }
    interface Download {CertWarningList.Snapshot fetch()throws IOException;void cancel();}
    // All state changes on Android's main thread. A public snapshot is shared
    // only in RAM; no checked URL, message, contact or file enters this object.
    static final class Session {
        final SharedPreferences preferences;
        final Supplier<Download> factory;
        final Handler ui=new Handler(Looper.getMainLooper());
        final ExecutorService worker=Executors.newSingleThreadExecutor();
        final Set<CertSessionView> views=new HashSet<>();
        final Runnable refresh=this::ensure;
        boolean enabled=false;
        long generation=0,nextAttempt=0;
        Download task;
        CertWarningList.Snapshot snapshot;
        Session(SharedPreferences preferences,Supplier<Download> factory){
            this.preferences=preferences;this.factory=factory;
            try{enabled=preferences.getBoolean(ENABLED,false);}catch(ClassCastException ignored){}
        }
        boolean offered(){try{return preferences.getBoolean(OFFERED,false);}catch(ClassCastException e){return false;}}
        void markOffered(){preferences.edit().putBoolean(OFFERED,true).commit();}
        boolean setConsent(boolean value){
            // Cancel before persisting revocation. A failed write is reported,
            // and the live process remains off; enabling requires a successful write.
            if(!value){enabled=false;invalidate(true);}
            boolean saved=preferences.edit().putBoolean(ENABLED,value).putBoolean(OFFERED,true).commit();
            enabled=value&&saved;
            if(!enabled)invalidate(true);
            else {nextAttempt=0;ensure();}
            notifyViews();return saved;
        }
        boolean fresh(){return enabled&&snapshot!=null&&snapshot.fresh(SystemClock.elapsedRealtime());}
        void attach(CertSessionView view){views.add(view);ensure();view.render();}
        void detach(CertSessionView view){views.remove(view);if(views.isEmpty())invalidate(false);}
        void invalidate(boolean clear){
            generation++;ui.removeCallbacks(refresh);
            if(task!=null){task.cancel();task=null;nextAttempt=SystemClock.elapsedRealtime()+10_000;}
            if(clear){snapshot=null;nextAttempt=0;}
        }
        void notifyViews(){for(CertSessionView view:views)view.render();}
        void ensure(){
            ui.removeCallbacks(refresh);
            if(!enabled||views.isEmpty())return;
            if(task!=null)return;
            long now=SystemClock.elapsedRealtime();
            if(fresh()){
                ui.postDelayed(refresh,Math.max(1,CertWarningList.FRESH_MS-(now-snapshot.received)));notifyViews();return;
            }
            if(now<nextAttempt){ui.postDelayed(refresh,nextAttempt-now);notifyViews();return;}
            download();
        }
        private void download(){
            if(!enabled||views.isEmpty()||task!=null)return;
            final long current=generation;
            final Download request=factory.get();task=request;snapshot=null;notifyViews();
            worker.execute(()->{
                CertWarningList.Snapshot result=null;
                try{result=request.fetch();}catch(Exception ignored){/* no input or network error logging */}
                final CertWarningList.Snapshot received=result;
                ui.post(()->{
                    if(!enabled||views.isEmpty()||current!=generation||task!=request)return;
                    task=null;snapshot=received;
                    long now=SystemClock.elapsedRealtime();
                    nextAttempt=received==null?now+CertWarningList.FRESH_MS:now;
                    // A very delayed snapshot is not reported as current.
                    if(received!=null&&!received.fresh(now))nextAttempt=now+CertWarningList.FRESH_MS;
                    ensure();notifyViews();
                });
            });
        }
    }
}
