"""Sichtflug-Hinweis: Flugstrecke unter der Grenze und freie Sichtlinie vom Piloten zur Drohne am Einsatzort.

Sichtlinie: Augenhöhe des Piloten über dem Landeplatz → Drohne über dem Einsatzort (Absetzhöhe über Grund).
Verdeckt, wenn das Gelände an einem Profilpunkt dazwischen höher liegt als die Linie.
Das Höhenmodell kennt keine Bäume und Gebäude: nur ein Hinweis, keine Freigabe.
"""


def pruefen(P, p):
    ds, ter = P["ds"], P["terrain"]
    dist = P["dist"]
    auge = ter[0] + p["sicht.augenhoehe_m"]
    ziel = ter[-1] + p["sicht.ziel_agl_m"]
    linie = [auge + (ziel - auge) * (d / dist if dist else 0) for d in ds]
    abstand = [linie[i] - ter[i] for i in range(1, len(ds) - 1)]
    min_abstand = min(abstand) if abstand else 0.0
    i_min = abstand.index(min_abstand) + 1 if abstand else 0
    frei = min_abstand >= 0
    nah = P["flight_len"] <= p["sicht.max_km"] * 1000  # Flugstrecke inkl. Steigen
    status = "ok" if (nah and frei) else ("weit" if not nah else "verdeckt")
    return {"status": status, "frei": frei, "nah": nah, "linie": linie, "min_abstand": min_abstand,
            "engstelle_km": ds[i_min] / 1000 if abstand else 0.0, "engstelle_m": ter[i_min] if abstand else 0.0,
            "dist_km": P["flight_len"] / 1000}
