# Pat's Ninja Quest

A pixel-art Secret Ninja gift for Pat, from Efe and the Digital Ninjas.

The game opens at Digital Ninjas HQ, where Efe, John, Fee, Dulce, Lorenzo and Jeremy send Pat off on holiday. The other 23 ninjas hide along the route and cheer when she runs past. She checks the departures board and then runs through 11 stops: Tokyo, Nara, Hong Kong, Ha Long Bay, Seoul, Paris, the Swiss Alps, Rome and the Vatican, the Canadian Rockies, New York and a scuba dive. Along the way she collects iced coffee, shuttlecocks and good dogs. She lands back in Manila for a welcome-home party at the pool hall with the whole team, and the game ends with her mission report.

## Play

Open `index.html` in a browser. Tap the screen or press Space to jump. Tap again in the air to double jump. Underwater, each tap swims up. Tap to move the dialogue along.

It is a single HTML file with no build step. The pixel font loads from Google Fonts. Any static host works, for example GitHub Pages from the `main` branch.

## Change things

- The closing message is `MESSAGE` near the top of the `<script>`.
- The team's lines are in `INTRO` and `FINALE`.
- Everyone's look (hair, skin, outfit, glasses, beard) and their cheer line are in `PEOPLE`. The pixel portraits are drawn from those traits by `drawPortrait`, so there are no portrait image files.
- Which ninjas appear in which city is `CAMEOS`.
