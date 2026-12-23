// node scripts/matrix.cjs   draws Matrix Decay's wallpapers: falling code that is falling apart
const { chromium } = require(process.env.PLAYWRIGHT || '/usr/lib/node_modules/@playwright/cli/node_modules/playwright-core')
const path = require('path')
function draw(kind) {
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
  // the word, as a mask the code lights up in
  let mask = null
  if (kind === 'wordmark') {
    const m = document.createElement('canvas'); m.width = W; m.height = H; const y = m.getContext('2d')
    y.font = "800 470px 'JetBrainsMono Nerd Font'"; y.textAlign = 'center'; y.textBaseline = 'middle'; y.fillText('taatzone', W / 2, H / 2 + 10); mask = y.getImageData(0, 0, W, H).data
  }
  const size = kind === 'wordmark' ? 14 : 26, quiet = kind === 'embers'
  x.textAlign = 'center'; x.textBaseline = 'middle'
  if (kind === 'rain') { glow(W * .5, H * .35, 1300, .20) } else if (quiet) glow(W * .82, H * .95, 1300, .34); else glow(W / 2, H / 2, 1300, .12)
  const put = (ch, px, py, colour, a, blur) => { x.globalAlpha = a; x.shadowBlur = blur; x.shadowColor = '#00ff41'; x.fillStyle = colour; x.fillText(ch, px, py) }
  x.font = `500 ${size - (mask ? 1 : 3)}px 'JetBrainsMono Nerd Font','Noto Sans CJK JP'`
  for (let px = size / 2; px < W; px += size) {
    const drops = []; let y0 = -R() * 900
    while (y0 < H) { const len = 260 + R() * 900; drops.push([y0, y0 + len]); y0 += len + 40 + R() * 420 }
    const depth = .35 + R() * .65
    for (let py = size / 2; py < H; py += size) {
      const d = drops.find(d => py >= d[0] && py < d[1]), k = d ? (py - d[0]) / (d[1] - d[0]) : 0, head = d && d[1] - py <= size
      const r = rot(px, py), inside = mask && mask[((py | 0) * W + (px | 0)) * 4 + 3] > 128
      let a = d ? (.05 + k * k * .85) * depth : 0
      if (mask) a = inside ? (R() < .03 ? .3 : .75 + R() * .25) : a * .28
      if (quiet) a *= Math.max(0, (px / W * .75 + py / H * .75) - .55) * 2.6
      if (r > .60 && !inside) { if (R() < .82) continue; a *= .4 }              // a hole
      let ox = 0, oy = 0, ch = pick()
      if (r > .50 && !inside) { ox = (R() - .5) * 9; oy = R() * 12; if (R() < .3) ch = '.' }   // the crumbling edge
      if (a < .015) continue
      const hot = head && !mask && a > .02
      put(ch, px + ox, py + oy, hot ? '#e0ffe5' : inside ? (R() < .12 ? '#e0ffe5' : '#00ff41') : k > .8 ? '#00ff41' : '#00b32d', Math.min(1, hot ? .95 * depth + .05 : a), hot ? 16 : inside ? 7 : 0)
    }
    // dust falling off the letters
    if (mask) for (let n = 0; n < 2; n++) { const py = H / 2 + 190 + Math.pow(R(), 2) * 420; if (px > 420 && px < W - 420 && R() < .55) put(R() < .5 ? '.' : pick(), px + (R() - .5) * 14, py, '#00ff41', .5 * (1 - (py - H / 2 - 190) / 430), 0) }
  }
  x.globalAlpha = 1; x.shadowBlur = 0
  const v = x.createRadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1600); v.addColorStop(0, 'rgba(4,6,5,0)'); v.addColorStop(1, 'rgba(4,6,5,.75)'); x.fillStyle = v; x.fillRect(0, 0, W, H)
}
;(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome-stable' })
  const p = await b.newPage({ viewport: { width: 2560, height: 1440 } })
  for (const [n, kind] of ['rain', 'wordmark', 'embers'].entries()) {
    await p.setContent(`<style>body{margin:0;font:800 20px 'JetBrainsMono Nerd Font'}</style><canvas width="2560" height="1440" style="display:block"></canvas>`)
    await p.evaluate(draw, kind)
    await p.screenshot({ path: path.join(__dirname, '..', 'matrix-decay/backgrounds', `${n + 1}-${kind}.jpg`), type: 'jpeg', quality: 90 })
  }
  await b.close()
})()
