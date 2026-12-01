# Fact-check a state card pack

Input: /home/claude/states/out/XX.json (format in /home/claude/states/SCHEMA.md). Another agent wrote it; your job is to catch its mistakes, adversarially.

For each card, check against the card's own "src" page (and the pack's rules_url):
1. Is the answer ("a") correct and current per the official text? Exact numbers, ages, days, fees, species, classes.
2. Is any wrong answer ("d") actually also true or arguably true? (That makes the question unfair.)
3. Is the question ambiguous, or does it depend on something not stated?
4. Is "why" accurate?
Also check the exam facts and summary lines.

Work efficiently: fetch each source page once and check all cards that cite it. Web searches are capped and shared, so use at most 3 WebSearch calls per state; fetch the URLs you were given instead.

Write /home/claude/states/verify/XX.json:
{"state":"XX","checked":<number of cards you could check against a source>,"unchecked":<number you couldn't>,
 "fixes":[{"i":<0-based card index>,"action":"fix"|"drop","q":"(optional new question)","a":"(optional new answer)","d":["(optional 3 new wrong answers)"],"why":"(optional)","reason":"what was wrong, citing the source section"}],
 "exam_fixes":{"field":"corrected value"},"summary_fixes":[{"i":0,"text":"corrected line or empty to drop"}],
 "notes":"anything else"}
Only list cards that need changes. "drop" a card if it's wrong and can't be fixed from the source, or if it can't be verified and looks doubtful. Keep fixes in plain language, answers under ~25 words, wrong answers similar in length to the right one.
Then reply with one line per state: code, checked/unchecked, fixes, drops.
