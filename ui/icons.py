"""Eigene Symbole je Artikel und Behälter (SVG, 64 × 64, STIHL-Orange auf hellem Grund).

Generische Zeichnungen, keine Produktfotos. Liegt ein Foto in assets/geraete/<id>.jpg, hat das Foto Vorrang.
"""
O, D, G, L, W, B = "#FF6600", "#1F1F1F", "#9C9C9C", "#D9D6D1", "#FFFFFF", "#4A7FB0"


def _saege(schiene=24, akku=False, gross=False):
    k = 1.12 if gross else 1.0
    x0 = 30
    return (f'<rect x="{x0}" y="27" width="{schiene + 4}" height="9" rx="4.5" fill="{G}"/>'
            f'<rect x="{x0 + 1}" y="28.5" width="{schiene + 2}" height="6" rx="3" fill="none" stroke="{D}" '
            f'stroke-width="1.4" stroke-dasharray="2 1.6"/>'
            f'<rect x="{8 - (k - 1) * 10}" y="{22 - (k - 1) * 8}" width="{24 * k}" height="{20 * k}" rx="5" fill="{O}"/>'
            f'<path d="M12 22c0-8 14-8 16 0" fill="none" stroke="{D}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<rect x="6" y="38" width="10" height="6" rx="2" fill="{D}"/>'
            + (f'<rect x="12" y="26" width="12" height="10" rx="1.5" fill="{D}"/><path d="M17 28l-2 4h3l-1 3" '
               f'stroke="{O}" stroke-width="1.4" fill="none"/>' if akku else
               f'<rect x="12" y="28" width="9" height="3" rx="1.5" fill="{D}" opacity=".35"/>'))


def _kette():
    return (f'<rect x="8" y="22" width="48" height="20" rx="10" fill="none" stroke="{D}" stroke-width="3" '
            f'stroke-dasharray="4 2.5"/><rect x="14" y="27" width="36" height="10" rx="5" fill="{L}"/>')


def _garnitur():
    return (f'<rect x="6" y="25" width="52" height="14" rx="7" fill="{G}"/>'
            f'<rect x="7.5" y="26.5" width="49" height="11" rx="5.5" fill="none" stroke="{D}" stroke-width="1.6" '
            f'stroke-dasharray="3 2"/><circle cx="14" cy="32" r="2.5" fill="{D}"/>')


def _freischneider(blatt=True):
    return (f'<path d="M14 10L48 50" stroke="{D}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<rect x="6" y="5" width="16" height="12" rx="3" fill="{O}" transform="rotate(48 14 11)"/>'
            f'<path d="M22 30l14-12M22 30l-6 4M36 18l5-3" stroke="{D}" stroke-width="2.5" stroke-linecap="round"/>'
            + (f'<circle cx="50" cy="52" r="9" fill="{G}"/><circle cx="50" cy="52" r="2.5" fill="{D}"/>'
               f'<path d="M41 47a10 10 0 0 1 16-3" stroke="{O}" stroke-width="3" fill="none"/>' if blatt else ""))


def _ruecken(extra):
    return (f'<rect x="6" y="10" width="20" height="28" rx="4" fill="{O}"/>'
            f'<rect x="9" y="14" width="14" height="8" rx="2" fill="{D}" opacity=".85"/>'
            f'<path d="M10 38v12M22 38v12" stroke="{D}" stroke-width="3" stroke-linecap="round"/>' + extra)


def _blaeser():
    return _ruecken(f'<path d="M26 30c10 0 12 4 14 10l14 10" stroke="{G}" stroke-width="7" fill="none" '
                    f'stroke-linecap="round"/><path d="M50 47l8 6" stroke="{D}" stroke-width="7" stroke-linecap="round"/>')


def _fr410():
    return _ruecken(f'<path d="M26 32c6 2 8 2 10 4" stroke="{D}" stroke-width="2.5" fill="none"/>'
                    f'<path d="M34 28L52 52" stroke="{D}" stroke-width="3.2" stroke-linecap="round"/>'
                    f'<path d="M36 38l8-6" stroke="{D}" stroke-width="2.5" stroke-linecap="round"/>'
                    f'<circle cx="53" cy="54" r="7" fill="{G}"/><circle cx="53" cy="54" r="2" fill="{D}"/>')


def _schnecke(x=32, y0=26, y1=60, w=10):
    windungen = "".join(f'<path d="M{x - w} {y} L{x + w} {y + 5}" stroke="{G}" stroke-width="3.5" '
                        f'stroke-linecap="round"/>' for y in range(y0 + 2, y1 - 4, 7))
    return f'<path d="M{x} {y0}V{y1}" stroke="{D}" stroke-width="3"/>{windungen}'


def _bohrer():
    return (_schnecke(32, 28, 60, 9) + f'<rect x="20" y="10" width="24" height="18" rx="4" fill="{O}"/>'
            f'<path d="M6 18h14M44 18h14" stroke="{D}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M6 14v8M58 14v8" stroke="{D}" stroke-width="3.5" stroke-linecap="round"/>')


def _trenn():
    return (f'<circle cx="40" cy="38" r="17" fill="{G}"/><circle cx="40" cy="38" r="4" fill="{D}"/>'
            f'<path d="M24 34a17 17 0 0 1 30-10" stroke="{D}" stroke-width="4" fill="none"/>'
            f'<rect x="4" y="22" width="22" height="16" rx="4" fill="{O}"/>'
            f'<path d="M8 22c0-7 12-7 14 0" stroke="{D}" stroke-width="3" fill="none"/>')


def _akku(im_geraet=False):
    rahmen = (f'<rect x="8" y="8" width="48" height="48" rx="6" fill="none" stroke="{D}" stroke-width="2" '
              f'stroke-dasharray="4 3"/>' if im_geraet else "")
    return (rahmen + f'<rect x="20" y="16" width="24" height="36" rx="4" fill="{O}"/>'
            f'<rect x="24" y="12" width="16" height="6" rx="2" fill="{D}"/>'
            f'<rect x="25" y="24" width="14" height="4" rx="1" fill="{W}"/><rect x="25" y="31" width="14" height="4" '
            f'rx="1" fill="{W}"/><rect x="25" y="38" width="14" height="4" rx="1" fill="{W}" opacity=".45"/>')


def _rueckenakku():
    """Rückentragbarer Akku: orange Gehäuse, heller Rücken, dunkler Griff mit Anzeige."""
    return (f'<path d="M14 14h36l4 8v34H14z" fill="{L}"/>'
            f'<path d="M18 14h32l4 8v34H18z" fill="{O}"/>'
            f'<path d="M26 6h16l4 12H22z" fill="{D}"/><rect x="29" y="9" width="10" height="5" rx="1" fill="{L}"/>'
            f'<rect x="27" y="20" width="16" height="7" rx="1" fill="{D}"/>'
            + "".join(f'<rect x="{29 + i * 2.6}" y="22.5" width="1.8" height="2" fill="{W}"/>' for i in range(5))
            + f'<path d="M22 30l6 16M48 30l-6 16" stroke="{D}" stroke-width="1.5" opacity=".25"/>'
            f'<rect x="14" y="52" width="40" height="4" fill="{L}"/>')


def _powerstation():
    return (f'<rect x="8" y="18" width="48" height="36" rx="5" fill="{D}"/>'
            f'<path d="M20 18v-6h24v6" stroke="{G}" stroke-width="4" fill="none"/>'
            f'<rect x="13" y="24" width="20" height="12" rx="2" fill="{O}"/>'
            f'<circle cx="43" cy="30" r="3" fill="{W}"/><circle cx="51" cy="30" r="3" fill="{W}"/>'
            f'<rect x="13" y="42" width="38" height="6" rx="2" fill="{G}"/>')


def _lader():
    return (f'<rect x="12" y="20" width="32" height="26" rx="4" fill="{G}"/>'
            f'<path d="M30 25l-6 9h5l-2 8 7-10h-5l2-7z" fill="{O}"/>'
            f'<path d="M44 33c8 0 8 12 14 12" stroke="{D}" stroke-width="2.5" fill="none"/>'
            f'<rect x="54" y="42" width="6" height="7" rx="1" fill="{D}"/>')


def _kanister(farbe=O, leer=False, doppelt=False, tropfen=False):
    fill, stroke = (W, farbe) if leer else (farbe, D)
    c = (f'<path d="M14 18h22l8 8v28H14z" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if leer else 0}"/>'
         f'<rect x="18" y="12" width="12" height="6" rx="2" fill="{D}"/>')
    if doppelt:
        c += (f'<path d="M44 28h10l4 4v22H44z" fill="{fill}" stroke="{stroke}" stroke-width="{2.5 if leer else 0}"/>'
              f'<rect x="47" y="23" width="7" height="5" rx="1.5" fill="{D}"/>')
    if tropfen:
        c += f'<path d="M28 30c-5 7-5 11 0 13 5-2 5-6 0-13z" fill="{W}"/>'
    return c


def _oel():
    return (f'<path d="M22 20h20v34a4 4 0 0 1-4 4H26a4 4 0 0 1-4-4z" fill="{D}"/>'
            f'<rect x="27" y="10" width="10" height="10" rx="2" fill="{G}"/>'
            f'<rect x="24" y="30" width="16" height="14" rx="2" fill="{O}"/>'
            f'<path d="M32 33c-3 4-3 6 0 8 3-2 3-4 0-8z" fill="{W}"/>')


def _tank():
    return (f'<rect x="10" y="22" width="34" height="28" rx="8" fill="{O}"/>'
            f'<rect x="20" y="16" width="12" height="7" rx="2" fill="{D}"/>'
            f'<path d="M44 30h6v14a3 3 0 0 0 6 0V26l-4-4" stroke="{D}" stroke-width="2.5" fill="none"/>'
            f'<rect x="15" y="34" width="24" height="11" rx="2" fill="{W}" opacity=".35"/>')


def _faellheber():
    return (f'<path d="M14 54L44 14" stroke="{D}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M40 12l12 2-4 10" stroke="{O}" stroke-width="6" fill="none" stroke-linejoin="round"/>'
            f'<rect x="8" y="48" width="14" height="8" rx="3" fill="{O}" transform="rotate(-53 15 52)"/>')


def _keile():
    return (f'<path d="M6 44L44 34v14z" fill="{O}"/><path d="M18 30L58 20v14z" fill="{O}" opacity=".75"/>'
            f'<path d="M6 44L44 34v14z" fill="none" stroke="{D}" stroke-width="1.5"/>')


def _axt():
    return (f'<path d="M18 56L40 16" stroke="{D}" stroke-width="4.5" stroke-linecap="round"/>'
            f'<path d="M34 10l20 8-6 8-18-4z" fill="{G}"/><path d="M48 18l6 0-6 8z" fill="{D}"/>'
            f'<rect x="12" y="48" width="10" height="10" rx="3" fill="{O}" transform="rotate(30 17 53)"/>')


def _feile(n=1):
    out = ""
    for i in range(n):
        dx = i * 9
        out += (f'<path d="M{14 + dx} 54L{38 + dx} 12" stroke="{G}" stroke-width="3" stroke-linecap="round"/>'
                f'<path d="M{14 + dx} 54L{20 + dx} 44" stroke="{O}" stroke-width="6" stroke-linecap="round"/>')
    return out


def _schaerfset():
    return (f'<rect x="8" y="26" width="40" height="12" rx="3" fill="{G}"/>'
            f'<path d="M12 32h32" stroke="{D}" stroke-width="2" stroke-dasharray="2 2"/>'
            f'<rect x="46" y="27" width="12" height="10" rx="3" fill="{O}"/>'
            f'<path d="M10 46L34 46" stroke="{G}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M34 46h12" stroke="{O}" stroke-width="6" stroke-linecap="round"/>')


def _blatt(schutz=False):
    zaehne = "".join(f'<path d="M32 32L32 13" stroke="{G}" stroke-width="5" transform="rotate({a} 32 32)"/>'
                     for a in range(0, 360, 30))
    s = (f'<circle cx="32" cy="32" r="18" fill="{G}"/>{zaehne}<circle cx="32" cy="32" r="16" fill="{L}"/>'
         f'<circle cx="32" cy="32" r="4" fill="{D}"/>')
    if schutz:
        s += f'<path d="M10 30a22 22 0 0 1 44 0" stroke="{O}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return s


def _erstehilfe():
    return (f'<rect x="10" y="20" width="44" height="32" rx="5" fill="{O}"/>'
            f'<rect x="24" y="13" width="16" height="8" rx="3" fill="none" stroke="{D}" stroke-width="3"/>'
            f'<path d="M28 28h8v6h6v8h-6v6h-8v-6h-6v-8h6z" fill="{W}"/>')


def _helm():
    return (f'<path d="M10 40a22 22 0 0 1 44 0z" fill="{O}"/><path d="M6 40h52v5H6z" fill="{D}"/>'
            f'<path d="M32 18v22M22 22l4 18M42 22l-4 18" stroke="{W}" stroke-width="2" opacity=".5"/>'
            f'<path d="M12 45v8a4 4 0 0 0 8 0v-8M44 45v8a4 4 0 0 0 8 0v-8" fill="{D}"/>'
            f'<path d="M20 47h24v10H20z" fill="none" stroke="{G}" stroke-width="1.6"/>'
            f'<path d="M24 47v10M28 47v10M32 47v10M36 47v10M40 47v10" stroke="{G}" stroke-width="1"/>')


def _gehoer():
    return (f'<path d="M14 34a18 18 0 0 1 36 0" fill="none" stroke="{D}" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="6" y="30" width="16" height="24" rx="7" fill="{O}"/><rect x="42" y="30" width="16" height="24" '
            f'rx="7" fill="{O}"/><rect x="18" y="35" width="5" height="14" rx="2" fill="{D}"/>'
            f'<rect x="41" y="35" width="5" height="14" rx="2" fill="{D}"/>')


def _hose():
    return (f'<path d="M18 8h28l4 48H36l-4-30-4 30H14z" fill="{O}"/><path d="M18 8h28v6H18z" fill="{D}"/>'
            f'<path d="M20 24l6 4M44 24l-6 4" stroke="{D}" stroke-width="2" opacity=".5"/>'
            f'<path d="M15 46h12M37 46h12" stroke="{W}" stroke-width="3" opacity=".7"/>')


def _stiefel():
    def s(x):
        return (f'<path d="M{x} 10h12v32l12 6v8H{x}z" fill="{D}"/><path d="M{x} 18h12v6H{x}z" fill="{O}"/>'
                f'<path d="M{x} 52h24" stroke="{G}" stroke-width="3"/>')
    return s(6) + s(30).replace(f'fill="{D}"', f'fill="{D}" opacity=".8"', 1)


def _handschuhe():
    def h(x, flip=""):
        return (f'<g {flip}><path d="M{x} 30v-14a3 3 0 0 1 6 0v10v-14a3 3 0 0 1 6 0v14v-12a3 3 0 0 1 6 0v14v-8a3 3 0 0 1 '
                f'6 0v18c0 8-6 14-13 14s-11-6-11-14z" fill="{O}"/><rect x="{x}" y="48" width="24" height="8" rx="2" '
                f'fill="{D}"/></g>')
    return h(6) + h(34).replace(f'fill="{O}"', f'fill="{O}" opacity=".75"', 1)


def _jacke():
    return (f'<path d="M22 8l10 6 10-6 14 8 4 18-8 2-2-10v32H14V26l-2 10-8-2 4-18z" fill="{O}"/>'
            f'<path d="M32 14v42" stroke="{D}" stroke-width="2"/><path d="M14 38h36M14 46h36" stroke="{L}" '
            f'stroke-width="3"/><path d="M26 8l6 8 6-8" fill="none" stroke="{D}" stroke-width="2"/>')


def _verpflegung():
    return (f'<path d="M14 18h10v6l3 4v26H11V28l3-4z" fill="{B}"/><rect x="15" y="12" width="8" height="6" rx="1" '
            f'fill="{D}"/><rect x="13" y="34" width="12" height="10" fill="{W}" opacity=".45"/>'
            f'<path d="M32 34h26l-3 20H35z" fill="{O}"/><path d="M34 34c0-8 22-8 22 0" fill="{L}"/>')


def _flexbox():
    """Orange Transporttasche mit dunklen Gurten und Anschlaggeschirr (vgl. Team-Rendering)."""
    return (f'<path d="M32 6v4" stroke="{G}" stroke-width="2.5"/><circle cx="32" cy="12" r="3" fill="none" '
            f'stroke="{G}" stroke-width="2.5"/>'
            f'<path d="M30 14L12 30M34 14l18 16" stroke="{O}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<rect x="4" y="30" width="56" height="24" rx="7" fill="{O}"/>'
            f'<rect x="4" y="46" width="56" height="8" rx="4" fill="{D}"/>'
            f'<path d="M4 37h56" stroke="{D}" stroke-width="2.5"/>'
            f'<path d="M16 30v24M48 30v24" stroke="{D}" stroke-width="4"/>'
            f'<rect x="29" y="36" width="6" height="7" rx="1" fill="{G}"/>')


def _gefahrgutbox():
    """Orange Hartschalenbox, Deckel offen, Akkus in Schaumeinlage (vgl. Team-Rendering)."""
    akkus = "".join(f'<rect x="{x}" y="{y}" width="11" height="6" rx="1" fill="{D}"/>'
                    f'<rect x="{x + 1.5}" y="{y + 1.5}" width="3" height="2" fill="{O}"/>'
                    for x, y in ((16, 33), (29, 33), (42, 33), (16, 41), (29, 41)))
    return (f'<path d="M10 8h44l-4 14H14z" fill="{O}"/><rect x="18" y="11" width="12" height="5" rx="1" fill="{W}"/>'
            f'<circle cx="44" cy="14" r="2.5" fill="{D}"/>'
            f'<rect x="6" y="24" width="52" height="32" rx="3" fill="{O}"/>'
            f'<rect x="12" y="29" width="40" height="22" rx="2" fill="{L}"/>{akkus}'
            f'<rect x="8" y="48" width="9" height="6" rx="1" fill="{W}"/>'
            f'<path d="M9 50h7M9 52h5" stroke="{D}" stroke-width="1"/>')


def _bigbag(gross=False):
    k = 1.0 if gross else 0.78
    w, h = 44 * k, 38 * k
    x, y = 32 - w / 2, 58 - h
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{L}" stroke="{G}" stroke-width="1.5"/>'
            f'<path d="M{x + 2} {y + h / 3}H{x + w - 2}M{x + 2} {y + 2 * h / 3}H{x + w - 2}" stroke="{W}" '
            f'stroke-width="1.5"/>'
            f'<path d="M{x + 4} {y}c0-8 8-8 8 0M{x + w - 12} {y}c0-8 8-8 8 0" fill="none" stroke="{O}" '
            f'stroke-width="3.5"/>'
            f'<path d="M{x} {y + 6}h{w}" stroke="{O}" stroke-width="2.5"/>')


def _netz():
    gitter = "".join(f'<path d="M{x} 22L{x - 6} 54" stroke="{O}" stroke-width="2"/>' for x in range(16, 58, 8))
    gitter += "".join(f'<path d="M12 {y}H54" stroke="{O}" stroke-width="2"/>' for y in range(28, 56, 8))
    return (f'<path d="M32 6v10" stroke="{D}" stroke-width="3"/><circle cx="32" cy="18" r="3" fill="none" '
            f'stroke="{D}" stroke-width="2.5"/><path d="M32 20L12 26M32 20l22 6" stroke="{D}" stroke-width="2"/>'
            + gitter)


ICONS = {
    "faellsaege_ms_462_c_m": _saege(30, gross=True),
    "motorsaege_ms_261_c_m": _saege(24),
    "akku_motorsaege_msa_300": _saege(22, akku=True),
    "freischneider_fs_461_c_em": _freischneider(),
    "erdbohrgeraet_bt_131": _bohrer(),
    "akku_trennschleifer_tsa_230": _trenn(),
    "rueckentragbarer_laubblaeser_br_800_c_e": _blaeser(),
    "rueckentragbarer_freischneider_fr_410_c_": _fr410(),
    "akku_ap_300_0_pc": _akku(),
    "akku_ap_300_im_geraet": _akku(im_geraet=True),
    "akku_ar_3000_l": _rueckenakku(),
    "powerstation_stihl_ps_3000": _powerstation(),
    "ladegeraet_al_301": _lader(),
    "gemisch_motomix_im_kombi_kanister_l": _kanister(tropfen=True),
    "kettenoel_bioplus": _oel(),
    "kombi_kanister_stihl_5_l_3_l_leer": _kanister(leer=True, doppelt=True),
    "kraftstoff_im_tank_br_800_l": _tank(),
    "kraftstoff_im_tank_fr_410_l": _tank(),
    "faellheber_76_cm": _faellheber(),
    "faellkeile_kunststoff_250_mm": _keile(),
    "spaltaxt_ax_20_pc": _axt(),
    "ersatzkette_ms_261": _kette(),
    "ersatzkette_ms_462": _kette(),
    "ersatzkette": _kette(),
    "stihl_schaerfset": _schaerfset(),
    "rundfeilen_zusaetzlich": _feile(3),
    "schneidgarnitur": _garnitur(),
    "ersatz_schneidwerkzeug": _blatt(),
    "bohrschnecke_150_695_mm": _schnecke(32, 6, 60, 12),
    "schneidwerkzeug_und_schutz_fr_410": _blatt(schutz=True),
    "schutzhelm": _helm(),
    "gehoerschutz": _gehoer(),
    "schnittschutzhose": _hose(),
    "schnittschutzstiefel": _stiefel(),
    "schutzhandschuhe": _handschuhe(),
    "forstjacke": _jacke(),
    "erste_hilfe_set": _erstehilfe(),
    "wasser_und_verpflegung": _verpflegung(),
    # Behälter
    "box_flex": _flexbox(),
    "box_gefahrgut": _gefahrgutbox(),
    "box_bigbag60": _bigbag(),
    "box_bigbag90": _bigbag(gross=True),
    "box_netz": _netz(),
}


def svg(aid, px):
    body = ICONS.get(aid)
    return f'<svg viewBox="0 0 64 64" width="{px}" height="{px}">{body}</svg>' if body else None
