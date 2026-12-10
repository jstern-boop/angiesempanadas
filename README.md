# Angie's Empanadas of Long Island: homepage demos

Two homepage previews built by Island Pixel Studios. Hidden from search engines (noindex).

- `basic/`: Option 1, a 3-page site (Home, Menu & Catering, Contact)
- `full/`: Option 2, a 5-page site (Home, Menu & Schedule, Catering & Events, Our Story, Contact)
- `index.html`: picker linking both

Links to other pages are placeholders and show a short "comes next" note.

Photos and the hero video currently load from Angie's existing Wix media library. At launch, copy them into `assets/img/`, update the URLs in `src/partials.py`, run `python3 src/build.py`, and tighten the Content-Security-Policy to `'self'` only.
