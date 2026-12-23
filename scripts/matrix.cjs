// node scripts/matrix.cjs [WORD] [OUTDIR]   draws Matrix Decay's wallpapers: falling code that is falling apart
const { chromium } = require(process.env.PLAYWRIGHT || '/usr/lib/node_modules/@playwright/cli/node_modules/playwright-core')
const path = require('path')
const word = process.argv[2] || 'yourzone', out = path.resolve(process.argv[3] || path.join(__dirname, '..', 'matrix-decay/backgrounds'))
function draw([kind, word]) {
  const W = 2560, H = 1440, c = document.querySelector('canvas'), x = c.getContext('2d')
  let s = 20261223 + kind.length * 977                        // the same numbers every time
  const R = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 }
  const glyphs = [...'アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワ0123456789:=*+<>|'], pick = () => glyphs[R() * glyphs.length | 0]
  x.fillStyle = '#060907'; x.fillRect(0, 0, W, H)
  const glow = (gx, gy, r, a) => { const g = x.createRadialGradient(gx, gy, 0, gx, gy, r); g.addColorStop(0, `rgba(0,120,40,${a})`); g.addColorStop(1, 'rgba(0,120,40,0)'); x.fillStyle = g; x.fillRect(0, 0, W, H) }
  // smooth noise: where it is high, the code has rotted away
  const N = 24, cells = Array.from({ length: N * N }, R), at = (i, j) => cells[(j % N) * N + i % N], ease = t => t * t * (3 - 2 * t)
  const noise = (u, v) => { const i = u | 0, j = v | 0, a = ease(u - i), b = ease(v - j); return (at(i, j) * (1 - a) + at(i + 1, j) * a) * (1 - b) + (at(i, j + 1) * (1 - a) + at(i + 1, j + 1) * a) * b }
  const rot = (px, py) => noise(px / 260, py / 260) * .65 + noise(px / 90 + 5, py / 90 + 3) * .35
  const name = kind === 'name', nx = 190, ny = 1185, nw = 700      // the name sits small in the lower left corner
  const size = 26, quiet = kind === 'embers'
  x.textAlign = 'center'; x.textBaseline = 'middle'
  if (kind === 'rain') { glow(W * .5, H * .35, 1300, .20) } else if (quiet) glow(W * .82, H * .95, 1300, .34); else glow(nx + nw / 2, ny, 1300, .30)
  const put = (ch, px, py, colour, a, blur) => { x.globalAlpha = a; x.shadowBlur = blur; x.shadowColor = '#00ff41'; x.fillStyle = colour; x.fillText(ch, px, py) }
  x.font = `500 ${size - 3}px 'JetBrainsMono Nerd Font','Noto Sans CJK JP'`
  for (let px = size / 2; px < W; px += size) {
    const drops = []; let y0 = -R() * 900
    while (y0 < H) { const len = 260 + R() * 900; drops.push([y0, y0 + len]); y0 += len + 40 + R() * 420 }
    const depth = .35 + R() * .65
    for (let py = size / 2; py < H; py += size) {
      const d = drops.find(d => py >= d[0] && py < d[1]), k = d ? (py - d[0]) / (d[1] - d[0]) : 0, head = d && d[1] - py <= size
      const r = rot(px, py)
      let a = d ? (.05 + k * k * .85) * depth : 0
      if (name) { const dx = Math.max(nx - px, 0, px - nx - nw), dy = Math.max(ny - 100 - py, 0, py - ny - 90); a *= .5 * Math.min(1, Math.hypot(dx, dy) / 260) }   // hushed, and clear around the name
      if (quiet) a *= Math.max(0, (px / W * .75 + py / H * .75) - .55) * 2.6
      if (r > .60) { if (R() < .82) continue; a *= .4 }              // a hole
      let ox = 0, oy = 0, ch = pick()
      if (r > .50) { ox = (R() - .5) * 9; oy = R() * 12; if (R() < .3) ch = '.' }   // the crumbling edge
      if (a < .015) continue
      const hot = head && a > .02
      put(ch, px + ox, py + oy, hot ? '#e0ffe5' : k > .8 ? '#00ff41' : '#00b32d', Math.min(1, hot ? (name ? .5 : .95) * depth + .05 : a), hot ? 16 : 0)
    }
  }
  if (name) {
    // each letter is made of tiny code, and its foot crumbles into dust
    const m = document.createElement('canvas'); m.width = W; m.height = H; const y = m.getContext('2d')
    let px = 150; const font = () => y.font = `800 ${px}px 'JetBrainsMono Nerd Font'`; font(); px = px * nw / y.measureText(word).width; font()
    y.textBaseline = 'middle'; y.fillText(word, nx, ny); const mask = y.getImageData(0, 0, W, H).data, cell = 8
    x.globalAlpha = .30; x.shadowBlur = 26; x.shadowColor = '#00ff41'; x.font = y.font; x.textAlign = 'left'; x.fillStyle = '#00b32d'; x.fillText(word, nx, ny)
    x.textAlign = 'center'; x.font = `700 ${cell + 1}px 'JetBrainsMono Nerd Font','Noto Sans CJK JP'`
    for (let gx = nx - 20; gx < nx + nw + 20; gx += cell) for (let gy = ny - px; gy < ny + px; gy += cell) if (mask[((gy | 0) * W + (gx | 0)) * 4 + 3] > 110) {
      const low = Math.max(0, (gy - ny) / px * 2)
      if (R() < low * .35) { put(pick(), gx + (R() - .5) * 16, gy + 20 + R() * R() * 120, '#00ff41', .15 + R() * .4, 0); continue }
      put(pick(), gx, gy, R() < .14 ? '#e0ffe5' : '#00ff41', .75 + R() * .25, 4)
    }
  }
  x.globalAlpha = 1; x.shadowBlur = 0
  const v = x.createRadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1600); v.addColorStop(0, 'rgba(4,6,5,0)'); v.addColorStop(1, 'rgba(4,6,5,.75)'); x.fillStyle = v; x.fillRect(0, 0, W, H)
}
;(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome-stable' })
  const p = await b.newPage({ viewport: { width: 2560, height: 1440 } })
  for (const [n, kind] of ['rain', 'name', 'embers'].entries()) {
    await p.setContent(`<style>body{margin:0;font:800 20px 'JetBrainsMono Nerd Font'}</style><canvas width="2560" height="1440" style="display:block"></canvas>`)
    await p.evaluate(draw, [kind, word])
    await p.screenshot({ path: path.join(out, `${n + 1}-${kind === 'name' ? word : kind}.jpg`), type: 'jpeg', quality: 90 })
  }
  await b.close()
})()
