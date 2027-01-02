# Nube plugins

Twenty free audio plugins for [REAPER](https://www.reaper.fm) (JSFX, macOS / Windows / Linux): a synthesizer, a sampler, a pitch
corrector, a full mixing and mastering chain, a master meter, a frequency-clash analyzer and a lo-fi / old-radio effect, plus Nube Teclado, an action to play the selected track
from the computer keyboard. Built with [Claude Code](https://claude.com/claude-code) for my own songs.

![Nube plugins](docs/nube_plugins.png)

| Plugin | What it is |
|---|---|
| [Nube Synth](https://github.com/KevinMeneses/nube-synth) | Polyphonic synth: 2 anti-aliased oscillators with 7-voice unison (supersaw), sub, noise, FM, filter, 3 envelopes, 2 LFOs, modulation matrix, glide (808 slides), live pitch and mod wheels (mod wheel position saved with the project), FX (hall reverb, ensemble chorus, delay, EQ), a 179-preset library |
| [Nube EQ](https://github.com/KevinMeneses/nube-eq) | 16-band parametric EQ with 6–48 dB/oct cuts and shelves, M/S, dynamic bands, sidechain and analyzer |
| [Nube Comp](https://github.com/KevinMeneses/nube-comp) | Compressor with 5 styles, saturation, M/S, sidechain and lookahead |
| [Nube Verb](https://github.com/KevinMeneses/nube-verb) | Algorithmic reverb (16-line FDN), 6 spaces, bloom, parallel mode, input EQ, reverb chorus, glue saturation, ducking, shimmer, freeze, 105 presets with 18 short reverbs for depth and width |
| [Nube Delay](https://github.com/KevinMeneses/nube-delay) | Delay: digital, tape, analog, lo-fi, diffuse; tempo sync (own note value per side), ping-pong, reverse echoes, pitch shift in the feedback loop, sides-only echoes, parallel mode, ducking, freeze, 49 presets |
| [Nube De-Ess](https://github.com/KevinMeneses/nube-deess) | De-esser with relative detection and phase-aligned split band |
| [Nube Limit](https://github.com/KevinMeneses/nube-limit) | Brickwall limiter with 4x true peak and a BS.1770 LUFS meter |
| [Nube Gate](https://github.com/KevinMeneses/nube-gate) | Gate / expander / ducker with hysteresis, transient detection, sidechain and MIDI trigger |
| [Nube Sampler](https://github.com/KevinMeneses/nube-sampler) | Sampler: classic, MPC-style chops (transients / equal / manual), multi-sample zones (key and velocity ranges, a whole folder maps itself) and a 16-pad drum kit (tune, volume and choke per pad), a built-in sample browser, one-shot, time-stretch, tempo sync, root-note detection, drag and drop (instrument) |
| [Nube Tune](https://github.com/KevinMeneses/nube-tune) | Pitch correction (auto-tune): key + 12 scales or custom notes, retune speed from robot to natural, humanize, flex-tune, formant-preserving PSOLA, MIDI target notes, key detection, note editor (draw notes like ReaTune manual / Melodyne, click to move playback) |
| [Nube Width](https://github.com/KevinMeneses/nube-width) | Mono-safe stereo width (M/S): width per band (4 draggable points), width limiter, synthetic side, mono bass, a pocket for the vocal, correlation meter |
| [Nube Duck](https://github.com/KevinMeneses/nube-duck) | Sidechain dynamic EQ: the beat makes room for the vocal only where they collide |
| [Nube Resonance](https://github.com/KevinMeneses/nube-resonance) | Dynamic resonance suppressor: finds harsh, ringing frequencies (vocal harshness, whistling pads, snare ring, booming 808 notes) and turns them down only while they stick out; M/S, delta listen, low-latency mode |
| [Nube Clip](https://github.com/KevinMeneses/nube-clip) | Soft clipper before the limiter: ceiling, knee, 4x oversampling, bass-only mode. Version 2 leaves phase rotation to Nube Fase; 1.0 stays available for old projects |
| [Nube Satura](https://github.com/KevinMeneses/nube-satura) | Multiband (1 to 4 bands) or parametric (up to 4 points on a live spectrum) saturation, each band or point in L/R or Mid/Side with separate settings for center and sides: tape, tube, hard, overdrive, fuzz, foldback; sub harmonics, 4x/8x oversampling, 31 presets |
| [Nube Transient](https://github.com/KevinMeneses/nube-transient) | Transient shaper: attack and sustain +/-, level-independent, lookahead, per band |
| [Nube Meter](https://github.com/KevinMeneses/nube-meter) | Master meter: LUFS, true peak, PLR, stereo image, bands vs a reference track, limiting warnings |
| [Nube Clash](https://github.com/KevinMeneses/nube-clash) | Frequency-clash analyzer: where the mix is crowded (mud, harshness, low end, resonances, wide bass) and, with the included action, which tracks clash, how often and what to try, and which pairs cancel each other (phase) |
| [Nube Lofi](https://github.com/KevinMeneses/nube-lofi) | Lo-fi / old radio: telephone, cassette, vinyl and old samplers in one chain (band-pass with nasal bump, saturation, bits, sample-rate reduction, static, flutter and slow wow, vinyl crackle), an Amount knob to drift into the radio, and an automatable tape stop |
| [Nube Fase](https://github.com/KevinMeneses/nube-fase) | Phase tool: rotate phase with up to 4 all-pass points without changing the frequency balance, map and search of the rotation that gains most headroom, check a track against another (kick and 808) and what is lost in mono |
| [Nube Teclado](https://github.com/KevinMeneses/nube-teclado) | Action (ReaScript, not a JSFX): play the selected track's instrument with the computer keyboard, no Virtual MIDI Keyboard window; one shortcut turns it on and off and gives the track back as it was. Needs [js_ReaScriptAPI](https://forum.cockos.com/showthread.php?t=212174) |

## Install

With [ReaPack](https://reapack.com): **Extensions → ReaPack → Import repositories…** and paste

```
https://github.com/KevinMeneses/nube-plugins/raw/main/index.xml
```

Then **Extensions → ReaPack → Browse packages**, search "Nube" and install. They show up as **JS: Nube …** in the FX
browser. The interfaces are in Spanish; hover any control to see what it does. Nube Teclado is an action (find it in
the action list and give it a shortcut) and needs js_ReaScriptAPI: if it's missing, the first time you turn it on it opens ReaPack on it (or downloads
it) and asks you to restart REAPER.

## How they were made

I'm a mobile engineer, not a DSP engineer. I designed these with Claude Code, and since an AI can't listen, every
feature is checked by rendering test cases inside REAPER and comparing them with the math: filter curves against the
bilinear transform, tuning to ±0.01 Hz, envelope times, FM sidebands against Bessel functions, echo positions to the
sample, reverb RT60, loudness against BS.1770, gate hysteresis on a slow ramp, pitch correction to ±0.1 cent and formants by LPC,
mono compatibility of the stereo widener, clipper curves with 4x oversampling and transient shaping that doesn't depend on level.
About 900 renders and 1,000+ automated checks across the twenty, plus mouse-driven UI tests. Each repo has its tests
under `tests/`.

## License

GPL-3.0-or-later. `make_index.py` regenerates `index.xml` from the plugin repos (commit-pinned sources).

---

## Español

Veinte plugins gratis para REAPER: un sintetizador, un sampler, un afinador automático (autotune) y una cadena de mezcla completa (gate, EQ, compresor, reverb, delay,
de-esser, ancho estéreo, EQ dinámico, estabilizador de resonancias, saturador, transient shaper, clipper y limitador) un medidor de master, un analizador de choques de frecuencias (qué pistas se pisan) y un efecto lo-fi / radio vieja (teléfono, cassette, vinilo, frenar cinta), hechos con Claude Code para mis canciones. Además, **Nube Teclado**: una acción para tocar el track seleccionado con el teclado de la computadora, sin la ventana del teclado virtual (necesita la extensión js_ReaScriptAPI; si falta, la primera vez que lo prendes la consigue y pide reiniciar REAPER). Se instalan con ReaPack pegando la URL de arriba en
**Extensions → ReaPack → Import repositories…**. Cada plugin se verifica renderizando casos de prueba dentro de REAPER
y comparándolos con la teoría.
