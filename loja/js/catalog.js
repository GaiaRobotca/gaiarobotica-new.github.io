/* Public catalog: no prices, stock or commercial claims are inferred. */
const GaiaCatalog = (() => {
'use strict';
const products = [
 {id:'chaveiro', name:'Chaveiro personalizado', category:'UM DETALHE SÓ SEU', description:'Seu nome, sua equipe ou sua ideia. Um pequeno detalhe para levar sua personalidade por onde for.', badge:'DO SEU JEITO', art:'key'},
 {id:'adesivo', name:'Adesivos GAIA', category:'COLE SUA PERSONALIDADE', description:'Dê uma nova cara ao notebook, à garrafa ou ao seu cantinho maker. Consulte artes e formatos.', badge:'CRIATIVIDADE QUE COLA', art:'adhesive'},
 {id:'kit', name:'Kit carrinho Arduino', category:'APRENDA CONSTRUINDO', description:'Tire a robótica do papel e comece um projeto na prática. Consulte componentes e disponibilidade.', badge:'SEU PRÓXIMO PROJETO', art:'kit'}
];
const productSummaries = {chaveiro:'Feito com a sua identidade.', adesivo:'Sua marca em qualquer lugar.', kit:'Robótica para montar e aprender.'};
const normalize = value => String(value).toLocaleLowerCase('pt-BR').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const known = id => products.some(p=>p.id===id);
function search(filter='todos', query='') {
 const term = normalize(query.trim());
 return products.filter(p => (filter==='todos' || p.id===filter) &&
  normalize([p.name,p.category,p.description,productSummaries[p.id]].join(' ')).includes(term));
}
function readCart(value) {
 try {
  const saved = JSON.parse(value);
  if (!Array.isArray(saved)) return [];
  return products.flatMap(p => {
   const entry = saved.find(i => i && i.id===p.id && Number.isInteger(i.quantity) && i.quantity>0);
   return entry ? [{id:p.id,quantity:Math.min(99,entry.quantity)}] : [];
  });
 } catch { return []; }
}
function changeQuantity(cart,id,delta) {
 if (!known(id) || ![-1,1].includes(delta)) return cart;
 const item = cart.find(i=>i.id===id);
 if(!item && delta<0 || item && item.quantity>=99 && delta>0) return cart;
 const amount = (item?.quantity || 0)+delta;
 return item ? cart.flatMap(i=>i.id===id ? amount>0?[{id,quantity:amount}]:[] : [i]) : [...cart,{id,quantity:1}];
}
return {products,summaries:productSummaries,search,readCart,changeQuantity};
})();
if (typeof module === 'object' && module.exports) module.exports = GaiaCatalog;
