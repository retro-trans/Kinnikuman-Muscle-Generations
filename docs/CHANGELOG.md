# Changelog

## 0.1.0 - 2026-12-29
- Project initialized from retro-trans/Elminage-II guides: BASE_RULES.md, AGENTS.md, debug_tools_guide.md.
- Fetched from romsfun (No-Intro): Kinnikuman - Muscle Generations (Japan) (v1.02) [ULJS-00046], PSP, by Bandai (wrestling/fighting).
- Verified ISO: UMD_DATA.BIN serial ULJS-00046, disc version 1.02, PSP system 2.60; size 352,321,536 bytes.
- Recorded hashes: MD5 862abcde8abb46a82eedc85f1e2fd31d / SHA1 94006d5bcd537d26aa0015b9e1f9041f61a92dcd / CRC32 a6719e94.
- ISO and original No-Intro zip kept in work/output/.


## 0.1.1 - 2026-12-29
- Added a local English profile build and VCDIFF patch for ULJS-00046 v1.02. Output SHA-256 is 698ef07e8145bf1ff0d99ca348eb78435c92d9fb3666091eb140eab196e2d4a7.
- Rebuilt all 51 wrestler profiles plus labels, compared all 468 fields after reinsertion and verified a byte-identical delta round trip with the project decoder.
- Added disc and FEDAT extraction, profile glossary, menu hint debugger overlay for 63 candidates, muted PPSSPP controls and live profile previews. The hint overlay is separate from the ISO.
- Booted through the no-save prompt and reached Victory character selection and match intro. Tested Options and profiles, captured all 51 through temporary preview pointers and checked names and finishers. Portraits in forced previews reflect the active slot. Save/load, progression, network, ending and physical PSP remain untested.
- See localization.md for known gaps. No release published.

## 0.1.2 - 2026-12-29
- Added 200 English credits preserving all three-digit control prefixes and rechecked 51 profiles. Verified VCDIFF reconstruction and re-extraction. SHA-256 is 538d73528f4488a4df439189f09c93a79c5820a2d4747a17b3466195ad39c3e8.
- Added 131 optional runtime entries for controls, options, menu arrows, roster names, confirmations and network prompts. Tested Options, arrows and Victory confirmation. Credits remain locked on a new save.
- Retained the 0.1.1 delta after reconstructing its exact ISO. No release.

## 0.1.3 - 2026-12-29
- Added K001 through K020. Verified patch and previewed all twenty on a fresh session. Several long lines clipped at x400. Replaced by 0.1.4.

## 0.1.4 - 2026-12-29
- Rewrapped 20 collectible biographies using estimated proportional glyph widths fitted to 114 rendered lines. Checked King Kinniku's repaired entry in the live viewer. Rechecked all source pointers, imported records and delta reconstruction. SHA-256 is 9525cb1cabad88a6e60a1011a4cf0b193f5a6242ac8d4dcad6f63464ae986bbf.
- Preserved 455 original collectible entries at their existing offsets. Archived older test builds as deltas.

## 0.1.5 - 2026-12-29
- Translated K021 through K100, bringing the collection to 100 of 475. Added direct numbered detail previews with a check for default sorting. Captured all 80 new entries via PPSSPP and reviewed their body layouts.
- Verified output SHA-256 dfb9e1687994d65beb5b333a4192c7d320c563913141448679a32cc3c55fb691.

## 0.1.6 - 2026-12-29
- Translated K101 through K200 and revised K022, K033, K067 and K095. Added a glossary cross-check for title and origin fields, including 253 terms. Enforced field width checks.
- Booted with the optional menu overlay. Checked 15 new entries through the viewer. K201 through K475 remain untranslated.
- Replaced the original full-disc VCDIFF window with 4 MiB windows after xdelta3 rejected the oversized window. Re-encoded 0.1.1 through 0.1.6 and independently decoded each with pyxdelta 0.3.0. Reconstructed ISOs matched byte for byte. Use the current patch files even for older versions.
- Verified output SHA-256 7d21a4fc1cbacb9f25723dd249f746522eceb804702c0aecf869515226213e87. No publication.

## 0.1.7 - 2026-12-29
- Translated the last 275 Kinkeshi entries, K201 through K475. Rebuilt all 475 records within the original 143,643-byte member and checked 520 glossary keys against titles, origins and profile terms.
- Added 17 collection UI strings to the optional PPSSPP overlay, bringing the total to 211. Adjusted the preview tool to allow more time for panel transitions.
- Re-extracted all three translated tables. The local decoder and pyxdelta both reproduced the 352,321,536-byte ISO. SHA-256 db217b399caa47aef06a31df1405071273fe873a02d69169a1dc0c636585dc80.
- Retained the verified 0.1.6 delta and removed its superseded test ISO. No publication.
- Inspected 20 new detail panels in muted PPSSPP and checked the revised collection overlay. See localization.md for routes, limitations and outstanding work.

## 0.1.8 - 2026-12-29
- Added 23 opening quote translations and a caption renderer. Rebuilt FE101 through FE123, preserving the decoded pixels above the captions. Re-extraction and independent decoding passed. The fresh PPSSPP boot still displayed Q17 in Japanese. This intermediate patch misses the loose copies and is superseded.
- Output SHA-256 91a171925c6add14447d1412506bc25a54595e71b1e0fbe3949c64fc3ed63ed4.

## 0.1.9 - 2026-12-29
- Updated the 345 loose Ws textures too. Checked identical packed and standalone tiles and verified the independent patch round trip. A fresh muted boot without an overlay displayed Q21 in English.
- Output SHA-256 cb7b795fc0f2fc01c2625c7e50a3b613e33f779d1a03618d157f016722ef7352.

## 0.1.10 - 2026-12-29
- Translated 19 distinct menu headings across 48 packed and loose texture rows. Preserved the original palettes, geometry and allocations. Mirrored the three English FEDAT tables to their byte-identical standalone source counterparts and checked both copies on re-extraction.
- Added system messages, button legends, four 51-slot rosters, pause actions and control labels to the optional PPSSPP overlay. It checks 462 slots on startup. Moved loading earlier for the first dialog.
- Confirmed English intro cards, headings, no-save prompt, character names, matchup, pause menu and control actions. Created a save in the isolated emulator profile, loaded it successfully and rebooted. The move list, some control graphics and save title still show Japanese. See localization.md for limits.
- Verified the patch with both decoders. Output SHA-256 27f7863c8065fc410cd29d765f038365197056028c7d6ae8894bc3b03c66ea0f. Retained the last ten deltas. No publication.

## 0.1.11 - 2026-12-29
- First English command list build for 51 fighters. The pointer round trip and independent patch check passed, but the in-game test revealed clipped names and button icons rendered over the text. Superseded.
- SHA-256 bc28466ef10aba0de685d9008dae735fa7ed24342b2f580af3043bae6d57266c.

## 0.1.12 - 2026-12-29
- Moved action icons to the start of each instruction, recalculated offsets and padded Latin strings to address the renderer's width estimate. Added the six tabs and the shared move-list title to the optional overlay. Preserved the dynamic player and control type numbers.
- Checked all 48 action lines in 15 screenshots on a fresh muted boot, Victory as Kinnikuman. Independently verified SHA-256 a9beae3939ac124263306673db115af8267ec3a3cec9952b24fc86eafdca4178.

## 0.1.13 - 2026-12-29
- First control and HUD texture pass. A compressed prefix and stored tail passed CRC and byte checks but the game stalled before the first logo on two boots. Do not use this diagnostic patch.
- SHA-256 b377c20500c2152fedc6d659b9fcdf0af14ec193c6f18f46fe298be8956e86d7.

## 0.1.14 - 2026-12-29
- Diagnostic build with the compressed archives untouched reached the first logo. SHA-256 94d8c4ba48476ba3492cb3682d8c9885e641abfe2397e0a7352cae16754ff308.

## 0.1.15 - 2026-12-29
- Rebuilt both gzip archives using the source compression level and adjusted DEFLATE block boundaries to keep exact lengths. Verified play through a Victory match intro, Controls and the Strike, Grab and Finisher icons in Move List. SHA-256 00c8a6dc3a9775aee9cb6b838564ca41adc427bbc4dca41df56b2bd2c828edc1.

## 0.1.16 - 2026-12-29
- Diagnostic boot with only GAME.bin.gz changed among the two gzip archives. Reached the first logo. SHA-256 b6314a9db9bda828888b424b0ff4836efeb92405bdcf0d6dbe05b1a8bf1c84b2.

## 0.1.17 - 2026-12-29
- Restored both translated archives and added checks on every unrelated decompressed member. Reproduced 0.1.15 byte for byte, including the patch itself. Added a command glossary with 549 entries and 1,393 move references.
- Independent xdelta reconstruction passed for 0.1.11 through 0.1.17. Retained ten recent deltas and one translated test ISO. No release.
- SHA-256 00c8a6dc3a9775aee9cb6b838564ca41adc427bbc4dca41df56b2bd2c828edc1.

## 0.1.18 - 2026-12-31
- Added tournament help, team order numbers, the park sign, Random and seven match result graphics. Checked 31 HUD file locations including loose and archived copies. ISO SHA-256 bb0abe4c7d481d7ff9165343f6a0bc2e483d034fb2010c76eba9cc244654e65c. Independent xdelta reconstruction matched all 352,321,536 bytes.
- Added 356 tag calls, 301 battle and related entries, eight network prompts and six additional strings. The portable PPSSPP file covers all 1,140 runtime slots. SHA-256 8cecdb8123d27381f56f39950927d5d2770c133fe1d621a6ad22c8f5523d636a.
- Fixed a missed bet requirement after testing the singles tournament. Rechecked the corrected screen and the tournament help on a fresh muted boot. See docs/localization.md. Local test build only.

## 0.1.19 - 2026-12-31
- Translated the Kinkeshi revival speech, ticket prices, card and coin labels and orange crate across tiled backgrounds. The infield price is a provisional reading of tiny lettering. Preserved palettes and checked 59 locations, including FE600 and FE800. Verified the English poster and Free Chojin list in muted PPSSPP. See work/ui/KMG-0.1.19. Artwork preview alone confirms the speech bubble, machine and crate.
- Independent xdelta reconstruction matched all 352,321,536 bytes. ISO SHA-256 dacf784b285b0450aa8160cc9602f3a89cada91a4fbffa69aaaf9ff88bd0012c. Fresh portable boot checked 1,140 entries with no pending writes.
- Inventoried niku_op and niku_ed. Movie subtitles remain in development. No release.

## 0.1.20 - 2026-12-31
- Added 16 timed opening story, team and title captions. Kept the PSP movie header, video packet boundaries, timestamps and audio. The patch grew from 5,511,430 to 12,828,072 bytes. Verified independent reconstruction and all 16 captions on a fresh muted PPSSPP boot through the title screen. See work/ui/KMG-0.1.20/captions.png. Opening commentary still pending in this version.
- ISO SHA-256 574a15d4e68db60d058f53cfd073dd3a2790cd7fc4023b2436323ffff7abf402. No release.

## 0.1.21 - 2026-12-31
- Added nine commentary cues covering the announcers from 6.20 to 31.20 seconds. Overlapping commentary is condensed and partly uncertain. Independent xdelta reconstruction matched the ISO, SHA-256 010116e50485a8492c5b76fc07c7f1237b7b9edc36c933d468f749a1fabcd5e0.
- Muted PPSSPP showed the upper captions at center left, overlapping the original artwork. See work/ui/KMG-0.1.21/op040.png. Diagnostic version only.

## 0.1.22 - 2026-12-31
- Centered commentary at the top of the opening. Verified all nine upper cues in PPSSPP and a clean skip back to the title. The final movie readback matched 260 timestamps, all 3,714 frame delimiters and all bytes outside the video payloads.
- Verified the English Elimination Battle instructions, order numbers, filled teams, bet prompt and Random stage. Found a clipped orange crate label in Settings. The previous tile range ended one tile early.
- Independent reconstruction passed. ISO SHA-256 3b4f9e18fe3519453841948cd282e2a5e7c2d8b3a544dfdffa841ccb1cb406b2.

## 0.1.23 - 2026-12-31
- Fixed the cropped crate label and added the full English title below the original logo. Preserved the copyright line. Verified both in PPSSPP. Reached live singles combat as Kinnikuman against Terryman with 1,140 portable entries confirmed. Verified all opening timestamps and independent patch reconstruction. ISO SHA-256 f9b17c633bde985eb7a1075ce69183bf223fddaf507af2ade60ec5d338d315a1.
- Inventoried 206 non-BGM AT3 files. Voice review underway. No release.

- Added an optional local Windows caption launcher for 535 timed voice cues, using the unchanged 0.1.23 ISO. Checked 206 non-BGM file entries and mapped 23 recordings to quote cards. Reviewed the AT3 events, checked trigger timing in singles and Victory Mode and tested launcher shutdown. See docs/coverage.md for limitations.

## 0.1.24 - 2026-12-31
- Added the English PSP library title and Options vending machine sign. Verified title, serial and revision on a cold boot, all 1,140 runtime records, the updated Options screen and successful loading of the previous build's English save. Confirmed the autosave preference persisted. Original test save backed up in work/source.
- Independent xdelta reconstruction and 260 video timestamps passed. ISO SHA-256 4beb41f95c2acd694f3c5270b0165775ed70864c14fe2d5953795af6e4cab12c. Ten recent patches retained. No release.

## 0.1.25 - 2026-12-31
- Translated the separate 90-line story.bin with complete CP932 round trip and pointer rebuild. Confirmed the first two entries in the Muscle Brothers versus 4-D Duo exchange in PPSSPP. Independent xdelta reconstruction passed. ISO SHA-256 a66f62261cea696e6143a840b37474dccdd5d65d2f8ac0622716ce25ead2e61c.

## 0.1.26 - 2026-12-31
- Tightened Dream Tag dialogue and added a conservative text width check against the two sampled lines. Verified 90 entries in 3,077 of 3,749 available bytes. Independent xdelta reconstruction and opening movie verification passed. ISO SHA-256 b3debb89713aadac4bef79c375bd95ee23617c17d2a7d8512e0e1eb1525eb8f3.
- Verified Victory Mode defeat and rematch, seven shortened diagnostic wins, English ending credits, five rewards and a persistent collection entry after reboot. Added private QA tools for arena inspection and an opt-in texture dump. No new patch or publication.

## 0.1.27 - 2026-12-31
- Added an arena texture inventory and English fan banners and broadcast labels inside eight model files and seven stage archives. The ISO and xdelta matched independently. The version with stored final DEFLATE blocks crashed in the ATRAC3 thread on the first Victory Mode load and stalled on retry. Failed diagnostic build. Do not play this version.

## 0.1.28 - 2026-12-31
- Rebuilt all seven arena archives with compressed tails and exact file lengths. Verified each changed model, ISO readback, independent xdelta reconstruction, 260 movie timestamps, 535 voice cues and 1,140 live labels. ISO SHA-256 6a1f0480c9d4f13010268bb83ef053c13e8e1cd80ca0a62990aa3f77ecf9cefa.
- Verified seven arenas with shortened private test fights and a rematch. Verified normal combat separately using Play English.cmd with live captions. Edited the Camel Clutch line, disabled local debugger pings after timeout warnings and retested startup and shutdown. See docs/coverage.md for remaining work. No publication.

## 0.1.29 - 2026-12-31
- Reviewed 90 Dream Tag source lines and revised 21 translations. All 90 passed the private emulator preview and fit checks. A separate boot confirmed the first two lines, team entrances and ordinary tag combat. The ISO differs from 0.1.28 only in story.bin. See work/ui/KMG-0.1.29/story/index.png, fit.json and docs/coverage.md.
- Reviewed six flagged voice recordings and revised SI017, LV3_07 and T_17. The optional launcher now has 537 verified cue records. Two shouts remain uncertain. No voice captions are included in the ISO.
- Verified 1,140 runtime slots, 90 live story pointers, arena sign data, all 260 opening timestamps and independent xdelta reconstruction. ISO SHA-256 9a8b52eaf50c21ea092eb0abbb4fc09c4a43fbcc03575c8181975ccc6d94ca0b. Latest ISO and ten latest deltas retained. No publication.

## 0.1.30 - 2026-12-31
- Typeset the English title and translated the rights notices. Added English lettering on three school buses, a shop and the KM6 poster. Verified 19 front-end textures and their packed copies with unchanged palettes, and confirmed the poster in live memory.
- Tested a portable INI cold boot, title, menu, Dream Tag dialogue and tag match. All 1,140 runtime slots, independent xdelta reconstruction and 260 opening timestamps passed. ISO SHA-256 f8f1ecc3c5399e93b4e12a14ea64e5025983e6598fec254cf565f8454edea633. No publication.
- Updated 549 total voice captions, checked prefix identification offline and verified all cue midpoints with simulated playback. Packaged the local kit, including a source-preserving patch helper. The caption launcher now works without an original image after patch creation.
- Checked all 475 Kinkeshi detail screens through isolated previews. Resolved the first-run no-save dialog timing in the Windows launcher and confirmed live captions in a clean kit directory. Final kit SHA-256 1ac6ccc71f4cf75c41228de90642a09ccbf70639b8c7c4423d5dcad030183e25.

## 0.1.31 - 2026-12-31
- Localized the PSP library icon, save icon and the wrestler-name pattern on the third save background. The cropped ends of names in that pattern are inferred. The original forehead emblem is retained on the first background.
- Reconstructed the 352,321,536-byte ISO independently and confirmed that only the three fixed PNG slots changed from 0.1.30. All 260 opening timestamps and 19 front-end textures passed. Checked the 26-file local launcher kit with invalid and valid inputs. Nothing published.
- In a fresh private PPSSPP directory the INI alone gave an English no-save prompt and all 1,140 strings matched. An ordinary save and load succeeded. The save contained the translated icon and third background. CPU Elimination Battle reached combat.

## 0.1.32 - 2026-12-31
- Corrected the fixed five-on-five instruction to "Pick fighters in order." Verified the second pick, a full first team, Kinkeshi prompt and active player match on the new image. Only two identical 1,368-byte texture slots changed.
- Confirmed all 503 nonblank move terms fit in 126 diagnostic previews on 0.1.30. The command bytes are unchanged through 0.1.32.
- Verified independent patch reconstruction, local kit, 260 opening timestamps, 19 front-end textures and 1,140 runtime slots. Retained one English ISO and ten recent deltas. No publication.
- Follow-up QA on the same image reached a four-fighter Singles Tournament match. Compared all 48 actions across both control layouts on 30 captured pages. Eighteen actions had the expected button changes.
- Verified two local PPSSPP peers through wireless discovery, challenge, Singles combat, pause, move list, return, Tag Tournament selection and disconnect. A late acceptance left one emulator waiting until restarted. Added local test tools and coverage notes. The kit is unchanged.
- Reviewed both copies of 200 credits. Added a source fingerprint check and marked the C160 reading as inferred. Revised LV3_43, T_18 and T_19. All 555 AT3 cue midpoints passed. Verified the updated local kit offline and in a fresh live PPSSPP run at Denen Coliseum. ZIP SHA-256 926745ac82701dbd317a71f4cd509f2bbd4f080be8ef4d68beb92f2c17d89236.
- Found a separate PPVA bank family with 591 voice samples. Added local extraction and verified the boundaries. Move and corner calls in these files require separate caption handling.
- Auditioned 645 populated PPVA slots. The launcher now captions 194 spoken calls including the line in effects slot 84. Verified 183 unique triggers and all 749 total caption midpoints in the extracted kit. Confirmed corner calls, introductions and Ramenman's attacks in a live Grand Canyon match. The final 27-file archive SHA-256 is b7ef121e9f512c5dda139a6b49428713f427410d811ff058a73c8d91d2298b78. The ISO and delta are unchanged. No publication.
- Added movie_audit.py and ram_review.py. Reviewed both movies and five live memory snapshots. Both audio payloads and the entire ending matched the source. Checked 25 opening cues, 121 ending images and 1,140 runtime entries. Reverified the patch reconstruction, kit contents, credits and 749 caption midpoints. No binary changes or publication.
- Expanded model QA to all seven stage archives, including the archive-only KM5T_200 model. Verified 22 edited texture instances against declared regions. Reviewed animated stage frames and 115 unique non-stage textures. Documented unclear signage and retained costume markings. The local 0.1.32 binaries are unchanged.

## 0.1.33 - 2026-12-31
- Translated nine stat messages and 13 special-move frames across four GIM effects. Kept the original arrows, timing and palettes. Verified all other ISO bytes against 0.1.32 and fixed three texture edges before packaging.
- Added complete loose and packed GIM frame inventory, reassembled background sheets and effect proofs. Checked 16 effect textures in memory during a normal tag match. Six numbered frames remain disc-only checks.
- Updated the local launcher and rebuilt the 27-file kit. Verified clean patch reconstruction, startup, captions and resources. No publication.

## 0.1.34 - 2026-12-31
- B01 shortened both clipped control labels to Skill. Verified after cold boot and cleared three Victory Mode encounters with an isolated HP assist.

## 0.1.35 - 2026-12-31
- B02 corrected the shared four, six and eight entry tournament hints. Verified in both formats.

## 0.1.36 - 2026-12-31
- B03 shortened the Ropes value to Barbed to clear the arrows. B04 corrected the CPU match confirmation to refer to the lineup. Verified all four fixes on 0.1.36, completed a Singles Tournament and archived 417 screenshots in work/playtests/KMG-20261231-131835. The ISO and xdelta payloads match 0.1.33. Use the latest runtime translation. No release.

## Repository setup for 0.1.36
- Added the contributor guide, noncommercial licenses and local launcher template. Verified the ISO, delta and PPSSPP text against a clean checkout. No game data or release package is included.

## 0.8.0 - 2026-12-31
- First public PSP release. Includes the verified 0.1.36 translation, a full ISO delta, PPSSPP runtime text and an optional Windows caption launcher. Added Retro Trans Automatic installation instructions.
