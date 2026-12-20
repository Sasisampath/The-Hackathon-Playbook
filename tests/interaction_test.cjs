const assert=require('node:assert/strict'), fs=require('node:fs'), vm=require('node:vm'), path=require('node:path');
const root=path.resolve(__dirname,'..'), src=fs.readFileSync(path.join(root,'app.js'),'utf8'), prompt=fs.readFileSync(path.join(root,'master-prompt.txt'),'utf8');
class Element{
 constructor(id='',dataset={}){this.id=id;this.dataset=dataset;this.checked=false;this.hidden=false;this.attrs={};this.textContent='';this.events={};this.style={};this.value='';this.span={textContent:''};this.classes=new Set();this.classList={toggle:x=>{const active=!this.classes.has(x);active?this.classes.add(x):this.classes.delete(x);return active;}};}
 addEventListener(e,fn){this.events[e]=fn}
 setAttribute(k,v){this.attrs[k]=v}
 querySelector(k){if(k==='span')return this.span;if(k==='.phase-count')return this.phaseCount;throw Error(k)}
 querySelectorAll(k){if(k==='input')return this.children;throw Error(k)}
 focus(){} select(){} setSelectionRange(){} scrollIntoView(){} remove(){}
}
function setup({storage=new Map(),clipboard=true,legacy=true,blockedStorage=false}={}){
 const ids=Object.fromEntries(['prompt-content','copy-status','manual','manual-text','master-prompt','manual-copy','expand','prompt-box','resource-count','progress-fill','progress-track','percentage','completed','storage-note','reset'].map(k=>[k,new Element(k)]));
 ids.manual.hidden=true;ids['prompt-content'].textContent=prompt;
 const buttons=['hero','prompt'].map(copy=>new Element('',{copy})),filters=['all','starter','ui','ai','backend','learning'].map(filter=>new Element('',{filter}));
 const data=JSON.parse(fs.readFileSync(path.join(root,'resources.json'),'utf8'));
 const resources=data.map(r=>new Element('',{category:r.category}));
 const phases=[4,4,4,4,5].map((n,i)=>{const e=new Element();e.children=Array.from({length:n},(_,j)=>new Element('task-'+(i+1)+'-'+(j+1)));e.phaseCount=new Element();return e;});
 const checks=phases.flatMap(p=>p.children);
 const selectors={'[data-copy]':buttons,'[data-filter]':filters,'[data-category]':resources,'.phase input[type="checkbox"]':checks,'.phase':phases};
 let copied=null;
 const document={getElementById:id=>ids[id],querySelectorAll:s=>selectors[s],createElement:()=>new Element(),body:{appendChild(){}},execCommand:()=>legacy,activeElement:null};
 const localStorage={getItem:k=>{if(blockedStorage)throw Error('blocked');return storage.get(k)||null},setItem:(k,v)=>{if(blockedStorage)throw Error('blocked');storage.set(k,v)},removeItem:k=>{if(blockedStorage)throw Error('blocked');storage.delete(k)}};
 const navigator=clipboard?{clipboard:{writeText:async s=>{copied=s}}}:{};
 vm.runInNewContext(src,{document,navigator,localStorage,clearTimeout:()=>{},setTimeout:()=>1});
 return {ids,buttons,filters,resources,phases,checks,storage,getCopied:()=>copied};
}
(async()=>{
 let a=setup();
 assert.equal(a.ids.percentage.textContent,'0%');
 await a.buttons[0].events.click();assert.equal(a.getCopied(),prompt);assert.equal(a.buttons[0].span.textContent,'Copied!');
 await a.buttons[1].events.click();assert.equal(a.getCopied(),prompt);
 a.ids.expand.events.click();assert.equal(a.ids.expand.attrs['aria-expanded'],'true');
 a.ids.expand.events.click();assert.equal(a.ids.expand.attrs['aria-expanded'],'false');
 a.ids['manual-copy'].events.click();assert.equal(a.ids.manual.hidden,false);assert.equal(a.ids['manual-text'].value,prompt);
 for(let [i,n] of [12,2,2,3,2,3].entries()){a.filters[i].events.click();assert.equal(a.resources.filter(r=>!r.hidden).length,n);assert.equal(a.filters[i].attrs['aria-pressed'],'true');}
 a.checks[0].checked=true;a.checks[0].events.change();a.checks[4].checked=true;a.checks[4].events.change();
 assert.equal(a.ids.percentage.textContent,'10%');assert.equal(a.ids.completed.textContent,'2 of 21 tasks completed');
 assert.equal(a.phases[0].phaseCount.textContent,'1/4');
 let b=setup({storage:a.storage});assert.equal(b.checks[0].checked,true);assert.equal(b.checks[4].checked,true);assert.equal(b.ids.percentage.textContent,'10%');
 b.checks.forEach(c=>{c.checked=true;c.events.change()});assert.equal(b.ids.percentage.textContent,'100%');
 b.ids.reset.events.click();assert.equal(b.ids.percentage.textContent,'0%');assert.equal(setup({storage:b.storage}).checks.filter(c=>c.checked).length,0);
 let c=setup({clipboard:false,legacy:false,blockedStorage:true});
 await c.buttons[0].events.click();assert.equal(c.ids.manual.hidden,false);assert.equal(c.ids['manual-text'].value,prompt);
 assert.match(c.ids['storage-note'].textContent,/unavailable/);c.checks[0].checked=true;c.checks[0].events.change();assert.equal(c.ids.percentage.textContent,'5%');
 let d=setup({clipboard:false,legacy:true});await d.buttons[1].events.click();assert.equal(d.buttons[1].span.textContent,'Copied!');
 console.log('PASS: interaction logic with mocked DOM: clipboard exact text, legacy/manual fallback, expand/collapse, six filters, progress, persistence, 100% completion, reset, storage-unavailable handling.');
})().catch(e=>{console.error(e);process.exitCode=1});
