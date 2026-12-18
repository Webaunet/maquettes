(function(){
var b=document.querySelector('.burger'),n=document.getElementById('nav');
function f(o){n.classList.toggle('ouvert',o);b.setAttribute('aria-expanded',o)}
b.addEventListener('click',function(){f(!n.classList.contains('ouvert'))});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('ouvert')){f(false);b.focus()}});
var q=document.querySelector('form');if(!q)return;
function err(i,t){document.getElementById('e-'+i).textContent=t;var c=document.getElementById(i);c.setAttribute('aria-invalid',!!t);c.setAttribute('aria-describedby','e-'+i);return !t}
var txt='';
q.addEventListener('submit',function(e){e.preventDefault();
var nom=q.nom.value.trim(),tel=q.tel.value.trim(),msg=q.msg.value.trim();
var a=err('nom',nom?'':'Indiquez votre nom.'),t=err('tel',/^(?:\+33|0)[1-9]\d{8}$/.test(tel.replace(/[\s.()-]/g,''))?'':'Indiquez un numéro à 10 chiffres.'),m=err('msg',msg?'':'Écrivez votre message.');
if(!(a&&t&&m)){q.querySelector('[aria-invalid=true]').focus();return}
txt='Bonjour,\n'+q.sujet.value+' : '+msg+'\n'+nom+', '+tel;
q.querySelector('.sms').href='sms:'+q.dataset.sms+'?&body='+encodeURIComponent(txt);
var p=q.querySelector('.pret');p.hidden=false;p.focus()});
q.querySelector('.copier').addEventListener('click',function(){var c=this;navigator.clipboard.writeText(txt).then(function(){c.textContent='Copié'},function(){c.textContent='Copie impossible'})});
})();
