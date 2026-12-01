# State card pack format (Falconry Permit Exam app)

Write ONE JSON file per state: /home/claude/states/out/XX.json (XX = 2-letter postal code). Then run
`python3 /home/claude/states/validate.py /home/claude/states/out/XX.json` and fix every error before you finish.

```json
{
  "state": "XX",
  "name": "Full state name",
  "program": true,                       // false if the state has no falconry program / falconry not allowed
  "agency": "Agency name",
  "agency_url": "https://... official falconry page",
  "rules_cite": "e.g. 'Title 14 CCR 670' or 'OAR 635-055'",
  "rules_url": "https://... official text of the state falconry regulation",
  "rules_amended": "latest amendment date you found, or null",
  "exam": {
    "questions": 100 | null,             // number of questions on the state written exam
    "pass_pct": 80 | null,               // passing score
    "minutes": 90 | null,                // time limit; null if untimed/unknown
    "format": "short plain description (in person / online / proctored, multiple choice, etc.)",
    "fee_usd": "text or null",
    "study_url": "official study materials URL or null",
    "notes": "anything notable (retake rules, which manual it's based on) or null",
    "src": "URL backing these exam facts"
  },
  "summary": ["5-10 one-sentence key points a test-taker in this state must know (plain language)"],
  "cards": [
    {"cat":"LAW","q":"question","a":"correct answer","d":["wrong 1","wrong 2","wrong 3"],
      "why":"1-3 sentence explanation","ref":"short citation e.g. '14 CCR 670(e)(2)'","src":"https://official source URL","conf":"H"}
  ],
  "unverified": ["things you could not confirm from an official source"]
}
```

## Card rules
- 80-100 cards per state when the state publishes enough rules; never pad with invented or generic facts. If a state publishes little, write fewer and say why in "unverified".
- Cards must be STATE-SPECIFIC: things this state's rules say (or where it differs from or adds to federal 50 CFR 21.82). The app already has ~450 general cards on birds, anatomy, behavior, equipment, training, health and these federal/general law topics, so don't duplicate them:
- What federal law of 1918 protects all native raptors?
- What federal law gives eagles extra protection?
- What federal law makes it illegal to transport or sell wildlife taken in violation of state or federal law across state lines?
- What are the three classes of falconry permit?
- When was the peregrine falcon removed from the federal endangered species list?
- Under federal rules, what raptors may be used in abatement work?
- What federal stamp do you need to hunt waterfowl with a raptor?
- Cover: agency & where the rules live; exam (format, score, retakes); permit classes, ages, residency, fees, terms, renewals; sponsors; apprentice species/age/number limits; General and Master limits; capture/take seasons, methods, limits, permits, closed areas; banding/microchips; reporting (3-186A, state reports, deadlines); facilities & inspection; required equipment; hunting licenses, seasons, quarry limits; transfers, sales, imports, nonresidents, temporary possession; release, hybrids, exotics, imprints; eagles; abatement, propagation, education/exhibition, rehab interplay; record keeping; penalties/revocation; any unique state rules.
- "cat" is one of LAW, BIRDS, PHYS, BEH, EQ, TRAIN, HEALTH. Most will be LAW; use EQ for facility/equipment rules, BIRDS for state species rules.
- Every card needs "src" (a URL to the official rule, agency page or official manual) and "ref" (section citation if one exists). "conf": "H" if the source states it plainly, "M" if indirect/older. Don't include "L" cards; put doubts in "unverified".
- Write in your OWN plain words (no copying sentences). Answers short: ideally under 25 words. Questions must make sense alone and name the state where helpful ("In Texas, ...").
- "d": exactly 3 wrong answers that are clearly wrong under this state's rules but plausible to a beginner, similar in length and style to the right answer. No "all/none of the above", no joke answers, no answer that is also true. For number questions, use nearby wrong numbers.
- No duplicate questions. Facts must be current as of 2026-11 (check amendment dates).

## Example cards (Washington)
[
 {
  "cat": "LAW",
  "q": "Which chapter of the Washington Administrative Code contains the state falconry regulations?",
  "a": "Chapter 220-420 WAC. It supersedes any WDFW web page or handout.",
  "d": [
   "Chapter 220-413 WAC, the general hunting rules.",
   "Chapter 77.15 RCW, the fish and wildlife enforcement code.",
   "Chapter 220-450 WAC, the wildlife rehabilitation rules."
  ],
  "why": "Each state writes its falconry rules into its administrative code. Washington's are all in one chapter, 220-420 WAC, and when a pamphlet or web page disagrees, the WAC wins.",
  "ref": "WAC 220-420"
 },
 {
  "cat": "LAW",
  "q": "Which two agencies jointly regulate falconry in Washington?",
  "a": "The U.S. Fish & Wildlife Service (USFWS) and the Washington Department of Fish & Wildlife (WDFW).",
  "d": [
   "WDFW and the Washington State Department of Agriculture.",
   "The U.S. Forest Service and WDFW.",
   "USFWS and the U.S. Department of Agriculture (APHIS)."
  ],
  "why": "Raptors are migratory birds, so the federal government (USFWS) sets the minimum standards. The state (WDFW) runs the permit program and can add stricter rules.",
  "ref": ""
 },
 {
  "cat": "LAW",
  "q": "Since January 1, 2014, who issues falconry permits: USFWS or the state?",
  "a": "The state (WDFW) only. The separate federal falconry permit was eliminated; states with USFWS-certified programs issue permits under the federal standards (50 CFR 21.82, formerly 21.29).",
  "d": [
   "Both. You need a federal permit and a state permit.",
   "USFWS only; the state issues a hunting license.",
   "The state only for apprentices; USFWS for General and Master."
  ],
  "why": "The federal falconry permit was phased out on January 1, 2014. Now each state with a certified program issues a single permit that meets federal standards.",
  "ref": "50 CFR 21.82"
 },
 {
  "cat": "LAW",
  "q": "How does the WAC define 'raptor'?",
  "a": "A migratory bird of Order Falconiformes or Strigiformes listed in 50 CFR 10.13, including bald and golden eagles.",
  "d": [
   "Any bird of prey kept for hunting, native or exotic, excluding eagles.",
   "A bird of Order Accipitriformes only.",
   "Any hawk or falcon, but not owls."
  ],
  "why": "'Raptor' in the rules means the hawks, falcons, eagles and owls on the federal migratory bird list, the two old orders Falconiformes and Strigiformes, eagles included.",
  "ref": "WAC 220-420-010"
 }
]
