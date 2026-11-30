# Static interface critique

This reduced workflow preserves the design-review portion of Impeccable critique without its engine, detector, overlay, persistence helper, Hook, Live Mode, installer, or downloaded scripts.

## Inspect

1. Resolve one concrete target file, component, page, or URL.
2. Read the relevant source. If an already-available browser or screenshot tool can render the target without installing software, starting Live Mode, or injecting scripts, inspect it at desktop and narrow widths.
3. Establish the surface mode: Persuade, Operate, Read, or Experience.
4. Read `critique-rubric.md` when full heuristic scoring or persona selection is needed.

## Assess

Evaluate design specificity, hierarchy, composition, typography, color, accessibility, states, copy, discoverability, error recovery, cognitive load, and responsive behavior. Walk the primary task with two or three relevant personas. Base every finding on a visible element, interaction, or source location.

Score each applicable Nielsen heuristic from 0 to 4. Mark a heuristic `n/a` only when it genuinely cannot apply, and use an applicable maximum of four times the number scored.

Interpret the normalized score as: 90% or more Excellent, 70–89% Good, 50–69% Acceptable, 30–49% Poor, and below 30% Critical. Tag issues P0 when they block task completion, P1 when they cause major difficulty, P2 when a workaround exists, and P3 when they are polish only.

## Report

Return:

1. Method and target
2. Design Health Score table
3. Design specificity verdict
4. What works
5. Three to five priority issues tagged P0–P3
6. Persona red flags
7. Concrete recommended changes

For every issue state what is wrong, why it affects users, and the smallest useful fix. Say when visual inspection was unavailable. Do not claim deterministic scan results or overlays in this edition.
