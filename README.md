# Falconry Permit Exam

Study app for the falconry permit written exam in **all 50 US states**: about 450 general cards (birds, anatomy, behavior, equipment, training, health, federal law) plus each state's own law cards and exam format. Pick your state in the app.

A free study app for the falconry permit written exam: spaced-repetition flashcards, practice tests and full mock exams. It covers general falconry knowledge plus the **Washington** (WAC 220-420) and **Illinois** (17 Ill. Adm. Code 1590) rules.

**Open the app:** https://slickhoz-bit.github.io/Falconry/

## Install it (do this before you start studying)

- **iPhone:** open the link in **Safari**, tap **Share**, then **Add to Home Screen**, and always open the app from that icon. Progress in a Safari tab and in the home-screen app are kept separately, and deleting the icon deletes its progress.
- **Android:** open the link in **Chrome** and tap **Install app** (or ⋮ → Add to Home screen). This version updates itself.
- **Already using the Android APK?** Keep it. It checks for updates once a day, and you can tap **Today → Settings → Check for updates**. New users should use the link above instead. ([APK download](Falconry-Permit-Exam.apk) for existing users.)

After the first visit it works offline. Your progress is saved only on your own phone; nothing is uploaded. Use **Today → Settings → Back up / restore progress** now and then: email the code to yourself.

## Checking the Android app is genuine

Every real version of the Android app is signed with the same certificate. Its SHA-256 fingerprint is:

```
7C:C2:8A:68:C4:F8:35:85:DC:F7:07:0D:AB:16:A9:ED:AB:7C:CB:AC:25:3D:D9:1A:0D:93:98:B4:30:14:14:85
```

To check a downloaded APK on a computer with the Android SDK: `apksigner verify --print-certs Falconry-Permit-Exam.apk` and compare the "SHA-256 digest" line.

**If Android says an update "conflicts with an existing package" or "isn't compatible", don't uninstall the app you have.** Uninstalling erases your progress, and that warning can mean the download wasn't genuine. Open an issue here instead.

## What's inside

- About 700 flashcards across birds, anatomy, behavior, equipment, training, health and law. Each has an explanation and a link to its source.
- Spaced repetition (FSRS), with flashcard or multiple-choice study.
- Full mock exams: Washington is 178 questions in 90 minutes; Illinois is 100 questions. You can flag questions, review every answer and keep a score history. You're "ready" at 88%+ on your last two mocks with 90% of the cards studied.
- A weak-spots drill, a photo ID quiz and a key-numbers drill.
- A readiness estimate, a daily reminder, and backup and restore.

## Sources

- Washington: Chapter 220-420 WAC and WDFW's exam topics, inspection form and permit conditions.
- Illinois: 17 Ill. Adm. Code Part 1590.
- Federal: 50 CFR 21.82.
- The NY DEC Falconry Examination Manual.
- Facts from The Modern Apprentice (themodernapprentice.com), written in our own words. That site's text and photos are © Lydia Ash and are not reproduced here.

Bird photos are from Wikimedia Commons, USFWS and similar free sources, credited in the app.

**Unofficial study aid.** Not affiliated with WDFW or IDNR. Not legal advice: always check the current regulations and ask your sponsor.

Maintainers: see [MAINTAINING.md](MAINTAINING.md).
