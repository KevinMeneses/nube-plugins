"""Regenera index.xml (ReaPack) con la versión y el commit actual de cada repo Nube (carpetas hermanas en ~/Music)."""
import subprocess, pathlib, re, datetime, os, urllib.parse
# carpeta con los repos Nube; NUBE_ROOT=~/Music cuando se corre desde un worktree
M = pathlib.Path(os.environ["NUBE_ROOT"]).expanduser() if os.environ.get("NUBE_ROOT") else pathlib.Path(__file__).resolve().parent.parent
P = [("NubeEQ", "nube-eq", "Parametric EQ, 16 bands, M/S, dynamic"), ("NubeComp", "nube-comp", "Compressor, 5 styles, sidechain, lookahead"),
     ("NubeVerb", "nube-verb", "Algorithmic reverb, 16-line FDN, bloom, parallel mode, input EQ, reverb chorus, glue saturation, shimmer, freeze, 105 presets"), ("NubeDeEss", "nube-deess", "De-esser, relative detection, split-band"),
     ("NubeLimit", "nube-limit", "Brickwall limiter, true peak, LUFS meter"), ("NubeDelay", "nube-delay", "Delay, tape / analog / lo-fi / diffuse, ping-pong, reverse, pitch shift in the feedback loop, sides-only echoes, parallel mode, ducking, 49 presets"),
     ("NubeSynth", "nube-synth", "Polyphonic synthesizer, supersaw unison, FM, glide, modulation matrix, hall reverb, ensemble chorus, EQ, 179 presets"),
     ("NubeGate", "nube-gate", "Gate / expander / ducker, transient detection, MIDI trigger"),
     ("NubeSampler", "nube-sampler", "Sampler, sample browser, multi-sample zones, 16-pad drum kit, MPC-style chops, one-shot, time-stretch, tempo sync"),
     ("NubeTune", "nube-tune", "Pitch correction (auto-tune), scales, formants, MIDI"),
     ("NubeWidth", "nube-width", "Mono-safe M/S stereo width, width per band (4 bands), width limiter, synthetic side, mono bass, vocal pocket"),
     ("NubeDuck", "nube-duck", "Sidechain dynamic EQ, the beat ducks under the vocal"),
     ("NubeResonance", "nube-resonance", "Dynamic resonance suppressor: finds and tames harsh, ringing frequencies automatically"),
     ("NubeClip", "nube-clip", "Soft clipper before the limiter, ceiling, knee, 4x oversampling, bass-only mode"),
     ("NubeSatura", "nube-satura", "Multiband (1-4 bands) or parametric (4 points on a live spectrum) saturation, L/R or mid/side per band: tape, tube, hard, overdrive, fuzz, foldback, sub harmonics, oversampling, 31 presets"),
     ("NubeTransient", "nube-transient", "Transient shaper, attack and sustain +/-, level-independent, lookahead, per band"),
     ("NubeMeter", "nube-meter", "Master meter, LUFS, true peak, PLR, stereo, bands vs reference"),
     ("NubeClash", "nube-clash", "Frequency-clash analyzer: where the mix is crowded, which tracks clash and which cancel each other (action included)"),
     ("NubeLofi", "nube-lofi", "Lo-fi / old radio: band, saturation, bits, wow and flutter, vinyl crackle, tape stop"),
     ("NubeFase", "nube-fase", "Phase rotation with all-pass points: before / after peaks, map and search of the best rotation, phase against another track, mono loss")]
# segundas versiones que conviven con la primera en el mismo repo: carpeta, repo, archivo, nombre, descripcion
P2 = [("NubeClip", "nube-clip", "nube_clip_2.jsfx", "Nube Clip 2", "Soft clipper before the limiter, ceiling, knee, 4x oversampling, bass-only mode (phase rotation moved to Nube Fase)")]
# versiones que ya no cambian: se quedan en su commit aunque el repo avance
FIJO = {"nube_clip.jsfx": "103acbb4364c02c61d512f67d0475d8520ef4dfd"}
# scripts extra que van en el mismo paquete (ReaPack los instala en Scripts y los registra como acción)
EXTRA = {"NubeTune": ["Nube Tune - ayudante.lua"], "NubeSampler": ["Nube Sampler - ayudante.lua"], "NubeClash": ["Nube Clash - Quien.lua"]}
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
# las entradas que no cambiaron de fuente conservan su fecha (el diff muestra solo lo nuevo)
_old = (pathlib.Path(__file__).parent / "index.xml")
_old = _old.read_text() if _old.exists() else ""
OLDT = dict((src, t) for t, src in re.findall(r'time="([^"]+)">\s*<source>([^<]+)</source>', _old))
cats = []
LISTA = []
for d, repo, desc in P:
    LISTA.append((d, repo, None, "Nube " + d[4:].replace("DeEss", "De-Ess"), desc))
    LISTA += [x for x in P2 if x[0] == d]
for d, repo, fname, name, desc in LISTA:
    sha = subprocess.check_output(["git", "-C", str(M / d), "rev-parse", "HEAD"], text=True).strip()
    otras = [x[2] for x in P2 if x[0] == d]
    f = M / d / fname if fname else next(x for x in (M / d).glob("*.jsfx") if x.name not in otras)
    sha = FIJO.get(f.name, sha); ver = re.search(r"^//version: (\S+)", f.read_text(), re.M).group(1)
    src = f"https://github.com/KevinMeneses/{repo}/raw/{sha}/{f.name}"
    extra = "".join(f'\n        <source type="script" main="main">https://github.com/KevinMeneses/{repo}/raw/{sha}/{urllib.parse.quote(x)}</source>' for x in EXTRA.get(d, []) if not fname)
    cats.append(f'''  <category name="{name}">
    <reapack name="{f.name}" type="effect" desc="{name} - {desc}">
      <metadata><link rel="website">https://github.com/KevinMeneses/{repo}</link></metadata>
      <version name="{ver}" author="Kev Meneses" time="{OLDT.get(src, now)}">
        <source>{src}</source>{extra}
      </version>
    </reapack>
  </category>''')
# acciones sueltas (sin JSFX): repo, archivo y descripcion; la version sale de "-- @version" del script
S = [("NubeTeclado", "nube-teclado", "Nube Teclado.lua",
      "Play the selected track with the computer keyboard, no Virtual MIDI Keyboard window (needs js_ReaScriptAPI)")]
for d, repo, fname, desc in S:
    sha = subprocess.check_output(["git", "-C", str(M / d), "rev-parse", "HEAD"], text=True).strip()
    ver = re.search(r"^-- @version (\S+)", (M / d / fname).read_text(), re.M).group(1)
    src = f"https://github.com/KevinMeneses/{repo}/raw/{sha}/{urllib.parse.quote(fname)}"
    name = "Nube " + d[4:]
    cats.append(f'''  <category name="{name}">
    <reapack name="{fname}" type="script" desc="{name} - {desc}">
      <metadata><link rel="website">https://github.com/KevinMeneses/{repo}</link></metadata>
      <version name="{ver}" author="Kev Meneses" time="{OLDT.get(src, now)}">
        <source main="main">{src}</source>
      </version>
    </reapack>
  </category>''')
(pathlib.Path(__file__).parent / "index.xml").write_text(f'''<?xml version="1.0" encoding="utf-8"?>
<index version="1" name="Nube plugins">
{chr(10).join(cats)}
  <metadata>
    <link rel="website">https://github.com/KevinMeneses/nube-plugins</link>
  </metadata>
</index>
''')
print("ok")
