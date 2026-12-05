// 作者：张怀森｜大冰的小屋
const {test}=require('node:test');
const assert=require('node:assert/strict');
const {create,STORAGE_KEY}=require('../assets/i18n.js');
test('switches controls, remembers both languages, preserves unknown content',()=>{
 const data=new Map(),storage={getItem:k=>data.get(k),setItem:(k,v)=>data.set(k,v)};
 const ui=create(storage);assert.equal(ui.language,'zh');
 assert.equal(ui.setLanguage('en'),true);assert.equal(ui.translate('监控设置'),'Monitoring settings');
 assert.equal(ui.translate('用户自己的栏目名称'),'用户自己的栏目名称');
 assert.equal(create(storage).language,'en');assert.equal(ui.source('Monitoring settings'),'监控设置');
 ui.setLanguage('zh');assert.equal(create(storage).translate('监控设置'),'监控设置');
 assert.equal(data.get(STORAGE_KEY),'zh');
});
test('unavailable storage keeps an in-page preference without throwing',()=>{
 for(const storage of [undefined,{getItem(){throw Error('blocked')},setItem(){throw Error('blocked')}}]) {
  const ui=create(storage);assert.equal(ui.language,'zh');assert.equal(ui.setLanguage('en'),false);
  assert.equal(ui.language,'en');assert.equal(ui.translate('未处理'),'Unprocessed');
 }
});
test('invalid preference falls back to Chinese',()=>{
 assert.equal(create({getItem:()=> 'invalid'}).language,'zh');
});
