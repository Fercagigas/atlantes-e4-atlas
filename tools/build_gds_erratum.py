"""Reproduce the 2026-12-05 public atlas erratum without altering archived results."""
import base64
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'corrections/2026-12-05-gds'
RUN = '20261128_174623_954450'
UNITS = ('mundo', 'EUR', 'SEAR')
SAMPLES = ('completa', 'depurada')
CHANGES = {
    'India': ('IND', '3.231', 'Established', '2.231', 'Progressing'),
    'United Kingdom': ('GBR', '3.714', 'Advanced', '3.393', 'Advanced'),
}
COLUMNS = dict(clark2020_niveles='orden_2017', eiu2015_quality_of_death='puntuacion_2015')
MEASURES = ['Gobernanza', 'Acceso', 'Capacidad_Operativa', 'I13']


def js(file, prefix):
    raw = (ROOT / file).read_text(encoding='utf-8')
    assert raw.startswith(prefix) and raw.endswith(';')
    return json.loads(raw[len(prefix):-1])


def archived(record):
    path = ROOT / f"data/records/{record['id']}.js"
    raw = path.read_text(encoding='utf-8')
    assert raw.startswith('window.ATLAS_RECORD(') and raw.endswith(');')
    ident, payload = json.loads('[' + raw[len('window.ATLAS_RECORD('):-2] + ']')
    assert ident == record['id']
    out = {}
    for entry in payload['files']:
        if 'gzip' not in entry:
            continue
        data = gzip.decompress(base64.b64decode(entry['gzip']))
        assert hashlib.sha256(data).hexdigest() == entry['sha256']
        out[entry['name']] = data.decode('utf-8')
    return out


def read_csv(raw):
    r = csv.DictReader(io.StringIO(raw))
    return r.fieldnames, list(r)


def write_csv(rows, fields):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fields, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode()


def corrected(rows):
    changed = []
    for row in rows:
        change = CHANGES.get(row['Country'])
        if change and row.get('GDS') == change[1]:
            iso, _, old_level, gds, level = change
            assert row.get('iso3', iso) == iso
            row['GDS'] = gds
            if 'Level' in row:
                assert row['Level'] == old_level
                row['Level'] = level
            changed.append(row['Country'])
    return changed


def number(row, field):
    return float(row[field]) if row[field] not in ('', None) else np.nan


def figures(analytic, profile, label):
    def order(row):
        return (-float(row['GDS']), row['Country'])
    options = [
        ('heatmap', analytic, [f'I{i}' for i in range(1, 15)]),
        ('dotplot', profile, MEASURES),
    ]
    outputs = {}
    for style, rows, columns in options:
        rows = sorted(rows, key=order)
        assert all(r['Country'] for r in rows)
        height = max(4, .18 * len(rows) + 1.5)
        values = np.array([[number(row, c) for c in columns] for row in rows])
        labels = [r['Country'] for r in rows]
        if style == 'heatmap':
            fig, ax = plt.subplots(figsize=(11, height))
            cmap = plt.get_cmap('YlOrRd').copy()
            cmap.set_bad('#cccccc')
            image = ax.imshow(values, aspect='auto', vmin=1, vmax=4, cmap=cmap)
            ax.set_xticks(range(len(columns)), columns)
            ax.xaxis.tick_top()
            ax.set_yticks(range(len(rows)), labels, fontsize=6)
            fig.colorbar(image, ax=ax, shrink=.55, ticks=[1, 2, 3, 4], label='Puntuación')
        else:
            fig, axes = plt.subplots(1, 4, figsize=(13, height), sharey=True)
            ax = axes[0]
            for i, sub in enumerate(axes):
                valid = np.isfinite(values[:, i])
                sub.scatter(values[valid, i], np.arange(len(rows))[valid], s=10)
                sub.set(xlim=(.8, 4.2), xticks=[1, 2, 3, 4],
                        title=columns[i].replace('_', ' '))
                sub.grid(axis='x', alpha=.3)
            ax.set_yticks(range(len(rows)), labels, fontsize=6)
            ax.invert_yaxis()
        fig.suptitle(f'{label} · {len(rows)} jurisdicciones · orden GDS descendente',
                     fontsize=13)
        fig.tight_layout()
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=110)
        plt.close(fig)
        outputs[f'{style}.png'] = buf.getvalue()
    return outputs


def bootstrap(x, y, seed, b):
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), size=(b, len(x)))
    a, d = x[idx], y[idx]
    rx, ry = stats.rankdata(a, axis=1), stats.rankdata(d, axis=1)
    rx -= rx.mean(axis=1, keepdims=True)
    ry -= ry.mean(axis=1, keepdims=True)
    den = np.sqrt((rx**2).sum(axis=1) * (ry**2).sum(axis=1))
    with np.errstate(divide='ignore', invalid='ignore'):
        rho = np.where(den > 0, (rx * ry).sum(axis=1) / den, np.nan)
    tau = [stats.kendalltau(xb, yb).statistic for xb, yb in zip(a, d)]
    return (*np.nanpercentile(rho, [2.5, 97.5]),
            *np.nanpercentile(tau, [2.5, 97.5]), int(np.isfinite(rho).sum()))


def main():
    study = js('data/study.js', 'window.ATLAS_DATA=')
    catalog = js('data/catalog.js', 'window.ATLAS_CATALOG=')
    assert study['meta']['run_id'] == RUN
    results, changes = {}, []
    comparisons = []
    for unit in UNITS:
        for sample in SAMPLES:
            key = f'{unit}/{sample}'
            expected = {'mundo': set(CHANGES), 'EUR': {'United Kingdom'},
                        'SEAR': {'India'}}[unit]
            prefix = f'resultados/{key}'
            matching = [r for r in catalog if r['source'].startswith(prefix + '/')]
            def record(method):
                return next(r for r in matching if r['source'] == f'{prefix}/{method}/unidad')
            profile_src = archived(record('02_descriptivos'))
            fields, profile = read_csv(profile_src['perfiles_pais.csv'])
            assert set(corrected(profile)) == expected, key
            results[f'{key}/perfiles_pais.csv'] = write_csv(profile, fields)
            fields = list(study['countries'][key][0])
            analytic = [
                {f: '' if row.get(f) is None else str(row[f]) for f in fields}
                for row in study['countries'][key]
            ]
            unaffected = [{k: v for k, v in row.items() if k not in ('GDS', 'Level')}
                          for row in analytic]
            assert set(corrected(analytic)) == expected, key
            assert unaffected == [{k: v for k, v in row.items() if k not in ('GDS', 'Level')}
                                  for row in analytic]
            assert set(r['Country'] for r in profile) == set(r['Country'] for r in analytic), key
            results[f'{key}/tabla_analitica.csv'] = write_csv(analytic, fields)
            for name, blob in figures(analytic, profile, key).items():
                results[f'{key}/{name}'] = blob
            validation = archived(record('34_validacion_externa_i13'))
            if 'validacion_externa_paises.csv' not in validation:
                continue
            fields, pairs = read_csv(validation['validacion_externa_paises.csv'])
            assert set(corrected(pairs)) == expected, key
            results[f'{key}/validacion_externa_paises.csv'] = write_csv(pairs, fields)
            fields, existing = read_csv(validation['validacion_externa_correlaciones.csv'])
            for row in existing:
                if row['medida'] != 'GDS' or row['evaluable'].lower() != 'true':
                    continue
                source = row['fuente']
                col = f'{source}:{COLUMNS[source]}'
                arr = np.array([[number(r, 'GDS'), number(r, col)] for r in pairs])
                x, y = arr[np.isfinite(arr).all(axis=1)].T
                assert len(x) == int(row['n'])
                rho, p_rho = stats.spearmanr(x, y)
                tau, p_tau = stats.kendalltau(x, y)
                seed = int.from_bytes(hashlib.sha256(f'{RUN}/{key}/{source}/erratum'.encode()).digest()[:8], 'big')
                lo, hi, tlo, thi, valid = bootstrap(x, y, seed, 10000)
                comparisons.append(dict(unidad=unit, muestra=sample, fuente=source, n=len(x),
                    rho_original=row['rho'], rho_corregido=rho, rho_ic_lo=lo, rho_ic_hi=hi,
                    rho_p=p_rho, tau_b=tau, tau_ic_lo=tlo, tau_ic_hi=thi, tau_p=p_tau,
                    b_validos=valid, semilla=seed, criterio_convergente=rho >= .3 and lo > 0))
            changes.extend((key, name) for name in sorted(expected))
    assert len(changes) == 8
    global_rhos = [r['rho_corregido'] for r in comparisons
                   if r['unidad'] == 'mundo' and r['muestra'] == 'completa']
    assert np.allclose(global_rhos, [.7676, .8388], atol=.00005)
    assert len(analytic) > 0
    profiles = list(csv.DictReader(io.StringIO(results['mundo/completa/perfiles_pais.csv'].decode())))
    assert {s: sum(r['Level'] == s for r in profiles) for s in
            ('Emerging', 'Progressing', 'Established', 'Advanced')} == dict(
                Emerging=81, Progressing=57, Established=34, Advanced=29)
    results['correlaciones_gds.csv'] = write_csv(comparisons, list(comparisons[0]))
    (OUT / 'perfiles_pais.csv').write_bytes(results['mundo/completa/perfiles_pais.csv'])
    (OUT / 'correlaciones_gds.csv').write_bytes(results['correlaciones_gds.csv'])
    with ZipFile(OUT / 'salidas_corregidas.zip', 'w') as archive:
        for name, blob in sorted(results.items()):
            archive.writestr(ZipInfo(name), blob, compress_type=ZIP_DEFLATED)
    print(f'{len(changes)} filas en seis vistas; {len(comparisons)} correlaciones GDS; {len(results)} archivos.')


if __name__ == '__main__':
    main()
