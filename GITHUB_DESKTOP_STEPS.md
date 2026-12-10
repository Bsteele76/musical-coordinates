# GitHub Desktop — Website Spreadsheet Editor Update

1. Download `Musical_Coordinates_Spreadsheet_Tab_Editing_GitHub_Update.zip` and **Extract All**.
2. In GitHub Desktop, choose `musical-coordinates` → **Repository → Show in Explorer**.
3. Open `docs/` in the extracted package and `docs/` in the local repository.
4. Copy these **four files** from extracted `docs/` into repository `docs/` (replace matching files):
   - `index.html` (homepage embedded editor updated)
   - `notation_editor.html` (standalone editor updated)
   - `notation_editor_ui.js` (selection, clipboard, undo, range and bulk controls)
   - `notation_editor_bulk.js` (**new**, pure operations; essential dependency)
5. **Do not change `.git`.** Confirm GitHub Desktop shows 4 files changed/added.
6. Summary: `Add spreadsheet-style chord and tablature block editing`.
7. **Commit to main**, **Push origin**.
8. Watch https://github.com/Bsteele76/musical-coordinates/actions . When green, refresh https://bsteele76.github.io/musical-coordinates/notation_editor.html with **Ctrl+F5**.

## Quick live test

1. Click an existing fret cell and press Escape to leave its edit field.
2. Click **Select chord** → **Copy**.
3. Click an empty moment (press Escape if the direct fret input appears) → **Paste copied block**. The chord's fret positions should appear.
4. Click **Undo**, then **Redo**.
5. Select 8 under **Insert blank moments**, then click **+ Insert after selection**.
6. Switch to **Solfa** labels. Fret positions must remain unchanged.
7. Download **editable JSON** to preserve durations, frames, and chord text.

The standalone and embedded home versions were checked locally. The GitHub Actions check verifies deployment, but it is not a browser-interaction test in GitHub CI.
