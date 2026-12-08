import { defineConfig } from 'astro/config';
import react from '@astrojs/react';
import tailwind from '@astrojs/tailwind';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import { readdir, readFile, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

// Visit counting (GoatCounter, no cookies): the script goes into every built page, the labs pages included,
// so a lab imported later is counted without touching its files. Redirect pages are left out.
const COUNTER = '<script data-goatcounter="https://vicjoy.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>';
const visitCounter = {
  name: 'visit-counter',
  hooks: {
    'astro:build:done': async ({ dir }) => {
      const root = fileURLToPath(dir);
      let n = 0;
      for (const f of await readdir(root, { recursive: true })) {
        if (!f.endsWith('.html')) continue;
        const file = join(root, f);
        const html = await readFile(file, 'utf8');
        if (html.includes('goatcounter') || /http-equiv="refresh"/i.test(html)) continue;
        const k = html.indexOf('</head>');
        if (k < 0) continue;
        await writeFile(file, html.slice(0, k) + COUNTER + html.slice(k));
        n++;
      }
      console.log(`visit counter: added to ${n} pages`);
    },
  },
};

export default defineConfig({
  site: 'https://taowenjin.com',
  output: 'static',
  // The site is the one-screen homepage plus the labs. Addresses of the earlier pages lead to it.
  redirects: {
    '/about': '/',
    '/contact': '/',
    '/publications': '/',
    '/projects': '/',
    '/classic': '/',
    '/full': '/',
    '/projects/field-robotics': '/',
    '/projects/folo': '/',
    '/projects/low-cost-ventilator': '/',
    '/projects/mask-defect-detection': '/',
    '/projects/optimo': '/',
    '/projects/pin-defect-detection': '/',
  },
  integrations: [
    react(),
    tailwind(),
    mdx(),
    sitemap(),
    visitCounter,
  ],
});
