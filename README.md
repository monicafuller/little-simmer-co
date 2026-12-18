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

The current Christmas jars use Mailchimp group `23951`: Cranberry Orange (`group[23951][1]`) and Spiced Cider (`group[23951][2]`).

If you add or rename a scent in Mailchimp, update its field name and label in `index.html` to match.

## Changing the collection

The live page shows only the current collection. Upcoming seasonal scent names are kept off the public site.

When a new season is ready to announce, replace the two scent entries in the `SCENTS` list in `index.html`, including names, descriptions, notes, ingredients, and Mailchimp group fields. Update the collection headings and announcement text at the same time.

## Custom domain

The `CNAME` file points GitHub Pages at `littlesimmerco.com`. Keep that file in the repository root.
