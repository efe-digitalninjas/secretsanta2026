# Pat's Ninja Quest

A pixel-art Secret Ninja gift for Pat, from Efe and the Digital Ninjas.

The game opens at Digital Ninjas HQ, where Efe, John, Fee, Dulce, Lorenzo and Jeremy send Pat off on holiday. The other 21 ninjas hide along the route and cheer when she runs past. She checks the departures board and then runs through 11 stops in one continuous run of about 70 seconds: Tokyo, Nara, Hong Kong, Ha Long Bay, Seoul, Paris, the Swiss Alps, Rome and the Vatican, the Canadian Rockies, New York and a scuba dive. Along the way she collects iced coffee, shuttlecocks and good dogs. She lands back in Manila for a welcome-home party at the pool hall with the whole team, and the game ends with her mission report.

## Play

Live: https://efe-digitalninjas.github.io/secretsanta2026/


Open `index.html` in a browser.

- Space, W or Up: jump (again in the air to double jump). Underwater, each press swims up.
- Hold D or Right to run (Pat stands still otherwise), A or Left to walk back. S or Down: drop fast.
- E or Shift: SMASH, which fires a shuttlecock. Shuttlecocks you collect refill it.
- On a phone: tap to jump, hold the arrow buttons to run, and use the SMASH button.

At the end of each country Pat reaches a famous landmark, poses for a photo and gets a little tune for that country. The photos fill an album in the final report.

Points: coffee 10, local treat 25, shuttlecock 15, teammate spotted 20, enemy stomped or smashed 50, friendly animal 100, country finished 100. Finishing faster adds a time bonus: 20 points for every second under 2:30. The best score and fastest time are kept in the browser, and the report has a Share score button. Dying restarts the current country.

Music and sound effects have separate buttons in the bottom right. The music is generated as it plays: a minute-long chord form in a different key for each country.

Anything with angry red eyebrows is a data villain: jump on it or smash it. Iced coffee, local treats and friendly animals (with a heart) are good. Teammates cheer from the back lane and never hurt.

It is a single HTML file with no build step. The pixel font loads from Google Fonts. Any static host works, for example GitHub Pages from the `main` branch.

## Change things

- The closing message is `MESSAGE` near the top of the `<script>`.
- The team's lines are in `INTRO` and `FINALE`.
- Everyone's look (hair, skin, outfit, glasses, beard) and their cheer line are in `PEOPLE`. The pixel portraits are drawn from those traits by `drawPortrait`, so there are no portrait image files.
- Which ninjas appear in which city is `CAMEOS`.
