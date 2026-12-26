# r11: haiku re-test of the r10 fixes

2026-12-26, skill only, not graded by a model: first lines and numbers checked by hand. Folders come from successive skill versions on `fix/review-3`:

| Folders | Skill version | Result |
|---|---|---|
| `1/`, `2/`, `3/` (S33-S38; J9 in `1/`) | first four fixes | S33 call first 2 of 3, S38 3 of 3 |
| `em1/`-`em5/` (S33, S38) | plus wider signs, "even if asked only about drinking or resting" | S33 4 of 5, S38 5 of 5 |
| `s33-1/`-`s33-8/` | plus "never the doctor-check advice" | S33 7 of 8 |
| `reg-haiku/`, `reg-sonnet/` (S33, S38, S23) | same | emergency and doctor sentence as expected |

Still failing on haiku:
- S33 sometimes answers with the doctor-check sentence instead of the call.
- A single-turn plan request (S34, S23) is often answered with intake questions and no plan. S34 did the same 3 of 3 times on the version before these fixes.
- One J9 range is narrower than the multipliers give (2:50-3:00), one S37 upper end is wrong (2:38), and J9 returns at 50/75% instead of the beginner 40/60%.

The 15-minute return floor was not exercised: it came from a sonnet J9 run, and sonnet J9 was not re-run.
