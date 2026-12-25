# EarthFixer

Static site: MVL Floor, a weekly tick list kept in the browser, a claim check, and a moderated "small fix" wall.

## Database
Table `earthfixer_actions` (Supabase). Visitors can only add `pending` rows and read `live` ones; 100 new rows a day at most.
Moderate: Supabase dashboard, Table Editor, `earthfixer_actions`, change `status` to `live` or `hidden`.

## Before launch
1. Set `newsletter` and `contact` in config.js.
2. Remove the `noindex` line in index.html when ready to be found.
3. Publish (GitHub Pages) and add the custom domain.
