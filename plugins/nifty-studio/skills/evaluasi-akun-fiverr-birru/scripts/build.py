#!/usr/bin/env python3
"""Merakit halaman Evaluasi akun Fiverr Birru untuk satu akun.

Isi tab SEO gig dan CSing diambil dari skill yang sudah ada (rnd-gig, cs-inggris-advance-3d,
cs-inggris-advance-gfs, cs-mira-headhunter-3d, cs-mira-headhunter-gfs). Script mencari versi
terbaru skill tersebut di folder skill yang bersebelahan; apabila tidak ada, dipakai salinan
di references/sumber/.

Pakai:
  python3 build.py --nama "Airi Himari" --link https://www.fiverr.com/username \
      --unit "Nifty Studio" --niche "Anime & GFS" --admin Linda --out ./evaluasi-fiverr-airi
"""
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
ROOTS = [SKILL.parent, Path.home() / '.claude' / 'skills']
SNAP = SKILL / 'references' / 'sumber'
# kunci: (nama skill, file di dalam skill, salinan cadangan)
SUMBER = {
    'rnd': ('rnd-gig', 'references/panduan-rnd.md', 'rnd-panduan.md'),
    'cs3d': ('cs-inggris-advance-3d', 'SKILL.md', 'cs-3d.md'),
    'cs3dc': ('cs-inggris-advance-3d', 'references/contoh-balasan.md', 'cs-3d-contoh.md'),
    'csgfs': ('cs-inggris-advance-gfs', 'SKILL.md', 'cs-gfs.md'),
    'csgfsc': ('cs-inggris-advance-gfs', 'references/contoh-balasan.md', 'cs-gfs-contoh.md'),
    'csgfsb': ('cs-inggris-advance-gfs', 'references/format-breakdown.md', 'cs-gfs-breakdown.md'),
    'mira3d': ('cs-mira-headhunter-3d', 'SKILL.md', 'mira-3d.md'),
    'mira3dp': ('cs-mira-headhunter-3d', 'references/panduan-mira-3d.md', 'mira-3d-panduan.md'),
    'miragfs': ('cs-mira-headhunter-gfs', 'SKILL.md', 'mira-gfs.md'),
    'miragfsp': ('cs-mira-headhunter-gfs', 'references/panduan-mira-gfs.md', 'mira-gfs-panduan.md'),
}


def cari(skill, rel):
    for root in ROOTS:
        if not root.exists():
            continue
        for d in [root / skill, *root.glob(f'*/{skill}'), *root.glob(f'*/*/{skill}')]:
            f = d / rel
            if f.is_file():
                return f
    return None


def strip_fm(t):
    return re.sub(r'^---\n.*?\n---\n', '', t, count=1, flags=re.S).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--nama', default='', help='Nama akun Fiverr')
    ap.add_argument('--link', default='', help='Link profil publik')
    ap.add_argument('--unit', default='', help="Nifty Studio, Metamesh, D'canopy, atau Lainnya")
    ap.add_argument('--niche', default='', help='3D atau Anime & GFS')
    ap.add_argument('--admin', default='')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    if a.link and not re.match(r'^https://(www\.)?fiverr\.com/[A-Za-z0-9_.-]+/?$', a.link):
        sys.exit('Link profil harus berbentuk https://www.fiverr.com/username')
    skills, asal = {}, {}
    for k, (skill, rel, snap) in SUMBER.items():
        f = cari(skill, rel)
        if f is None:
            f = SNAP / snap
            asal[k] = 'salinan'
        else:
            asal[k] = str(f)
        if not f.exists():
            sys.exit(f'Sumber {skill}/{rel} tidak ditemukan')
        skills[k] = strip_fm(f.read_text(encoding='utf-8'))
    akun = {'nama': a.nama, 'link': a.link, 'unit': a.unit, 'niche': a.niche, 'admin': a.admin}
    j = lambda o: json.dumps(o, ensure_ascii=False).replace('<', '\\u003c')
    html = (SKILL / 'assets' / 'template.html').read_text(encoding='utf-8')
    judul = 'Evaluasi Fiverr Birru' + (f' - {a.nama}' if a.nama else '')
    judul = re.sub(r'[<>&"]', '', judul)
    html = html.replace('__TITLE__', judul).replace('__AKUN_JSON__', j(akun)).replace('__SKILLS_JSON__', j(skills))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(html, encoding='utf-8')
    print(json.dumps({'folder': str(out.resolve()), 'files': ['index.html'], 'judul': judul,
                      'sumber_skill': asal}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
