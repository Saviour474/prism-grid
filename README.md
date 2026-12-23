# PRISM GRID

A sleek dark neon 9×9 block puzzle game for Android (offline APK) and web.

## Download Android APK

**[Download PrismGrid.apk (v1.0 · ~250 KB)](https://github.com/Saviour474/prism-grid/raw/refs/heads/main/PrismGrid.apk)**

- **Package:** `com.prismgrid.game` (`v1.0`)
- **Compatibility:** Android 6.0+ (`minSdkVersion 23`, `targetSdkVersion 35`)
- **Permissions:** None (100% offline; scores and audio preferences save locally)

### How to Install
1. Tap the download link above on your Android phone to download `PrismGrid.apk`.
2. Open the downloaded file from your notifications or file manager.
3. Allow **Install unknown apps** if prompted.
4. Because the APK is self-signed, Play Protect may show an unrecognized-app prompt — tap **Install anyway** to install and play.

## Features
- **Row, Column & 3×3 Box Clears:** Strategic 9×9 grid with combo multipliers (`DOUBLE`, `TRIPLE`, `PRISM BREAK!`) and consecutive **Streak** bonuses.
- **Classic & Rush Modes:** Endless high-score chase or 2-minute timed sprint, with separate saved best scores.
- **Clear-Line Anticipation & Effects:** Completing rows, columns, and 3×3 boxes pulse before drop, followed by sweep beams, shatter particles, shockwave rings, and micro-shake.
- **Power-Ups & Hint:** Earn **Blast** (3×3 explosion) and **Reroll** (fresh tray) charges by clearing lines, plus a free **Hint** button for the highest-value move.
- **Web Audio SFX:** Synthesized sound effects for placements, ascending pentatonic combos, blasts, rerolls, and timer ticks with a mute toggle.

## Project Structure
- `PrismGrid.apk` — Signed, zipaligned release APK (`v1` + `v2` + `v3` signatures)
- `assets/index.html` — Self-contained HTML/CSS/JS game (also playable directly in any browser)
- `src/com/prismgrid/game/MainActivity.java` — Offline hardware-accelerated Android WebView wrapper with notch/gesture safe-area insets
- `res/` — Dark fullscreen theme and adaptive glossy launcher icons (`mdpi`–`xxxhdpi`)
- `gen_icons.py` — Generates the launcher icons with Pillow
- `build.sh` — Rebuilds and signs the APK with `aapt2`, `javac`, `d8`, `zipalign`, and `apksigner`
