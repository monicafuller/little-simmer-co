# Little Simmer Co.

Website for Little Simmer Co., small-batch simmer pot mixes in clear-front pouches.

This is a single static page: `index.html`. There is nothing to build or install.

## Brand files

Logo files live in `brand/`:

- `logo-primary-light` and `logo-primary-dark` (stacked)
- `logo-horizontal-light` and `logo-horizontal-dark`
- `logo-icon-light` and `logo-icon-dark`

Each mark is provided as SVG and transparent PNG. Use the light files on pale backgrounds and the dark files on deep backgrounds.

The favicon and social preview image are based on the same monogram.

## Viewing the redesign before it goes live

**littlesimmerco.com** still shows the old site until you merge the redesign pull request into `main`. GitHub Pages only deploys `main` today.

Ways to preview the new site:

1. **Publish card in this chat** — If a preview was offered here, choose **Publish** on that card (private is fine: only you see it when signed in). Then open the link it gives you. Add season previews to the address bar, for example `?preview=spring` or `?preview=summer`.
2. **GitHub Pages on the review branch** — In the repo, **Settings** → **Pages**, set **Branch** to `cursor/little-simmer-redesign-1599` and folder **/ (root)**. After a minute or two, open `https://monicafuller.github.io/little-simmer-co/` (your custom domain still points at `main` until you switch it back). When you are done reviewing, set Pages back to **main**.
3. **On your computer** — Download or clone the `cursor/little-simmer-redesign-1599` branch, open a terminal in that folder, run `python3 -m http.server 8080`, then visit `http://localhost:8080/` in your browser.

## Hosting (GitHub Pages)

1. In this repository on GitHub, open **Settings**, then **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Choose branch **main** and folder **/ (root)**, then save.
4. The custom domain is `littlesimmerco.com` (see the `CNAME` file).

## Mailchimp signup

The preorder form posts straight to your Mailchimp audience (the address is `MAILCHIMP_ACTION` near the bottom of `index.html`). It sends first name, last name, email and scent choices. Mailchimp's hidden spam-protection field is included, so leave it in.

## Scent ingredients (your cheat sheet)

Every scent’s **in-the-pouch** ingredient list lives in `seasons/winter.js`, `fall.js`, `spring.js`, and `summer.js` (`items` on each scent). That is the only place to edit recipes.

After you change ingredients, names, or Mailchimp fields, refresh the reference and labels:

```sh
python3 scripts/build_scent_guide.py
python3 scripts/build-labels.py
```

(`build-labels.py` also runs the scent guide so you can use that one command if you prefer.)

| What | Where |
| --- | --- |
| Printable table + packing list (browser) | **https://littlesimmerco.com/scents/** |
| Same info as Markdown in the repo | `scents/INGREDIENTS.md` |
| Machine-readable export | `scents/guide.json` |
| Copacker / packing (per season) | `fulfillment/season-winter.md` (etc.) and `fulfillment/copacker-all-scents.csv` |

The **scent notes** on the website (`notes` in each season file) are for marketing copy on the cards; **items** are what you actually layer in the pouch and print on labels.

When you rotate seasons, `./start-season.sh` refreshes the scent guide and points you at the matching **`fulfillment/season-<season>.md`** handoff. See `fulfillment/README.md` for the full checklist.

## Pouch labels

Printable back-panel labels for each scent live in `labels/`. See `labels/README.md`. Regenerate after ingredient changes:

```sh
python3 scripts/build-labels.py
```

Each scent in the current season file has a Mailchimp field, such as `group[23951][1]`. The correct group fields for Winter, Fall, Spring, and Summer are already set in each file under `seasons/`. If you add or rename a scent in Mailchimp, update that field and the scent name in the matching season file, then start the season again.

## Starting a season

The live page reads one file: `season.js`. That file holds the current season’s announcement, headings, colors, two scents, and Mailchimp scent choices.

Ready season packs live in `seasons/`:

- `winter.js`
- `fall.js`
- `spring.js`
- `summer.js`

To start a season:

```sh
./start-season.sh spring
```

That copies the chosen pack over `season.js` and refreshes `og-image.png` to match. Open the site, check the colors and scent details, then commit `season.js` and `og-image.png` when you are ready to publish.

### Preview a season before you publish

Add `?preview=spring` (or `winter`, `fall`, `summer`) to the site address. That loads the season pack in your browser without changing `season.js`. The live homepage still shows only the current season in `season.js`.

### What updates automatically

When you start a season or use `?preview=`, the page updates:

- Announcement bar, hero, collection headings, and signup copy
- Season colors, scent cards, and hero color panels
- Mailchimp scent checkboxes and group fields for that season
- Meta description tags in the browser

### What you still do when publishing

- Run `./start-season.sh` for the season you want live
- Review the site in the browser
- Commit and push `season.js` and `og-image.png` together
- Merge to `main` only when you are ready for the live site to change

The logo, favicon, Mailchimp audience URL, spam field, CNAME, Instagram link, and contact email do not need to change when you switch seasons unless something about the business changes.

You can also ask for a season to be started and reviewed. The other season packs stay in the repository so the next season can be started quickly. Anyone who opens those files can read the upcoming scent names, so start a season only when you are ready for those names to be public.

To change a scent’s ingredients, description, notes, or colors, edit that season’s file in `seasons/`, then run `./start-season.sh` for the same season again.

## Custom domain

The `CNAME` file points GitHub Pages at `littlesimmerco.com`. Keep that file in the repository root.