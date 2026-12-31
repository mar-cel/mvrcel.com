// Everything you're likely to change lives here.
// New name? Also swap src/assets/logo.svg and public/favicon.svg + .png.
const name = 'MVRCEL';

interface Site {
  name: string; tagline: string; email: string; bio: string;
  socials: { icon: 'instagram' | 'soundcloud'; label: string; url: string }[];
  hero: 'photo' | 'video';
  gallery: boolean;
  video: { wide: string; tall: string; poster: string };
}

export const site: Site = {
  name,
  tagline: 'DJ & producer',
  email: 'booking@mvrcel.com',
  socials: [
    { icon: 'instagram', label: 'Instagram', url: 'https://www.instagram.com/its.mvrcel/' },
    { icon: 'soundcloud', label: 'SoundCloud', url: 'https://soundcloud.com/itsmvrcel' },
  ],
  bio: `${name} is a San Francisco-based DJ & producer who grew up in the Bay Area. Behind the decks since 2014, ${name} built a sound on open-format sets spanning EDM, pop and hip hop. In 2026, that turned into original music, with a focus on melodic bass and dubstep.`,
  hero: 'photo', // 'photo' (src/assets/hero.jpg) or 'video' (files below)
  gallery: false, // true shows src/assets/gallery under the bio
  video: {
    wide: '/video/hero-1080.mp4', // 16:9
    tall: '/video/hero-vertical.mp4', // 9:16, for upright phones and tablets
    poster: '/video/hero-poster.jpg',
  },
};
