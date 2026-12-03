"""Schritt 2 · Flugweg: Höhenprofil alle 30 m, geplante Flughöhe, Flugzeit und Sichtflug-Hinweis."""
import streamlit as st

from core.fmt import de
from ui import charts, state
from ui.components import footer, kpi_html, kpis, nav, note, page_head, section_title
from ui.theme import GREY_400, GREY_600, GREY_900, ORANGE, ORANGE_LIGHT

PATH = "views/flugweg.py"
S = state.S
R = state.result()
P, p, SI = R["P"], R["p"], R["sicht"]

page_head(PATH, "Flugweg", f"Von {S.w_start_name} ({de(P['start_alt'])} m) zu {S.w_einsatz} ({de(P['ziel_alt'])} m).")
kpis([kpi_html("Entfernung", de(P["flight_len"] / 1000, 2), "km", "Flugstrecke je Richtung", accent=True),
      kpi_html("Höhenunterschied", ("+" if P["dh"] >= 0 else "−") + de(abs(P["dh"])), "m"),
      kpi_html("Flugzeit", de(P["out_min"] + P["back_min"], 1), "min", "hin und zurück, ohne Bodenzeit")])
st.write("")

# ---------- Hinweis Sichtflug ----------
grenze = de(p["sicht.max_km"], 1)
if SI["status"] == "ok":
    note(f"<b>Sichtflug möglich.</b> Flugstrecke unter {grenze} km und keine Erhebung zwischen Pilot und Drohne "
         f"(mindestens {de(SI['min_abstand'])} m Luft unter der Sichtlinie).", icon="✓")
elif SI["status"] == "verdeckt":
    note(f"<b>Sicht verdeckt.</b> Bei {de(SI['engstelle_km'], 2)} km liegt das Gelände {de(-SI['min_abstand'])} m "
         "über der Sichtlinie. Luftraumbeobachter am Einsatzort einplanen.", warn=True, icon="!")
else:
    note(f"<b>Flugstrecke über {grenze} km.</b> Sichtflug nach Teamregel nicht vorgesehen"
         + (", die Sichtlinie selbst ist frei." if SI["frei"] else ", zudem verdeckt Gelände die Sichtlinie."),
         warn=True, icon="!")
if not P["real"]:
    note("Höhendaten nicht verfügbar, das Profil ist eine Gerade. Die Sichtprüfung ist deshalb nicht aussagekräftig.",
         warn=True, icon="!")

# ---------- Flugprofil ----------
st.write("")
section_title("Flugprofil")
with st.container(border=True):
    st.markdown(
        f"""<div style="display:flex;gap:18px;flex-wrap:wrap;font-size:.85rem;color:{GREY_900}">
          <span><span style="display:inline-block;width:22px;height:3px;background:{ORANGE};vertical-align:middle;margin-right:6px"></span>Geplante Flughöhe</span>
          <span><span style="display:inline-block;width:22px;border-top:2px dashed {GREY_600};vertical-align:middle;margin-right:6px"></span>Sichtlinie Pilot → Drohne ({de(p['sicht.ziel_agl_m'])} m über Ziel)</span>
          <span><span style="display:inline-block;width:14px;height:12px;background:#E4DED4;border-top:2px solid #8C8273;vertical-align:middle;margin-right:6px"></span>Gelände</span>
          <span><span style="display:inline-block;width:14px;height:12px;background:{ORANGE_LIGHT};vertical-align:middle;margin-right:6px"></span>Korridor {de(P['clear'])} bis {de(P['ceiling'])} m über Grund</span>
        </div>""", unsafe_allow_html=True)
    st.altair_chart(charts.profile_chart(P, SI["linie"]), width="stretch")
st.markdown(f"<div style='color:{GREY_400};font-size:.78rem;margin-top:6px'>Höhenmodell ({P['source']}, alle "
            f"{de(P['step_eff'])} m) ohne Bäume, Gebäude, Seile und Leitungen. Ersetzt keine Prüfung durch den "
            "Piloten vor Ort.</div>", unsafe_allow_html=True)
nav(PATH)
footer()
