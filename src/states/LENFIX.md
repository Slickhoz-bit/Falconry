# Remove the "pick the longest answer" giveaway from state card packs

Files: /home/claude/states/final/XX.json (format in /home/claude/states/SCHEMA.md). These cards are already fact-checked. In 71% of them the right answer ("a") is longer than all three wrong answers ("d"), so test-takers can guess by length. Fix that WITHOUT changing any facts.

For each state:
1. Run `python3 /home/claude/states/lencue.py /home/claude/states/final/XX.json` to see the cards that stand out.
2. For each listed card, edit with a small Python script (read JSON, change, write back with indent=1, ensure_ascii=False):
   - Preferred: rewrite the 3 wrong answers so they are about as long and as specific as the right answer. Add plausible but WRONG detail in the same style (e.g. a wrong number plus a wrong condition, a wrong agency plus a wrong deadline). Each must stay clearly wrong under this state's rules (check against the card's own "a" and "why" and the other cards in the pack), and must not become partly true.
   - Also allowed: shorten "a" by moving explanatory clauses (examples, the reason, a citation) into "why", as long as "a" still fully answers the question. Never change the fact itself.
   - Never touch "q", "ref", "src", "conf". Keep answers under ~25 words.
3. Target per state: right answer longest in at most 35% of cards and shortest in at least 15%. Re-run lencue.py until you get there.
4. Run `python3 /home/claude/states/validate.py /home/claude/states/final/XX.json` → must be 0 errors.

Do not use the web. Reply with one line per state: before% → after% longest, cards edited.
