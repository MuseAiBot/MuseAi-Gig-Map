![MuseAi Gig Map](https://capsule-render.vercel.app/api?type=waving&color=0:ff2d2d,100:ff7a18&height=180&section=header&text=MuseAi%20Gig%20Map&fontSize=48&fontColor=ffffff)

# MuseAi Gig Map

Rideshare Gig Map — South Florida night tracker for Lyft + Uber. Long trips $20 and up only. Home base: Boynton Beach, FL.

**Tonight: Wed Dec 2, 2026, after 11pm EST. #1: Downtown Miami 11th St, Club Space + E11EVEN.**

![Phone map - real OpenStreetMap with heat circles](images/phone-first.png)

![Desktop map - real OpenStreetMap with heat circles](images/desktop-first.png)

## The map

Open `index.html`. It is a real map, not a drawing. Real OpenStreetMap tiles, real streets, I-95, Everglades, Atlantic Ocean, city labels, with the 12 ranked heat circles on top.

- First circle paints in about 0.2 seconds. A drawn street map underneath covers the wait while tiles load, so the map is never a blank box.
- Tap a circle for rank, reason, peak window, closing time, long-trip $20+ yes/no, and Google Maps / Waze links.
- Buttons: **11 PM / Midnight / 2 AM**, **Busiest / Long-Trip $20+**. Time and lens combine, they do not reset each other.

## Tonight's ranked zones

| Rank | Spot | Heat | Peak | Long trip $20+ |
|---|---|---|---|---|
| 1 | Downtown Miami 11th St — Club Space + E11EVEN | 5 | 11pm–4am+ | Yes |
| 2 | LIV Nightclub, Fontainebleau, Miami Beach | 5 | 11:30pm–4am | Yes |
| 3 | Factory Town, Miami | 4 | 10pm–3am | Yes |
| 4 | Faena Beach, Miami Beach | 4 | 11pm–midnight | Yes |
| 5 | Wynwood, Miami | 3 | 11pm–2am | No |
| 6 | FLL Airport | 3 | 11pm–1am | Yes |
| 7 | South Beach Ocean Dr / Collins | 3 | 11pm–3am | No |
| 8 | MIA Airport | 2 | 9–11pm, thin after | Yes |
| 9 | Watsco Center, Coral Gables | 2 | 11:15–11:45pm | No |
| 10 | Clematis Street, West Palm Beach | 2 | 11pm–2am | No |
| 11 | Atlantic Ave, Delray Beach | 2 | 11pm–1am | No |
| 12 | Las Olas Blvd, Fort Lauderdale | 2 | 11pm–1am | No |

Dead after 11pm: PBI Airport, Mizner Park Boca, Boca Parade route, Hollywood Boardwalk, Brickell.

Weather tonight: warm, humid, dry. Feels 82–85°F all night, humidity 82–87%, wind E 8–9 mph, rain 5–10%.

## No live surge

There is no live Lyft/Uber surge feed. Heat 1–5 is a proxy from verified ticketed events, set times, flight banks, and closing times, not a surge reading.

## Use it

Open `index.html` in any browser. No backend, no sign-in, no booking. Static HTML only.

Built by Muse AI for Git-FED. Repo: MuseAiBot/MuseAi-Gig-Map. Import or fork it to your own account to keep your copy.

![Muse AI](https://capsule-render.vercel.app/api?type=waving&color=0:7c3aed,100:ff2d2d&height=120&section=footer&text=Muse%20AI&fontSize=28&fontColor=ffffff)
