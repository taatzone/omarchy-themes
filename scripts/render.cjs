// node scripts/render.cjs DIR [THEMES]   turns the pages wallpapers.py made into the themes' backgrounds
const { chromium } = require(process.env.PLAYWRIGHT || '/usr/lib/node_modules/@playwright/cli/node_modules/playwright-core')
const fs = require('fs'), path = require('path'), dir = path.resolve(process.argv[2]), themes = path.resolve(process.argv[3] || path.join(__dirname, '..'))
;(async () => {
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome-stable' })
  const p = await b.newPage({ viewport: { width: 2560, height: 1440 }, reducedMotion: 'reduce' })
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html'))) {
    const [, mode, name] = f.match(/^(\w+?)-(.*)\.html$/)
    await p.goto('file://' + path.join(dir, f)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200)
    await p.screenshot({ path: path.join(themes, 'blueprint-' + mode, 'backgrounds', name + '.png') })
  }
  await b.close()
})()
