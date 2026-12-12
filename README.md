# Conlee HVAC concept site

A sample website by Big Blue Web Services for a fictional Dallas–Fort Worth heating and air conditioning contractor. It has a residential path and a commercial path. Live at https://hvac.bigblueweb.com and kept out of search results.

Everything about the company is invented: prices, reviews, projects, people and the licence number are samples, and every phone number uses 555. A banner on every page says so.

## Build

Needs Python 3.12 or later and nothing else.

```
python3 build/build.py
```

This writes 41 pages and their assets to `site/`, then checks every internal link and image. `site/` is generated, so it is not committed.

To preview with working forms (needs PHP 8):

```
cd site && php -S 127.0.0.1:8099
```

## Layout

- `build/build.py` is the entry point. It renders each page and copies `src/` into `site/`.
- `build/kit.py` holds the page shell: head, header, navigation, footer and shared components.
- `build/p_company.py`, `build/p_res.py` and `build/p_com.py` hold the company, residential and commercial pages.
- `build/data.py` holds shared content such as prices, reviews, projects and service areas.
- `build/diagrams.py` draws the SVG diagrams: the house cutaway, rooftop unit, central plant, controls network and DFW map.
- `build/icons/` holds the Lucide icons the site uses.
- `build/photos.txt` lists each photo's Pexels ID, file name and width. `build/photos.py` downloads the originals and makes the WebP files in `src/assets/img/`; it needs Pillow and curl.
- `src/assets/` holds CSS, JavaScript, fonts, the logo files and the photos (WebP at full size and 800px).
- `src/server/` holds `.htaccess`, `robots.txt` and the form handler `forms/submit.php`.

CSS and JavaScript links carry a content hash, so browsers pick up changes after a redeploy.

## Deploy

Zip the contents of `site/`, including the hidden `.htaccess` files, and deploy the archive to the hvac.bigblueweb.com website on Hostinger. With the Hostinger CLI you can run `hostinger up site --domain hvac.bigblueweb.com --yes` instead. A deploy replaces everything in `public_html`.

## Search engines

Every page has a robots `noindex` meta tag, and `.htaccess` sends an `X-Robots-Tag: noindex` header with every response. `robots.txt` deliberately allows crawling, because a crawler has to fetch a page to see its noindex.

## Forms

Seven forms post to `forms/submit.php`. The handler validates the entries, rejects posts from other websites, has a honeypot field and a minimum fill time, and limits submissions per connection.

Delivery is off until a recipient is set. Until then the forms reply in demo mode and nothing is sent. To turn delivery on, do one of these:

- set the `CONLEE_FORM_TO` environment variable on the server, or
- create `conlee-forms.ini` one level above the web root, containing `to = "inbox@example.com"`.

## Credits

- Icons: Lucide, ISC License. The licence is in `build/icons/LICENSE.txt`.
- Photos: Pexels, under the Pexels licence.
- Fonts: Archivo and JetBrains Mono, under the SIL Open Font License.
