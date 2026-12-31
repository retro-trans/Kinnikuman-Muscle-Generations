# Editing and testing the English translation

## Set up a checkout

Run from the repository root in PowerShell 7 on Windows with Python 3.11. Keep Python assertions enabled. Install FFmpeg with libx264 and libass and make sure ffmpeg is on PATH. Rendering uses local Windows fonts including Arial, Arial Narrow, Arial Black, Georgia and Impact. Different font or video encoder versions can change the output.

```powershell
python -m pip install pycdlib numpy Pillow pyxdelta==0.3.0 -r tools/play-requirements.txt
New-Item -ItemType Directory -Force work/output,work/source,work/ui
```

Place your clean Japanese ULJS-00046 v1.02 disc in work/output as `Kinnikuman - Muscle Generations (Japan) (v1.02).iso`. Keep only one source matching `*v1.02*.iso`. Check the [source checksum](PLAY.md) before building. The emulator is only needed for live testing.

## Make a first edit

1. Run `python tools/restore.py --write` once to regenerate local working files. Back up any local drafts before repeating this step.
2. Run `python tools/story.py` to read the source and validate the 90 lines. Edit an English field in [story.en.json](../work/translation/en/story.en.json). Keep IDs, source fingerprints, control sequences and record order intact. Check names against the [glossary](../work/glossary).
3. Check accuracy against the scene, edit for clarity and character voice, then proofread the rendered lines. For graphic quotes, run `python tools/quotes.py --preview`. Compare ws1.png with q1.png in work/source and continue through pair 23.
4. Run the following checks and rebuild. Build outputs can overwrite previous tests.

```powershell
python tools/story.py
python tools/build.py --write
python tools/portable.py --write
python tools/verify_patch.py work/output/KMG-0.1.36.iso --verify
```

The build extracts disc tables locally, reinserts translated data and writes the ISO and delta. The portable tool creates work/output/PPSSPP/PSP/Cheats/ULJS00046.ini. The verifier should print True and the rebuilt image hash. The [test guide](PLAY.md) lists baseline hashes. An edited disc can have a different hash. Runtime changes may affect only the INI or launcher data.

## Test and share changes

For a local launcher kit from the unchanged baseline, run the commands below and follow [PLAY.md](PLAY.md).

```powershell
Copy-Item -LiteralPath 'tools/Play English.cmd' -Destination work/output/
python tools/pack_play.py
```

The kit and prepare.py check pinned build values. For a new version, update version references and hashes after independent verification. Test from a cold boot with a separate PPSSPP profile and muted audio. Keep the original save backed up. Capture and debugging scripts may require an active emulator session or local captures. Physical PSP compatibility is unverified.

Only commit English `*.en.json` translation files. Keep source text, dumps, screenshots, game files and generated packages local. For edits to the local profile and hint drafts, run `python tools/strip_jp.py --write` before staging. This exporter requires work/source/scan.txt from tools/scan.py against an unmodified game session. A normal build uses the tracked English data directly. Review the diff and record changes in the [changelog](CHANGELOG.md).
