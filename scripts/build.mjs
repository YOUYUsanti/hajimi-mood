import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { createHash } from 'node:crypto'
import { zip } from './zip.mjs'
import { stickers } from '../src/index.mjs'
const base = new URL('../', import.meta.url)
const read = name => readFileSync(new URL(name, base))
const text = name => read(name).toString('utf8').replaceAll('\r\n', '\n')
const dist = new URL('dist/', base)
mkdirSync(dist, { recursive: true })
const checksums = []
function emit(name, contents) {
  const hash = createHash('sha256').update(contents).digest('hex')
  checksums.push(hash + '  ' + name)
  writeFileSync(new URL(name, dist), contents)
  console.log('Built ' + name)
}

const license = text('LICENSE')
const images = Object.create(null)
const hd = { 'LICENSE.txt': Buffer.from(license) }
const assets = {}
const items = stickers('burst')
for (const [index, item] of items.entries()) {
  const folders = ['hajimi']
  if (item.group === 'daily') folders.push('hajimi-head', 'hajimi-head-tight', 'hajimi-micro-a')
  for (const folder of folders) {
    const path = 'assets/stickers/' + folder + '/' + item.id + '.png'
    const bytes = read(path)
    images[path] = 'data:image/png;base64,' + bytes.toString('base64')
    assets[path] = bytes
  }
  const number = String(index + 1).padStart(2, '0')
  hd[number + '_' + item.label + '.png'] = read('assets/hd/' + item.id + '.png')
}

// Bundle these three dependency-free ES modules into one inline module for file:// use.
const js = ['src/catalog.mjs', 'src/index.mjs', 'demo/demo.mjs']
  .map(file => text(file).replace(/^import .*$/gm, '').replace(/^export /gm, ''))
  .join('\n')
  .replace('/* embed license */ null', () => JSON.stringify(license))
  .replace('/* embed images */ null', () => JSON.stringify(images))
if (/<\/script/i.test(js)) throw Error('Invalid script content')
const csp = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'"
const html = text('demo/index.html')
  .replace('<head>', '<head>\n<meta http-equiv="Content-Security-Policy" content="' + csp + '">')
  .replace('<link rel="stylesheet" href="./mood.css">', () => '<style>\n' + text('demo/mood.css') + '</style>')
  .replace('<script type="module" src="./demo.mjs"></script>', () => '<script type="module">\n' + js + '\n</script>')
emit('hajimi-mood.html', html)
emit('hajimi-stickers-33.zip', zip(hd))
const files = { ...assets }
for (const path of ['LICENSE', 'src/catalog.mjs', 'src/index.mjs', 'demo/demo.mjs', 'demo/index.html', 'demo/mood.css']) {
  files[path] = Buffer.from(text(path))
}
const readme = text('README.md')
const usage = readme.slice(readme.indexOf('## 接进网页'), readme.indexOf('## 源码与授权'))
files['README.md'] = Buffer.from('# 哈基米心情条 · 网页接入包\n\n' + usage +
  '[完整源码、构建脚本与测试](https://github.com/YOUYUsanti/hajimi-mood) · [MIT 许可](LICENSE)\n')
emit('hajimi-mood-web-1.0.0.zip', zip(files))
writeFileSync(new URL('SHA256SUMS.txt', dist), checksums.join('\n') + '\n')
