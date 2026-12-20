import {endpoint, publicOrigin} from './analytics-config.js?v=20261220-1';
const ID='sr-portfolio-browser', OPT='sr-portfolio-analytics-optout';
const active = Boolean(endpoint && location.origin===publicOrigin);
function privacyDisabled(){try{return navigator.globalPrivacyControl===true||navigator.doNotTrack==='1'||window.doNotTrack==='1'||localStorage.getItem(OPT)==='1'}catch{return true}}
function preferenceLabel(btn){btn.textContent=privacyDisabled()?'Analytics: disabled':'Opt out of analytics';btn.setAttribute('aria-pressed',String(privacyDisabled()));}
function optOutControl(){
  const footer=document.querySelector('.footer-bottom');
  if(!footer)return;
  const btn=document.createElement('button');btn.type='button';btn.id='portfolio-privacy';btn.style.cssText='background:transparent;border:0;color:inherit;text-decoration:underline;padding:0;font:inherit;cursor:pointer';preferenceLabel(btn);
  btn.addEventListener('click',()=>{
    if(navigator.globalPrivacyControl===true||navigator.doNotTrack==='1'||window.doNotTrack==='1'){btn.textContent='Analytics disabled by browser privacy preference';return}
    try{if(localStorage.getItem(OPT)==='1'){localStorage.removeItem(OPT);preferenceLabel(btn);btn.textContent='Analytics enabled on next page visit'}else{localStorage.setItem(OPT,'1');localStorage.removeItem(ID);preferenceLabel(btn)}}catch{btn.textContent='Analytics disabled'}
  });
  footer.appendChild(btn);
}
optOutControl();
function track(){
  if(!active||privacyDisabled()||location.pathname.startsWith('/admin'))return;
  try{
    let id=localStorage.getItem(ID);
    if(!id){id=crypto.randomUUID();localStorage.setItem(ID,id)}
    fetch(endpoint+'/api/visit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id,path:location.pathname}),keepalive:true,credentials:'omit',referrerPolicy:'no-referrer'}).catch(()=>{});
  }catch{/* Storage blocked: do not track. */}
}
track();
const form=document.querySelector('#portfolio-contact-form'),status=document.querySelector('#portfolio-contact-status');
if(form&&status){
  const submit=form.querySelector('button[type="submit"]');
  if(active){submit.disabled=false;status.textContent=''}else{submit.disabled=true;status.textContent='The contact service is not connected in this preview. It will be available on the published website after setup.'}
  form.addEventListener('submit',async e=>{
    e.preventDefault();if(!active||submit.disabled)return;
    submit.disabled=true;status.textContent='Sending…';
    const data=new FormData(form);
    try{
      const response=await fetch(endpoint+'/api/contact',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:data.get('name'),email:data.get('email'),message:data.get('message'),website:data.get('website'),consent:data.get('consent')==='on'}),credentials:'omit',referrerPolicy:'no-referrer'});
      const result=await response.json();
      if(!response.ok||!result.ok){status.textContent=result.error||'Your message could not be sent. Please try again.';status.dataset.state='error';return}
      form.reset();status.textContent='Thank you. Your message has been received.';status.dataset.state='success';
    }catch{status.textContent='Unable to send right now. Please try again or connect via LinkedIn.';status.dataset.state='error'}
    finally{submit.disabled=false}
  });
}
