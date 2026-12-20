'use strict';
(function(){
  const prompt = document.getElementById('prompt-content').textContent;
  const buttons = [...document.querySelectorAll('[data-copy]')];
  const status = document.getElementById('copy-status');
  const manualPanel = document.getElementById('manual');
  const manualText = document.getElementById('manual-text');
  const promptSection = document.getElementById('master-prompt');
  let copiedTimer;
  let copyInProgress = false;
  manualText.value = prompt;
  function manualCopy(scroll) {
    manualPanel.hidden = false;
    status.textContent = 'Select the complete prompt below and copy it manually.';
    if(scroll) manualPanel.scrollIntoView({block:'center'});
    manualText.focus({preventScroll:true});
    manualText.select();
    try{manualText.setSelectionRange(0,prompt.length);}catch{}
  }
  function legacyCopy(){
    const t = document.createElement('textarea');
    t.value = prompt;
    t.readOnly = true;
    t.style.cssText = 'position:fixed;top:0;left:0;opacity:0;width:1px;height:1px;font-size:16px;';
    document.body.appendChild(t);
    const previous = document.activeElement;
    t.focus({preventScroll:true});
    t.select(); t.setSelectionRange(0,t.value.length);
    let ok = false;
    try{ok = Boolean(document.execCommand('copy'));}catch{}
    t.remove();
    if(previous && previous.focus) previous.focus({preventScroll:true});
    return ok;
  }
  async function copyPrompt(button) {
    if(copyInProgress) return;
    copyInProgress = true;
    let success = false;
    try{
      if(navigator.clipboard && typeof navigator.clipboard.writeText === 'function'){
        try{await navigator.clipboard.writeText(prompt);success = true;}catch{}
      }
      if(!success) success = legacyCopy();
      if(success){
        clearTimeout(copiedTimer);
        buttons.forEach(b=>b.querySelector('span').textContent='Copied!');
        status.textContent = 'Copied! Paste the complete master prompt into your AI assistant.';
        manualPanel.hidden=true;
        copiedTimer=setTimeout(()=>{
          buttons.forEach(b=>b.querySelector('span').textContent=b.dataset.copy==='hero'?'Copy Master Prompt':'Copy Prompt');
          status.textContent='';
        },2800);
      }else manualCopy(button.dataset.copy === 'hero');
    }finally{copyInProgress=false;}
  }
  buttons.forEach(b=>b.addEventListener('click',()=>copyPrompt(b)));
  document.getElementById('manual-copy').addEventListener('click',()=>manualCopy(false));
  const expand = document.getElementById('expand');
  const promptBox = document.getElementById('prompt-box');
  expand.addEventListener('click',()=>{
    const current = promptBox.classList.toggle('expanded');
    expand.setAttribute('aria-expanded',String(current));
    expand.textContent = current?'Collapse prompt ↑':'Expand full prompt ↓';
    if(!current) promptSection.scrollIntoView({block:'start'});
  });

  const filters = [...document.querySelectorAll('[data-filter]')];
  const resources = [...document.querySelectorAll('[data-category]')];
  const resultCount = document.getElementById('resource-count');
  function filterResources(category){
    let visible=0;
    for(const item of resources){
      const match = category==='all'||item.dataset.category===category; item.hidden=!match; if(match)visible++;
    }
    filters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===category)));
    resultCount.textContent=visible+' verified '+(visible===1?'resource':'resources');
  }
  filters.forEach(b=>b.addEventListener('click',()=>filterResources(b.dataset.filter)));
  filterResources('all');

  const storageKey='productwithsasi.hackathon-checklist.v1';
  const checks=[...document.querySelectorAll('.phase input[type="checkbox"]')];
  const progress=document.getElementById('progress-fill');
  const progressTrack=document.getElementById('progress-track');
  const percentage=document.getElementById('percentage');
  const completed=document.getElementById('completed');
  const phases=[...document.querySelectorAll('.phase')];
  const storageNote=document.getElementById('storage-note');
  let localAvailable=true;
  let saved={};
  try{
    const parsed=JSON.parse(localStorage.getItem(storageKey)||'{}');
    if(parsed && typeof parsed==='object' && !Array.isArray(parsed)) saved=parsed;
  }catch{localAvailable=false;}
  checks.forEach(c=>{c.checked=saved[c.id]===true;});
  function update(save){
    const count=checks.filter(c=>c.checked).length;
    const pct=Math.round((count/checks.length)*100);
    progress.style.width=pct+'%';
    progressTrack.setAttribute('aria-valuenow',String(pct));
    percentage.textContent=pct+'%';
    completed.textContent=count+' of '+checks.length+' tasks completed';
    phases.forEach(phase=>{
      const tasks=[...phase.querySelectorAll('input')];
      phase.querySelector('.phase-count').textContent=tasks.filter(c=>c.checked).length+'/'+tasks.length;
    });
    if(save){try{
      localStorage.setItem(storageKey,JSON.stringify(Object.fromEntries(checks.map(c=>[c.id,c.checked]))));
      localAvailable=true;
    }catch{localAvailable=false;}}
    storageNote.textContent=localAvailable?'Progress is saved locally on this device. No accounts or tracking.':'Local storage is unavailable in this browser. Checklist changes work but may not survive a reload.';
  }
  checks.forEach(c=>c.addEventListener('change',()=>update(true)));
  document.getElementById('reset').addEventListener('click',()=>{
    checks.forEach(c=>{c.checked=false;});
    try{localStorage.removeItem(storageKey);}catch{localAvailable=false;}
    update(false);
  });
  update(false);
  if(typeof IntersectionObserver==='function'){
    const ratio=document.querySelector('.ratio-bar');
    if(ratio){
      const observer=new IntersectionObserver(entries=>{if(entries.some(e=>e.isIntersecting)){ratio.classList.add('animate');observer.disconnect();}},{threshold:0.5});
      observer.observe(ratio);
    }
  }
})();
