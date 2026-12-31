#!/bin/sh
# Builds a copy with relative paths, for hosting outside the domain root.
set -e
npx astro build
rm -rf preview && cp -r dist preview
sed -i -E 's#(["( ,])/(_astro|video)/#\1\2/#g; s#</title>#</title><meta name="claude:search" content="One-page website prototype for a DJ and music producer: full-screen photo, social buttons, bio and contact email. Near-black and blue look.">#' preview/index.html
