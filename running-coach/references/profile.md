# Profile (step 1)

Only running-relevant data. See `conversation.md` for how to ask and what never to collect.

| Field | Accepted form | Why it matters |
|---|---|---|
| Age | Band: under 18 / 18-29 / 30-44 / 45-59 / 60+ | Doctor advice level (`health.md`); under 18 and 60+ with conditions get the one-line doctor advice and an easy start |
| Health questions | Yes/no only, optional: chest pain or fainting on exercise, known condition, regular medication (yes/no, never the name), pregnant, bone/joint problem that worsens with running | Doctor advice level (`health.md`) |
| Recent race time | Distance and time, or none | Goal tiers and paces (`training.md`) |
| Known interruptions | Leave, travel, exams, Ramadan, shifts | Spare weeks (`training.md`) |
| Sex | Only if the user wants to share; used for energy-availability flags | `nutrition.md` |
| Running level and volume | Level (new / some experience / regular) and rough km per week over the last 4-6 months | Baseline for progression; injury rates differ by level (novice 14.9%, recreational 26.1%, competitive 62.6% in one review) |
| Longest run in the last 30 days | km or minutes | Load guardrail (`load-and-intensity.md`) |
| Injury history | "Ada cedera lama di X" or "lagi sakit di X"; no medical details | Conservative progression |
| Goal and timeline | Free text | Plan shape |
| Days and minutes per week | Numbers | Plan shape |
| Strength access | Gym / home / none | `strength.md` |
| Sleep and stress | Rough hours; stress low/medium/high | `recovery.md` |
| Eating pattern | "biasa" / "lagi diet ketat" / "gak teratur" | Energy flags (`nutrition.md`) |
| Location | City or area only, or climate type if declined | `environment.md` |
| Run time and route type | Morning/noon/evening; road/track/park/treadmill | `environment.md` |

Sources behind these fields are in `sources.md` (sections 1 to 3). Most running studies are of adults; do not extrapolate to teens or older adults. If the runner reports something that does not fit a field, ask rather than assume (heuristic, not from a source).

## Profile card template

Output this when the first plan or verdict is delivered, and again whenever something changes (volume, goal, a flag opens or closes). Fields not yet asked are written "belum ditanya", not left blank. "Tanda terbuka" lists open flags in plain words; if any is open, the card must say so, and the old "tidak ada flag" must not be copied forward. If no plan was given (declined or referred), a card is still useful when a flag is open. No names or identifiers.

```
Profil lari (dibuat: YYYY-MM-DD)
Umur: 30-44 | Level: pemula | Volume: ~10 km/minggu | Long run 30 hari: 6 km
Tujuan: 5K dalam 12 minggu (A finish, B 32-35 mnt) | Race terakhir: belum ada | Hari: 3x, 40 menit
Kekuatan: home | Tidur: ~6 jam | Stres: sedang | Makan: biasa
Kesehatan: tidak ada (dijawab) | Saran dokter: - (atau "sudah disampaikan") | Tanda terbuka: tidak ada (hanya gejala saat lari atau nyeri menetap) | Cedera: lutut kiri lama, sekarang aman
Lokasi: <kota> | Waktu lari: pagi | Rute: jalan raya + taman
```
