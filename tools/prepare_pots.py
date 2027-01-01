"""Assembler le chargeur privé à partir des 36 dérivés WebP, sans écrire de média dans Git."""
import base64
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ('printemps', 'ete', 'lavande', 'acacia', 'cremeux', 'noisette',
              'gingembre', 'vanille', 'ail')
FORMATS = ('mini', '250', '500', '1000')


def build(directory):
    """Retourner le code à intégrer au script privé, avant le rendu du catalogue."""
    directory = Path(directory).resolve()
    if directory.is_relative_to(ROOT):
        raise ValueError('Conserver les médias hors du dépôt')
    previews = {}
    for reference in REFERENCES:
        for size in FORMATS:
            name = f'{reference}-{size}'
            for width in (216, 360, 648, 864):
                path = directory / str(width) / f'{name}.webp'
                if not path.is_file() or not path.stat().st_size:
                    raise FileNotFoundError(path)
            source = directory / '216' / f'{name}.webp'
            data = subprocess.check_output([
                'magick', str(source), '-resize', '90x125', '-strip',
                '-quality', '45', 'webp:-',
            ])
            previews[name] = 'data:' + 'image/webp;base64,' + base64.b64encode(data).decode('ascii')
    payload = json.dumps(previews, separators=(',', ':'))
    if len(payload) > 90000:
        raise ValueError('Budget dépassé pour les aperçus des 36 pots')
    code = (ROOT / 'assets/js/pots.js').read_text(encoding='utf-8')
    return code + '\nconst jarImages = createJarRenderer(' + payload + ');\n'
