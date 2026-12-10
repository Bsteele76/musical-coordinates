# Update: Direct per-column frames and point labels

1. Download the ZIP and choose **Extract All**.
2. In GitHub Desktop choose **Repository → Show in Explorer**.
3. Copy everything inside the extracted `docs` folder into your repository's `docs` folder, preserving subfolders and replacing matching files. Do not touch `.git`.
4. Commit summary: **Make notation frames and solfa point labels directly editable**.
5. Click **Commit to main**, then **Push origin**.
6. After GitHub Actions Pages deployment is green, press **Ctrl+F5** on your website.
7. Open **Editable Coordinate Notation Workbench**. Above the tab click **Solfa (8/Fa)** or **Mode names (8/Lydian)**. In the **Frame · change here** row under each moment, directly select collection and home; the cell labels should update instantly. Click **↶ Inherit section/global** to clear that moment's override.

The editor works both as the embedded copy in `docs/index.html` and as the standalone `docs/notation_editor.html`. The source of both was synchronized in the ZIP.

No Lean theorem or research data changed. The chord-code grammar is still preserved literally, not automatically interpreted.
