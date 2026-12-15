# Where in the World Is the Improvement Team?

A one-page CY2026 travel map for the improvement team. `index.html` is fully
self-contained (map, libraries and data are all inside it), so it works on
GitHub Pages, from a shared drive, or opened straight from a laptop.

## Update the data

1. Open `data/Improvement_Team_Travel_Template.xlsx` on your work computer.
2. **People** tab: name and home city (dropdown). **Trips** tab: person, VA site, first day.
3. Missing a city or site? Add it to the **Cities** or **Sites** tab. Lat/Lon and Icon can be left blank.
4. Upload the saved file to the Miles Map project and ask Claude to rebuild the map.
   The newest upload replaces the old data.

Claude runs:

```bash
python3 tools/build.py data/Travel_Data.xlsx index.html
```

The build stops and lists anything it can't place (unknown person, site, city, or a missing date).
People with no Home City still get a card and trip count, but no miles or map lines.

**Privacy:** the page is public, so it shows the optional *Display Name* from the People tab, or else the first name (plus a last initial when two people share a
first name). The filled workbook has full names and is **not** committed (see `.gitignore`); only the built
page and made-up sample data are in this repo.

## How the numbers work

| Stat | Rule |
|---|---|
| Trips | One row on the Trips tab = one trip. |
| Miles | Great-circle (straight-line flight) distance, home city to site, times 2. |
| Week streak | Most consecutive calendar weeks (Mon to Sun) in which the person started a trip. |
| Visits | One site on one start date, however many travelers went (the team counts once). |
| Unique sites | Distinct VA sites visited. Home cities are never counted as sites. |
| Most visited site | Site with the most visits in the current filter. Ties are all listed. |
| Repeat routes | Each repeat of the same home-to-site route bows a little further out so every trip shows. |

## Print to PDF

Click **Print to PDF**, choose **Save as PDF** as the destination in Chrome, and keep
**Background graphics** checked. Page 1 is the map, page 2 is the team and traveler stats, page 3 is the sites summary. The pages print
whatever filters are currently set.

## Create the GitHub repo (one time)

1. Go to <https://github.com/new>.
2. Name it (for example `miles-map`), choose **Public** or **Private**, and click **Create repository**.
   - A free GitHub account can only publish a Pages site from a **public** repo. Anyone with the link can see it.
   - A private repo with Pages needs GitHub Pro (or a Team/Enterprise plan).
3. Make sure Claude can reach it: connect GitHub at <https://claude.ai/connect-github> and install the
   Claude GitHub App on the new repo when asked.
4. In the Miles Map project, open **Project settings > Resources** and add the repo.
5. Tell Claude in the thread. Claude pushes these files and opens a pull request.
6. After the pull request is merged: in the repo, go to **Settings > Pages**, set
   **Source** to *Deploy from a branch*, pick `main` and `/ (root)`, and click **Save**.
   The link appears at the top of that page within a minute or two
   (`https://<your-username>.github.io/miles-map/`).

## Files

| Path | What it is |
|---|---|
| `index.html` | The dashboard (built file, the thing you share) |
| `data/Improvement_Team_Travel_Template.xlsx` | Blank template to fill in |
| `data/Sample_Travel_Data.xlsx` | Made-up sample data used for the preview |
| `data/Travel_Data.xlsx` | Your filled workbook. Kept out of git on purpose. |
| `tools/build.py` | Excel to `index.html` |
| `tools/page.html` | Page design (edit this, then rebuild) |
| `tools/make_template.py`, `tools/places.py` | Rebuild the template and its starter site list |
| `vendor/` | d3, topojson-client, us-atlas (ISC licensed) |
