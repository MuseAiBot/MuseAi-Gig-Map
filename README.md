![MuseAi Gig Map](https://capsule-render.vercel.app/api?type=waving&color=0:ff2d2d,100:ff7a18&height=180&section=header&text=MuseAi%20Gig%20Map&fontSize=48&fontColor=ffffff)

# MuseAi Gig Map

Rideshare Gig Map — South Florida night tracker for Lyft + Uber. Long trips $20 and up only. Home base: Boynton Beach, FL.

**Tonight: Wed Dec 2, 2026, after 11pm EST. #1: Downtown Miami 11th St, Club Space Beltools, $36, peak 2-5 AM, through Thursday afternoon. E11EVEN with Diplo.**

![Phone map - real OpenStreetMap with heat circles](images/phone-first.png)

![Desktop map - real OpenStreetMap with heat circles](images/desktop-first.png)

## The map

Open `index.html`. It is a real map, not a drawing. Real OpenStreetMap tiles, real streets, I-95, Everglades, Atlantic Ocean, city labels, with the 12 ranked heat circles on top.

- First circle paints in about 0.5 seconds with tiles blocked, about 2.4 seconds live. A drawn street map underneath covers the wait while tiles load, so the map is never a blank box.
- Tap a circle for rank, reason, peak window, closing time, long-trip $20+ yes/no, and Google Maps / Waze links.
- Buttons: **11 PM / Midnight / 2 AM**, **Busiest / Long-Trip $20+**. Time and lens combine, they do not reset each other.

## Tonight's ranked zones

| Rank | Spot | Heat | Peak | Long trip $20+ |
|---|---|---|---|---|
| 1 | Downtown Miami 11th St — Club Space Beltools + E11EVEN Diplo | 5 | 2-5 AM | Yes |
| 2 | LIV Nightclub, Fontainebleau, Miami Beach — John Summit | 5 | 1-4 AM | Yes |
| 3 | Factory Town, Miami — Factory Basel, five stages | 4 | 10 PM-6 AM, egress 3-6 AM | Yes |
| 4 | Faena Beach, Miami Beach — Major Lazer | 4 | 11 PM-midnight | Yes |
| 5 | Wynwood, Miami — Red Dot / Spectrum fairs, Mana Wynwood | 3 | 11 PM-2 AM | No |
| 6 | FLL Airport | 3 | 11-11:30 PM, bank 12:30-2 AM | Yes |
| 7 | South Beach Ocean Dr / Collins | 3 | 11 PM-3 AM | No |
| 8 | Little River Studios — Guy Gerber Rumors, $73 | 3 | 11 PM-3 AM | Yes |
| 9 | Watsco Center, Coral Gables | 2 | 11:15-11:45 PM | No |
| 10 | Clematis Street, West Palm Beach | 2 | 11 PM-2 AM | No |
| 11 | Atlantic Ave, Delray Beach | 2 | 11 PM-1 AM | No |
| 12 | Las Olas Blvd, Fort Lauderdale | 2 | 11 PM-1 AM | No |

Dead after 11pm: MIA Airport (quiet 11 PM-2:40 AM, do not stage), PBI Airport, Mizner Park Boca, Boca Parade route (roads closed until about 11 PM), Hollywood Boardwalk, Brickell.

ZeyZey Miami: SG Lewis 7 PM, $38, with LP Giobbi, noted in the Miami area, not ranked separately.

Weather tonight: warm and humid, 78F feels 83F, no rain, rain chance 2% after 10 PM.

## No live surge

There is no live Lyft/Uber surge feed. Heat 1–5 is a proxy from verified ticketed events, set times, flight banks, and closing times, not a surge reading.

## Use it

Open `index.html` in any browser. No backend, no sign-in, no booking. Static HTML only. Updated daily.

Built by Muse AI for Git-FED. Repo: MuseAiBot/MuseAi-Gig-Map. Import or fork it to your own account to keep your copy.

![Muse AI](https://capsule-render.vercel.app/api?type=waving&color=0:7c3aed,100:ff2d2d&height=120&section=footer&text=Muse%20AI&fontSize=28&fontColor=ffffff)
