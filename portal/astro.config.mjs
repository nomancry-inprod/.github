// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

const ncpDaemons = [
  { label: 'ncp-db (:7432)', slug: 'daemons/ncp-db', badge: { text: 'v0.9.0', variant: 'note' } },
  { label: 'ncp-broker (:7433)', slug: 'daemons/ncp-broker', badge: { text: 'v1.0.0', variant: 'success' } },
  { label: 'ncp-vault (:7434)', slug: 'daemons/ncp-vault', badge: { text: 'v0.2.0', variant: 'caution' } },
  { label: 'ncp-gateway (:7435)', slug: 'daemons/ncp-gateway', badge: { text: 'v0.2.0', variant: 'caution' } },
  { label: 'ncp-metrics (:7436)', slug: 'daemons/ncp-metrics', badge: { text: 'v0.2.0', variant: 'caution' } },
  { label: 'ncp-storage (:7437)', slug: 'daemons/ncp-storage', badge: { text: 'v0.2.0', variant: 'caution' } },
];

export default defineConfig({
  site: 'https://docs.nomancry.dev',
  output: 'static',
  integrations: [
    starlight({
      title: 'Nomancry (NC) Docs',
      description: 'Official documentation for nc v0.0.41, six ncp-* daemons, and the ML-DSA-65 signed registry.',
      tagline: 'Capability Keystone · nc v0.0.41 · 58 signed records / 47 packages',
      pagefind: true,
      lastUpdated: true,
      customCss: ['./src/styles/keystone.css'],
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/nomancry-inprod',
        },
      ],
      head: [
        { tag: 'meta', attrs: { name: 'theme-color', content: '#134E4A' } },
        { tag: 'link', attrs: { rel: 'alternate', type: 'text/plain', href: '/llms.txt', title: 'llms.txt v2.1' } },
      ],
      editLink: {
        baseUrl: 'https://github.com/nomancry-inprod/.github/edit/main/portal/',
      },
      sidebar: [
        { label: 'Tutorials', collapsed: false, autogenerate: { directory: 'tutorials' } },
        { label: 'How-To Guides', collapsed: false, autogenerate: { directory: 'how-to' } },
        { label: 'Reference', collapsed: false, autogenerate: { directory: 'reference' } },
        { label: 'Explanation', collapsed: true, autogenerate: { directory: 'explanation' } },
        { label: 'RFCs', collapsed: true, autogenerate: { directory: 'rfcs' } },
        { label: 'Glossary Map', slug: 'glossary' },
        { label: 'ncp-* Daemons (:7432–:7437)', collapsed: false, items: ncpDaemons },
      ],
    }),
  ],
});
