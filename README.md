# 24/7 Protection directory preview

Static, white-only website preview published by the existing GitHub Pages deployment from `main`: https://william2535.github.io/247-site/ . This repository does not publish to the production company site.

## Pages and journeys

- Home: compact introduction and four service shortcuts, followed by About, the verified Red Rose Awards 2026 Small Business win, BAFE/SSAIB credentials and separately labelled memberships.
- `/services/`: Fire Safety, Electronic Security and Life Safety. Each category has its own page with the existing official service links (5 + 5 + 4).
- `/maintenance/`: servicing, takeovers, monitoring and an immediate link to `/maintenance/fire-alarm-maintenance/` (two taps from Home).
- `/about/`: directory for team, coverage, sectors, certifications and news, each on its own page.
- `/contact/`: official phone, email, address, enquiry destination and separate Uptick portal.

Every route is a real directory containing `index.html`; direct links work on GitHub Pages without a client router or redirect fallback. All navigation is ordinary browser navigation, preserving Back/Forward behavior. Main navigation has four links. On phones, Call and Menu stay fixed at the bottom while scrolling; the menu opens above the bar. The bar respects device safe areas and reserves its measured height below the footer. Escape, an outside click or moving keyboard focus back into the page closes the menu without moving the scroll position. Desktop navigation remains in the header. Without JavaScript, navigation stays visible in normal flow.

## Editing and running

Edit `content/company.json`, `content/photos.json`, `scripts/build.py`, `styles.css` or `site.js`. Regenerate all pages with:

```sh
python scripts/build.py
python -m http.server 3000
```

The generator uses only Python's standard library. Commit the generated HTML with source changes; Pages serves these files directly. No runtime dependencies, fonts, analytics, forms or third-party scripts are loaded.

Themes and the picker have been removed. Older `?style=` links simply display the white site. There are no entrance animations; reduced-motion preferences disable the small hover transitions.

## Content and photography

Company information, team entries, contact details and all 14 official service links are retained from the latest verified preview. Enquiries stay on https://247protection.co.uk/contact-us/ and portal sign-in on https://protection.onuptick.com/login/ . Every page retains `noindex, nofollow` and the design-preview label.

The company logo and two identified team portraits come from the official company site. Equipment photography comes from Wikimedia Commons under the licenses listed in [assets/CREDITS.md](assets/CREDITS.md). Those photographs are explicitly labelled as representative equipment, not company installations. Image files are unchanged source thumbnails; the layout scales them proportionally without cropping. Photo credits link to their sources and licenses beside each image. Do not portray this imagery as evidence of company projects or replace licensing information with a generic stock-image credit.

## Before publishing

Check all 14 routes at phone, tablet and desktop widths, including direct links, Back/Forward, keyboard focus, mobile Menu, no-script navigation, contrast and overflow. Confirm Home's four shortcuts and phone/portal links are visible near the top. Complete Home → Maintenance → Fire alarm maintenance in two taps. Preserve the official service destinations and prevent requests to tracking or third-party assets.

## Home trust evidence

The Red Rose Awards 2026 Small Business winner is confirmed by the [organiser’s winners article](https://www.redroseawards.co.uk/news/general-news/revealed-the-red-rose-awards-2926-winners) and the company’s official award graphic. BAFE registration (303037), SSAIB certification and ADSA/FIA/LANPAC memberships use the company’s [published certifications](https://247protection.co.uk/about/certifications/) and official graphics. Memberships are labelled separately from certification; the preview does not imply broader approval or unverified schemes.
