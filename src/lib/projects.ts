import { getCollection, type CollectionEntry } from 'astro:content';

export type Project = CollectionEntry<'projects'> & { sheet: string };

// Drafts show in dev and in builds made with PUBLIC_SHOW_DRAFTS=1 (the local Docker preview).
const showDrafts = import.meta.env.DEV || import.meta.env.PUBLIC_SHOW_DRAFTS === '1';

export async function getProjects(): Promise<Project[]> {
  const all = await getCollection('projects', (p) => showDrafts || !p.data.draft);
  all.sort((a, b) => b.data.year - a.data.year || a.data.title.localeCompare(b.data.title));
  return all.map((p, i) => ({ ...p, sheet: String(i + 1).padStart(2, '0') }));
}

// One accent per project type, so a card's category reads at a glance.
const ACCENTS: Record<string, string> = {
  app: '#ff6fb5',
  firmware: '#ffd54a',
  hardware: '#ff9a3d',
  site: '#4dd2ff',
  network: '#a6ff4d',
  skill: '#b99aff',
  plugin: '#ff5c5c',
  platform: '#ffffff',
};

export const accentFor = (type: string) => ACCENTS[type] ?? '#ffd54a';

type Data = CollectionEntry<'projects'>['data'];

// What opens when the cover is clicked. Projects with only a generated drawing open nothing.
export function lightboxFor(d: Data) {
  if (d.video) return { 'data-lightbox': 'video', 'data-badge': '▶ PLAY', 'data-title': d.title, 'data-video': d.video.src, 'data-poster': d.video.poster && `/media/${d.video.poster}` };
  if (d.cycle) return { 'data-lightbox': 'cycle', 'data-badge': '⤢ VIEW', 'data-title': d.title };
  if (d.cover) return { 'data-lightbox': 'image', 'data-badge': '⤢ VIEW', 'data-title': d.title };
  return {};
}
