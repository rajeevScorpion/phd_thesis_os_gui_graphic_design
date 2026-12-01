"""Chapter 4 correlation and timing analysis (design: 00_project/ch04_pack_correlation_design.md).

Inputs: ch04_structured_codes.csv (media and gui lanes; codebook ch04_structured_codebook.md).
Outputs: ch04_correlation_results.json and ch04_correlation_series.csv next to this script.
Zero dependencies. Run `python ch04_correlation_analysis.py --selftest` to check the statistics on synthetic data.
"""
import csv, json, math, random, sys
from collections import defaultdict
from pathlib import Path

DEPTH = ['gloss', 'gradient', 'shadow_bevel', 'render_3d_mark', 'translucency']
PLANAR = ['flat_colour_dominant', 'monoline_pictograms', 'geometric_marks']
YEARS = range(1998, 2026)


def index(row, keys):
    """Scaled 0..len(keys) over judged variables; None when fewer than all but one are judged."""
    vals = [row[k] for k in keys if row.get(k) in ('0', '1')]
    if len(vals) < len(keys) - 1:
        return None
    return sum(v == '1' for v in vals) * len(keys) / len(vals)


def year_of(d):
    return int(str(d)[:4])


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(a, b):
    n = len(a); ma = sum(a) / n; mb = sum(b) / n
    sa = math.sqrt(sum((x - ma) ** 2 for x in a)); sb = math.sqrt(sum((y - mb) ** 2 for y in b))
    if sa == 0 or sb == 0:
        return float('nan')
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb)


def spearman(a, b, perms=20000, seed=7):
    """Spearman rho with a two-sided permutation p-value."""
    if len(a) < 4:
        return {'rho': None, 'p': None, 'n': len(a)}
    ra, rb = ranks(a), ranks(b)
    rho = pearson(ra, rb)
    if math.isnan(rho):
        return {'rho': None, 'p': None, 'n': len(a)}
    rng = random.Random(seed); rb2 = rb[:]; hits = 0
    for _ in range(perms):
        rng.shuffle(rb2)
        if abs(pearson(ra, rb2)) >= abs(rho) - 1e-12:
            hits += 1
    return {'rho': round(rho, 3), 'p': round((hits + 1) / (perms + 1), 4), 'n': len(a)}


def fisher_two_sided(a, b, c, d):
    """2x2 table [[a, b], [c, d]]; two-sided Fisher exact p."""
    n1, n2, k, n = a + b, c + d, a + c, a + b + c + d
    p = lambda x: math.comb(n1, x) * math.comb(n2, k - x) / math.comb(n, k)
    obs = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, k - n2), min(k, n1) + 1) if p(x) <= obs + 1e-12))


def gui_step(gui_rows):
    """Year -> depth index of the latest Windows release generally available by 30 June of that year."""
    rel = sorted((r['date'], index(r, DEPTH), index(r, PLANAR)) for r in gui_rows if r['series_id'] == 'WINDOWS')
    out = {}
    for y in YEARS:
        cur = [x for x in rel if x[0] <= f'{y}-06-30']
        if cur:
            out[y] = {'depth': cur[-1][1], 'planar': cur[-1][2], 'release': cur[-1][0]}
    return out


def pack_years(media_rows):
    """For pack series: version in market from its date to the next version's date (or last_seen)."""
    series = defaultdict(list)
    for r in media_rows:
        if r.get('series_id'):
            series[r['series_id']].append(r)
    yearly = defaultdict(list)
    for sid, vs in series.items():
        vs.sort(key=lambda r: r['date'])
        for i, v in enumerate(vs):
            d = index(v, DEPTH)
            if d is None:
                continue
            start = year_of(v['date'])
            end = year_of(vs[i + 1]['date']) - 1 if i + 1 < len(vs) else year_of(v.get('last_seen') or v['date'])
            for y in range(start, end + 1):
                yearly[y].append((sid, d))
    return series, yearly


def analyse(rows):
    gui = [r for r in rows if r['lane'] == 'gui']
    media = [r for r in rows if r['lane'] == 'media']
    step = gui_step(gui)
    res = {'n_media_units': len(media), 'n_gui_versions': len(gui), 'gui_step': step}

    # 1. All dated media units: unit depth index against the Windows step value in its year.
    pairs = [(index(r, DEPTH), step[year_of(r['date'])]['depth']) for r in media
             if index(r, DEPTH) is not None and year_of(r['date']) in step and step[year_of(r['date'])]['depth'] is not None]
    res['unit_level'] = spearman([p[0] for p in pairs], [p[1] for p in pairs])

    # 2. Pack series: year-level mean depth vs GUI step, levels and first differences.
    series, yearly = pack_years(media)
    ys = [y for y in YEARS if yearly.get(y) and y in step and step[y]['depth'] is not None]
    pm = {y: sum(d for _, d in yearly[y]) / len(yearly[y]) for y in ys}
    res['series_count'] = len(series)
    res['year_level'] = spearman([pm[y] for y in ys], [step[y]['depth'] for y in ys])
    dy = [y for y in ys if y - 1 in pm]
    res['first_differences'] = spearman([pm[y] - pm[y - 1] for y in dy], [step[y]['depth'] - step[y - 1]['depth'] for y in dy])
    res['year_series'] = [{'year': y, 'pack_mean_depth': round(pm[y], 3), 'n_series': len(yearly[y]), 'gui_depth': step[y]['depth']} for y in ys]

    # 3. Redesign timing: depth-reducing redesigns (drop >= 2) by period.
    windows = {'2006-2011': (2006, 2011), '2012-2018': (2012, 2018)}
    counts = {w: {'redesigns': 0, 'depth_reducing': 0} for w in windows}
    events = []
    for sid, vs in series.items():
        for prev, cur in zip(vs, vs[1:]):
            a, b = index(prev, DEPTH), index(cur, DEPTH)
            if a is None or b is None:
                continue
            y = year_of(cur['date'])
            red = (a - b) >= 2
            if red:
                events.append({'series': sid, 'year': y, 'from': a, 'to': b})
            for w, (lo, hi) in windows.items():
                if lo <= y <= hi:
                    counts[w]['redesigns'] += 1
                    counts[w]['depth_reducing'] += red
    a, c = counts['2012-2018']['depth_reducing'], counts['2006-2011']['depth_reducing']
    b, d = counts['2012-2018']['redesigns'] - a, counts['2006-2011']['redesigns'] - c
    res['redesign_counts'] = counts
    res['depth_reducing_events'] = sorted(events, key=lambda e: e['year'])
    res['fisher_2012_vs_2006'] = round(fisher_two_sided(a, b, c, d), 4) if (a + b) and (c + d) else None
    return res


def selftest():
    assert ranks([3, 1, 2, 2]) == [4.0, 1.0, 2.5, 2.5]
    s = spearman([1, 2, 3, 4, 5, 6], [2, 4, 6, 8, 10, 12], perms=2000)
    assert s['rho'] == 1.0 and s['p'] < 0.01, s
    assert abs(fisher_two_sided(8, 2, 1, 9) - 0.0055) < 0.001  # textbook value
    mk = lambda lane, sid, date, depth: dict(lane=lane, series_id=sid, date=date, last_seen='',
                                              **{k: ('1' if i < depth else '0') for i, k in enumerate(DEPTH)},
                                              **{k: '0' for k in PLANAR})
    rows = [mk('gui', 'WINDOWS', '2001-10-25', 4), mk('gui', 'WINDOWS', '2012-10-26', 0)]
    rows += [mk('media', f'S{i}', '2003-01-01', 4) for i in range(5)] + [mk('media', f'S{i}', '2013-01-01', 1) for i in range(5)]
    r = analyse(rows)
    assert r['series_count'] == 5 and r['redesign_counts']['2012-2018']['depth_reducing'] == 5
    assert r['year_level']['rho'] > 0.9, r['year_level']
    print('selftest ok')


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        selftest(); sys.exit()
    here = Path(__file__).parent
    with (here / 'ch04_structured_codes.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    res = analyse(rows)
    (here / 'ch04_correlation_results.json').write_text(json.dumps(res, indent=2), encoding='utf-8')
    with (here / 'ch04_correlation_series.csv').open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, ['year', 'pack_mean_depth', 'n_series', 'gui_depth'])
        w.writeheader(); w.writerows(res['year_series'])
    print(json.dumps({k: res[k] for k in ('n_media_units', 'n_gui_versions', 'series_count', 'unit_level', 'year_level', 'first_differences', 'redesign_counts', 'fisher_2012_vs_2006')}, indent=1))
