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
            for width in (144, 216, 288, 360, 480, 648, 864):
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


def prepare_sizes(originals, directory):
    """Produire les sept largeurs à partir des PNG privés validés."""
    originals, directory = Path(originals).resolve(), Path(directory).resolve()
    if any(p.is_relative_to(ROOT) for p in (originals, directory)):
        raise ValueError('Conserver les médias hors du dépôt')
    for width in (144, 216, 288, 360, 480, 648, 864):
        folder = directory / str(width)
        folder.mkdir(parents=True, exist_ok=True)
        for reference in REFERENCES:
            for size in FORMATS:
                name = f'{reference}-{size}'
                source = originals / f'{name}.png'
                dest = folder / f'{name}.webp'
                if dest.exists() and dest.stat().st_mtime_ns > max(source.stat().st_mtime_ns, Path(__file__).stat().st_mtime_ns):
                    continue
                data = subprocess.check_output([
                    'magick', str(source), '-resize', f'{width}x>', '-strip',
                    '-quality', ('87' if width >= 648 else '85'), '-define', 'webp:method=5', 'webp:-',
                ])
                dest.write_bytes(data)
