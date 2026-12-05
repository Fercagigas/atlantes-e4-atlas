/* Presentation-only erratum; the November result archive remains immutable. */
(function () {
  'use strict';
  const study = window.ATLAS_DATA;
  if (study?.meta?.run_id !== '20261128_174623_954450') return;
  const changes = {
    IND: [3.231, 'Established', 2.231, 'Progressing'],
    GBR: [3.714, 'Advanced', 3.393, 'Advanced']
  };
  for (const [key, rows] of Object.entries(study.countries)) {
    if (!/^(mundo|EUR|SEAR)\/(completa|depurada)$/.test(key)) continue;
    for (const row of rows) {
      const change = Object.hasOwn(changes, row.iso3) && changes[row.iso3];
      if (change && row.GDS === change[0] && row.Level === change[1]) {
        [row.GDS, row.Level] = change.slice(2);
      }
    }
  }
})();
