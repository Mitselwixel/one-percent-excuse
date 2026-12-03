# BUILD_LOG — The One Percent Excuse

- 3 Des 2026 ~07:26 WIB (fresh worker run for scheduled task
  `makefun-onepercent-rebuild`, post-opening): bounty opened 3 Des 2026
  07:20 WIB, closes 5 Des 2026 07:20 WIB. Prize $2 total, 6 paid places
  (1st $0.69, 2nd $0.48, 3rd $0.33), sponsor paddlepop. Free entry.
- No pre-opening build existed: screening 06:33 WIB deliberately built
  nothing before the bounty opened. All files in this repo were authored
  fresh in this post-opening session (07:26 WIB onward).
- GitHub repo `Mitselwixel/one-percent-excuse` created 3 Des 2026,
  after the bounty opened.

## Candidates (all fresh, authored in this session)

1. (123 chars) "I held 1% through his entire meeting just to die
   mid-sentence, so his last words to the client were 'as you can see
   on my—'" — good timing turn, but the payoff lands on the user, not
   the laptop's own voice.
2. (142 chars) "I wasn't dying at 1% — I was stalling, and I timed my
   last breath for the exact second he said 'don't worry, I've got
   plenty of battery left.'" — CHOSEN. The turn is the laptop's: it
   wasn't dying, it was stalling on purpose, and it times its death to
   punish the user's hubris. First person, its own battery, its user,
   its last moment, one breath.
3. (133 chars) "One percent isn't a warning, it's my resignation letter
   — I watched him ignore me for three hours and picked this exact
   second to go." — strong voice, but "resignation letter" is a
   one-note metaphor with no second beat.
4. (108 chars) "I survived three years of tabs he never closed, and I
   chose to die at 1% right as he typed 'final_final_v2'." — funny,
   but too close to the save-your-work gag the brief rules out.
5. (117 chars) "At 1%, I realized I wasn't his laptop at all — I was
   his portable heater with a screen, and he never once thanked me."
   — nice image, but no real turn: it states a feeling, it doesn't
   do anything.

## Final line

"I wasn't dying at 1% — I was stalling, and I timed my last breath
for the exact second he said 'don't worry, I've got plenty of battery
left.'" (142 characters, single line, original — no charger-cable,
save-your-work, or update gag; the laptop weaponizes its own death.)

## main.py

- stdlib-only, deterministic, self-checks (1–200 chars, single line,
  not only whitespace, no leading/trailing whitespace, byte-identical
  round-trip), writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`, chmod 0644
  on the file only (never on `/output` itself).
- Local run: `MAKEFUN_OUTPUT_DIR=/tmp/onepercent-out python3 main.py`
  passes; output verified 142 characters, one line, mode 0644.
- Files: `main.py`, `README.md`, `BUILD_LOG.md`, `LICENSE` (MIT),
  `owner.json` and `.makefun/owner.json` (wallet
  `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K` — the `.makefun/`
  copy is what the kit's `repo_owner` check asks for).
- Bundle + submit NOT done by this worker — handled top-level after
  this run, per the task brief.
