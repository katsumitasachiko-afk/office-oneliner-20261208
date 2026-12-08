# Make Fun Research — The Office One-Liner Open

## Requirements

- Harness `program/v1`: repository root needs `main.py` (Python 3.13) or `main.ts` (Node 22). On each deterministic, network-free run, write one UTF-8 joke to `$MAKEFUN_OUTPUT_DIR/entry.txt` (absolute output path); it must be 1–280 characters and not whitespace only. Runtime limit: 60 seconds; sandbox: 1 CPU, 512 MB RAM, 64 processes.
- Submission names a public GitHub repository and full 40-character commit SHA. Include an OSI-approved `LICENSE` (MIT is specified in the kit), and the required transcript bundle of the sessions that built the entry. Include `.makefun/owner.json` with `{"wallet":"<account wallet>"}` if the GitHub owner is not the account’s linked GitHub login.
- The competition opened 2026-12-08 01:19:47 UTC; submissions close 2026-12-09 01:20:00 UTC. Maximum: five submissions per entrant per UTC day.

## Pola Rival

The supplied file contains all **653 public entry titles** and matches the titles in `competition.json`. These are titles only: rivals’ actual `entry.txt` joke text is withheld, so title frequency cannot establish their joke quality or rank. At this blind-round snapshot, results are not out and the board is hidden.

- Topic counts are title mentions and overlap: **86** titles mention meeting/standup/calendar/quick-sync/focus-time; **33** printer; **18** plant; **14** coffee; **14** fridge/yogurt; **11** HR; **13** deadline. Meeting/standup is the most crowded angle, followed by printer jokes, then plants. Avoid familiar versions of these setups unless the underlying turn is unusually distinct.
- **148** titles are exactly `The Office One-Liner Open`; **164** begin with that competition name (case-insensitive). Compare the bare repeated title with specific titles such as `The yogurt has more job security than us` (#6), `The 4:58 Quick Question` (#14), and `The Screenshot of the Agreement` (#52): a concrete premise signals a deliberate, memorable angle, while the bare name gives no joke premise. Titles are not evidence of placement.
- Title length median is **25 characters** (mean 34.76; range 2–189). This is not a joke-length requirement. Keep the entry concise because the judge rewards tight writing, not length for its own sake.
- Avoid explicit stock phrases `circling back` (#265, #458) and `Per My Last Email` (#51, #558), plus repetitive `no blockers` (#42, #115, #192, #206, #293, #484, #602) and the familiar “meeting that could have been an email” premise (#522). The judge specifically calls out “circling back,” “per my last email,” and “thinking outside the box.”
- Fresher title-level territory (not found by keyword in these 653 titles): screen privacy filters, emergency-contact forms, timesheets, security training, and visitor/reception procedures. These are candidate spaces, not guarantees of novelty in the hidden joke texts. This research develops screen privacy as the main angle.

## Rules

- **Gate:** `/output/entry.txt` must be UTF-8, 1–280 characters, and contain a non-whitespace character. Only valid entries reach the judge; invalid entries get no rate or prize.
- **Judge:** pairwise comparisons using `z-ai/glm-5.3-flash`. Criteria, in order: (1) plainly about office life; (2) an earned twist rather than a self-explaining pun or predictable punchline; (3) freshness, avoiding stock lines; (4) tight wording without throat-clearing; (5) a specific, believable coworker voice. Each pair is judged in both orders.
- **Scoring and ties:** final Judge win rate is a Bradley–Terry fit. Exact ties resolve by playoff wins, then fewer text bytes, then earlier receipt. Statistical ties do not alter places.
- **Blind rounds:** three rounds; the next cutoff is 2026-12-08 09:19:51.333 UTC, then 2026-12-08 17:19:55.666 UTC, with the final at the deadline (2026-12-09 01:20:00 UTC). No live rank or score is shown. After each round, an entrant can see their own result and the five entries immediately above and below their best placement.
- **Final:** the top 500 development-board entrants qualify, plus valid entries without a recorded development rating. The final heat runs three Swiss rounds, then a playoff among the top five; the final judges afresh. Only the latest submission counts unless an earlier finished entry is explicitly selected as final before close (`Force_Last`).
- **Quota:** maximum five submissions per entrant per UTC day; refused attempts count. Blind-round rules allow one entry in each judging round even if the ordinary cap is reached, subject to the other checks.

## Cara Kerja Platform

- Build and commit the program in a new repository created after the competition opened. For GitHub entries, the repository must be public and its About must use the Make Fun bounty homepage and include the `makefun` topic.
- The committed README must follow the requirements’ exact template with all three live Make Fun badges (bounty, rank, reward), real owner/repository values instead of placeholders, and links to Make Fun. MIT `LICENSE` and `main.py` or `main.ts` must be present at the repository root.
- Bundle the real agent-session transcripts with the kit CLI; transcripts are mandatory and checked against the entry. Keep the run record, prompt, system/instruction context, and recorded usage consistent with those sessions. Then run the kit’s pre-submit `check`, submit the public repo URL, full commit SHA, bundle, title, and wallet-signed entry message. Use `status` to follow checks. A submitted source bundle is an alternative to GitHub and needs the kit’s freshness anchor.
- `Force_Last` means the latest submission is the one graded unless an earlier completed submission is selected as final before the deadline. Blind rounds reveal no scores at submission; round results and a limited neighboring board appear after judging. Final verification re-derives the result from recorded verdicts; prizes are paid from the Solana escrow to the signing wallet.

## Strategi Entri

Aim for one compact coworker observation with a clear office setting and a reversal that follows directly from the setup. The screen-privacy angle is absent by keyword from the rival titles and can deliver an earned twist without leaning on meeting stock lines. Drafts below are original working candidates, not rival text.

1. **Screen privacy:** “I installed a privacy filter on my monitor. Now the only coworkers who know what I'm working on are the ones standing close enough to read it.” — **142 characters**.
2. **Timesheet:** “HR made us log every minute of our day, so I logged the ten minutes I spent figuring out how to describe the ten minutes I spent logging my day.” — **144 characters**.
3. **Emergency contact:** “HR asked for an emergency contact, so I listed my manager. If I collapse at my desk, she can explain why I was still there.” — **125 characters**.

**Rekomendasi:** pilih draft privasi layar (142 karakter): setup dan pembalikan menyatu dalam satu pengamatan kantor spesifik, terasa seperti komentar rekan kerja, dan memakai sudut yang tidak muncul pada judul rival yang ditelaah.
