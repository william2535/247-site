# 24/7 Protection website preview

Static design preview, published by the repository's existing GitHub Pages deployment from `main` at https://william2535.github.io/247-site/. This is not the production company website.

## Local preview

Run `python -m http.server 3000` from this directory, then open http://localhost:3000.

- `index.html`: company content, official destinations and illustrative SVG.
- `styles.css`: responsive layout, Daylight/Midnight/Signal palettes and reduced-motion rules.
- `site.js`: progressive enhancement for theme links, mobile navigation and one-time section reveals.

Daylight is the default. Direct links use `?style=daylight`, `?style=midnight` or `?style=signal`; an unknown value falls back to Daylight. Theme changes preserve the current section. No theme preference is stored, no third-party requests are made by the page, and no forms, analytics or tracking are included. The mobile navigation remains available without JavaScript. Reduced-motion mode disables all transitions and animations.

## Content and assets

Company information and all 14 service destinations were checked against https://247protection.co.uk/. Enquiries, detailed service information and portal sign-in stay on their official destinations.

`assets/247-logo.webp` is the unchanged official company logo from https://247protection.co.uk/wp-content/uploads/2025/07/247logo.webp. The inline building graphic is an illustration, labelled as such, and does not depict an actual installation.

## Release checks

Before publishing, check phone (including 320px), tablet and desktop widths in all three themes: no overflow or clipping, visible service links, text contrast, keyboard focus, menu open/close and anchor navigation, direct theme links, phone and portal destinations, reduced motion and the no-JavaScript fallback. Publishing changes only this GitHub Pages preview; it does not update the production site.
