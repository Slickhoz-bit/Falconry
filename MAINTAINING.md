# Maintaining the Falconry Permit Exam app

Everything needed to change and rebuild the app is in this repo, **except the Android signing key**, which the owner keeps privately.

## Layout

| Path | What it is |
|---|---|
| `src/index.html` | **The source.** The single-file app (HTML, CSS, JS, cards and base64 images). Edit this. |
| `src/enrich/*.py` | Python lists the card sets were generated from (Illinois, WDFW, The Modern Apprentice, etc.). Reference only; the cards themselves live in `src/index.html`. |
| `build/build.sh` | Builds everything (see below). |
| `build/transform.py` | Turns the source into the offline web app: adds the manifest, CSP and theme colors, and stamps the version. |
| `build/sw.js` | Service-worker template: network first, falling back to the cache after 4 s. |
| `build/android/` | Android wrapper project (apktool format): a WebView, Back-button handling, and the alarm bridge (`smali/.../Bridge.smali`). |
| repo root (`index.html`, `sw.js`, `manifest.webmanifest`, icons, `version.json`, `Falconry-Permit-Exam.apk`, `Falconry-Permit-Exam.html`) | **Built output**, served by GitHub Pages at https://slickhoz-bit.github.io/Falconry/. Don't edit these by hand. |

## Release a new version

1. Edit `src/index.html`. Avoid printing it whole: lines contain huge base64 strings.
2. Pick the next version: `versionCode` is an integer that must go up by at least 1 (see `version.json`); `versionName` is like `2.19`.
3. Build:
   ```bash
   KEYSTORE=/path/release.jks KS_PASS_FILE=/path/KS_PASS build/build.sh 30 2.19 "What changed, in one sentence."
   ```
   Without `KEYSTORE`, only the web app is built. Commit only that if no key is available, and don't touch `version.json`'s APK fields. The first run downloads apktool and apksigner from npm into `.tools/` (git-ignored).
4. Check the printed certificate SHA-256: it must be `7cc28a68c4f83585dcf7070dab16a9edab7ccbac253dd91a0d9398b430141485`. Any other key means installed Android apps can't update.
5. Commit and push to `main`. GitHub Pages republishes within a minute or two:
   - web and iPhone users get it on their next online launch;
   - Android APK users get a banner (checked daily) or use **Check for updates**.

## The signing key

- `release.jks` (PKCS12, alias `falconry`) and its password are **not** in this repo. The owner has both (sent in the Claude chat on 2026-11-28). Ask the owner for them when an APK build is needed.
- `.gitignore` blocks `*.jks` and `KS_PASS*`. Never commit either.
- If the key is ever lost: Android users must uninstall and reinstall, which wipes progress, so tell them to make a backup code first. Web/PWA users are unaffected.

## Things that break users' data

- **The address.** Progress is stored per web address. Renaming the GitHub account or this repo, or moving hosts, orphans everyone's progress (GitHub Pages doesn't redirect renamed repos). The address is also built into every APK's update check. Don't rename.
- Changing a card's question text changes its ID (`cat_hash(question)`) and drops progress on that card. To fix wording, use the `FIX` table (by ID) or `IDKEEP`.

## Checks before pushing

- Open the built `index.html` with a local server and confirm there are no console errors.
- The app's internal tests live in the chat history. At minimum, run a mock exam, a study session and a backup/restore round trip.


## State card packs (all 50 states)
- Washington and Illinois cards live inside `src/index.html`. The other 48 states are JSON packs in `src/states/XX.json` (format: `src/states/SCHEMA.md`).
- Researched from official sources in Nov 2026, then independently fact-checked (`VERIFY.md`) and balanced so answer length gives nothing away (`LENFIX.md`, check with `lencue.py`).
- After editing a pack: `python3 src/states/validate.py src/states/XX.json`, then `python3 src/states/embed.py src/index.html src/states` and rebuild.
- Each pack's `unverified` list says what couldn't be confirmed; those are the first things to check when a state changes its rules.

## Check-by dates and the yearly recheck

Cards whose facts change every year (fees, season dates, bag limits, quotas, drawings) carry `"exp": "YYYY-MM-DD"` in `src/states/XX.json`. On or after that date the app hides the card and tells the user how many were hidden in the state notes. Rules for setting `exp`:

- Fees (incl. statutory fee caps): Dec 31 of the next year. Fines and rule-set "no fee" cards get no `exp`.
- Seasons/bag limits with a year: the day after the season ends. Seasons with no year from an agency page: Aug 1 next year. Seasons written into the rule itself: no `exp`.
- Quotas/drawings: the day after the window, or Dec 31 if open-ended.
- "Current"/"as of" statements: Dec 31 next year.

A scheduled task ("Falconry app yearly rules recheck", every July 15) re-researches cards that are expired or expiring, sets new dates, runs `validate.py`, `lencue.py` and `embed.py`, and opens a pull request `yearly-update-<YEAR>`. It does not build the APK; after merging, release normally with the signing key.
