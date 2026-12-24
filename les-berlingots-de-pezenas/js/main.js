(function(){
var b=document.querySelector('.burger'),n=document.getElementById('menu');
function menu(o){n.classList.toggle('ouvert',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Fermer le menu':'Ouvrir le menu')}
b.addEventListener('click',function(){menu(!n.classList.contains('ouvert'))});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('ouvert')){menu(false);b.focus()}});
document.addEventListener('click',function(e){if(!e.target.closest('.entete'))menu(false)});
// onglets : une famille à la fois sur téléphone et tablette
document.querySelectorAll('.onglets').forEach(function(g){g.addEventListener('click',function(e){var t=e.target.closest('button');if(!t)return;
g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===t)});
g.parentNode.querySelectorAll('.famille').forEach(function(f){f.classList.toggle('actif',f.id==='f-'+t.dataset.f)})})});
// quantité : 20 à 30 g par invité
var c=document.getElementById('calcul');
if(c){var i=document.getElementById('invites'),p=document.getElementById('poids'),d=document.getElementById('detail'),kg=function(g){return g<1000?Math.round(g)+'\u00a0g':(g/1000).toLocaleString('fr-FR',{maximumFractionDigits:2})+'\u00a0kg'};
var maj=function(){var v=Math.min(2000,Math.max(0,parseInt(i.value,10)||0)),r=c.elements.forme.value==='coupe';
if(!v){p.textContent='…';d.textContent="Indiquez le nombre d'invités.";return}
var a=v*20,z=v*30;p.textContent=(z<1000||a>=1000?kg(a).replace(/\u00a0.*/,''):kg(a))+' à '+kg(z);
d.textContent=r?'Soit 6 à 10 berlingots coupés main par invité. Un berlingot pèse environ 2 à 3 g.':'Soit 4 à 6 berlingots ovales par invité. Un berlingot pèse environ 4 g.'};
c.addEventListener('input',maj);c.addEventListener('submit',function(e){e.preventDefault()});maj();
document.getElementById('envoi').addEventListener('click',function(){try{sessionStorage.setItem('demande','Pour '+i.value+' invités, berlingots '+(c.elements.forme.value==='coupe'?'coupés main':'ovales')+', soit '+p.textContent+'.')}catch(e){}})}
// report de la quantité calculée dans le formulaire
var f=document.getElementById('kform');
if(f){try{var m=sessionStorage.getItem('demande');if(m){f.elements.msg.value=m;f.elements.besoin.value='Mariage, baptême ou évènement';sessionStorage.removeItem('demande')}}catch(e){}}
})();
