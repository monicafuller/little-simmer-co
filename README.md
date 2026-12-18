# Little Simmer Co.

Website for Little Simmer Co., small-batch simmer pot mixes in 16 oz mason jars.

This is a single static page: `index.html`. There is nothing to build or install.

## Brand files

Logo files live in `brand/`:

- `logo-primary-light` and `logo-primary-dark` (stacked)
- `logo-horizontal-light` and `logo-horizontal-dark`
- `logo-icon-light` and `logo-icon-dark`

Each mark is provided as SVG and transparent PNG. Use the light files on pale backgrounds and the dark files on deep backgrounds.

The favicon and social preview image are based on the same monogram.

## Hosting (GitHub Pages)

1. In this repository on GitHub, open **Settings**, then **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Choose branch **main** and folder **/ (root)**, then save.
4. The custom domain is `littlesimmerco.com` (see the `CNAME` file).

## Mailchimp signup

The preorder form posts straight to your Mailchimp audience (the address is `MAILCHIMP_ACTION` near the bottom of `index.html`). It sends first name, last name, email and the jar choices. Mailchimp's hidden spam-protection field is included, so leave it in.

Each scent in the current season file has a Mailchimp field, such as `group[23951][1]`. If you add or rename a scent in Mailchimp, update that field and the scent name in the matching file under `seasons/`, then start the season again.

## Starting a season

The live page reads one file: `season.js`. That file holds the current season’s announcement, headings, colors, and two scents.

Ready season packs live in `seasons/`:

- `christmas.js`
- `fall.js`
- `spring.js`
- `summer.js`

To start a season:

```sh
./start-season.sh fall
```

That copies the chosen pack over `season.js`. Open the site, check the colors and scent details, then commit `season.js` when you are ready to publish.

You can also ask for a season to be started and reviewed. The homepage only shows the current season. The other packs stay in the repository so the next season can be started quickly. Anyone who opens those files can read the upcoming scent names, so start a season only when you are ready for those names to be public.

To change a scent’s ingredients, description, notes, or colors, edit that season’s file in `seasons/`, then run `./start-season.sh` for the same season again.

## Custom domain

The `CNAME` file points GitHub Pages at `littlesimmerco.com`. Keep that file in the repository root.
