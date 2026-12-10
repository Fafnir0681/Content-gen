# OBS Studio — build the PlayForge Labs rig

Sixty-one assets exist and none of them have ever been in OBS. This is the
build order, with exact coordinates, so the rig goes up once and correctly
instead of being nudged into place by eye.

It is also the test bench for sound. A cue cannot be judged in a browser tab —
it gets judged the fortieth time it fires while you are mid-sentence over
gameplay. Section 7 builds the rig that lets you fire any cue on a keypress.

Canvas throughout: **1920 × 1080**. Every coordinate below is the source's
top-left corner on that canvas, entered in **Edit → Transform (Ctrl+E)**, not
dragged.

---

## 0. Before OBS opens

Get the `brand/` folder onto the streaming PC and **put it somewhere
permanent**. OBS stores absolute paths to every file; move the folder later
and every source goes red at once.

Suggested: `C:\PlayForgeLabs\brand\`

Throughout this document `<BRAND>` means that folder.

---

## 1. Profile vs Scene Collection — learn this first

OBS keeps two separate things, and confusing them is the most common beginner
mistake:

| | Holds | Menu |
|---|---|---|
| **Profile** | Encoder, bitrate, resolution, stream keys, hotkeys | Profile menu |
| **Scene Collection** | Every scene and source you build | Scene Collection menu |

They are independent. You can stream the same scenes to a different platform
by swapping the profile, and you can rebuild your whole look without touching
your encoder settings.

Create both now, named `PlayForge Labs`:
- **Profile → New** → `PlayForge Labs`
- **Scene Collection → New** → `PlayForge Labs`

Export the scene collection after every session that changes it. That export
is your backup; there is no other one.

---

## 2. Settings (Profile)

**Video**
- Base (Canvas) Resolution: `1920x1080`
- Output (Scaled) Resolution: `1920x1080`
- Downscale Filter: Lanczos
- FPS: `60` if the GPU allows it, otherwise `30`. Pick one and leave it — the
  stinger and the alert animations were rendered to look right at either, but
  changing it mid-setup makes every timing judgement suspect.

**Audio**
- Sample Rate: `48 kHz` — matches every cue file. A mismatch here forces OBS
  to resample and smears transients, which is exactly the 450 ms strike.
- Channels: Stereo

**Output** → Advanced
- Encoder: hardware (NVENC / AMD / QuickSync) if present, `x264` otherwise
- Rate Control: CBR
- Bitrate: 6000 Kbps is the safe all-platform figure. Keyframe interval `2`.

---

## 3. Scene list

Build them in this order. Names are numbered so they sort correctly and so a
hotkey list reads sensibly.

```
00 — Shared        (nested; never switched to directly)
01 — Starting Soon
02 — Gameplay
03 — Just Chatting
04 — BRB
05 — Technical
06 — Ending
99 — Cue Test      (sound bench, section 7)
```

**Remember:** in the Sources list, **top = front.** The list is drawn back to
front from the bottom up. Every source table below is written in list order,
so enter them top-first.

---

## 4. `00 — Shared` — the nested scene

This is the OBS technique worth learning before any other. Furniture that
appears on several scenes lives **here once**, and the other scenes include
this scene as a single source. Change the chatbox position once and every
scene follows.

| Source | Type | File | Position | Size |
|---|---|---|---|---|
| `Alerts` | Browser | alert widget URL | 500, 90 | 920 × 420 |
| `Now Playing` | Image | `<BRAND>/overlay/now-playing.png` | 1420, 40 | 460 × 104 |
| `Recent Events` | Image | `<BRAND>/overlay/recent-events.png` | 1420, 164 | 460 × 172 |
| `Chat Frame` | Image | `<BRAND>/overlay/chatbox.png` | 1480, 364 | 400 × 660 |
| `Nameplate` | Image | `<BRAND>/overlay/nameplate.png` | 40, 928 | 640 × 112 |
| `Socials` | Image | `<BRAND>/overlay/socials-strip.png` | 720, 964 | 760 × 92 |

The right-hand column is right-edge aligned at x=1880, giving a 40 px margin.
Nameplate ends at x=680 and Socials begins at 720, so they never collide.

**Chat widget:** `chatbox.png` is a *frame only*. The live chat goes in as a
separate Browser source **behind** it (lower in the list), inset ~16 px:
position `1496, 380`, size `368 × 628`.

---

## 5. The scenes

### `02 — Gameplay`

| Source | Type | File / Setting | Position | Size |
|---|---|---|---|---|
| `Shared` | Scene | `00 — Shared` | 0, 0 | 1920 × 1080 |
| `Goal Fill` | Image | `<BRAND>/overlay/goalbar-fill.png` | 40, 40 | 560 × 84 |
| `Goal Frame` | Image | `<BRAND>/overlay/goalbar-frame.png` | 40, 40 | 560 × 84 |
| `Frame` | Image | `<BRAND>/overlay/gameplay-frame.png` | 0, 0 | 1920 × 1080 |
| `Game` | Game Capture | — | 0, 0 | 1920 × 1080 |

The fill sits **above** the frame in the list but shares its exact footprint —
that is the masking convention from `overlay/README.md`. Crop the fill from
the left to `20 + round(520 × P/100)` px for P percent. Never scale it; the
rounded cap distorts.

`gameplay-frame.png` is a border with corner accents across the full canvas,
so the game capture simply fills the canvas behind it. No inner-rectangle
maths.

### `01 — Starting Soon`

| Source | Type | File | Position | Size |
|---|---|---|---|---|
| `Alerts` | Browser | alert widget URL | 500, 90 | 920 × 420 |
| `Countdown` | Browser / Image | timer widget, or `<BRAND>/overlay/timer-countdown.png` | 880, 820 | 560 × 190 |
| `Backdrop` | Image | `<BRAND>/channel/scene-starting.png` | 0, 0 | 1920 × 1080 |

x=880 is the left edge of the mark and of the red divider rule in the
artwork, so the countdown aligns to the lockup column. Everything below
y≈800 on the right half is empty space by design — that gap is the timer's.

This is the one scene that uses the full `Shared` set sparingly: no chat, no
nameplate. The screen is already complete artwork.

### `04 — BRB` / `05 — Technical` / `06 — Ending`

Identical structure, one file different:

| Scene | Backdrop |
|---|---|
| `04 — BRB` | `<BRAND>/channel/scene-brb.png` |
| `05 — Technical` | `<BRAND>/channel/scene-technical.png` |
| `06 — Ending` | `<BRAND>/channel/scene-ending.png` |

| Source | Type | Position | Size |
|---|---|---|---|
| `Alerts` | Browser | 500, 90 | 920 × 420 |
| `Backdrop` | Image | 0, 0 | 1920 × 1080 |

`06 — Ending` may also carry `<BRAND>/transitions/endcard.png` if you want the
"thanks for watching" card rather than the scene screen.

### `03 — Just Chatting`

No face-cam, by design — the mascot plate occupies the slot a webcam frame
would hold. This is the scene that proves the decision works.

| Source | Type | File | Position | Size |
|---|---|---|---|---|
| `Shared` | Scene | `00 — Shared` | 0, 0 | 1920 × 1080 |
| `Mascot` | Media | `<BRAND>/mascot/mascot-plate-idle.webm` | 120, 360 | 484 × 680 |
| `Frame` | Image | `<BRAND>/overlay/gameplay-frame.png` | 0, 0 | 1920 × 1080 |
| `Backdrop` | Colour | `#110D0D` | 0, 0 | 1920 × 1080 |

**Mascot source settings — all three matter:**
- ✅ **Loop** — it is a seamless 6 s cycle
- ✅ **Restart playback when source becomes active**
- ❌ **Close file when inactive** — leave off, or there is a visible hitch on
  every scene change back

If the plate shows a black box instead of transparency, the Media Source is
decoding without alpha. The file is VP9 `yuva420p`; OBS reads it correctly,
but a hardware decoder override can strip the alpha channel. Turn hardware
decoding off on that source.

---

## 6. The stinger transition

This is why `transitions/stinger.webm` exists.

**Scene Transitions panel → `+` → Stinger**

- Video File: `<BRAND>/transitions/stinger.webm`
- Transition Point Type: **Time**
- Transition Point: **800 ms**
- Audio Monitoring: Monitor and Output
- Track Matte: off

800 ms is the frame the artwork fully covers the screen. That is the number
the stinger was rendered against, and it is also where its sound cue will
strike. Set it to anything else and the cut happens while the screen is still
partly transparent — the viewer sees the old scene through the transition.

Set it as the default transition, and keep a `Cut` transition available on a
hotkey for emergencies.

`transitions/bumper.mp4` is **not** a transition. It is a 4 s branded clip for
the top of a stream or a break — a Media Source in its own scene.

---

## 7. The cue test bench — `99 — Cue Test`

The reason for setting OBS up before finishing the sounds. This scene lets you
fire any cue on a keypress, over real gameplay, at real stream volume.

Build it once:

1. New scene `99 — Cue Test`.
2. Add one **Media Source** per cue, pointing at the alert `.webm`, positioned
   `500, 90`.
3. On each: ✅ **Restart playback when source becomes active**, ❌ Loop,
   ❌ Close file when inactive.
4. **Settings → Hotkeys**, find each source, and bind **Show** and **Hide** to
   a key. F13–F24 if a stream deck or macro keyboard is available; otherwise
   Ctrl+Alt+1…9.
5. Add `99 — Cue Test` as a nested **Scene source** inside `02 — Gameplay`,
   at the top of the list.

Now, with gameplay running and the game's own audio up at the level you
actually stream at, press the key. The cue fires over the top of everything,
exactly as a real alert will.

**Judge in this order — a take that fails an earlier test is rejected without
hearing the rest:**

1. At stream volume, over gameplay. Never in isolation.
2. Against its own animation, playing together — does the strike land on the
   flash?
3. In mono, through one phone speaker. The honest listening condition.
4. Twenty times in a row. Gimmicks die here; textures survive.
5. Three at once — raid, sub and follow together. Still distinguishable?

`sound/IDENTITY.md` holds the written target to judge against, and
`tools/sfxfit.py` times any candidate file so its strike lands at 450 ms.
Those exist to consult when something feels wrong and the reason is not
obvious — not to decide anything in advance of the desk.

**Audio routing:** a Media Source's sound goes to the stream but not
necessarily to your own headphones. **Advanced Audio Properties** → set the
cue sources to **Monitor and Output**, or you will be mixing cues you cannot
hear.

---

## 8. Hotkeys — so you can go through the motions

Bind every scene to a key. This is what turns a static layout into something
you can rehearse with, and rehearsal is where the sound profile actually
forms.

| Key | Scene |
|---|---|
| Ctrl+Alt+1 | 01 — Starting Soon |
| Ctrl+Alt+2 | 02 — Gameplay |
| Ctrl+Alt+3 | 03 — Just Chatting |
| Ctrl+Alt+4 | 04 — BRB |
| Ctrl+Alt+5 | 05 — Technical |
| Ctrl+Alt+6 | 06 — Ending |

Run a full dry stream to local recording: Starting Soon → stinger → Gameplay
→ fire every cue → stinger → BRB → back → Ending. Watch the recording. That
twenty-minute exercise finds more problems than any amount of inspection.

---

## 9. Multi-streaming to four platforms

Twitch, YouTube Live, Kick and TikTok at once. OBS sends **one** RTMP output
natively, so this needs one of:

- a restream service (the simple path, costs money, adds latency), or
- a multi-output plugin that adds parallel RTMP targets, or
- a second encode on a separate machine.

Each platform's ingest requirements, and TikTok's eligibility rules for a
stream key at all, move frequently enough that they need checking at setup
time rather than trusting anything written here. Worth settling **before**
the encoder settings in section 2 are final, since the lowest common
denominator among the four sets the bitrate.

Vertical assets for TikTok are already built in `<BRAND>/vertical/` and need a
second canvas, which is a separate rig — not this one.

---

## 10. What is still open

- **TikTok safe zones** are unverified on a real device. `vertical/safe-zone-guide.png`
  is the test card: display it on a phone in the TikTok Live preview and check
  nothing important sits under the UI. If it is wrong, widen `SAFE` in
  `tools/vertical.js` and every vertical asset re-renders from that one
  constant.
- **Sounds.** Eleven event cues and three scene beds. The bench in section 7
  is where they get decided.
