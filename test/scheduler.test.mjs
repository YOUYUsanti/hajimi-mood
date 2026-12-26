import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { schedule, stickers } from '../src/index.mjs'

const options = { mode: 'burst' }
const ids = (text, opts) => schedule(text, opts).moods.map(x => x.id)
const body = (text, opts) => schedule(text, opts).parts.filter(p => typeof p !== 'string')
const inlines = (text, opts) => body(text, opts).map(x => x.id)
const tiers = (text, opts = options) => schedule(text, opts).moods.map(x => x.tier)

test('default 29 and opt-in 33 have separate aliases', () => {
  assert.equal(stickers().length, 29)
  assert.equal(stickers('burst').length, 33)
  assert.equal(schedule('').mode, 'classic')
  assert.equal(schedule('').layout, 'moodbar')
  assert.deepEqual(ids('好呀 😊😄🤬'), [])
  assert.deepEqual(ids('好呀 😊😄🤬', options), ['heart','laugh-cry','boom-angry'])
  assert.deepEqual(ids('收到 [彻底笑爆]'), [])
  assert.deepEqual(ids('收到 [彻底笑爆]', options), ['boom-laugh'])
  assert.throws(() => schedule('x', { mode: 'other' }), RangeError)
  assert.throws(() => schedule('x', { layout: 'other' }), RangeError)
})
test('all named entries, aliases and images resolve', () => {
  for (const [mode, count] of [['classic',43],['burst',48]]) {
    const aliases = new Set()
    for (const item of stickers(mode)) {
      assert.deepEqual(ids('说 [' + item.label + ']', {mode}), [item.id])
      for (const key of item.aliases) {
        assert.ok(!aliases.has(key))
        aliases.add(key)
        const direct = {'🤣':'boom-laugh','🥳':'boom-win','🤬':'boom-angry','😡':'boom-angry'}
        const target = mode === 'burst' && direct[key] || item.id
        assert.deepEqual(ids('说 '+key,{mode}), [target])
        for(const layout of ['inline','avatar','moodbar']){
          const result = schedule('说 '+key,{mode,layout})
          for(const p of [...body('说 '+key,{mode,layout}),...result.moods]) {
            assert.ok(readFileSync(new URL('../'+p.src,import.meta.url)).length > 100)
          }
        }
      }
    }
    assert.equal(aliases.size, count)
  }
})
test('PNG dimensions and RGBA channels, including all four burst illustrations', () => {
  let count = 0
  for (const item of stickers('burst')) {
    const paths = {'hd':544,'stickers/hajimi':320}
    if (item.group === 'daily') Object.assign(paths, {
      'stickers/hajimi-head':256, 'stickers/hajimi-micro-a':256, 'stickers/hajimi-head-tight':128
    })
    for (const [dir, width] of Object.entries(paths)) {
      const bytes = readFileSync(new URL('../assets/'+dir+'/'+item.id+'.png', import.meta.url))
      assert.equal(bytes.subarray(0,8).toString('hex'),'89504e470d0a1a0a')
      assert.deepEqual([bytes.readUInt32BE(16),bytes.readUInt32BE(20),bytes[25]],[width,width,6])
      count++
    }
  }
  assert.equal(count,108)
})
test('classic deduplicates, limits the bar and keeps the first three', () => {
  assert.deepEqual(ids('看 👀 想 🤔🧐 嗯 😏 啊 😭😭😭'),['watching','thinking','sarcastic'])
  assert.deepEqual(ids('忍住 😂🤣😹'),['laugh-cry'])
  assert.deepEqual(ids('懂了 🙏😭'),['kneel','crying'])
})
test('a late burst takes a slot while earlier winners keep their order', () => {
  const msg = '看 👀 想 🤔 嗯 😏 啊 😭😭😭'
  assert.deepEqual(ids(msg, options),['watching','thinking','boom-cry'])
  assert.deepEqual(ids(msg, {...options,layout:'avatar'}),['boom-cry','watching','thinking'])
  assert.deepEqual(ids(msg, {...options,layout:'inline'}),['boom-cry'])
  assert.deepEqual(ids('哎 😡🤣🥳😭🙏', {...options,layout:'inline'}),['boom-angry','boom-laugh'])
})
test('combos, single peaks, tags and non-combos', () => {
  for (const [source, target] of [
    ['😡','boom-angry'],['😠💢','boom-angry'],['🤩🎉','boom-win'],['🥳','boom-win'],
    ['😂😹','boom-laugh'],['🤣','boom-laugh'],['😿😭','boom-cry'],['🙏😭','boom-cry'],
    ['[滑跪请罪]😭','boom-cry'],['🙏🙏','kneel'],['🎉','party'],['😿','crying']
  ]) assert.deepEqual(ids('嗯 '+source, options),[target])
  assert.deepEqual(tiers('好 👀👀 🤔 😢'),[2,1,1])
  assert.deepEqual(tiers('😢️', {...options,layout:'avatar'}),[1])
  assert.deepEqual(tiers('嗯 [先掀桌子] [极其极其极其] [燃起来了]'),[3,3,3])
  assert.deepEqual(ids('嗯 😂', options), ['laugh-cry'])
})
test('one to three isolated tokens render in place. Four tokens return to the bar', () => {
  for(const mode of ['classic','burst']){
    assert.deepEqual(ids('我认了\n🙏😭',{mode}),[])
    assert.deepEqual(inlines('我认了\n🙏😭',{mode}),['kneel','crying'])
    assert.deepEqual(inlines('😭😭😭',{mode}),['crying','crying','crying'])
    assert.deepEqual(ids('看 👀\n👀',{mode}),[])
    assert.deepEqual(inlines('😭😭😭😭',{mode}),[])
  }
  assert.deepEqual(ids('😭😭😭😭',options), ['boom-cry'])
  assert.deepEqual(inlines('🤣',options), ['boom-laugh'])
  assert.deepEqual(ids('🙏😭',{...options,layout:'avatar'}),['boom-cry'])
})
test('emoji and tags keep body order, original two-pass order applies to summary', () => {
  const text='吃 👀 [递小鱼干] 🎉'
  assert.deepEqual(ids(text),['fish','watching','party'])
  assert.deepEqual(inlines(text,{layout:'inline'}),['watching','fish','party'])
  assert.deepEqual(ids('哎 '+'👀'.repeat(24)+'😂\n好 🎉'),['watching','party'])
})
test('whole emoji avoid false matches inside skin tones and joined sequences', () => {
  assert.deepEqual(ids('亲 🫶🏽 ❤️‍🔥 🙂‍↔️',options),[])
  assert.deepEqual(ids('亲 🫶🏽 ❤️‍🔥 🙂‍↔️',{...options,wholeEmoji:false}),['heart'])
  assert.deepEqual(ids('好 ❤️ 🙇‍♂️ 😮‍💨', options),['heart','kneel','speechless'])
  assert.deepEqual(ids('符号 ✅ ❌ ⚠️ 🔥 📌 ✨'),[])
})
test('literal spans, unrecognized tags and ordinary text stay readable', () => {
  const tick=String.fromCharCode(96)
  for(const s of ['心里好开心','[猫猫]','https://example.org/😂','[😂](https://example.org)',
    tick+'😡'+tick, tick.repeat(3)+'\n🤔\n'+tick.repeat(3),'~~~\n🤔\n~~~','<b>不执行</b>']){
    const r = schedule(s, options)
    assert.deepEqual(r.moods,[])
    assert.equal(r.parts.join(''),s)
  }
  const text='👀\n测试 😂[递小鱼干]'
  const r=schedule(text,{layout:'inline'})
  assert.equal(r.parts.map(p=>p.raw||p).join(''),text)
})
