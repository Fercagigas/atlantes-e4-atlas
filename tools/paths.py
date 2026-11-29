"""Shared paths for nested and standalone atlas checkouts."""
import os
from pathlib import Path

SITE = Path(os.environ.get('ATLANTES_SITE', Path(__file__).resolve().parents[1])).resolve()
_parent = Path(__file__).resolve().parents[2]
_default = _parent if (_parent / 'pipeline').is_dir() else _parent / 'atlantes-e4'
ROOT = Path(os.environ.get('ATLANTES_ROOT', _default)).resolve()
if not (ROOT / 'pipeline').is_dir():
    raise FileNotFoundError(f'ATLANTES source checkout not found: {ROOT}')

def require_complete(manifest):
    """Accept any verified complete edition, never an October-only constant."""
    if not manifest.get('finalized') or manifest.get('input_integrity') != 'stable':
        raise ValueError('Publication requires a finalized run with stable inputs')
    states = manifest.get('resumen_estados', {})
    if not states or any(states.get(k, 0) for k in ('error', 'bloqueado')):
        raise ValueError('Publication requires task states without errors or blocks')
    required = {'mundo','AFR','AMR','EMR','EUR','SEAR','WPR','asia_pacifico','asia_pacifico_i8global'}
    params = manifest.get('parametros', {})
    if set(params.get('unidades', [])) != required or set(params.get('muestras', [])) != {'depurada','completa'}:
        raise ValueError('Publication requires all nine populations and both samples')
