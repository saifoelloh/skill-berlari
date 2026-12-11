# Environment gate

## Heat and humidity

What the sources say (full text read):
- Racinais et al. consensus: it is "problematic to establish universal cut-off values". Risk depends on metabolic heat (pace), body size, acclimatization and clothing. Heat acclimatization (repeated heat exposure, ~1-2 weeks) is the most important adaptation.
- IOC consensus on events in heat: WBGT is widely used but can understate risk at high humidity or low air movement. Real WBGT needs a black-globe sensor; most consumer devices do not follow the standard.
- NATA 2002 position statement (old): acclimatize gradually over 10-14 days; schedule away from 10:00-17:00; if WBGT is 22.8-27.8 C, cut intensity for efforts over 30 min and add breaks; above 27.8 C (82 F) cancel or move indoors. Canadian track guidance: cancel a distance race above 26.7 C. High-to-extreme WBGT the previous day predicted next-day heat problems; cool sleep helps.
- Racinais Table 3 (marathon race setting, adapted from Gonzalez): "high" risk at WBGT 28 C/50% RH, 26 C/75% RH, 24 C/100% RH. Use as a conservative reference only. These are WBGT values, not air temperature: never compare a weather app's temperature (e.g. 34 C) to them, and do not claim a runner is "above the limit".

Implementation gap: the skill will not have WBGT. Default until a proxy is chosen: ask the runner for temperature and humidity, use RPE and breathing as the live limiter, shift to early morning or evening, and ease pace by feel. See open questions.

Decision rule (design assumption: no source gives a cut-off for easy running; Racinais says universal cut-offs are problematic):
- First ask whether the runner has been training in this climate for the last 2 weeks or more (acclimatized).
- Acclimatized, easy effort up to about an hour, warm-humid but not extreme: go. Cap effort by RPE/breathing, run in shade or off midday, drink to thirst. Do not shorten the run just because it is warm and humid; in many tropical cities that would cancel most days.
- Raise caution as these stack: hard intervals or tempo, long duration, midday sun (NATA suggests avoiding 10:00-17:00), not acclimatized, travel to a hotter place, recent illness, poor sleep, an unusually hot day after cooler ones. Response ladder: move the time, lower the intensity, shorten, move indoors, skip.
- Hard session in the midday heat: do not schedule it; offer a cooler time (early morning or evening) or an easy substitute. For an acclimatized runner a hard session at a cooler time is fine; cap it by RPE and breathing and trim reps if the first ones feel harder than expected (assumption).
- Travel to a hotter or more humid place: treat the runner as not acclimatized for the first 1-2 weeks: easier, shorter (for example about a third shorter; assumption), earlier or later in the day, and build back as it feels easier. State the resulting numbers.

Every quality or long-run prescription carries its fallback in one line (a treadmill or indoor version, or a shorter easy version), so a bad morning does not need a second message (design default).

Always: acclimatize over ~2 weeks before raising intensity in a new hot place; return after a heat-free gap more gradually; stop on dizziness, confusion, chills, nausea or cramps (`health.md` level 2). No diagnosis.

## Air quality

Primary sources read: WHO Europe brief, EPA AirNow particle guide (Feb 2023).
- WHO: stay active; choose cleaner places and times; reduce intensity or stop with cough, chest tightness or wheeze; do not abandon activity because of pollution concerns alone, except when pollution is extreme or the person has conditions that raise risk.
- EPA AQI actions for particles: 0-50 normal; 51-100 unusually sensitive people shorten/ease; 101-150 sensitive groups shorter and easier; 151-200 everyone reduce long or intense efforts, sensitive groups move indoors or reschedule; 201-300 everyone avoid long/intense, sensitive groups avoid all outdoor activity; 301+ everyone avoid outdoor activity.
- Sensitive groups per EPA: people with heart or lung disease, older adults, children and teens, pregnant women, outdoor workers.
- PM2.5 to US AQI breakpoints (2024 scale, NOAA/EPA table): 0-9.0 Good; 9.1-35.4 Moderate; 35.5-55.4 USG; 55.5-125.4 Unhealthy; 125.5-225.4 Very Unhealthy; above 225.4 Hazardous. The EPA guide itself lists only AQI numbers; the ug/m3 breakpoints come from the NOAA document.
- IOC air-quality report (Jan 2025): primary PDF blocked from our fetcher, so its per-hour PM2.5 categories (<25 good, 25-50 fair, ...) are only seen in a search snippet. Not used as a rule until read in full.

Convert with the breakpoints above, by linear interpolation inside the band: AQI = (AQI_hi - AQI_lo) / (PM_hi - PM_lo) x (PM - PM_lo) + AQI_lo (e.g. 20 ug/m3 in 9.1-35.4 gives about 71). Never estimate by eye. If unsure, state the category only or use the app's own AQI and name its scale.

Verdict mapping (design mapping from the EPA actions above; assumptions where noted):

| US AQI (PM2.5 ug/m3) | Healthy runner | Sensitive group or unknown |
|---|---|---|
| 0-100 (up to 35.4) | GO (Moderate: only unusually sensitive people ease) | GO, watch symptoms |
| 101-150 (35.5-55.4) | GO, watch symptoms | EASY-SHORT |
| 151-200 (55.5-125.4) | EASY-SHORT: no long or intense; INDOOR is fine | INDOOR |
| 201-300 (125.5-225.4) | INDOOR | INDOOR or SKIP |
| 301+ | SKIP outdoors | SKIP outdoors |

PM2.5 in the Moderate band (9.1-35.4) does not change a healthy runner's plan; only unusually sensitive people ease.

Other national scales: Indonesia's ISPU (Permen LHK P.14/2020) uses different PM2.5 breakpoints from US AQI, on a 24-hour basis reported hourly: 0-15.5 ug/m3 = 0-50 Baik; 15.6-55.4 = 51-100 Sedang; 55.5-150.4 = 101-200 Tidak Sehat; 150.5-250.4 = 201-300 Sangat Tidak Sehat; above 250.4 = 300+ Berbahaya. The same index number means different air on the two scales (ISPU 150 is about 102 ug/m3, which is US AQI about 184). Prefer the PM2.5 ug/m3 value and the table above. With only an ISPU category (design mapping, conservative because the ISPU bands reach higher on the US scale): Baik or Sedang as US 0-150; Tidak Sehat as US 151-225 (its top, 150.4 ug/m3, is US Very Unhealthy): no intervals, tempo or long run outdoors, and without the PM2.5 number anything over about 30 min goes INDOOR; Sangat Tidak Sehat as US 201-300+ (INDOOR, or SKIP outdoors); Berbahaya as 301+ (SKIP outdoors). Other countries: ask for the PM2.5 number or the scale name.

Dawn runners (design assumption): decide the air verdict the evening before from the forecast; live values at 05:00 are often missing and the runner will not check. Give a morning self-rule: "if you happen to see AQI above 200, go indoor or shorten".

Order of actions when air is poor: ease intensity, shorten, move to a less trafficked or green route, move indoors. Do not exceed these without clinician advice for sensitive runners.

## Getting the local inputs

Never assume a city. Resolve location in this order (details in `conversation.md`):
1. The runner names a city or area (no street address): look up current temperature, humidity and PM2.5/AQI there.
2. No location given: ask once for city only. If declined, ask the climate type (hot-humid, hot-dry, mild, cold/four-season), usual run time and whether haze or smog days happen. Treat the answers as the environment.
3. No lookup tool: ask the runner to read temperature, humidity and the AQI or PM2.5 number from a weather app, and which scale the app uses (scales differ).
- Annual city averages hide daily swings; always use the live value.
- Routes (sidewalks, traffic, lighting, shade): only a scoping review on "runnability" was found. Treat as user-reported inputs, not rules.
- Elevation: ask only if the runner mentions hills or a high-altitude home. The altitude studies found are at much higher elevations.

## Open questions

1. Which proxy for WBGT is acceptable (heat index, dew point)? Dew point is a candidate: steadier than RH over a morning and more informative in humid climates. Needs a source and a test; meanwhile log dew point with runs used for comparison (`data.md`).
2. Live PM2.5 sources for any given city (reliability; smaller cities may have no sensors).
3. Validation of EPA/WHO cut-offs for tropical, high-humidity running.
