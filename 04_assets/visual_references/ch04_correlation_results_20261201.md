# Chapter 4 correlation run 1, 1 December 2026 (pilot; internal record)

Design: `00_project/ch04_pack_correlation_design.md`. Script: `ch04_correlation_analysis.py` (selftest passed before the run). Input: `ch04_structured_codes.csv` (99 rows: 40 structured media units, 49 pack-series versions, 10 GUI versions). Outputs: `ch04_correlation_results.json`, `ch04_correlation_series.csv`. Status: **[ANALYSIS] pilot result on first-pass codes; not reportable as a finding until second coding and the pre-2012 baseline exist.**

## Inputs and their limits

- Pack series: 21 series, 49 versions (VIS-0356 to VIS-0404). Coded by one AI-assisted coder (C1) from shuffled copies blind to date and series order; 3 versions judged inadequate (S-08-V1, S-12-V1, S-17-V1). The coder reported that `gradient` and `shadow_bevel` were judged liberally on small glossy wrappers, so these are the least reliable variables. Identical designs that appeared twice in the blind set (S-16 2020 and 2024 captures, S-17-V3/V4, S-13-V1/V2) received identical depth codes. Main-session spot-checks of S-08 and S-20 agreed with the depth direction; codes were not altered after unblinding.
- Dates are first Wayback captures on official sites ("in market by"). SRC-0150 shows the lag: the Frooti relaunch (S-08-V3) launched in April 2015, but its first capture on the official site is January 2020.
- Windows step (depth index by year, latest release available by 30 June): 98/2000/Me 2; XP 4; Vista and 7 5; 8 0; 10 1; 11 0. The Windows 8, 10 and 11 screenshots are labelled "-like" in the GUI codes (build unverified).
- Coverage: only 2 series were on official sites by 2006 to 2008, and 10 or more only from 2012. The XP and Vista periods are effectively unobserved for packs.

## Results (as computed)

| Test | rho | permutation p | n |
|---|---|---|---|
| Unit level: each dated media unit's depth index vs Windows step in its year | -0.037 | 0.756 | 75 units |
| Year level: mean pack depth (versions in market) vs Windows step, 2006 to 2025 | -0.315 | 0.179 | 20 years |
| First differences (change vs change) | 0.072 | 0.776 | 19 years |

Redesign timing (drop of two or more in depth index): 2006 to 2011, 1 redesign observed, 0 depth-reducing; 2012 to 2018, 13 redesigns, 1 depth-reducing (S-20 Roses, captured 2017). The second event is S-08 Frooti (captured 2020; launched 2015 per SRC-0150). Fisher's exact p = 1.0: the baseline window has one redesign, so the test has no power.

Year-level pack mean depth ranges from 0.83 to 2.03 and peaks in 2012, the year Windows dropped to 0. It does not fall after 2012.

## Per-series paths (depth index, by first-capture year)

Falls: S-01 Milano 1.0 to 0 (2013); S-08 Frooti 3 to 0 (2015 launch); S-13 Mad Angles 2 to 1 (2024); S-19 Corn Flakes 2 to 1 (2015); S-20 Roses 3 to 1 (2017).
Stable: S-02, S-03, S-04, S-05, S-06, S-09, S-10, S-11, S-14, S-15, S-17, S-18.
Rises (contrary cases): S-07 Real 2.5 to 3 (2025); S-21 Crunchie 2.5 to 3.75 (2019). S-16 Doritos has no codable early version and is 3 in 2020.

## Reading (researcher to judge)

- On this pilot, pack depth cues do not move with the Windows step at year or redesign level. This is a null result with a contrary year-level sign, not evidence against the hypothesis in general. The sample cannot see the XP to Windows 8 transition, because pre-2012 pack versions are scarce, and depth timings are bounded by site lag.
- Category convention is a visible rival: snack and confectionery bags (Bingo, Doritos, Crunchie, Nimkin) keep gloss, gradients and shadowed wordmarks into the 2020s, while dairy and staples (Amul, Mother Dairy, Bisleri) are flat throughout.
- The one documented redesign reason (Frooti, SRC-0150) cites youth relevance and contemporary look, with digital brand building alongside; it names no screen or interface reason.

## What would make the test informative

1. Pre-2012 pack versions: archive photographs, museum records or trade press with dates, to give the 2006 to 2011 baseline at least 10 redesigns.
2. Launch dates (rank 1 or 2 evidence) in place of capture dates for each redesign.
3. A second, human coder on at least 20 per cent (10 versions), with Krippendorff's alpha per variable; drop variables below 0.667 from tests.
4. Verified Windows 8, 10 and 11 builds for the GUI step; rival steps (iOS 7, Material) coded so that timing can be compared.
