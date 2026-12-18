# Little Simmer Co.

Website for Little Simmer Co., small-batch simmer pot mixes in 16 oz mason jars.

This is a single static page: `index.html`. There is nothing to build or install.

## Hosting (GitHub Pages)

1. In this repository on GitHub, open **Settings**, then **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Choose branch **main** and folder **/ (root)**, then save.
4. After a minute the site is live at `https://monicafuller.github.io/little-simmer-co/`.

## Connecting Mailchimp

The preorder form is ready for Mailchimp but not connected yet.

1. In Mailchimp, create an **Embedded form** for your audience and copy its code.
2. Find the `action="https://...list-manage.com/subscribe/post?u=...&id=..."` URL in that code.
3. Paste that URL into `MAILCHIMP_ACTION` near the bottom of `index.html`.
4. The form already uses Mailchimp's standard `FNAME` and `EMAIL` field names.

## Changing seasons

All four seasons (Christmas, Fall, Spring, Summer) are already set up in `index.html`, two scents each, in the `SEASONS` list near the bottom.

- To switch the whole site (headline, announcement bar, scents, form options, seasons strip), change `CURRENT_SEASON` to `"christmas"`, `"fall"`, `"spring"` or `"summer"`.
- To preview a season without switching, add `?season=fall` (or `spring`, `summer`) to the end of the address. Anyone who knows that trick can also see it, so don't put unannounced scents here if that matters.
- To edit a scent's ingredients, description or scent notes, change its entry in `SEASONS`.

## Custom domain

When you buy a domain (for example littlesimmerco.com), add it under **Settings, Pages, Custom domain** and follow GitHub's DNS instructions.
