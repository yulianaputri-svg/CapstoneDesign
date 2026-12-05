# Changelog

## 0.6.1 (5 December 2026): polish after a full visual walkthrough
- Every page was run end to end in a browser and checked from screenshots.
- Sidebar navigation left-aligned; section labels no longer overlap the buttons.
- Smart insights: variable names shown in bold (raw "**" markers removed); "p (Holm) = < .001" corrected to "p (Holm) < .001".
- Result and reliability tiles: notes such as "2 excluded" or "large" no longer carry a misleading up-arrow.
- APA line and results paragraph wrap instead of being cut off; download buttons sit in one left-aligned row.
- Performance targets shown in words ("load and quality ≤ 15 s") instead of a raw dictionary.

## 0.6.0 (30 November 2026): interface redesign
- Restrained, professional visual language: flat surfaces with 1 px borders, one accent colour, no gradients, glows or emoji;
  quieter typography (600-650 weights), neutral greys, 8-10 px radius.
- Start page: plain headline on the page instead of a coloured banner; feature row as one bordered panel.
- Icons in buttons, toasts and expanders use the Material icon set; status is shown by labelled pills ("Met", "Not met").
- New visual system: system font stack (Segoe UI Variable / Inter / SF), cards, metric tiles, tabs and buttons with consistent spacing and radius.
- Sidebar navigation with icons, a done-mark per step and a progress stepper; step headers with eyebrow, title and subtitle.
- Redesigned start page: hero, four feature tiles, file-options panel and data preview.
- Page title and an "About" menu entry; deploy button and footer hidden; error details hidden from end users (`showErrorDetails = "none"`).
- Chip text changed to "Verified statistics" (accuracy is verified against an independent exact reference, see `verification/`).

## 0.5.1: fixes from verification
- Typo detection uses optimal-string-alignment (Damerau) distance, so transposed letters are caught (TC-04 10/10).
- Welch t and Welch ANOVA keep the exact degrees of freedom (`extra["df_exact"]`).
- "Sunset" theme accent darkened to #C2410C (contrast 5.18:1, WCAG AA).

## 0.5.0
- Six languages, five colour themes, reliability and validity, smart insights, sample-size planner, PDF report.
