'use strict';
function regionalForestPanel(){return panel('Árboles por población y muestra',`<p>Resultados propios de cada población, calculados en la ejecución ${esc(window.ATLAS_FORESTS.run_id)}. Una variante no aplicable conserva su motivo; no se sustituye por el árbol mundial.</p><div class="controls">${lvSelect('rf-unit','Población del bosque',lvUnit)}${lvSelect('rf-sample','Muestra del bosque',lvSamples)}</div><div id="rf-status" class="notice"></div><div id="rf-methods"></div><div id="rf-metrics"></div><div id="rf-figures"></div><p><a href="data/regional-forests-coverage.csv" download>Descargar cobertura de las 72 tareas</a> · <a href="data/regional-forests-audit.json">Procedencia verificada</a></p><p class="metric-note">Los RMSE se promedian dentro de cada cohorte y modelo. Las cohortes con IDH pueden tener países diferentes: no se comparan como si fueran la misma muestra. La animación inicial y las secciones siguientes detallan el mundo con muestra completa.</p>`)}
function mountRegionalForests(){
 const draw=()=>{
  const unit=lvControl('rf-unit').value,sample=lvControl('rf-sample').value;
  const records=window.ATLAS_FORESTS.cohorts[unit+'/'+sample];
  lvControl('rf-status').textContent=unitName(unit)+' · '+sample+' · '+records.filter(r=>r.estimated).length+' de 4 variantes con evaluación predictiva';
  lvControl('rf-methods').innerHTML=lvTable(['Variante','Estado','Motivo','Originales'],records.map(r=>[esc(r.label),r.estimated?(r.reason.startsWith('Solo el control')?'Solo control evaluado':'Evaluada'):r.state==='ok'?'Sin evaluación completa':'No aplicable',esc(r.reason||'—'),`<button data-open="${r.record_id}">Árboles, tablas y diagnóstico</button>`]));
  lvControl('rf-metrics').innerHTML=lvTable(['Variante','Cohorte','Modelo','RMSE medio','Evaluaciones'],records.flatMap(r=>r.metrics.map(m=>[esc(r.label),esc(m.cohort||'Cohorte de la tarea'),esc(m.model),fmt(m.rmse,4),m.evaluations])));
  const figures=records.flatMap(r=>r.figures.map(f=>({...f,label:r.label+' · '+f.name.replaceAll('_',' ')})));
  lvControl('rf-figures').innerHTML=figures.length?`<label>Árbol o figura de la población<select id="rf-figure">${figures.map((f,i)=>`<option value="${i}">${esc(f.label)}</option>`).join('')}</select></label><figure class="latest-figure"><a id="rf-image-link" target="_blank" rel="noopener"><img id="rf-image" loading="lazy"></a><figcaption id="rf-caption"></figcaption></figure>`:'<p>No hay figura de árbol disponible para esta selección; consulta los motivos y diagnósticos anteriores.</p>';
  if(figures.length){const show=()=>{const f=figures[+lvControl('rf-figure').value];lvControl('rf-image').src=f.url;lvControl('rf-image').alt=unitName(unit)+' · '+sample+' · '+f.label;lvControl('rf-image-link').href=f.url;lvControl('rf-caption').textContent=unitName(unit)+' · '+sample+' · '+f.label};lvControl('rf-figure').onchange=show;show()}
 };
 lvControl('rf-unit').onchange=draw;lvControl('rf-sample').onchange=draw;draw();
}
