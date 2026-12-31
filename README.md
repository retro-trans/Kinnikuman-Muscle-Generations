# Kinnikuman Muscle Generations — translation project

An English fan translation of *Kinnikuman Muscle Generations* for PlayStation Portable. The supported edition is the Japanese **ULJS-00046, disc version 1.02**. The project combines a disc patch with English text loaded by PPSSPP.

## Contribute

Help us check wrestling terminology, character voices and the timing of battle captions. Join the [Retro Trans Discord](https://discord.gg/nZBZfTDfCP). For a bug report, include the build, emulator version, mode, fighters and the steps that led to the problem. A screenshot of the full screen helps us check text placement.

## Play it

**No patch has been published yet.** The current local test build is **0.1.36**. It covers menus, profiles, move lists, Dream Tag dialogue, Kinkeshi descriptions, credits, battle graphics and opening subtitles. The original voices remain in Japanese. An optional Windows launcher displays English captions during combat.

### Apply

If you have a locally built test kit, start from a clean ISO of your own game.

| Source | Local patch | Required runtime text |
| --- | --- | --- |
| Japan, ULJS-00046 v1.02, 352,321,536 bytes | `KMG-0.1.36.xdelta` | `PPSSPP/PSP/Cheats/ULJS00046.ini` or the 0.1.36 launcher |

Source SHA-1 is `94006d5bcd537d26aa0015b9e1f9041f61a92dcd`. See the [installation guide](docs/PLAY.md) for SHA-256 checksums and Windows setup. No other edition or previously patched input has been verified.

From the repository root after building the patch, run the following in PowerShell if you need to recreate the English ISO.

```powershell
python tools/prepare.py "work/output/Kinnikuman (Japan) (v1.02).iso"
```

Back up existing saves and any existing file named `ULJS00046.ini`. Copy the generated INI into `PSP/Cheats` on your PPSSPP memory stick, enable cheats and cold-boot the English ISO. The disc alone leaves some menus in Japanese. Builds 0.1.33 through 0.1.36 share the same disc bytes. Update the runtime text to get the latest fixes.

For captions, use the [Windows launcher instructions](docs/PLAY.md) instead of the INI. A test save created in 0.1.34 loaded successfully in 0.1.36. Compatibility with all saves and physical PSP playback remains unverified.

## Check the translation

With the source ISO and working files set up as described below, run `python tools/quotes.py --preview`. Compare the original and English quote panels under `work/source`. For dialogue, `python tools/story.py` checks the 90 English lines against source fingerprints, space limits and the available line width.

## Translate it

The [editing guide](docs/EDITING.md) covers setup, extraction and local testing. For a first edit, keep the record IDs and hashes in [story.en.json](work/translation/en/story.en.json) and change only an English `en` field. Run these commands from the repository root with your own source ISO in place.

```powershell
python tools/restore.py --write
python tools/story.py
python tools/build.py --write
python tools/portable.py --write
python tools/verify_patch.py work/output/KMG-0.1.36.iso --verify
```

Restore once before editing generated working files. Repeating it overwrites local drafts. The build reads the original disc tables and checks the reinserted data. The verifier independently applies the delta and compares the output.

## What is here

| Path | Purpose |
| --- | --- |
| [work/translation/en](work/translation/en) | English text, caption timings, graphic layouts and source fingerprints |
| [work/glossary](work/glossary) | Fighter names, moves, collection terms and battle terminology |
| [tools](tools) | Disc readers, text importers, graphics and subtitle tools, PPSSPP helpers and verification scripts |
| [docs](docs) | Setup, editing instructions and [change history](docs/CHANGELOG.md) |

## Using these tools

The tested environment uses Windows, Python 3.11, PowerShell 7, FFmpeg and PPSSPP. See [setup and verification](docs/EDITING.md) for dependencies and the difference between the build tools and test-only helpers. Game images, extracted assets, emulator profiles, screenshots and local test packages stay outside Git.

## Do not sell this

Noncommercial forks, improvements and further translations are welcome with credit. The original tools use PolyForm Noncommercial 1.0.0. Translation materials and documentation use CC BY-NC 4.0. See [LICENSE.md](LICENSE.md) for attribution and exclusions. Players supply their own game.

## Credits

- **pow** — project lead.
- Codex assisted with extraction, translation, editorial passes, tooling and emulator testing.
- The build uses Python, pycdlib, NumPy, Pillow, FFmpeg and Windows typography tools. Test and verification tools use PPSSPP and pyxdelta. The lettering uses locally installed Arial, Arial Black, Arial Narrow, Georgia and Impact.
- Bandai published the original game. Original game and character rights remain with their respective owners.

## Status

The current build includes 51 fighter profiles, 475 Kinkeshi records, 90 Dream Tag lines, 1,734 named move slots and 1,140 runtime text entries. The optional caption system has 749 cues. Some recordings share cues.

The latest playtest covered three Victory Mode wins, a deliberate loss and retry, a Singles Tournament championship, save/load and all eight control layouts. Four UI fixes passed cold-boot replay. The test used an isolated profile and health adjustments. Human proofreading coverage has not been measured. Rare triggers, small background signs, overlapping calls and one credit reading still need review. The theme song is unsubtitled.

See the [changelog](docs/CHANGELOG.md) for build history.
