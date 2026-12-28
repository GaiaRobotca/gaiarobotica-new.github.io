const {test}=require('node:test');
const assert=require('node:assert/strict');
const {products,search,readCart,changeQuantity}=require('../loja/js/catalog.js');
test('unique finite catalog and category filter',()=>{
 assert.equal(products.length,new Set(products.map(p=>p.id)).size);
 assert.equal(search().length,3);
 assert.deepEqual(search('adesivo').map(p=>p.id),['adesivo']);
 assert.equal(search('adesivo','Arduino').length,0);
});
test('accent insensitive search and empty results',()=>{
 assert.deepEqual(search('todos','ROBOTICA').map(p=>p.id),search('todos','robótica').map(p=>p.id));
 assert.equal(search('todos','nao-existe').length,0);
 assert.equal(search('todos','personalizado').length,1);
});
test('cart rejects malformed, missing, duplicate and invalid items',()=>{
 assert.deepEqual(readCart('{bad'),[]);
 assert.deepEqual(readCart(JSON.stringify([null,{id:'kit',quantity:100},{id:'kit',quantity:4},{id:'x',quantity:2},{id:'adesivo',quantity:-1}])),[{id:'kit',quantity:99}]);
});
test('quantity capped and removal at zero, unknown IDs ignored',()=>{
 let cart=[];
 cart=changeQuantity(cart,'kit',1);
 assert.deepEqual(cart,[{id:'kit',quantity:1}]);
 assert.deepEqual(changeQuantity(cart,'kit',-1),[]);
 assert.equal(changeQuantity(cart,'fake',1),cart);
 for(let i=0;i<120;i++)cart=changeQuantity(cart,'kit',1);
 assert.deepEqual(cart,[{id:'kit',quantity:99}]);
 assert.equal(changeQuantity(cart,'kit',1),cart);
});
