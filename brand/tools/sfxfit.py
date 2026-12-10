#!/usr/bin/env python3
"""Fit a generated sound effect to the alert animation.

The generator gives raw material, not a cue. Measured across 12 takes, the
strike onset landed anywhere from 0 to 245ms, clips ran to 6s against a 2.5s
cap, and peaks varied by 10.5dB. None of that is promptable away, so it is
imposed here instead:

  1. Detect the strike transient (walk back from the energy peak to where it
     last sat under 10% of it -- the attack, not the peak).
  2. Shift so the strike lands at exactly 450ms, the frame the alert flashes
     and the mascot lands the pose. Pad the head with silence or trim it.
  3. Trim to the cue's length with a short fade-out, so it cannot click.
  4. Normalise to a common peak, then apply the cue's deliberate offset, so
     the loudness hierarchy is designed rather than accidental.

Output is WAV, not MP3: MP3 encoder delay shifts playback by roughly 26ms
depending on the decoder, and the whole point of this tool is that the strike
lands where the picture says it does.

    python3 tools/sfxfit.py <cue> <in.mp3> <out.wav>
    python3 tools/sfxfit.py --measure <file.wav> ...
"""
import sys, os, subprocess, wave, struct
import numpy as np

SR = 48000
ONSET = 0.450          # where the strike must land; alertanim.js IMPACT
FADE = 0.080           # fade-out, long enough to avoid a click

# length, gain offset in dB. Raid is loudest by design: it is the only alert
# that brings new viewers. Follow is lightest: a greeting, not a celebration.
CUES = {
    "follow":   (1.30, -6.0),
    "sub":      (1.80, -3.0),
    "resub":    (1.90, -3.0),
    "giftsub":  (2.20, -3.0),
    "bits":     (1.80, -3.5),
    "tip":      (1.80, -4.0),
    "raid":     (2.50,  0.0),
    "ytmember": (1.80, -3.0),
    "kicksub":  (1.80, -3.0),
    "stinger":  (1.60,  0.0),   # strike at 800ms -- pass --onset 0.800
    "bumper":   (4.00, -2.0),   # strike at 900ms -- pass --onset 0.900
}
PEAK_REF = -1.0        # dBFS before the per-cue offset

def decode(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR),
         "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0

def find_onset(a):
    win = int(SR * 0.005)
    n = (len(a) - win) // win
    env = np.sqrt(np.array([(a[i*win:i*win+win]**2).mean() for i in range(n)]))
    if not len(env) or env.max() <= 0:
        return 0.0
    thr, i = env.max() * 0.10, int(env.argmax())
    while i > 0 and env[i] > thr:
        i -= 1
    return i * win / SR

def fit(a, onset_target, length):
    shift = int(round((onset_target - find_onset(a)) * SR))
    a = np.concatenate([np.zeros(shift), a]) if shift > 0 else a[-shift:]
    total = int(round(length * SR))
    a = np.concatenate([a, np.zeros(total - len(a))]) if len(a) < total else a[:total]
    f = int(FADE * SR)
    a[-f:] *= np.linspace(1.0, 0.0, f)        # never end on a discontinuity
    return a

def write_wav(path, a):
    a = np.clip(a, -1.0, 1.0)
    w = wave.open(path, "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((a * 32767).astype("<i2").tobytes()); w.close()

def main(argv):
    if "--measure" in argv:
        for p in [x for x in argv if not x.startswith("--")]:
            a = decode(p)
            print(f"  {os.path.basename(p):<24} {len(a)/SR:5.2f}s  "
                  f"onset {find_onset(a):.3f}s  peak {20*np.log10(max(abs(a).max(),1e-9)):6.1f}dB")
        return 0
    onset = ONSET
    if "--onset" in argv:
        onset = float(argv[argv.index("--onset") + 1])
        del argv[argv.index("--onset"):argv.index("--onset") + 2]
    pos = [x for x in argv if not x.startswith("--")]
    if len(pos) != 3:
        print(__doc__); return 1
    cue, src, dst = pos
    if cue not in CUES:
        print(f"unknown cue {cue!r}; known: {', '.join(CUES)}"); return 1
    length, gain = CUES[cue]
    a = fit(decode(src), onset, length)
    peak = max(abs(a).max(), 1e-9)
    a *= (10 ** ((PEAK_REF + gain) / 20)) / peak
    write_wav(dst, a)
    print(f"  {cue:<9} {dst}  {length:.2f}s  strike@{onset*1000:.0f}ms  "
          f"peak {PEAK_REF+gain:+.1f}dB")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
