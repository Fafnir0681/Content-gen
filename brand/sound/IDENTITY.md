# PlayForge Labs — Sound Identity

The audio equivalent of the colour palette and the type spec. It decides what
the channel sounds like **before** any cue gets made, so a candidate can be
held against a written target and rejected on a reason rather than a shrug.

**Not a gate.** The sound profile is expected to grow in practice, at the OBS
desk, with cues firing over real gameplay — not to be settled on paper first.
What follows is a reference to consult when a cue feels wrong and the reason
is not obvious, and a record of decisions already taken (the 450 ms strike, the
loudness law, the forbidden list) so they do not get re-litigated. Sections 1-6
are the useful part. Section 9 is a map, not a schedule.

Source-agnostic on purpose. It says what the sound *is*, not who makes it —
generated, licensed library, or recorded. If a source cannot hit the target,
that is a verdict on the source, not a reason to lower the target.

---

## 1. The core idea

> **Impact, then consequence. The forge supplies the attack. The lab supplies
> the tail.**

The brand is a Viking in a lab coat. The visuals solved that by putting both
halves in one object — an anvil inside a flask, a smith in white cotton. Sound
resolves it the same way, inside one gesture:

Something is **struck** (forge: physical, broadband, instant, un-tuned) and
something **rings** as a result (lab: tuned, filtered, slightly synthetic, as
though the strike energised a glass vessel rather than a bare anvil).

A raw anvil hit is the forge half on its own. That is what we had, and it is
half a brand.

### Why this rule and not "hammers, bigger and bigger"

Nine alerts that are one gesture at nine volumes read as one sound with a
broken volume knob. Splitting the gesture in two gives a second axis: vary
**which half dominates** rather than only how loud it is. A follow is almost
all attack. A tip is almost all resonance. Both are unmistakably the same
channel.

---

## 2. The palette

**In — the forge half (attack):** struck steel, struck stone, hammer on wood,
a bellows breath, ember crackle, the dull knock of tongs set down.

**In — the lab half (tail):** struck glass, a tuned metal bar, filtered
resonance, a bowl of liquid, a faint electrical hum settling, a flask
stoppered.

**Out — not in the palette, at any size, for any cue:**

| Forbidden | Why |
|---|---|
| Bell chimes, glockenspiel, marimba UI tones | The generic Twitch alert. Avoid above all else — it says "default settings." |
| Melody on any alert | A tune is unbearable by its twentieth play. Alerts are textures and intervals. Melody is reserved for the bumper, which plays once a stream. |
| Speech, vocal samples, shouts | Cannot be localised, cannot be unheard, dates instantly. |
| "Ka-ching", coin piles, cash registers | Makes money the subject. Reads as a donation farm. |
| Cartoon gags — boing, slide whistle, record scratch | A character, and characters wear out. |
| Riser sweeps on alerts | A riser promises something *about* to happen. An alert reports something that already did. |
| Reverb tails over 1.2 s | Smears across commentary and stacks into mud during a raid. |
| Cinematic sub-bass braams | Fatiguing, and they distort on phone speakers. |
| Anything resembling an OS or phone notification | Viewers reach for their own phone. The worst possible outcome for an alert. |

---

## 3. Where it sits in the spectrum

Gameplay and commentary own roughly **200 Hz – 4 kHz**. A cue living entirely
in that band gets masked, or steps on the voice. So every cue carries its
information in two windows either side of it:

- **Body — 100–250 Hz.** Gives presence at low volume. This is why a quiet cue
  still registers.
- **Air — 5–9 kHz.** Cuts through without being shrill.
- **Voice band — 1–3 kHz: a shallow dip.** Deliberately carved so speech stays
  intelligible underneath. Non-negotiable; it is the difference between a cue
  that fires over talking and one that interrupts it.

**Nothing essential above 12 kHz** — stream encoding at low bitrate throws it
away. **Nothing essential below 60 Hz** — most of the audience is on laptop
speakers, phone speakers, or one earbud, and will never hear it.

**Mono-compatible, always.** Cues are centred. Any stereo width lives in the
tail, never in the transient: a transient split across channels collapses to a
lisp in mono.

---

## 4. The pitch ladder

Every resonant tail is tuned to one root so cues never clash with each other
or with background music. Root is **D**, low and un-cheerful, degrees drawn
from D / F / A / C.

Importance climbs the ladder. This, not volume, is the main reason a raid feels
bigger than a follow.

| Degree | Hz (approx) | Carries |
|---|---|---|
| D2 | 73 | raid only — the sole cue with real low end |
| D3 | 147 | raid body |
| A3 | 220 | raid swell |
| D4 | 294 | follow, resub first strike |
| F4 | 349 | sub, resub second strike, giftsub, ytmember, kicksub |
| A4 | 440 | bits |
| C5 | 523 | tip — highest, warmest, glass-led |

---

## 5. The loudness law

> **Loudness and length are inversely proportional to how often the cue fires.**

This is the anti-annoyance rule, and the direct answer to whether a cue will
wear on an audience. A follow can fire forty times in a stream, so it gets the
shortest length and the quietest level. A raid fires once, brings new people,
and earns the full budget.

Levels are set in **LUFS short-term, not peak.** Peak-matched cues of differing
density sound wildly unequal — a dense cue and a sparse cue at the same peak
differ by 6 dB or more perceptually. Peak alignment is exactly why the first
batch felt inconsistent take to take.

| Class | Relative level | Length |
|---|---|---|
| follow | −6 | ≤ 0.6 s |
| sub, ytmember, kicksub, resub, bits, tip, giftsub | −3 | ≤ 1.6 s |
| raid | 0 (reference) | ≤ 2.5 s |
| stinger | 0, but brief | ≤ 1.6 s |
| bumper | −2, sits under a voiceover | ≤ 4.0 s |
| scene beds | −27 LUFS integrated, never competes with a voice | loop |

No alert exceeds 2.5 s. Longer ones overlap and stack badly when three arrive
together.

---

## 6. Timing grammar

- **The strike lands at 450 ms** on every alert — the frame the animation
  flashes and the mascot lands the pose. `resub` strikes twice, at 450 ms and
  630 ms. Stinger at 800 ms. Bumper at about 900 ms.
- **Before the strike is anticipation, not silence.** 450 ms of nothing
  followed by a hit reads as a sync fault. Fill it with air — a breath of
  noise, a bellows intake — rising into the impact.
- **Attack ≤ 10 ms** on the forge half. Instant, or it is not an impact.
- **The tail decays to −40 dB inside the cue's length.** No cue is cut off
  mid-ring; an 80 ms fade closes it so it never ends on a click.

---

## 7. How a candidate gets judged

In this order. A take that fails an earlier test is rejected without
considering the later ones.

1. **At stream volume, over gameplay.** Never in isolation. Cues that sing
   solo routinely vanish under game audio.
2. **Against its own visual, playing together.** The strike either lands on the
   flash or it does not.
3. **Mono, through one phone speaker.** The honest listening condition.
4. **Twenty times in a row.** If it has a *character*, this is where the
   character becomes a problem. Textures survive it; gimmicks do not.
5. **Three at once.** Raid, sub and follow fired together — the real worst
   case. They must still be distinguishable.

---

## 8. Scene beds are a different class

The screens — Starting Soon, Be Right Back, Ending — are not cues and do not
follow the rules above. A cue is a strike. A bed is a **room**.

The identity for a bed is the forge *space*, not the forge impact: low room
tone, ember crackle, a slow bellows pulse, an occasional far-off metal tap,
nothing on a grid. This is the one place the lab half may bubble audibly,
because there is no gameplay to stay out of the way of.

No melody, no perceptible loop point, and quiet enough — around −27 LUFS — that
talking over it needs no adjustment. A bed is noticed only when it stops.

---

## 9. What the work actually is

The eleven cues were never the whole job. Written out, so it can be scheduled
rather than discovered:

1. **This document.** Done.
2. **Eleven event cues** — nine alerts, stinger, bumper.
3. **Three scene beds** — Starting Soon, Be Right Back, Ending. Loops.
4. **A mix pass** — LUFS-match the whole set, verify the voice-band dip, check
   in mono, check three-at-once.
5. **A source decision**, taken against sections 1–6 rather than by preference:
   generated, licensed library, or recorded.

Stage 5 is a real fork and is cheaper to settle before stage 2 than after.
