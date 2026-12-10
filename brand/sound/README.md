# sound/

No audio files here yet. This directory holds the **decisions** about audio;
the cues themselves arrive once they have been judged at the OBS desk.

| File | What it is |
|---|---|
| `IDENTITY.md` | What the channel sounds like, and why. Reference, not a gate. |

## Why the identity document exists

The first sound pass generated eleven cues from a two-sentence brief — *metal,
fire and glass*, *the hammer strike is the signature* — and the takes were
rejected without anyone being able to say precisely why. That is the failure
mode a written target prevents: a candidate can be refused on a reason rather
than a shrug.

It names materials, forbidden sounds, where cues sit in the spectrum, the
pitch ladder, and the loudness law (loudness and length are inversely
proportional to how often a cue fires). The 450 ms strike timing is recorded
there too, so it does not get re-litigated.

## Why there are no files yet

The profile is expected to grow in practice rather than be settled on paper.
A cue cannot be judged in a browser tab; it is judged the fortieth time it
fires while you are talking over gameplay. `../OBS-SETUP.md` §7 builds the
bench that makes that possible — any cue on a keypress, over real gameplay,
at real stream volume.

## Tools

- `../tools/sfxfit.py` — times any candidate so its strike lands at 450 ms,
  trims to length, and sets level. Outputs WAV, never MP3: encoder delay
  shifts MP3 playback by ~26 ms depending on the decoder and undoes the
  alignment.
- `../tools/syncpreview.sh` — muxes a fitted cue onto its own animation so the
  pair can be watched together. Useful for a first pass; it does not replace
  the OBS bench.
