# Musical Coordinates — Animated Voice-Leading Performance Studio

## Publish with GitHub Desktop (website-only update)

1. Download `Musical_Coordinates_Animated_Voice_Leading_Studio_GitHub_Update.zip` and choose **Extract All**.
2. Open GitHub Desktop and select **Bsteele76 / musical-coordinates**.
3. Select **Repository → Show in Explorer**.
4. Open the repository's `docs` folder.
5. Open the extracted ZIP's `docs` folder.
6. Copy these **three files** into your repository's `docs` folder, replacing the matching files:
   - `index.html`
   - `coordinate_bridge.html`
   - `planet.html`
7. Do not modify the `.git` directory or the repository's Lean/Python code.
8. GitHub Desktop should show **three modified files** (assuming no concurrent edits).
9. Enter this commit summary:
   `Add animated multi-voice phrase studio across musical coordinate views`
10. Select **Commit to main**, then **Push origin**.
11. Check https://github.com/Bsteele76/musical-coordinates/actions for green workflow results and Pages deployment.
12. Open https://bsteele76.github.io/musical-coordinates/coordinate_bridge.html#phrase-studio and press **Ctrl+F5** once if your browser cached an older page.

## Try the new studio

- Start with **Contrary motion** and click **Play**. The 3D globe, 12-location belt, torus grid, guitar fretboard, and pitch graph should follow the same two sounding voices.
- Switch to **Changing modal home**. Step from beat 2 to beat 3: the clock stays at collection 4, the selected home changes from Aeolian (6) to Ionian (1), and the lower voice stays A3.
- Select **Three independent voices**. Observe three different colored pitch trajectories.
- Select **Chromatic oceans**, then step to beat 3. The display should identify some notes as ocean coordinates in collection 4.
- Try **Tempo**, **Repeat**, and **Sound on**. Sound requires a user gesture and a browser with Web Audio.
- Open the full standalone globe to confirm the original planet controls still work.

## Scope and limitations

These are original educational sequences, not transcribed historical compositions. The 3D link, torus, fretboard, and 12-location belt share an explicitly selected collection, home marker, and sounding note-event data inside the **Connected Workbench**. The two separate externally hosted torus and fretboard prototypes remain linked, not directly synchronized. The animated lines interpolate visual positions between discrete note events; they do not imply an audible glissando.

This update adds no new Lean theorems or benchmark results and does not publish a new GitHub release tag. A green Actions run verifies the repository workflow and deployment; it does not replace a quick visual/audio check on the public website.
