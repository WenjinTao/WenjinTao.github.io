import { defineConfig } from 'astro/config';
import react from '@astrojs/react';
import tailwind from '@astrojs/tailwind';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';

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
  ],
});
