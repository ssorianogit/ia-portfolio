import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    summary: z.string().max(200),
    // makers: personal builds, published in full. work: employer-adjacent, pattern only.
    track: z.enum(['makers', 'work']),
    type: z.enum(['app', 'firmware', 'hardware', 'network', 'site', 'plugin', 'skill', 'platform']),
    stack: z.array(z.string()).default([]),
    status: z.enum(['shipped', 'in-progress', 'archived']).default('shipped'),
    year: z.number().int(),
    links: z.array(z.object({ label: z.string(), url: z.url() })).default([]),
    // File name under public/media/. Without it the card shows a placeholder.
    cover: z.string().optional(),
    // Same-framed photos shown as a cross-fading loop (card: on hover; page: always). Beats `cover`.
    cycle: z.array(z.object({ src: z.string(), label: z.string() })).optional(),
    // Short clip for the lightbox (web-friendly mp4/webm in public/media). Beats `cycle`.
    video: z.object({ src: z.string(), poster: z.string().optional() }).optional(),
    // Screenshots shown as a thumbnail grid under the text; a click opens a lightbox that steps through them.
    gallery: z.array(z.object({ src: z.string(), title: z.string(), caption: z.string().optional() })).optional(),
    // Drafts render in dev only; the production build skips them.
    draft: z.boolean().default(true),
  }),
});

export const collections = { projects };
