## Status: RETIRED — Dec 3, 2026

Git-FED retired the rideshare gig map on Dec 3, 2026. The Muse Space (`rideshare-gig-map`) and the local HTML file were deleted after this final update. This repo is the frozen archive of the last map: **Thu Dec 3, 2026, after 11pm EST — #1 Downtown Miami 11th St**. The map is no longer updated.

The same information continues as text in the nightly Lyft drive briefing and the after-11pm Lyft busy scan.

Live copies frozen at Dec 3: GitLab Pages https://museai-gig-map-92cc0f.gitlab.io/ and Cloudflare Pages https://museai-gig-map.pages.dev (both still serve the Dec 3 map unless removed).

![MuseAi Gig Map](https://capsule-render.vercel.app/api?type=waving&color=0:ff2d2d,100:ff7a18&height=180&section=header&text=MuseAi%20Gig%20Map&fontSize=48&fontColor=ffffff)

# MuseAi Gig Map
> Rideshare Gig Map - South Florida night tracker for Lyft + Uber, long trips $20+. #1 Downtown Miami 11th St, Club Space + E11EVEN. Live map with 12 ranked zones, dead zones, 11pm / midnight / 2am + Long-Trip lens.

![Muse AI](https://img.shields.io/badge/Muse%20AI-7c5cfc?style=for-the-badge)
![museai](https://img.shields.io/badge/museai-7c5cfc?style=flat-square)
![FedPromptly](https://img.shields.io/badge/FedPromptly-fedpromptly.com-ff7a59?style=flat-square)

Rideshare Gig Map — South Florida night tracker for Lyft + Uber. Long trips $20 and up only. Home base: Boynton Beach, FL.

**Tonight: Thu Dec 3, 2026, after 11pm EST. PEAK night, Art Basel VIP preview day 2 plus Usher and Chris Brown at Hard Rock Stadium, about 65,000 people. #1: Downtown Miami 11th St, Club Space Paradise with Jamie Jones, $30, peak 2-5 AM, runs to Friday 8 PM.**

![Phone map - real OpenStreetMap with heat circles](images/phone-first.png)

![Desktop map - real OpenStreetMap with heat circles](images/desktop-first.png)

## The map

Open `index.html`. It is a real map, not a drawing. Real OpenStreetMap tiles, real streets, I-95, Everglades, Atlantic Ocean, city labels, with the 12 ranked heat circles on top.

- Tap a circle for rank, reason, peak window, closing time, long-trip $20+ yes/no, and Google Maps / Waze links.
- Buttons: **11 PM / Midnight / 2 AM**, **Busiest / Long-Trip $20+**. Time and lens combine, they do not reset each other.

## Tonight's ranked zones

| Rank | Spot | Heat | Peak | Long trip $20+ |
|---|---|---|---|---|
| 1 | Downtown Miami 11th St — Club Space Paradise + E11EVEN T.I. + Ground + Floyd | 5 | 2-5 AM | Yes |
| 2 | Hard Rock Stadium — Usher and Chris Brown, 65,000, egress 11 PM-midnight only | 5 | 11 PM-midnight | Yes |
| 3 | LIV Nightclub, Fontainebleau — Prospa, $90 | 5 | 1-4 AM | Yes |
| 4 | Factory Town, Miami — Diplo b2b BLOND:ISH, five stages, $70 | 4 | 10 PM-6 AM | Yes |
| 5 | Wynwood, Miami — Sable WhoMadeWho, $83 | 3 | 11 PM-2 AM | No |
| 6 | South Beach — Queen Volkoder, $30 | 3 | 11:30 PM-3 AM | No |
| 7 | MIA Airport — 21 arrivals 11 PM-3 AM | 3 | 11:15 PM-1 AM | Yes |
| 8 | FLL Airport — 14 arrivals 11-11:58 PM, dead after 1 AM | 3 | 11-11:58 PM | Yes |
| 9 | Clematis Street, West Palm Beach — tree lighting ended 10 PM, bar spillover | 2 | 11 PM-1 AM | No |
| 10 | ZeyZey / Little River — Rochelle Jordan, $41, Francis Mercier, $65 | 2 | 11 PM-1 AM | No |
| 11 | Las Olas Blvd, Fort Lauderdale — American Social DJ to 2 AM | 2 | 10 PM-midnight | No |
| 12 | Hialeah Park — III Points Latin Mafia, egress 11-11:30 PM only | 2 | 11-11:30 PM | No |

Dead after 11pm: PBI Airport (zero arrivals after 11 PM), Mizner Park Boca, Delray Atlantic Ave, Hollywood Boardwalk, Brickell, Faena Beach.

Weather tonight: warm, humid, breezy. Feels 83-87F all night, Miami Beach 80F feels 87F, gusts to 21 mph. Rain 2-4% at 11 PM, up to 19% by 4 AM in Boynton. East breeze 7-13 mph. Rip Current Statement for the beaches, no driving impact.

## No live surge

There is no live Lyft/Uber surge feed. Heat 1–5 is a proxy from verified ticketed events, set times, flight banks, and closing times, not a surge reading.

## Use it

Open `index.html` in any browser. No backend, no sign-in, no booking. Static HTML only. Updated daily.

Live page: https://museai-gig-map-92cc0f.gitlab.io/

Built by Muse AI for Git-FED. Repo: MuseAiBot/MuseAi-Gig-Map on GitHub, fedpromptly/MuseAi-Gig-Map on GitLab. Import or fork it to your own account to keep your copy.

![Muse AI](https://capsule-render.vercel.app/api?type=waving&color=0:7c3aed,100:ff2d2d&height=120&section=footer&text=Muse%20AI&fontSize=28&fontColor=ffffff)
