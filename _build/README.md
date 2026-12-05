# How this site is built

- `build.py` generates every page except the homepage (`index.html`), plus `data/airlines.js`, `favicon.svg`, `robots.txt` and `sitemap.xml`.
- Airline limits and the bag list live at the top of the "Shared data" section in `build.py`. Edit them there, never in `data/airlines.js`.
- To rebuild: set `SITE` in `build.py` to the folder holding a copy of this repo, then run `python3 build.py`.
- When `data/airlines.js` changes, bump the `?v=` number in the script tags (build.py and index.html) so browsers fetch the new file.
- The homepage (`index.html`) is edited by hand.
- Amazon tracking ID: carryonpoints-20. Affiliate links use rel="sponsored nofollow noopener".
