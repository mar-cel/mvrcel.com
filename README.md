# mvrcel.com

Website for MVRCEL, a DJ and producer. One static page built with [Astro](https://astro.build), set up to deploy on Cloudflare Workers.

![The site on a computer and a phone](docs/screenshot.jpg)

## Highlights

- Responsive hero: upright screens fill with the photo, wide screens scroll down it to the decks.
- Images are resized to WebP at build time and served by screen size.
- No UI framework, and very little JavaScript.
- Optional video hero and photo gallery with a keyboard and swipe friendly viewer, switched by config.

## Run it

Needs Node 22.

```sh
npm install
npm run dev      # local server
npm run build    # output in dist/
```

## Edit it

| What | Where |
| --- | --- |
| Name, tagline, bio, links, email | `src/config.ts` |
| Hero: `'photo'` or `'video'` | `hero` in `src/config.ts` |
| Gallery on or off | `gallery` in `src/config.ts` |
| Hero photo | `src/assets/hero.jpg` (strip location metadata first) |
| Gallery photos | `src/assets/gallery/`, shown in filename order |
| Video | `public/video/` (16:9, 9:16 and a poster) |
| Colors and layout | `src/styles.css` |

The gallery images and video are placeholders drawn by the scripts in `tools/`.

## Deploy

Cloudflare Workers Builds, with build command `npm run build` and deploy command `npx wrangler deploy`.

## Credits

Built with [Claude Code](https://claude.com/claude-code). Social icons from [Simple Icons](https://simpleicons.org). Photo and name are not licensed for reuse.
