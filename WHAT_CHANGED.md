# Usability repair: visible per-moment frames and point label switching

- The prior frame controls were in a right-hand "Selected column" inspector; many users did not notice them. The new **Frame · change here** row under each moment has an explicit collection dropdown (1–12) and modal-home dropdown (1–7). The row supports 4:4, 9:4, and other declared frames, with an **Inherit** button.
- The point-name selector existed in the global settings panel; the new large, direct buttons are located immediately above the tablature. Options: numbers, twelve solfa/ocean names, Greek modal names for seven continent points (ocean names remain solfa), and the spreadsheet's short point codes.
- Point 4 is **Fa/Lydian**, point 3 is **Mi/Phrygian**, point 6.5 is **Li** (ocean), and point 7 is **Ti/Locrian**. The modal-home number after the colon is a separate independent setting.
- Reframing updates labels immediately; neither physical frets nor MIDI pitches change. Note-specific explicit frames still override column frames.
- Text exports now reflect newly selected label types. Editable JSON schema is unchanged.
- Updated both the standalone HTML editor and the self-contained embedded homepage editor to avoid out-of-sync interfaces.
