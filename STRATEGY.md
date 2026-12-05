# Strategy — Draft, 2:47 a.m.

An original English poem about the last message never sent, written as a small, mundane draft about a fern left on a windowsill.
The unsent message matters precisely because it says almost nothing.

## Why this angle

Most unsent-message poems reach for a grand confession. This entry does the opposite: the draft is trivial on the surface — a plant watered on Tuesdays from a chipped blue mug —
so the weight has to live in the hesitation, not the content.
The twist lands in one turn: the speaker does not fear rejection, but kindness. "because if I sent it, you'd answer kindly, / and kind would be the end of it."
A kind reply would close the door gently and finally, so the draft stays unsent to keep the possibility, however thin, alive.

## How it meets the judge criteria

- **Feeling carried, not explained:** the emotion is staged, not stated — a screen dimming twice, a thumb waking it, a name waiting at the top of the chat.
  The poem never says "I miss you."
- **Vivid, precise imagery:** "a small dusk" for the dimming screen; a name "patient as a held door"; a thumb "lit from underneath / like something holding its breath"; a fern "listening for a key in the door."
- **Rhythm and language:** free verse with deliberate line breaks that mimic typing, pausing, and hovering. The repeated "beside" ("beside the grocery list, / beside 'call the landlord'") drops the draft into ordinary life, which is exactly the ache.
- **Originality:** the fern-and-mug angle avoids the familiar "I still love you" draft. Specifics — Tuesdays, tea tasting like pennies — make the scene singular rather than generic.

## Form and limits

Plain UTF-8 text, 680 characters against the scorer gate of 1–1000 characters, leaving comfortable headroom.
Title included as the first line, followed by the poem body.

## Implementation and validation

`main.py` is pure Python stdlib with no dependencies; it writes the fixed poem text to `/output/entry.txt`.
The output is fully deterministic: two consecutive runs produce byte-identical files,
verified by SHA-256 `be58c60ff3e8af1c3af84387f4e3fb77bc3dc5ace7a4b3d080c0175c8dd03376`.
