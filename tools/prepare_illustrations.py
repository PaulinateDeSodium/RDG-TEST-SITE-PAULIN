"""Produire les variantes de la maquette à côté des originaux privés."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PROFILES = {
    'aquarelle': (384, 576, 720, 834),
    'film': (384, 576, 720, 960),
}


def prepare(directory):
    directory = Path(directory).resolve()
    if directory.is_relative_to(ROOT):
        raise ValueError('Conserver les médias hors du dépôt')
    output = directory / 'web'
    output.mkdir(exist_ok=True)
    for name, widths in PROFILES.items():
        # Réduire les variations d’opacité du lavis à 64 niveaux sans tramage.
        alpha = ['-channel', 'A', '+dither', '-posterize', '64', '+channel'] if name == 'aquarelle' else []
        source = directory / 'illustrations' / f'{name}.webp'
        for width in widths:
            dest = output / f'{name}-{width}.webp'
            subprocess.run(['magick', str(source), '-resize', f'{width}x>', *alpha,
                            '-strip', '-quality', '82', '-define', 'webp:method=4',
                            '-define', 'webp:alpha-quality=100', str(dest)], check=True)
            if dest.stat().st_size >= source.stat().st_size:
                if width != widths[-1]:
                    raise ValueError(f'Variante trop lourde : {dest.name}')
                dest.write_bytes(source.read_bytes())
    # Les lettres du logo animé sont découpées à des coordonnées fixes.
    subprocess.run(['magick', str(directory / 'naissance-v10/noir.png'),
                    '-strip', '-define', 'webp:lossless=true',
                    str(output / 'logo.webp')], check=True)


def responsive(name, sizes):
    widths = PROFILES[name]
    sources = ', '.join(f'web/{name}-{w}.webp {w}w' for w in widths)
    return (f'src="web/{name}-{widths[-1]}.webp" srcset="{sources}" '
            f'sizes="{sizes}" decoding="async"')
