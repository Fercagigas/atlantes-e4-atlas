"""Rebuild the interactive report views from explicitly verified current runs."""
import argparse
import csv
import hashlib
import json
import shutil
from pathlib import Path
from paths import ROOT, SITE, require_complete


def main(results, complements, c10, conditional, patterns, verification, reports):
    results, complements, c10, conditional, patterns, verification, reports = (
        p.resolve() for p in (results, complements, c10, conditional, patterns, verification, reports))
    sources = {}

    def read_bytes(path):
        path = Path(path).resolve()
        raw = path.read_bytes()
        sources[path.relative_to(ROOT).as_posix()] = hashlib.sha256(raw).hexdigest()
        return raw

    def read(path):
        return json.loads(read_bytes(path).decode('utf-8-sig'))

    def rows(path):
        return list(csv.DictReader(read_bytes(path).decode('utf-8-sig').splitlines()))

    def result(base, method, case='unidad'):
        folder = base / method / case
        raw = read_bytes(folder / 'resultado.json')
        if folder.is_relative_to(conditional):
            # This separately reconciled campaign has a campaign manifest, not
            # native DAG task markers. read_bytes records every byte hash for QA.
            assert conditional_manifest['finalized'] and conditional_manifest['input_integrity']=='stable'
        else:
            marker = read(folder / '_tarea.json')
            assert marker['salidas']['resultado.json'] == hashlib.sha256(raw).hexdigest(), folder
        return json.loads(raw)

    verified = read(verification)
    assert verified['ready']
    manifest = read(results / '_procedencia/manifiesto.json')
    require_complete(manifest)
    assert manifest['run_id'] == verified['run_id']
    comp = read(complements / '_procedencia/manifiesto.json')
    require_complete(comp)
    conditional_manifest = read(conditional / 'manifiesto.json')
    assert conditional_manifest['finalized'] and conditional_manifest['input_integrity'] == 'stable'
    units = manifest['parametros']['unidades']
    latest = dict(moderation=[], patterns=rows(patterns), qca={}, sem={})
    world_base=results/'mundo/completa'
    forests={name:result(world_base,method)['datos'] for name,method in [
        ('original','17b_random_forest'),('ordered','17c_bosque_ordenado'),
        ('repeat','17d_bosque_repeticion'),('flexible','17e_bosque_flexible')]}
    def mean_metric(name,**filters):
        values=[r['rmse'] for r in forests[name]['metricas']
                if all(r.get(k)==v for k,v in filters.items())]
        assert values,(name,filters)
        return sum(values)/len(values)
    branches=rows(world_base/'17e_bosque_flexible/unidad/tablas/ramas.csv')
    arrivals={i:sum(int(r['llegadas_prueba']) for r in branches
                   if r['modelo']=='seleccion_interna' and int(r['repeticiones_bloque'])==i)
              for i in range(7)}
    total=sum(arrivals.values());assert total>0
    repeated=[r for r in rows(world_base/'17d_bosque_repeticion/unidad/tablas/ramas.csv')
              if r['modelo']=='repeticion_fija']
    latest['forest']=dict(n=forests['original']['n_i13_observado'],
        repetitions=forests['original']['repeticiones'],arrivals=total,
        rmse=[mean_metric('original',cohorte='todos_I13_observado',modelo='indicadores'),
              mean_metric('ordered',modelo='mezcla_6'),
              mean_metric('repeat',modelo='repeticion_fija'),
              mean_metric('flexible',modelo='seleccion_interna')],
        repeat_percent=[100*arrivals[i]/total for i in range(7)],
        optional_leaves=sum(int(r['hojas']) for r in repeated),
        optional_cagc=sum(int(r['hojas']) for r in repeated if r['secuencia']=='C-A-G-C'),
        idh_n=forests['original']['n_idh_observado'],
        idh_rmse=[mean_metric('original',cohorte='idh_observado',modelo=model)
                  for model in ('indicadores','indicadores_IDH')])
    latest['sem_meta']={}
    config=read(c10.parent.parent/'configuracion/mundo/completa/config.json')
    synthesis=read(ROOT/config['sintesis'])
    world=next(r for r in synthesis['resultados'] if r['unidad']=='mundo' and r['muestra']=='completa')
    gaussian=result(complements/'mundo/completa','35_c10_aprendido')['datos']
    codes={'Gobernanza':'G','Acceso':'A','Capacidad_Operativa':'C','I13':'I13'}
    latest['dependencies']=dict(
        edges=[[codes[e['a']],codes[e['b']],e['parcial_mediana']] for e in gaussian['red'] if e['frecuencia_intentos']>=.8],
        stability=gaussian['red'],
        orders=[dict(label=' → '.join(codes[n] for n in r['orden']),criteria=r['criterios'],preferred=r['preferido'])
                for r in next(t['ordenes'] for t in world['umbrales'] if t['umbral']==2.5)],
        candidates=[r['id'] for r in world['candidatos']],selected=world['candidatos_preferidos'])
    for unit in units:
        for sample in ('completa', 'depurada'):
            base = conditional / unit / sample
            learned=c10/unit/sample/unit/sample
            cases=[(base,case) for case in ('C1','C7','C9')]
            learned_cases=sorted(p.name for p in (learned/'19b_moderaciones').glob('C10*') if p.is_dir())
            assert 'C10M' in learned_cases, (unit,sample,'missing transferred model')
            cases.extend((learned,case) for case in learned_cases)
            for source_base,case in cases:
                d = result(source_base, '19b_moderaciones', case).get('datos',{})
                for row in d.get('filas',[]):
                    # Keep the CSV-compatible strings consumed by the existing UI.
                    n=d.get('n')
                    if n is None:
                        n=result(learned,'00_datos')['datos']['n_final']
                    latest['moderation'].append({k:str(v) for k,v in {
                        **{k:v for k,v in row.items() if k!='rubin'},
                        'unidad':unit,'muestra':sample,'casuistica':case,'n':n}.items()})
            folder = base / '14_fsqca/GAC/tablas'
            qca=result(base,'14_fsqca','GAC')['datos']['por_casuistica']['C1']
            latest['qca'][unit+'/'+sample] = dict(
                rules=rows(folder/'reglas_niveles_C1.csv'),
                minimum=rows(folder/'requisitos_minimos_C1.csv'),
                levels={level:d['n_casos'] for level,d in qca['por_nivel'].items()})
    c10_models = {}
    for unit, sample, cases in [('mundo','completa',['C10M']),
                                ('asia_pacifico','depurada',['C10M','C10R1'])]:
        base = c10/unit/sample/unit/sample
        for case in cases:
            original = result(base, '08a_sem_ml', case)
            assert original['estado'] == 'ok', (unit, case)
            d = original['datos']
            coef = d['completo']['coeficientes']
            c10_models[unit+'/'+case] = dict(unit=unit,sample=sample,n=d['n'],m=d['m'],
                case=case,source=(base/'08a_sem_ml'/case/'resultado.json').relative_to(ROOT).as_posix(),
                rows=[dict(path=path,**v) for path,v in coef.items()])
    for case in ('C1','C7','C9','C10M'):
        base = c10/'mundo/completa/mundo/completa' if case=='C10M' else results/'mundo/completa'
        d = result(base,'08a_sem_ml',case)['datos']
        latest['sem'][case] = [dict(ruta=b+' ~ '+a,estimate_pooled=v['b'],
            ci_lower=v['ic_lo'],ci_upper=v['ic_hi'],p_value=v['p'])
            for path,v in d['completo']['coeficientes'].items() for a,b in [path.split(' -> ')]]
        latest['sem_meta'][case]=dict(n=d['n'],m=d['m'],r2=d['completo']['r2']['I13']['R2'])
    networks = {}
    for unit in units:
        original = result(complements/unit/'depurada','35_c10_aprendido')
        d = original.get('datos',{})
        networks[unit] = dict(n=d.get('n'),state='ok' if d.get('red') else original['estado'],
            sem_state=original['estado'],
            reason=original.get('motivo',''),models=len(d.get('miembros_clase',[])),
            edges=[[v['a'],v['b'],v['parcial_mediana']] for v in d.get('red',[])
                   if v.get('parcial_mediana') is not None and abs(v['parcial_mediana'])>.01],
            run_id=comp['run_id'],method='Mediana de las correlaciones parciales en remuestras C10; |parcial| > 0,01.')
    tree = rows(results/'mundo/completa/17c_bosque_ordenado/unidad/tablas/arboles_ejemplo.csv')
    tree = [r for r in tree if r['modelo']=='G-A-C' and r['repeticion']=='1' and r['pliegue']=='1']
    assert tree
    outputs={}
    for name, variable, value in [('latest-results','ATLAS_LATEST',latest),
                                  ('regional-networks','REGIONAL_NETWORKS',networks),
                                  ('c10-models','ATLAS_C10',c10_models),
                                  ('tutor-tree','TUTOR_TREE',tree)]:
        (SITE/'data'/f'{name}.js').write_text('window.'+variable+'='+json.dumps(value,
            ensure_ascii=False,separators=(',',':'),allow_nan=False)+';',encoding='utf-8')
        outputs['data/'+name+'.js']=hashlib.sha256((SITE/'data'/f'{name}.js').read_bytes()).hexdigest()
    figures=SITE/'assets/latest-figures'
    figures.mkdir(parents=True,exist_ok=True)
    assert not any(figures.iterdir()), 'Build figures in an empty staging directory'
    for p in (reports/'figuras').glob('*'):
        if p.suffix not in ('.svg','.png','.jpg'):continue
        raw=read_bytes(p)
        shutil.copyfile(p,figures/p.name)
        outputs['assets/latest-figures/'+p.name]=hashlib.sha256(raw).hexdigest()
    for name in ('arbol_todos_I13_observado_indicadores_bloque_completo.png',
                 'arbol_todos_I13_observado_indicadores_rama_mixta.png'):
        p=world_base/'17b_random_forest/unidad/figuras'/name
        raw=read_bytes(p)
        shutil.copyfile(p,figures/name)
        outputs['assets/latest-figures/'+name]=hashlib.sha256(raw).hexdigest()
    (SITE/'data/current-views-manifest.json').write_text(json.dumps(dict(
        run_id=manifest['run_id'],complements_run=comp['run_id'],sources=sources,outputs=outputs),
        ensure_ascii=False,indent=2),encoding='utf-8')
    print('Current interactive views rebuilt; verified sources:',len(sources))
    from build_regional_forests import main as build_forests
    build_forests()


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for name in ('results','complements','c10','conditional','patterns','verification','reports'):
        parser.add_argument('--'+name,type=Path,required=True)
    main(**vars(parser.parse_args()))
