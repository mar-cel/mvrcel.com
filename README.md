# Artist site

Built with [Astro](https://astro.build). `npm install`, then `npm run dev` to work on it or `npm run build` to output `dist/`.

- **Name, bio, links, email:** `src/config.ts`
- **Gallery:** off for now; set `gallery: true` in `src/config.ts` to show it
- **Photos:** `src/assets/gallery` (shown in filename order, resized at build)
- **Hero:** `hero` in `src/config.ts` switches between the photo (`src/assets/hero.jpg`) and the video
- **Video:** `public/video` (`hero-1080.mp4` 16:9, `hero-vertical.mp4` 9:16, `hero-poster.jpg`)
- **Colors and layout:** `src/styles.css`
- **Domain:** `astro.config.mjs`

`tools/placeholder_*` drew the stand-in video and photos and can be deleted with them.

## Deploys

Cloudflare builds and publishes every push to `main` (build `npm run build`, deploy `npx wrangler deploy`).
