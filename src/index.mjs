// A stateless extraction of the classic and three-tier chat sticker rules.
// Input is one plain-text reply. No HTML, DOM, model calls or stored preferences.
import { catalog } from './catalog.mjs'

const stripVS = token => token.replaceAll('\uFE0F', '')
const byId = new Map(catalog.map(item => [item.id, item]))
const peaks = new Map([
  ['😡', 'boom-angry'], ['🤬', 'boom-angry'],
  ['🥳', 'boom-win'], ['🤣', 'boom-laugh']
])

function makePack(burst) {
  const items = catalog.filter(item => burst || item.group !== 'boom').map(item => {
    const { extraAliases = [], ...rest } = item
    const aliases = Object.freeze([...item.aliases, ...(burst ? extraAliases : [])])
    return Object.freeze({ ...rest, aliases })
  })
  const labels = new Map(items.map(item => [item.label, item.id]))
  const emoji = new Map()
  for (const item of items) {
    for (const alias of item.aliases) emoji.set(stripVS(alias), item.id)
  }
  // Also accept the unqualified spelling of a sequence with a variation selector.
  const tokens = new Set([...items.flatMap(i => i.aliases), ...emoji.keys()])
  const alternatives = [...tokens].sort((a, b) => b.length - a.length)
    .map(t => t.replace(/[.*+?^$()|[\]{}\\]/g, '\\$&')).join('|')
  return { burst, items: Object.freeze(items), labels, emoji,
    pattern: new RegExp('(?:' + alternatives + ')\\uFE0F?', 'gu') }
}
const classic = makePack(false)
const burst = makePack(true)
function packFor(mode) {
  if (mode === 'classic') return classic
  if (mode === 'burst') return burst
  throw new RangeError('Unknown mode. Use classic or burst.')
}
export function stickers(mode = 'classic') {
  return packFor(mode).items
}

// These common literal spans are left untouched. A Markdown host should pass
// only prose from its parser. This helper does not try to implement Markdown.
function maskLiterals(line) {
  return line.replace(/`+[^`\n]+`+|!?\[[^\]\n]*\]\([^\n)]*\)|(?:https?:\/\/|file:\/\/\/|[A-Za-z]:[\\/])\S+/gu,
    text => '\0'.repeat(text.length))
}
let segmenter
function scanLine(line, pack, wholeEmoji) {
  if (!line.trim()) return []
  const source = maskLiterals(line)
  const hits = []
  const add = (index, raw, id, isTag) => hits.push({ index, raw, id, isTag })
  // The original renderer visits named tags before emoji within each line.
  for (const match of source.matchAll(/\[([^\[\]\n\0]{1,16})\]/gu)) {
    const id = pack.labels.get(match[1])
    if (id) add(match.index, match[0], id, true)
    if (hits.length === 24) break
  }
  if (hits.length < 24) {
    if (wholeEmoji) {
      segmenter ??= new Intl.Segmenter('zh', { granularity: 'grapheme' })
      for (const { index, segment } of segmenter.segment(source)) {
        const id = pack.emoji.get(stripVS(segment))
        if (id) add(index, segment, id, false)
        if (hits.length === 24) break
      }
    } else {
      for (const match of source.matchAll(pack.pattern)) {
        add(match.index, match[0], pack.emoji.get(stripVS(match[0])), false)
        if (hits.length === 24) break
      }
    }
  }
  // Only one to three recognized tokens and whitespace can fill a solo line.
  const solo = hits.length <= 3 &&
    hits.reduce((n, h) => n + h.raw.length, 0) === line.replace(/\s/gu, '').length
  for (const hit of hits) {
    hit.solo = solo
    if (solo && pack.burst && !hit.isTag) hit.id = peaks.get(stripVS(hit.raw)) ?? hit.id
  }
  return hits
}

function escalations(hits) {
  const counts = new Map()
  const direct = new Set()
  for (const { id, raw, isTag } of hits) {
    counts.set(id, (counts.get(id) ?? 0) + 1)
    if (!isTag && peaks.has(stripVS(raw))) direct.add(peaks.get(stripVS(raw)))
  }
  const n = id => counts.get(id) ?? 0
  const promote = new Map()
  function track(target, condition, members) {
    if (condition || direct.has(target)) {
      for (const member of members) promote.set(member, target)
    }
  }
  track('boom-angry', n('angry') >= 2, ['angry'])
  track('boom-win', n('star-eyes') + n('party') >= 2, ['star-eyes', 'party'])
  track('boom-laugh', n('laugh-cry') >= 2, ['laugh-cry'])
  track('boom-cry', n('crying') >= 2 || (n('crying') && n('kneel')), ['crying', 'kneel'])
  return { counts, promote }
}

function itemFor(id, tier, position, pack, raw) {
  const { label, punch = '', group } = byId.get(id)
  let folder = 'hajimi'
  if (group === 'daily' && position !== 'solo' && tier < 3) {
    folder = pack.burst ? 'hajimi-micro-a'
      : position === 'inline' ? 'hajimi-head-tight' : 'hajimi-head'
  }
  return { id, label, punch, tier, position, ...(raw ? { raw } : {}),
    src: 'assets/stickers/' + folder + '/' + id + '.png' }
}

function summarize(hits, pack, layout, includeSolo = false) {
  const solo = new Set(includeSolo ? [] : hits.filter(h => h.solo).map(h => h.id))
  const eligible = includeSolo ? hits : hits.filter(h => !h.solo)
  const rules = pack.burst ? escalations(eligible) : null
  const unique = new Map()
  for (const hit of eligible) {
    const id = rules?.promote.get(hit.id) ?? hit.id
    if (solo.has(id) || unique.has(id)) continue
    let tier = 1
    if (rules) {
      tier = id === 'crying' && stripVS(hit.raw) === '😢' ? 1 : byId.get(id).baseTier
      if (tier === 1 && rules.counts.get(id) >= 2) tier = 2
    }
    unique.set(id, itemFor(id, tier, layout === 'avatar' ? 'avatar' : 'bar', pack))
  }
  const items = [...unique.values()]
  if (layout === 'inline') return items.filter(i => i.tier === 3).slice(0, 2)
  if (layout === 'avatar' && !items.length && !includeSolo && solo.size) {
    return summarize(hits, pack, layout, true)
  }
  // Stable ties. The avatar sorts by intensity. The bar keeps the winners
  // in encounter order so a late punchline remains at the end.
  const top = [...items].sort((a, b) => b.tier - a.tier).slice(0, 3)
  if (layout === 'avatar') return top
  return items.filter(item => top.includes(item))
}

/** Return display data only. Strings in parts are untrusted text, never HTML. */
export function schedule(text, { mode = 'classic', layout = 'moodbar', wholeEmoji = true } = {}) {
  const pack = packFor(mode)
  if (!['moodbar', 'inline', 'avatar'].includes(layout)) throw new RangeError('Unknown layout')
  const hits = [], parts = []
  let fence = ''
  for (const [index, line] of String(text ?? '').replace(/\r\n?/g, '\n').split('\n').entries()) {
    if (index > 0) parts.push('\n')
    const marker = line.trimStart().match(/^(?:```+|~~~+)/u)?.[0]
    if (marker || fence) {
      if (!fence) fence = marker
      else if (marker?.startsWith(fence)) fence = ''
      parts.push(line)
      continue
    }
    const lineHits = scanLine(line, pack, wholeEmoji)
    hits.push(...lineHits)
    let offset = 0
    for (const hit of lineHits.sort((a, b) => a.index - b.index)) {
      if (!hit.solo && layout !== 'inline') continue
      if (hit.index > offset) parts.push(line.slice(offset, hit.index))
      parts.push(itemFor(hit.id, 1, hit.solo ? 'solo' : 'inline', pack, hit.raw))
      offset = hit.index + hit.raw.length
    }
    if (offset < line.length) parts.push(line.slice(offset))
  }
  const moods = summarize(hits, pack, layout)
  return { mode, layout, parts, moods }
}
