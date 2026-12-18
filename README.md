# Little Simmer Co.

Website for Little Simmer Co., small-batch simmer pot mixes in 16 oz mason jars.

This is a single static page: `index.html`. There is nothing to build or install.

## Hosting (GitHub Pages)

1. In this repository on GitHub, open **Settings**, then **Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Choose branch **main** and folder **/ (root)**, then save.
4. After a minute the site is live at `https://monicafuller.github.io/little-simmer-co/`.

## Mailchimp signup

The preorder form posts straight to your Mailchimp audience (the address is `MAILCHIMP_ACTION` near the bottom of `index.html`). It sends first name, last name, email and the jar choices. Mailchimp's hidden spam-protection field is included, so leave it in.

Each scent has a Mailchimp group field (`mc` in the `SEASONS` list, like `group[23951][1]`):

| Season | Group ID | Options |
|---|---|---|
| Christmas | 23951 | Cranberry Orange (1), Spiced Cider (2) |
| Fall | 23952 | Pumpkin Spice (4), Orchard Pear (8) |
| Spring | 23953 | Lemon Lavender (16), Rose Citrus (32) |
| Summer | 23954 | Peach Ginger (64), Berry Mint (128) |

If you add or rename a scent in Mailchimp, update its `mc` value and name in `index.html` to match.

## Changing seasons

All four seasons (Christmas, Fall, Spring, Summer) are already set up in `index.html`, two scents each, in the `SEASONS` list near the bottom.

- To switch the whole site (headline, announcement bar, scents, form options, seasons strip), change `CURRENT_SEASON` to `"christmas"`, `"fall"`, `"spring"` or `"summer"`.
- To preview a season without switching, add `?season=fall` (or `spring`, `summer`) to the end of the address. Anyone who knows that trick can also see it, so don't put unannounced scents here if that matters.
- To edit a scent's ingredients, description or scent notes, change its entry in `SEASONS`.

## Custom domain

When you buy a domain (for example littlesimmerco.com), add it under **Settings, Pages, Custom domain** and follow GitHub's DNS instructions.
