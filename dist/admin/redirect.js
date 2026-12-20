import {endpoint} from '../assets/analytics-config.js';
const text=document.querySelector('#configuration-status');
const link=document.querySelector('#admin-link');
if(endpoint){link.href=endpoint+'/admin';link.hidden=false;text.textContent='Continue to the server-protected administrator sign-in.'}
else{text.textContent='The analytics backend has not been configured.'}
