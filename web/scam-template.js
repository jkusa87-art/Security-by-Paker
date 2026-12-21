/* GPL-3.0-only. No network, storage, analytics, or message history. */
(function(){
"use strict";
const brand=/* GENERATED_BRAND */;
const rules=/* GENERATED_PATTERNS */;
const labels=/* GENERATED_LABELS */;
const strongRules=/* GENERATED_STRONG */;
const reviewRules=/* GENERATED_REVIEW */;
const actions=/* GENERATED_ACTIONS */;
const modules=/* GENERATED_MODULES */;
const familyLabels=/* GENERATED_FAMILY_LABELS */;
const familyQuestions=/* GENERATED_FAMILY_QUESTIONS */;
const familyAnswers=/* GENERATED_FAMILY_ANSWERS */;
const blank=new RegExp(/* GENERATED_BLANK */);
const limit=/* GENERATED_LIMIT */;
const compiled=Object.entries(rules).map(([name,re])=>[name,new RegExp(re)]);
const actionKeys=patterns=>Object.keys(actions).filter(k=>patterns.some(p=>actions[k].includes(p)));
function inspect(text){
  if(typeof text!=="string"||text.length>limit||blank.test(text))throw new Error("invalid_message");
  const clean=text.toLowerCase().replace(/ł/g,"l").normalize("NFKD").replace(/[\p{Mn}\p{Cf}]/gu,"").replace(/[^a-z0-9]+/g," ").trim();
  const flags=new Set(compiled.filter(([,re])=>re.test(clean)).map(([n])=>n));
  const match=clauses=>[...new Set(clauses.filter(([,a,b])=>a.every(n=>flags.has(n))&&(!b.length||b.some(n=>flags.has(n)))).map(([n])=>n))];
  let patterns=match(strongRules);
  const strong=patterns.length>0;
  const review=match(reviewRules);
  if(!strong)patterns=review;
  else {
    const covered=new Set(actionKeys(patterns));
    for(const p of review){
      if(patterns.includes(p))continue;
      const extra=actionKeys([p]).filter(k=>!covered.has(k));
      if(extra.length){patterns.push(p);extra.forEach(k=>covered.add(k));}
    }
  }
  return {module:"paker-anti-scam-rules-v2",status:strong?"strong_signals":patterns.length?"review":"no_pattern",
    patterns,signals:[...flags].sort(),actions:actionKeys(patterns),analysis:"contextual_rules_not_ml",verdict:"not_a_safety_verdict",network_used:false};
}
function familyCheck(answers){
  if(!Array.isArray(answers)||answers.length!==familyQuestions.length||!Array.from(answers).every(a=>typeof a==="string"&&familyAnswers.includes(a)))throw new Error("invalid_answers");
  return {status:answers.includes("yes")?"pause":answers.includes("unknown")?"uncertain":"no_selected_signals",assessment:"manual_checklist_not_fraud_verdict"};
}
if(typeof module!=="undefined"&&module.exports){module.exports={inspect,familyCheck};return;}
const copy={
 pl:{scenario:"Przykład wiadomości",exBlik:"BLIK",exDelivery:"Dopłata do paczki",exInvestment:"Fałszywa inwestycja",exBank:"Rzekoma blokada konta",exFamily:"Oszustwo na wnuczka",exOrdinary:"Zwykła wiadomość",messageLabel:"Wiadomość",demoLabel:"Ochrona przed oszustwami",back:"← Aplikacje Paker",tag:"Bezpieczeństwo • wersja rozwojowa",headline:"Sprawdź, zanim zaufasz.",description:"AI Security by Paker to rozwijany pakiet ochrony komputera i telefonu. Wypróbuj lokalny analizator podejrzanych wiadomości.",demo:"Sprawdź wiadomość",demoDesc:"Wklej podejrzaną wiadomość. Nie wpisuj rzeczywistych kodów, haseł ani danych osobowych. Tekst będzie analizowany wyłącznie w przeglądarce.",placeholder:"Wklej tekst wiadomości (maks. 8192 znaki)",analyze:"Sprawdź",clear:"Wyczyść",example:"Wstaw przykład",initial:"Wynik pojawi się tutaj.",source:"Kod źródłowy",sourceDesc:"Wersja 0.20.0-beta.1 · źródła, nie instalator. Nie zastępuje używanego antywirusa.",modules:"Stan modułów",m1:"Skaner plików",m1d:"SHA-256, opcjonalny ClamAV i testowe monitorowanie wybranego folderu na komputerze. Bez blokowania uruchamiania.",m2:"AI Link",m2d:"Model cech hosta i opcjonalne dane z publicznej Listy Ostrzeżeń CERT Polska (Windows/Linux/Android). Brak partnerstwa; nie jest to werdykt bezpieczeństwa.",m3:"Anti-Scam",m3d:"Reguły kontekstowe; w aplikacjach Windows/Linux/Android opcjonalne sprawdzanie jawnych linków według listy ostrzeżeń.",m4:"Password Vault",m4d:"Generator i eksperymentalny szyfrowany sejf Windows/Linux. Tylko fikcyjne dane; nie działa w przeglądarce ani na Androidzie.",m5:"APK Inspect",m5d:"Analiza metadanych archiwum. Podpis nie jest weryfikowany.",m6:"Bazy zagrożeń",m6d:"Windows/Linux: import i pobieranie podpisanych baz skrótów od jawnie wybranego wydawcy. Brak produkcyjnego klucza i dostawcy skrótów.",m7d:"Tryb Seniora, ręczna lista kontrolna rozmowy i ogólna prośba o pomoc. Android: lokalny zaufany numer i szkic SMS; bez monitoringu.",m8d:"Reguły wykrywania podejrzanych żądań płatności; bez dostępu do banku.",m9d:"Reguły rozpoznawania próśb o instalację zdalnego dostępu; bez blokowania aplikacji.",m10:"Szyfrowana kopia izolacyjna",m10d:"Testowa kopia z weryfikacją SHA-256, szyfrowaniem i odzyskiwaniem. Oryginał pozostaje na miejscu — to nie kwarantanna.",m11:"Analiza plików i reguły YARA",m11d:"Lokalne sygnały nagłówków i podejrzanych nazw. Opcjonalny adapter YARA wymaga instalacji i rzeczywistych testów silnika; trafienia nie są werdyktem.",download:"Zobacz źródła rozwojowe",privacy:"Prywatność: demo nie wysyła tekstu, nie zapisuje historii i nie monitoruje innych aplikacji.",notAI:"To demonstracja reguł, nie model językowy i nie werdykt bezpieczeństwa. Brak ostrzeżeń nie oznacza, że wiadomość jest prawdziwa."},
 en:{scenario:"Message example",exBlik:"BLIK",exDelivery:"Parcel fee",exInvestment:"Fake investment",exBank:"Alleged account block",exFamily:"Family emergency scam",exOrdinary:"Ordinary message",messageLabel:"Message",demoLabel:"Anti-Scam",back:"← Paker apps",tag:"Security • development preview",headline:"Check before you trust.",description:"AI Security by Paker is a developing security suite for computers and phones. Try the local suspicious-message analyzer.",demo:"Check a message",demoDesc:"Paste a suspicious message. Do not enter real codes, passwords or personal data. Text is analyzed only in your browser.",placeholder:"Paste message text (max. 8192 characters)",analyze:"Check",clear:"Clear",example:"Insert example",initial:"The result will appear here.",source:"Source code",sourceDesc:"Version 0.20.0-beta.1 · source, not an installer. Keep your existing antivirus.",modules:"Module status",m1:"File scanner",m1d:"SHA-256, optional ClamAV and experimental desktop folder monitoring. Does not block execution.",m2:"AI Link",m2d:"Hostname-feature model and optional public CERT Polska warning-list data on Windows/Linux/Android. No affiliation; not a safety verdict.",m3:"Anti-Scam",m3d:"Contextual rules; optional local warning-list lookup of explicit links on Windows/Linux/Android.",m4:"Password Vault",m4d:"Generator and experimental encrypted Windows/Linux vault. Fictitious data only; not available in the browser or Android.",m5:"APK Inspect",m5d:"Archive metadata. Signatures are not verified.",m6:"Threat indicators",m6d:"Windows/Linux: signed hash database import and download from an explicitly chosen issuer. No production key or hash feed provider.",m7d:"Senior mode, manual call checklist and general help request. Android: local trusted number and SMS draft; no monitoring.",m8d:"Payment-request rules; no access to bank accounts.",m9d:"Detects remote-access installation requests; no app blocking.",m10:"Encrypted incident copy",m10d:"Experimental copy with SHA-256 verification, encryption and recovery. The original remains in place — not quarantine.",m11:"File signals and YARA rules",m11d:"Local header and suspicious-name signals. Optional YARA adapter requires installation and real engine tests; matches are not a verdict.",download:"View development source",privacy:"Privacy: the demo does not transmit text, store history, or monitor other apps.",notAI:"This is a rule demonstration, not a language model or safety verdict. No match does not establish that a message is genuine."}
};
let senior=false;
let familyStatus=null;
let lastResult=null;
let invalidResult=false;
const systemCode=()=>{const c=(navigator.language||"en").toLowerCase().split("-")[0];return brand[c]?c:"en";};
let preference="system";
try{const p=localStorage.getItem("paker-lang");if(p==="system"||brand[p])preference=p;}catch(e){}
let lang=systemCode()==="pl"?"pl":"en";
const $=id=>document.getElementById(id);
function language(pref){
  preference=pref==="system"||brand[pref]?pref:"system";
  const chosen=preference==="system"?systemCode():preference;
  const l=chosen==="pl"?"pl":"en";
  lang=l;document.documentElement.lang=l;
  $("lang").value=preference;
  $("lang").setAttribute("aria-label",brand[chosen].language_label);
  $("brand-name").textContent=brand[chosen].app_name;
  $("brand-name").setAttribute("lang",chosen);
  $("family-catalog").textContent=brand[chosen].family_apps;
  $("feedback").textContent=brand[chosen].feedback;
  $("feedback").setAttribute("href","https://pakersoft.com/feedback/index.html#app=security&version=0.20.0-beta.1&platform=Web&lang="+l);
  $("lang-system").textContent=brand[chosen].system_language;
  try{localStorage.setItem("paker-lang",preference);}catch(e){}
  const names={m1:"module_scanner",m2:"module_url",m3:"module_scam",m4:"module_vault",m5:"module_apk",m6:"module_threats",m7:"module_family",m8:"module_banking",m9:"module_remote"};
  document.querySelectorAll("[data-copy]").forEach(node=>{const key=node.dataset.copy;node.textContent=names[key]?modules[l][names[key]]:copy[l][key]});
  document.querySelectorAll("[data-family]").forEach(node=>{node.textContent=familyLabels[l][node.dataset.family]});
  $("senior-toggle").textContent=familyLabels[l][senior?"family_regular":"family_senior"];
  $("family-panel").setAttribute("aria-label",familyLabels[l].family_title);
  if(familyStatus!==null)showFamily(familyStatus);
  document.title=brand[chosen].app_name+" — "+modules[l].module_scam;
  $("message").placeholder=copy[l].placeholder;
  $("message").setAttribute("aria-label",copy[l].messageLabel);
  document.querySelector(".demo").setAttribute("aria-label",copy[l].demoLabel);

  updateCount();
  if(lastResult)renderResult(lastResult);
  else if(invalidResult){resetVisual();$("result-title").textContent=labels[lang].scam_invalid;}
  else resetVisual();
}
function updateCount(){
  const n=$("message").value.length;
  $("input-count").textContent=labels[lang].scam_input_count+": "+n+" / "+limit+(n>limit?" · "+labels[lang].scam_oversized:"");
  $("check").disabled=n===0||n>limit;
}
function resetVisual(){ $("result").className="result";$("result-title").textContent=copy[lang].initial;$("result-list").replaceChildren();$("guidance").textContent="";}
function reset(){lastResult=null;invalidResult=false;resetVisual();}
function renderResult(r){
  resetVisual();
    $("result").classList.add(r.status);
    $("result-title").textContent=labels[lang]["scam_"+r.status];
    for(const pattern of r.patterns){const li=document.createElement("li");li.textContent=labels[lang]["scam_"+pattern];$("result-list").append(li);}
    $("guidance").textContent=r.actions.map(k=>labels[lang]["scam_action_"+k]).concat(labels[lang].scam_guidance).join(" ");
}
$("check").addEventListener("click",()=>{
  reset();
  if($("message").value.length>limit){$("result-title").textContent=labels[lang].scam_oversized;return;}
  try{lastResult=inspect($("message").value);renderResult(lastResult);}
  catch(e){invalidResult=true;$("result-title").textContent=labels[lang].scam_invalid;}
  finally{$("message").value="";updateCount();}
});
$("message").addEventListener("input",()=>{reset();updateCount();});
$("message").addEventListener("keydown",event=>{
  if((event.ctrlKey||event.metaKey)&&event.key==="Enter"&&!$("check").disabled){
    event.preventDefault();$("check").click();
  }
});
$("clear").addEventListener("click",()=>{$("message").value="";reset();updateCount();$("message").focus();});
const examples={
 pl:{blik:"Hej, podeślesz mi kod BLIK? Muszę pilnie zapłacić. Oddam wieczorem.",delivery:"Paczka wymaga dopłaty. Kliknij link i zapłać 2 zł.",investment:"Inwestycja bez ryzyka, wpłać 200 zł teraz.",bank:"Bank: konto zablokowane. Kliknij link teraz.",family:"Babciu, miałem wypadek. Przelej mi pieniądze, nie dzwoń do nikogo.",ordinary:"Zadzwoń do mnie wieczorem."},
 en:{blik:"Please send BLIK right now. I will repay you.",delivery:"Your parcel has a delivery fee. Pay using the link.",investment:"Investment: guaranteed profits, deposit money now.",bank:"Your bank account is blocked. Click the link.",family:"Grandma, I had an accident. Please send money now.",ordinary:"See you tomorrow."}
};
$("example").addEventListener("click",()=>{$("message").value=examples[lang][$("scenario").value]||"";reset();updateCount();$("message").focus();});
function showFamily(status){
  familyStatus=status;
  const panel=$("family-result");
  panel.className="family-result "+status;panel.hidden=false;
  $("family-status").textContent=familyLabels[lang]["family_"+status];
  $("family-advice").textContent=familyLabels[lang].family_advice;
}
function hideFamily(){
  familyStatus=null;$("family-result").hidden=true;
  $("family-status").textContent="";$("family-advice").textContent="";
}
for(const key of familyQuestions)$("family-"+key).addEventListener("change",hideFamily);
$("family-check").addEventListener("click",()=>{
  try{const r=familyCheck(familyQuestions.map(k=>$("family-"+k).value));showFamily(r.status);}
  catch(e){hideFamily();}
});
$("family-reset").addEventListener("click",()=>{
  for(const key of familyQuestions)$("family-"+key).value="unknown";
  hideFamily();
});
$("senior-toggle").addEventListener("click",()=>{
  senior=!senior;document.body.classList.toggle("senior-mode",senior);
  $("senior-toggle").setAttribute("aria-pressed",String(senior));
  $("senior-toggle").textContent=familyLabels[lang][senior?"family_regular":"family_senior"];
});
$("lang").addEventListener("change",()=>language($("lang").value));
window.addEventListener("pagehide",()=>{
  $("message").value="";reset();updateCount();hideFamily();
  for(const key of familyQuestions)$("family-"+key).value="unknown";
});
language(preference);
})();
