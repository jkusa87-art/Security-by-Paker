/* Local DOM-contract test, not a real browser rendering test. */
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const root=path.resolve(__dirname,".."), html=fs.readFileSync(path.join(root,"web/index.html"),"utf8");
const mk=()=>({value:"",textContent:"",className:"",attrs:{},children:[],
 setAttribute(k,v){this.attrs[k]=v},addEventListener(k,fn){this[k]=fn},
 classList:{add(v){this.last=v},toggle(v,state){this.last=v;this.state=state}},replaceChildren(){this.children=[]},append(k){this.children.push(k)},focus(){}});
const ids=Object.fromEntries([...html.matchAll(/\bid="([^"]+)"/g)].map(m=>[m[1],mk()]));
const copies=[...html.matchAll(/data-copy="([^"]+)"/g)].map(m=>Object.assign(mk(),{dataset:{copy:m[1]}}));
const families=[...html.matchAll(/data-family="([^"]+)"/g)].map(m=>Object.assign(mk(),{dataset:{family:m[1]}}));
const demo=mk(),document={documentElement:{},body:mk(),getElementById:k=>ids[k],querySelectorAll:q=>q==="[data-copy]"?copies:families,querySelector:()=>demo,createElement:()=>mk()};
const qs=["payment","credentials","remote","identity","pressure","link"];
for(const k of qs)ids["family-"+k].value="unknown";
const context=vm.createContext({document,navigator:{language:"pl"},window:mk()});
vm.runInContext(fs.readFileSync(path.join(root,"web/scam.js"),"utf8"),context);
const values=()=>Object.fromEntries(copies.map(n=>[n.dataset.copy,n.textContent]));
function checkLanguage(locale){
  ids.lang.value=locale;ids.lang.change();
  assert.equal(document.documentElement.lang,locale);
  assert.ok(copies.every(n=>typeof n.textContent==="string"&&n.textContent.length));
  assert.equal(values().m3,locale==="pl"?"Ochrona przed oszustwami":"Anti-Scam");
  assert.equal(values().m4,locale==="pl"?"Menedżer haseł":"Password manager");
  assert.equal(values().m7,locale==="pl"?"Ochrona rodziny":"Family protection");
  assert.equal(values().m10,locale==="pl"?"Szyfrowana kopia izolacyjna":"Encrypted incident copy");
  assert.equal(values().m11,locale==="pl"?"Analiza plików i reguły YARA":"File signals and YARA rules");
  assert.ok(values().m10d.includes(locale==="pl"?"nie kwarantanna":"not quarantine"));
  for(const sample of ["blik","delivery","investment","bank","family","ordinary"]){
    ids.scenario.value=sample;ids.example.click();assert.ok(ids.message.value);
    ids.check.click();assert.equal(ids.message.value,"");
    assert.equal(ids.result.classList.last,sample==="ordinary"?"no_pattern":"strong_signals");
    assert.ok(ids.guidance.textContent.length>0);
    if(sample==="delivery")assert.ok(ids.guidance.textContent.includes(locale==="pl"?"oficjalnej aplikacji przewoźnika":"carrier’s official app"));
  }
  ids.message.value="test";ids.clear.click();assert.equal(ids.message.value,"");
  assert.ok(families.every(n=>typeof n.textContent==="string"&&n.textContent.length));
  ids["senior-toggle"].click();assert.equal(ids["senior-toggle"].attrs["aria-pressed"],"true");
  assert.equal(document.body.classList.state,true);
  ids["senior-toggle"].click();assert.equal(document.body.classList.state,false);
  ids["family-reset"].click();
  ids["family-check"].click();assert.equal(ids["family-result"].className,"family-result uncertain");
  for(const k of qs)ids["family-"+k].value="no";
  ids["family-check"].click();assert.equal(ids["family-result"].className,"family-result no_selected_signals");
  ids["family-payment"].value="yes";ids["family-payment"].change();assert.equal(ids["family-result"].hidden,true);
  ids["family-check"].click();assert.equal(ids["family-result"].className,"family-result pause");
  assert.ok(ids["family-status"].textContent.includes("STOP"));
  assert.ok(ids["family-advice"].textContent.length);
  ids["family-reset"].click();assert.equal(ids["family-result"].hidden,true);
  assert.ok(qs.every(k=>ids["family-"+k].value==="unknown"));
}
checkLanguage("pl");checkLanguage("en");
// New local review lifecycle, UTF-16 limits, retranslation and safe cleanup.
ids.lang.value="pl";ids.lang.change();ids.message.value="Faktura: nowy rachunek. Przelej pieniądze.";ids.message.input();
assert.equal(ids.check.disabled,false);
ids.check.click();assert.equal(ids.message.value,"");
assert.ok(ids["result-list"].children.length);
const before=ids["result-title"].textContent;
ids.lang.value="en";ids.lang.change();assert.notEqual(ids["result-title"].textContent,before);
assert.ok(ids.guidance.textContent.includes("Confirm new account"));
ids.message.value="a".repeat(8193);ids.message.input();
assert.equal(ids.check.disabled,true);assert.ok(ids["input-count"].textContent.includes("8193"));
assert.equal(ids["result-list"].children.length,0);
ids.message.value="😀".repeat(4096);ids.message.input();assert.equal(ids.check.disabled,false);
ids.message.value="Podaj BLIK pilnie";ids.message.input();
ids.message.keydown({ctrlKey:true,key:"Enter",preventDefault(){}});
assert.equal(ids.message.value,"");assert.ok(ids["result-list"].children.length);
ids.message.value="private fixture";ids.message.input();context.window.pagehide();
assert.equal(ids.message.value,"");assert.equal(ids["result-list"].children.length,0);
console.log("Web UI contract: PL/EN, 12 message examples, senior/checklist flows and input lifecycle passed");
