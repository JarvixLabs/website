(function(){
var d=document.documentElement,k='jarvix-theme';
function get(){try{return localStorage.getItem(k)}catch(e){return null}}
d.setAttribute('data-theme',get()||'dark');
document.addEventListener('DOMContentLoaded',function(){
var c=document.querySelector('footer .copy');if(c)c.textContent=c.textContent.replace(/\d{4}/,new Date().getFullYear());
var nav=document.querySelector('header nav'),b=document.createElement('button');
if(!nav)return;
b.type='button';b.className='theme-toggle';
function paint(){var t=d.getAttribute('data-theme');b.textContent=t==='dark'?'☀':'☾';b.setAttribute('aria-label',t==='dark'?'Switch to light theme':'Switch to dark theme');}
b.onclick=function(){var t=d.getAttribute('data-theme')==='dark'?'light':'dark';d.setAttribute('data-theme',t);try{localStorage.setItem(k,t)}catch(e){}paint();var m=document.getElementById('menu-toggle');if(m)m.checked=false;};
paint();nav.insertBefore(b,nav.querySelector('.btn'));
});
})();
