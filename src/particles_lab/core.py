"""Particles in Space Lab — educational trapped-radiation environment model.

Simplified, deterministic model of the Van Allen belts: given altitude,
inclination, aluminium shielding, solar activity and mission duration it
estimates the belt region, a trapped-flux index, dose rate behind shielding,
total ionizing dose and a qualitative single-event-effect risk. It is an
educational approximation, NOT AP8/AE8/SPENVIS-grade mission analysis.
"""
import math

EARTH_R_KM = 6371.0
SOLAR_FACTOR = {"quiet": 0.6, "active": 1.0, "storm": 2.8}

REGIONS = [
    {"name": "LEO / inner fringe", "altitude": "150–1,000 km",
     "note": {"en": "Mostly galactic cosmic rays and South Atlantic Anomaly passes.",
              "pt": "Sobretudo raios cósmicos galácticos e passagens pela Anomalia do Atlântico Sul.",
              "es": "Sobre todo rayos cósmicos galácticos y pasos por la Anomalía del Atlántico Sur."}},
    {"name": "Inner belt (protons)", "altitude": "1,000–6,000 km",
     "note": {"en": "Energetic trapped protons; harsh for electronics.",
              "pt": "Prótons aprisionados energéticos; severo para a eletrônica.",
              "es": "Protones atrapados energéticos; severo para la electrónica."}},
    {"name": "Slot region", "altitude": "6,000–13,000 km",
     "note": {"en": "Relatively quiet gap between the belts.",
              "pt": "Faixa relativamente calma entre os cinturões.",
              "es": "Franja relativamente calma entre los cinturones."}},
    {"name": "Outer belt (electrons)", "altitude": "13,000–60,000 km",
     "note": {"en": "Trapped electrons; deep-dielectric charging risk.",
              "pt": "Elétrons aprisionados; risco de carga dielétrica profunda.",
              "es": "Electrones atrapados; riesgo de carga dieléctrica profunda."}},
]

def region_for(altitude_km):
    if altitude_km < 1000: return "LEO / inner fringe"
    if altitude_km < 6000: return "Inner belt (protons)"
    if altitude_km < 13000: return "Slot region"
    if altitude_km < 60000: return "Outer belt (electrons)"
    return "Beyond the belts (GEO+)"

def _belt_profile(altitude_km):
    """Log-scale trapped flux index 0..10 from two gaussian belt peaks."""
    def peak(center, width, height):
        return height * math.exp(-((math.log10(max(altitude_km, 150)) - math.log10(center)) ** 2) / (2 * width ** 2))
    return peak(3000, 0.28, 8.6) + peak(20000, 0.30, 7.6) + 0.35

def analyze(altitude_km=20200, inclination_deg=55, shielding_mm=3.0, solar="active", days=1825):
    altitude_km = min(max(float(altitude_km), 150), 200000)
    inclination_deg = min(max(float(inclination_deg), 0), 98)
    shielding_mm = min(max(float(shielding_mm), 0), 50)
    days = min(max(int(days), 1), 36500)
    if solar not in SOLAR_FACTOR:
        raise ValueError("solar must be quiet|active|storm")
    l_shell = (EARTH_R_KM + altitude_km) / EARTH_R_KM
    # Polar/high-inclination orbits sample belt horns and open field lines.
    inc_factor = 1.0 + 0.45 * (inclination_deg / 90.0) ** 2
    flux = min(10.0, _belt_profile(altitude_km) * inc_factor * (0.75 + 0.25 * SOLAR_FACTOR[solar]))
    # Unshielded dose grows steeply with flux; aluminium attenuates ~exp.
    dose_unshielded = 0.8 * (10 ** (flux / 3.4)) * SOLAR_FACTOR[solar]
    dose = dose_unshielded * math.exp(-0.55 * shielding_mm) + 0.4 * SOLAR_FACTOR[solar]
    tid_krad = dose * days / 1_000_000.0
    see_score = flux * SOLAR_FACTOR[solar] * (1.2 if inclination_deg > 70 else 1.0)
    see = "low" if see_score < 4 else "moderate" if see_score < 9 else "high" if see_score < 16 else "severe"
    if tid_krad < 5 and see_score < 9:
        v = {"en": "Benign for most electronics with standard parts and spot shielding.",
             "pt": "Benigno para a maioria da eletrônica com componentes padrão e blindagem pontual.",
             "es": "Benigno para la mayoría de la electrónica con componentes estándar y blindaje puntual."}
    elif tid_krad < 30:
        v = {"en": "Rad-tolerant parts and a shielding budget are advisable.",
             "pt": "Componentes tolerantes à radiação e orçamento de blindagem são aconselháveis.",
             "es": "Componentes tolerantes a la radiación y presupuesto de blindaje son aconsejables."}
    else:
        v = {"en": "Harsh environment: rad-hard parts, heavy shielding and SEE mitigation required.",
             "pt": "Ambiente severo: componentes rad-hard, blindagem pesada e mitigação de SEE necessários.",
             "es": "Entorno severo: componentes rad-hard, blindaje pesado y mitigación de SEE necesarios."}
    return {
        "altitude_km": altitude_km, "inclination_deg": inclination_deg,
        "shielding_mm": shielding_mm, "solar": solar, "days": days,
        "l_shell": round(l_shell, 2), "region": region_for(altitude_km),
        "flux_index": round(flux, 2), "dose_mrad_day": round(dose, 2),
        "tid_krad": round(tid_krad, 3), "see_risk": see,
        "verdict": v, "regions": REGIONS,
    }

DEMO_INPUT = {"altitude_km": 20200, "inclination_deg": 55, "shielding_mm": 3.0, "solar": "active", "days": 1825}

def demo():
    return analyze(**DEMO_INPUT)

def chart_svg():
    """Deterministic SVG: flux index vs altitude (log x), belt arcs motif."""
    W, H, pad = 960, 420, 56
    pts = []
    for i in range(121):
        alt = 10 ** (math.log10(200) + i * (math.log10(80000) - math.log10(200)) / 120)
        f = min(10.0, _belt_profile(alt))
        x = pad + (W - 2 * pad) * i / 120
        y = H - pad - (H - 2 * pad) * f / 10
        pts.append(f"{x:.1f},{y:.1f}")
    bands = []
    for lo, hi, label, col in [(1000, 6000, "inner p+", "#fb923c"), (6000, 13000, "slot", "#fde68a"), (13000, 60000, "outer e-", "#f87171")]:
        x1 = pad + (W - 2 * pad) * (math.log10(lo) - math.log10(200)) / (math.log10(80000) - math.log10(200))
        x2 = pad + (W - 2 * pad) * (math.log10(hi) - math.log10(200)) / (math.log10(80000) - math.log10(200))
        bands.append(f'<rect x="{x1:.1f}" y="{pad}" width="{x2-x1:.1f}" height="{H-2*pad}" fill="{col}" opacity="0.13"/>'
                     f'<text x="{(x1+x2)/2:.1f}" y="{pad-10}" text-anchor="middle" fill="{col}" font-size="15" font-weight="bold">{label}</text>')
    ticks = "".join(
        f'<text x="{pad+(W-2*pad)*(math.log10(a)-math.log10(200))/(math.log10(80000)-math.log10(200)):.1f}" y="{H-18}" text-anchor="middle" fill="#a7aec4" font-size="13">{a:,} km</text>'
        for a in (200, 1000, 10000, 35786, 80000))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" rx="18" fill="#0b0d14"/>'
            + "".join(bands)
            + f'<polyline points="{" ".join(pts)}" fill="none" stroke="#f87171" stroke-width="3.5"/>'
            + f'<text x="{pad}" y="30" fill="#eef1f8" font-size="19" font-weight="bold">Trapped flux index vs altitude — ARA 1482</text>'
            + ticks + "</svg>\n")
