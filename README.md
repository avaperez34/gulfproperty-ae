# GulfProperty.ae

A static search engine for **new developments and master communities across the six GCC countries** (UAE, Saudi Arabia, Qatar, Bahrain, Kuwait, Oman).

- Client-side search and filters (country, city, developer, property type, price band, off-plan / ready) over `data/projects.json`
- A page per project (`project.html?id=…`) with a link to its source
- Compare up to 4 projects (`compare.html`)
- Methodology and source list (`about.html`)

## Data
164 projects compiled 2026-12-04 from developer pages, government and government-owned developer pages, published reports and Wikipedia.
Only what each source states is recorded; missing prices and dates are shown as "Not published".

| Country | Projects |
|---|---|
| UAE | 79 |
| Saudi Arabia | 28 |
| Qatar | 16 |
| Bahrain | 17 |
| Kuwait | 7 |
| Oman | 17 |

Published starting price: 38 · Published handover date: 28

## Status
**Preview only.** Pages carry `<meta name="robots" content="noindex,follow">` while in preview; remove it at go-live.
Custom domain not configured: when ready, add a `CNAME` file containing `gulfproperty.ae`, set DNS at the registrar, and set the custom domain in Settings → Pages.
