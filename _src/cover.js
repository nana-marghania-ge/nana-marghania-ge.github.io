// Facebook-ის სურათი (img/cover.jpg, img/cover-en.jpg). გაშვება: python3 -m http.server 8123 და შემდეგ node _src/cover.js
const { chromium } = require('playwright');
const T = {
  cover: ['ka', 'თვითშეფასებიდან', 'განვითარებამდე', 'ინსტრუმენტები სკოლებისთვის', 'ნანა მარღანია, მენტორი მასწავლებელი', 56],
  'cover-en': ['en', 'From Self-Assessment', 'to Development', 'Practical tools for schools', 'Nana Marghania, mentor teacher', 48]
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.route(/goatcounter/, r => r.abort());
  for (const [f, [lang, a, c, sub, by, size]] of Object.entries(T)) {
    await p.goto('http://localhost:8123/index.html');
    await p.evaluate(([lang, a, c, sub, by, size]) => {
      const h1 = '"Site Serif"', d = document;
      d.documentElement.lang = lang; d.body.replaceChildren();
      const add = (tag, css, text, par) => { const n = d.createElement(tag); n.style.cssText = css; if (text) n.textContent = text; (par || d.body).append(n); return n; };
      d.body.style.cssText = 'margin:0;font-family:"Site Sans";width:1200px;height:630px;overflow:hidden;position:relative;background:#123f3a;color:#fff';
      add('div', 'position:absolute;right:-130px;top:-20px;width:690px;height:690px;border-radius:50%;background:#e2eeeb');
      const im = add('img', 'position:absolute;right:0;bottom:0;width:540px;height:auto'); im.src = '/img/scene-home.svg';
      const l = add('div', 'position:absolute;left:56px;top:0;height:630px;width:600px;display:flex;flex-direction:column;justify-content:center');
      const t = `font:700 ${size}px/1.25 ${h1};white-space:nowrap`;
      add('div', t, a, l); add('div', t + ';color:#f2b632', c, l);
      add('div', 'font-size:30px;line-height:1.4;margin-top:26px', sub, l);
      add('div', 'width:90px;height:5px;background:#f2b632;margin:34px 0 20px', '', l);
      add('div', 'font-size:23px;line-height:1.4;color:#d5e6e2', by, l);
      return Promise.all([im.decode(), d.fonts.ready]);
    }, [lang, a, c, sub, by, size]);
    await p.waitForTimeout(400);
    await p.screenshot({ path: `img/${f}.jpg`, type: 'jpeg', quality: 90 });
  }
  await b.close();
})();
