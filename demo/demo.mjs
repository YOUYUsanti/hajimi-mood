import { schedule, stickers } from '../src/index.mjs'

const images = /* embed images */ null
const licenseText = /* embed license */ null
const asset = key => images ? images[key] : new URL('../' + key, import.meta.url).href
const full = id => asset('assets/stickers/hajimi/' + id + '.png')
const find = selector => document.querySelector(selector)
const input = find('#line')
const dialog = find('#detail')
const stage = find('#stage')
let mode = 'classic'
let layout = 'moodbar'
let current = ''
function make(tag, cls, text) {
  const node = document.createElement(tag)
  if (cls) node.className = cls
  if (text) node.textContent = text
  return node
}
function picture(src, label = '') {
  const image = new Image()
  image.src = src
  image.alt = label
  image.draggable = false
  return image
}
function addText(text) {
  const room = input.maxLength - input.value.length + input.selectionEnd - input.selectionStart
  if (text.length <= room) input.setRangeText(text, input.selectionStart, input.selectionEnd, 'end')
  input.focus()
  refresh()
}
function show(id) {
  const item = stickers(mode).find(x => x.id === id)
  current = '[' + item.label + ']'
  find('#big').src = full(item.id)
  find('#big').alt = item.label
  find('#name').textContent = item.label
  find('#punch').textContent = item.punch || item.aliases.join('　')
  find('#save').href = full(item.id)
  find('#save').download = item.label + '.png'
  dialog.showModal()
}
function pose(item) {
  const button = make('button', 'pose t' + item.tier + ' ' + item.position)
  button.dataset.id = item.id
  button.title = item.label + (item.punch ? ' · ' + item.punch : '')
  button.setAttribute('aria-label', '查看' + item.label)
  button.append(picture(asset(item.src), item.raw || ''))
  if (!item.raw) button.append(make('span', '', item.label))
  button.onclick = () => show(item.id)
  return button
}
function refresh() {
  const result = schedule(input.value, { mode, layout })
  stage.className = layout
  const body = make('div', 'body')
  for (const part of result.parts) body.append(typeof part === 'string' ? part : pose(part))
  stage.replaceChildren(body)
  if (result.moods.length) {
    const strip = make('div', 'strip')
    strip.append(...result.moods.map(pose))
    stage.append(strip)
  } else if (result.parts.every(p => typeof p === 'string')) {
    stage.append(make('span', 'hint', '加个表情，或者从抽屉里挑一张。'))
  }
  for (const button of document.querySelectorAll('[data-mode], [data-layout]')) {
    const selected = button.dataset.mode === mode || button.dataset.layout === layout
    button.setAttribute('aria-pressed', String(selected))
  }
}
function shelf() {
  const choices = stickers(mode)
  find('#counter').textContent = choices.length + ' 张'
  const tiles = choices.map(item => {
    const tile = make('button', 'tile')
    tile.dataset.group = item.group
    tile.dataset.id = item.id
    tile.title = item.aliases.join(' ') || '[' + item.label + ']'
    tile.append(picture(full(item.id)), make('span', '', item.label))
    tile.onclick = () => show(item.id)
    return tile
  })
  find('#palette').replaceChildren(...tiles)
  find('#mascot').src = full(mode === 'classic' ? 'fish' : 'boom-laugh')
}
for (const emoji of ['👀', '🤔', '😂', '🤣', '🙏', '😭', '🤩', '🎉', '😡', '🫶']) {
  const button = make('button', '', emoji)
  button.onclick = () => addText(emoji)
  find('#quick').append(button)
}
for (const [label, text] of [
  ['认错', '我就改了一行 👀  这回我认了 🙏😭'],
  ['庆功', '全跑通了！🤩🎉'],
  ['压轴', '先看看 👀 想一下 🤔 我就知道 😏 怎么又挂了 😭😭😭'],
  ['另起一行', '这回我认了\n🙏😭'],
  ['递鱼干', '辛苦啦！\n[递小鱼干]']
]) {
  const button = make('button', '', label)
  button.onclick = () => { input.value = text; refresh() }
  find('#examples').append(button)
}
find('#clear').onclick = () => { input.value = ''; input.focus(); refresh() }
for (const button of document.querySelectorAll('[data-mode]')) {
  button.onclick = () => { mode = button.dataset.mode; shelf(); refresh() }
}
for (const button of document.querySelectorAll('[data-layout]')) {
  button.onclick = () => { layout = button.dataset.layout; refresh() }
}
find('#close').onclick = () => dialog.close()
find('#insert').onclick = () => { dialog.close(); addText(current) }
find('#license').onclick = () => {
  if (!licenseText) { location.href = '../LICENSE'; return }
  find('#notice').textContent = licenseText
  find('#terms').showModal()
}
for (const el of document.querySelectorAll('dialog')) {
  el.addEventListener('click', e => {
    if (e.target !== el) return
    const box = el.getBoundingClientRect()
    if (e.clientX < box.left || e.clientX > box.right || e.clientY < box.top || e.clientY > box.bottom) el.close()
  })
}
input.addEventListener('input', refresh)
shelf()
refresh()
