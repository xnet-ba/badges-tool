---
name: xnet-badges-tool
description: Jedinstveni toolkit za status bedzeve — staticni i dinamicki shields.io bedzevi, endpoint-badge JSON API-ji, raster/PNG mirror, Badge3D STL modeli i Beadgrid uzorci. Koristi kada korisnik trazi bedz, badge, naljepnicu, STL model bedza ili bead pattern.
tools: Read, Grep, Glob, Bash, Write, Edit
---

# xnet-badges-tool

Ujedinjuje 5 izvora u jedan alat: `awesome-badges` (katalog servisa),
`endpoint-badges-directory` (endpoint-kompatibilni API-ji), `shields.io/badges`
(URL gramatika + stilovi), `3d.shields.io` (badge -> STL) i `beads.shields.io`
(badge -> fuse bead pattern).

## Kada aktivirati

- Korisnik trazi bedz za README (build, coverage, verzija, licenca, downloads...).
- Dinamicki bedz sa vlastitog JSON/YAML/XML/TOML API-ja (endpoint badge).
- PNG bedz za Slack/HTML mail (SVG se tamo ne renderuje) — raster mirror.
- Fizicki objekt: STL model bedza za 3D print, ili beadgrid uzorak za perle.

## CLI (stdlib only, bez dependencija)

```bash
python3 scripts/badges.py static --label "build" --message passing --color brightgreen --style flat --logo github
python3 scripts/badges.py endpoint-json --label test --message "42 passed" --color green
python3 scripts/badges.py endpoint-url --data-url "https://api.moj.io/status.json"
python3 scripts/badges.py raster --url "https://img.shields.io/badge/build-passing-brightgreen"
python3 scripts/badges.py stl --url "https://img.shields.io/badge/build-passing-brightgreen"
python3 scripts/badges.py beads --url "https://img.shields.io/badge/build-passing-brightgreen"
python3 scripts/badges.py catalog
python3 -m unittest discover -s tests -v
```

## URL gramatika (shields.io)

- `.../badge/{label}-{message}-{color}`; bez labela: `.../badge/{message}-{color}`.
- Escapes: razmak -> `_` (ili `%20`), `_` -> `__`, `-` -> `--`.
- Stilovi: `plastic | flat | flat-square | for-the-badge | social` (`?style=`).
- Logo: `?logo=<simple-icons slug>` (+ `logoColor`, `logoSize=auto`); boje: hex/rgb/css imena.
- Testirano: `scripts/badges.py` radi escape + query string umjesto agenta.

## Dinamicki bedzevi

- Endpoint schema: `{"schemaVersion":1,"label":"...","message":"...","color":"..."}`
  (+ opcionalno `namedLogo`, `isError:true`). Generise `endpoint-json`.
- Dinamicki JSON/YAML/XML/TOML/regex bedzevi citaju isti API princip;
  puni popis kompatibilnih API-ja: `catalog` + endpoint-badges-directory repo.
- Cell Shield trik: celija javnog Google Sheeta kao backend bez vlastitog servera.

## Raster / 3D / Beads

- Raster: isti path na `raster.shields.io` (PNG). Backend: squint (Rust+libcairo);
  stari svg-to-image-proxy je deprecated.
- 3D: zalijepi badge URL na `https://3d.shields.io/` -> preview -> STL export.
- Beads: zalijepi badge URL na `https://beads.shields.io/` -> fuse bead pattern.
- `stl`/`beads` komande daju linkove; tacan query param tih SPA alata nije
  ugovoren pa je fallback rucni paste badge URL-a u formu.

## Obavezno pravilo

Svaki eksterni URL (bedz, widget, ikona) MORA vratiti HTTP 200 na
`curl -s -o /dev/null -w "%{http_code}" --max-time 15` prije ugradnje u README.
Mrtav servis se ne ugradjuje. Privremeni klonovi idu u `/tmp/opencode/`.
