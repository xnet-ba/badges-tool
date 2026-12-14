<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00FF41,100:003300&height=200&section=header&text=xnet-badges-tool&fontSize=70&fontColor=ffffff" alt="xnet-badges-tool header" width="100%"/>

<img src="assets/header.svg" alt="badges --all terminal" width="80%"/>

[![skill](https://img.shields.io/badge/skill-xnet--badges--tool-00FF41?style=for-the-badge&logo=opencode&logoColor=white)](./SKILL.md)
[![shields](https://img.shields.io/badge/powered_by-shields.io-blue?style=for-the-badge&logo=shieldsdotio&logoColor=white)](https://shields.io/)
[![python](https://img.shields.io/badge/python-stdlib_only-yellow?style=for-the-badge&logo=python&logoColor=white)](#cli)
[![license](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)](./LICENSE)
![views](https://komarev.com/ghpvc/?username=xnet-ba&label=views&color=00FF41&style=for-the-badge)

**Jedan skill za sve bedzeve** — staticne, dinamicke, raster PNG, 3D STL i bead uzorke. 🏷️🖨️📿

[🚀 Brzi start](#-brzi-start) •
[✨ Mogucnosti](#-mogucnosti) •
[🧰 Katalog](#-katalog) •
[🖨️ 3D & 📿 Beads](#️-3d--beads-fizicki-bedzevi) •
[📦 Instalacija](#-instalacija-skill)

</div>

---

## 🏷️ Sto je ovo?

<table>
<tr>
<td width="50%">

### ❌ Prije — 5 tabova
- `awesome-badges` — samo linkovi 📚
- `endpoint-badges-directory` — samo API-ji 🔌
- `shields.io/badges` — samo web forma 🖱️
- `3d.shields.io` — samo STL 🖨️
- `beads.shields.io` — samo perle 📿

</td>
<td width="50%">

### ✅ Sada — 1 skill
- 🖥️ jedan CLI: `static · endpoint · raster · stl · beads`
- 📋 `SKILL.md` za AI agente (OpenCode / Claude Code)
- ✅ testovi: `python3 -m unittest discover -s tests`
- 🎨 ovaj README kao demo galerija

</td>
</tr>
</table>

<div align="center">
<img src="https://skillicons.dev/icons?i=py,js,ts,bash,markdown" alt="stack icons"/>
</div>

---

## 🚀 Brzi start

```bash
# 1. kloniraj
git clone https://github.com/xnet-ba/badges-tool.git && cd badges-tool

# 2. staticni bedz (URL + markdown)
python3 scripts/badges.py static --label "build" --message passing --color brightgreen --logo github

# 3. dinamicki bedz sa vlastitog API-ja
python3 scripts/badges.py endpoint-json --label test --message "42 passed" --color green
python3 scripts/badges.py endpoint-url --data-url "https://api.moj.io/status.json"

# 4. PNG za Slack/mail, STL za print, perle za craft
python3 scripts/badges.py raster --url "https://img.shields.io/badge/build-passing-brightgreen"
python3 scripts/badges.py stl    --url "https://img.shields.io/badge/build-passing-brightgreen"
python3 scripts/badges.py beads  --url "https://img.shields.io/badge/build-passing-brightgreen"
```

### 🎨 Galerija stilova (sve zivo sa shields.io)

| Stil | Bedz |
|------|------|
| `plastic` | ![plastic](https://img.shields.io/badge/build-passing-brightgreen?style=plastic) |
| `flat` | ![flat](https://img.shields.io/badge/build-passing-brightgreen?style=flat) |
| `flat-square` | ![flat-square](https://img.shields.io/badge/build-passing-brightgreen?style=flat-square) |
| `for-the-badge` | ![for-the-badge](https://img.shields.io/badge/build-passing-brightgreen?style=for-the-badge) |
| `social` | ![social](https://img.shields.io/badge/build-passing-brightgreen?style=social) |

> 💡 Gramatika: `…/badge/{label}-{message}-{color}` · razmak→`_` · `_`→`__` · `-`→`--` · logo: `?logo=<simple-icons slug>`

---

## ✨ Mogucnosti

| # | Ikonica | Funkcija | Izvor | Komanda |
|---|---------|----------|-------|---------|
| 1 | 🏷️ | Staticni bedzevi (svi stilovi, logotipi, boje) | shields.io/badges | `static` |
| 2 | 🔌 | Endpoint-badge JSON schema (`schemaVersion:1` + `namedLogo`/`isError`) | endpoint-badges-directory | `endpoint-json` |
| 3 | 🔄 | Dynamic JSON/YAML/XML/TOML/regex omotac | shields.io + endpoint dir | `endpoint-url` |
| 4 | 🖼️ | Raster PNG mirror (Slack, HTML mail — SVG se tamo ne vidi!) | squint (Rust+libcairo) | `raster` |
| 5 | 🖨️ | Badge → 3D model → print-ready STL | 3d.shields.io | `stl` |
| 6 | 📿 | Badge → fuse bead pattern za craft | beads.shields.io | `beads` |
| 7 | 📚 | Katalog 10+ servisa i alata | awesome-badges | `catalog` |

---

## 🖨️ 3D & 📿 Beads — fizicki bedzevi

<table>
<tr>
<td width="50%" align="center">

### 🖨️ Badge3D
[![3d](https://img.shields.io/badge/Badge3D-STL_za_print-orange?style=for-the-badge)](https://3d.shields.io/)
1. kopiraj URL bedza
2. zalijepi na **3d.shields.io**
3. preview modela → export **.stl**
4. print! 🖨️

</td>
<td width="50%" align="center">

### 📿 Beadgrid
[![beads](https://img.shields.io/badge/Beadgrid-bead_pattern-purple?style=for-the-badge)](https://beads.shields.io/)
1. kopiraj URL bedza
2. zalijepi na **beads.shields.io**
3. preuzmi fuse bead uzorak
4. slaži perle! 📿

</td>
</tr>
</table>

---

## 🧰 Katalog

| Servis | Tip | Opis |
|--------|-----|------|
| [Shields.io](https://shields.io/) | 🌐 dinamicki | Original iz 2014, `badge-maker` JS engine |
| [Badgen.net](https://badgen.net/) | ⚡ dinamicki | Brz, classic + flat stilovi |
| [For The Badge](https://forthebadge.com/) | 🧱 staticni | Kultni boxy stil (`?style=for-the-badge`) |
| [gradient-badge](https://github.com/bokub/gradient-badge) | 🌈 staticni | Gradient classic/flat |
| [Endpoint Directory](https://github.com/badges/endpoint-badges-directory) | 🔌 API-ji | API-ji kompatibilni s endpoint badgeom |
| [squint](https://github.com/badges/squint/) | 🖼️ raster | Rust+libcairo PNG proxy (zamjena za svg-to-image-proxy) |
| [Simple Icons](https://simpleicons.org/) | 🎨 ikone | Izvor `?logo=` slugova |
| [Custom Icon Badges](https://github.com/DenverCoder1/custom-icon-badges) | 🎨 ikone | Octicons + vlastite ikone na shields.io |

---

## 📦 Instalacija (skill)

**OpenCode / Claude Code** — kopiraj `SKILL.md` + `scripts/` u svoj skill dir, ili:

```bash
# kao OpenCode skill (per-user)
mkdir -p ~/.config/opencode/skills/xnet-badges-tool
cp SKILL.md ~/.config/opencode/skills/xnet-badges-tool/
cp -r scripts ~/.config/opencode/skills/xnet-badges-tool/
```

Test: `python3 -m unittest discover -s tests -v` → **8/8 zeleno** ✅

---

<div align="center">

![stats](https://github-readme-stats.vercel.app/api?username=xnet-ba&show_icons=true&theme=dark)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:003300,100:00FF41&height=120&section=footer" width="100%"/>

*izvori: [awesome-badges](https://github.com/badges/awesome-badges) · [endpoint-badges-directory](https://github.com/badges/endpoint-badges-directory) · [shields.io/badges](https://shields.io/badges) · [3d.shields.io](https://3d.shields.io/) · [beads.shields.io](https://beads.shields.io/)*

</div>
