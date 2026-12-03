"""Wetter: 7 Tageskarten (anklickbar) und darunter immer die Stunden des gewählten Tages.

Stunden zweifach dargestellt (eine Variante fliegt später raus):
  a) Stundenleiste 6 bis 20 Uhr mit Ampel, hell/dunkel und Tabelle der Werte
  b) Diagramm Wind, Böen und Regen
"""
import html

import altair as alt
import pandas as pd
import streamlit as st

from core import wetter
from core.fmt import de
from ui import state
from ui.components import note, section_title
from ui.theme import FONT, GREY_600, GREY_900, INK, ORANGE

S = state.S
FARBE = {"grün": "#2F7A3E", "gelb": "#E0A100", "rot": "#C62828", "dunkel": "#3B3F4A"}
VON, BIS = 6, 20

CSS = """<style>
[class*="st-key-wxday_"] { position: relative; }
[class*="st-key-wxday_"] [class*="st-key-wxb_"] {
  position: absolute !important; inset: 0; width: 100% !important; height: 100% !important; z-index: 2; margin: 0; }
[class*="st-key-wxb_"] .stButton, [class*="st-key-wxb_"] .stButton div, [class*="st-key-wxb_"] .stButton button {
  width: 100% !important; height: 100% !important; min-height: 100%; }
[class*="st-key-wxb_"] .stButton button { opacity: 0; cursor: pointer; }
[class*="st-key-wxday_"]:hover .lp-wx-day { box-shadow: 0 0 0 1px #FF6600; }
.lp-wx-day .s { color: #6B6B6B; margin-top: 2px; }
.lp-hr { width: 100%; border-collapse: separate; border-spacing: 2px; font-size: .78rem; table-layout: fixed; }
.lp-hr th { font-weight: 600; color: #6B6B6B; text-align: center; padding: 2px 0; }
.lp-hr td { text-align: center; padding: 4px 0; color: #2B2B2B; background: #FAFAF9; }
.lp-hr td.l { text-align: left; color: #6B6B6B; background: none; width: 104px; padding-left: 0; }
.lp-hr tr.a td.c { color: #fff; font-weight: 700; border-radius: 4px; height: 30px; font-size: .9rem; }
.lp-hr td.w { background: #FDECEA; color: #C62828; font-weight: 700; }
</style>"""


def _f(v, nd=0, einheit=""):
    return "–" if v is None else f"{de(v, nd)}{einheit}"


def waehlen(datum):
    S.wx_tag = datum


def _karten(tage, p):
    cols = st.columns(len(tage), gap="small")
    for col, t in zip(cols, tage):
        ampel, gruende = wetter.flugampel(t, p)
        sym, txt = wetter.WMO.get(t["code"], ("·", ""))
        tip = html.escape(f"{txt}. " + ("; ".join(gruende) if gruende else "flugtauglich"))
        sel = "sel" if t["datum"] == S.wx_tag else ""
        with col, st.container(key=f"wxday_{t['datum']}"):
            st.markdown(
                f'<div class="lp-wx-day {ampel} {sel} notranslate" translate="no" title="{tip}">'
                f'<div class="d">{wetter.tagname(t["datum"])}</div><div class="i">{sym}</div>'
                f'<div class="t">{_f(t["tmax"])}° / {_f(t["tmin"])}°</div>'
                f'<div class="m">💧 {_f(t["regen_mm"], 1)} mm · {_f(t["regen_pct"])} %</div>'
                f'<div class="m">💨 Böen {_f(t["boe"])} m/s</div>'
                f'<div class="m">↑ Höhe {_f(t["wind_hoehe"])} m/s</div>'
                f'<div class="s">☀ {t.get("aufgang") or "–"} – {t.get("untergang") or "–"}</div></div>',
                unsafe_allow_html=True)
            st.button(" ", key=f"wxb_{t['datum']}", on_click=waehlen, args=(t["datum"],), width="stretch")


def _status(h, p):
    return "dunkel" if wetter.dunkel(h) else wetter.stunden_ampel(h, p)


def _leiste(std, p):
    """a) Stundenleiste mit Ampel und Tabelle der Werte."""
    kopf = "".join(f"<th>{h['stunde']}</th>" for h in std)
    zellen = []
    for h in std:
        s = _status(h, p)
        sym = "🌙" if s == "dunkel" else ("✓" if s == "grün" else ("!" if s == "gelb" else "✕"))
        zellen.append(f"<td class='c' style='background:{FARBE[s]}' title='{s}'>{sym}</td>")

    def zeile(label, key, nd, grenze=None):
        out = []
        for h in std:
            v = h.get(key)
            warn = grenze is not None and v is not None and v > grenze
            out.append(f"<td class='{'w' if warn else ''}'>{_f(v, nd)}</td>")
        return f"<tr><td class='l'>{label}</td>{''.join(out)}</tr>"

    hell = "".join(f"<td>{'☀' if not wetter.dunkel(h) else '🌙'}</td>" for h in std)
    st.markdown(
        f"<table class='lp-hr notranslate' translate='no'><tr><td class='l'>Uhr</td>{kopf}</tr>"
        f"<tr class='a'><td class='l'>Flug-Ampel</td>{''.join(zellen)}</tr>"
        f"<tr><td class='l'>Hell / dunkel</td>{hell}</tr>"
        + zeile("Wind Höhe m/s", "wind_hoehe", 0, p["wetter.wind_max_ms"])
        + zeile("Böen m/s", "boe", 0, p["wetter.boe_max_ms"])
        + zeile("Regen mm", "regen_mm", 1, 0.2)
        + zeile("Temperatur °C", "temp", 0)
        + "</table>", unsafe_allow_html=True)
    st.caption("✓ flugtauglich · ! nahe Grenze oder Regenrisiko · ✕ nicht flugtauglich · 🌙 dunkel "
               "(Sonnenauf- und -untergang am Ort, Berge können früher Schatten werfen). Rot hinterlegt: über "
               "dem Grenzwert.")


def _diagramm(std, p):
    """b) Diagramm Wind, Böen und Regen mit Ampel und Dunkelheit im Hintergrund."""
    df = pd.DataFrame([{"Uhr": h["stunde"], "Wind in Flughöhe": h["wind_hoehe"], "Böen (10 m)": h["boe"],
                        "Regen mm": h["regen_mm"] or 0, "Temp °C": h["temp"], "Ampel": _status(h, p)}
                       for h in std])
    x = alt.X("Uhr:O", title="Uhrzeit", axis=alt.Axis(labelAngle=0, labelExpr="datum.value + ' h'"))
    band = alt.Chart(df).mark_rect(opacity=.14).encode(
        x=x, color=alt.Color("Ampel:N", scale=alt.Scale(domain=list(FARBE), range=list(FARBE.values())), legend=None),
        tooltip=["Uhr", "Ampel"])
    lang = df.melt(id_vars=["Uhr"], value_vars=["Wind in Flughöhe", "Böen (10 m)"], var_name="Größe", value_name="m/s")
    linien = alt.Chart(lang).mark_line(point=True, strokeWidth=2.5).encode(
        x=x, y=alt.Y("m/s:Q", title="m/s"),
        color=alt.Color("Größe:N", scale=alt.Scale(domain=["Wind in Flughöhe", "Böen (10 m)"], range=[ORANGE, INK])),
        tooltip=["Uhr", "Größe", alt.Tooltip("m/s:Q", format=".1f")])
    grenzen = alt.Chart(pd.DataFrame([{"g": p["wetter.wind_max_ms"], "Grenze": "Grenze Wind"},
                                      {"g": p["wetter.boe_max_ms"], "Grenze": "Grenze Böen"}])).mark_rule(
        strokeDash=[5, 4]).encode(y="g:Q", color=alt.value(GREY_600), tooltip=["Grenze", "g"])
    regen = alt.Chart(df).mark_bar(color="#4A7FB0", opacity=.85).encode(
        x=x, y=alt.Y("Regen mm:Q", title="Regen mm", axis=alt.Axis(format=".1f", tickCount=3),
                     scale=alt.Scale(domain=[0, max(1.0, float(df["Regen mm"].max()))])),
        tooltip=["Uhr", "Regen mm", "Temp °C"])

    def stil(c):
        return c.configure_view(stroke=None).configure_axis(
            labelFont=FONT, titleFont=FONT, labelColor=GREY_900, titleColor=GREY_600, gridColor="#F0F0F0"
        ).configure_legend(orient="top", title=None, labelFont=FONT)

    st.altair_chart(stil(alt.layer(band, linien, grenzen).resolve_scale(color="independent").properties(height=300)),
                    width="stretch")
    st.altair_chart(stil(regen.properties(height=130)), width="stretch")
    st.caption("Hintergrund je Stunde: grün flugtauglich, gelb nahe Grenze, rot nicht flugtauglich, dunkelgrau dunkel.")


def anzeigen(R):
    p, P = R["p"], R["P"]
    st.markdown(CSS, unsafe_allow_html=True)
    tage, _ = state.wetter_laden(R["job"]["ziel"], P["ziel_alt"])
    if not tage:
        note("Wettervorhersage derzeit nicht erreichbar. Später erneut laden.", warn=True, icon="!")
        return
    tage = tage[:7]
    if S.get("wx_tag") not in [t["datum"] for t in tage]:
        S.wx_tag = tage[0]["datum"]

    section_title("Die nächsten 7 Tage · Tag anklicken")
    _karten(tage, p)
    st.markdown(
        f"<div class='lp-wx-legend notranslate' translate='no' style='color:{GREY_600};font-size:.8rem;"
        f"margin-top:6px'>Flug-Ampel:"
        + "".join(f"<span style='background:{c}'></span>{n}" for n, c in FARBE.items() if n != "dunkel")
        + f" · Grenzen: Wind {de(p['wetter.wind_max_ms'])} m/s, Böen {de(p['wetter.boe_max_ms'])} m/s, "
          f"Regen {de(p['wetter.regen_max_mm'], 1)} mm, ab {de(p['wetter.temp_min_c'])} °C</div>",
        unsafe_allow_html=True)

    t = next(x for x in tage if x["datum"] == S.wx_tag)
    std = [h for h in t.get("stunden", []) if VON <= h["stunde"] <= BIS]
    st.write("")
    section_title(f"Stunden am {wetter.tagname(t['datum'])}")
    if not std:
        note("Für diesen Tag liefert die Vorhersage keine Stundenwerte. Seite in einigen Minuten neu laden.",
             warn=True, icon="!")
        return
    fenster = wetter.flugfenster(t["stunden"], p, VON, BIS)
    hell = f"hell von {t.get('aufgang') or '–'} bis {t.get('untergang') or '–'} Uhr"
    if fenster:
        txt = " · ".join(f"{a:02d}–{b:02d} Uhr" for a, b in fenster)
        note(f"<b>Flugfenster:</b> {txt} <span style='color:{GREY_600}'>(flugtauglich und hell · {hell})</span>",
             icon="✓")
    else:
        note(f"<b>Kein Flugfenster</b> zwischen {VON:02d} und {BIS:02d} Uhr · {hell}.", warn=True, icon="!")
    st.write("")
    with st.container(border=True):
        _leiste(std, p)
    st.write("")
    with st.container(border=True):
        _diagramm(std, p)

    st.caption("Vorhersage: Open-Meteo (CC BY 4.0) für Lage und Höhe des Einsatzorts. Im Gebirge sind Talwinde "
               "und Gewitter schwer vorherzusagen, ab etwa 5 bis 7 Tagen nimmt die Genauigkeit deutlich ab. "
               "Planungshilfe, die Entscheidung trifft der Pilot vor Ort.")
