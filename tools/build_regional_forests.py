"""Expose and audit every current forest task; never fit or substitute a model."""
import csv,hashlib,json
from collections import Counter,defaultdict
from paths import ROOT,SITE,require_complete

def main():
    manifest=json.loads((ROOT/'resultados/_procedencia/manifiesto.json').read_text(encoding='utf8'))
    require_complete(manifest)
    raw=(SITE/'data/catalog.js').read_text(encoding='utf8')
    catalog={r['source']:r for r in json.loads(raw.split('=',1)[1].strip().rstrip(';'))}
    methods={'17b_random_forest':'Bosque original','17c_bosque_ordenado':'Bosque ordenado','17d_bosque_repeticion':'Repetición opcional','17e_bosque_flexible':'Bosque flexible'}
    cohorts={}; sources={}; coverage=[]
    for unit in manifest['parametros']['unidades']:
        for sample in manifest['parametros']['muestras']:
            records=[]
            for method,label in methods.items():
                relative=f'resultados/{unit}/{sample}/{method}/unidad'
                folder=ROOT/relative
                marker=json.loads((folder/'_tarea.json').read_text(encoding='utf8'))
                assert marker['run_id']==manifest['run_id'],relative
                for name,digest in marker['salidas'].items():
                    p=folder/name
                    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,str(p)
                    sources[p.relative_to(ROOT).as_posix()]=digest
                result=json.loads((folder/'resultado.json').read_text(encoding='utf8'))
                assert result['estado'] in ('ok','no_aplicable'),relative
                record=catalog[relative]
                assert record['state']==result['estado']
                grouped=defaultdict(list)
                for metric in result.get('datos',{}).get('metricas',[]):
                    if isinstance(metric.get('rmse'),(int,float)):
                        grouped[(metric.get('cohorte',''),metric.get('modelo',''))].append(metric['rmse'])
                summary=[dict(cohort=c,model=m,rmse=sum(v)/len(v),evaluations=len(v)) for (c,m),v in grouped.items()]
                reason=result.get('motivo','')
                if method=='17c_bosque_ordenado' and summary and all(m['model']=='libre_3' for m in summary):
                    reason='Solo el control libre de profundidad 3 tiene evaluación completa. Los órdenes impuestos no alcanzan cobertura predictiva completa.'
                if result['estado']=='ok' and not summary:
                    feasibility=folder/'tablas/factibilidad.csv'
                    assert feasibility.exists(),relative
                    attempts=list(csv.DictReader(feasibility.read_text(encoding='utf-8-sig').splitlines()))
                    assert attempts,relative
                    if all(int(r['arboles_validos'])==0 for r in attempts):
                        reason='Ejecución completada sin árboles factibles: ninguna remuestra cumplió las restricciones del bosque ordenado; no hay RMSE evaluable.'
                    else:
                        assert all(not m.get('cobertura_completa') for m in result['datos']['metricas']),relative
                        reason='Árboles factibles en algunos pliegues, pero cobertura predictiva incompleta; no hay RMSE evaluable para la población.'
                item=dict(method=method,label=label,state=result['estado'],estimated=bool(summary),reason=reason,record_id=record['id'],metrics=summary,figures=record['figures'])
                records.append(item)
                coverage.append(dict(population=unit,sample=sample,method=label,state=item['state'],estimated=item['estimated'],reason=item['reason'],run_id=manifest['run_id'],source=relative))
            cohorts[unit+'/'+sample]=records
    report=dict(result='PASS',run_id=manifest['run_id'],tasks=len(coverage),states=dict(Counter(r['state'] for r in coverage)),estimated=sum(r['estimated'] for r in coverage),completed_without_full_evaluation=sum(r['state']=='ok' and not r['estimated'] for r in coverage),verified_files=len(sources),coverage=coverage,sources=sources)
    (SITE/'data/regional-forests.js').write_text('window.ATLAS_FORESTS='+json.dumps(dict(run_id=manifest['run_id'],cohorts=cohorts),ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
    (SITE/'data/regional-forests-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    with (SITE/'data/regional-forests-coverage.csv').open('w',newline='',encoding='utf-8-sig') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(coverage[0]));writer.writeheader();writer.writerows(coverage)
    print(json.dumps({k:v for k,v in report.items() if k not in ('coverage','sources')}))

if __name__=='__main__':main()
