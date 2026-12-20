"""Estimasi laju pelepasan gas melalui lubang (model orifice ideal).

Asumsi: gas ideal, reservoir stagnasi, aliran isentropik, koefisien discharge
konstan, dan tekanan hilir seragam. Model tidak mencakup blowdown dinamis,
friksi pipa, dua-fasa, atau perubahan geometri lubang.
"""
import math

R_UNIVERSAL = 8.314462618  # J/(mol K)

def gas_orifice_mass_flow(
    upstream_pressure_pa: float,
    downstream_pressure_pa: float,
    temperature_k: float,
    molecular_weight_kg_per_mol: float,
    gamma: float,
    leak_diameter_m: float,
    discharge_coefficient: float = 0.8,
):
    """Mengembalikan (mdot_kg_s, flow_regime) untuk gas ideal."""
    vals = [upstream_pressure_pa, downstream_pressure_pa, temperature_k,
            molecular_weight_kg_per_mol, gamma, leak_diameter_m, discharge_coefficient]
    if any(v <= 0 for v in vals) or gamma <= 1:
        raise ValueError("Semua input harus positif dan gamma harus > 1.")
    if upstream_pressure_pa <= downstream_pressure_pa:
        return 0.0, "no_forward_flow"

    area = math.pi * leak_diameter_m**2 / 4.0
    r_specific = R_UNIVERSAL / molecular_weight_kg_per_mol
    pressure_ratio = downstream_pressure_pa / upstream_pressure_pa
    critical_ratio = (2.0 / (gamma + 1.0)) ** (gamma / (gamma - 1.0))

    if pressure_ratio <= critical_ratio:
        term = (2.0 / (gamma + 1.0)) ** ((gamma + 1.0) / (gamma - 1.0))
        mdot = (discharge_coefficient * area * upstream_pressure_pa
                * math.sqrt(gamma / (r_specific * temperature_k) * term))
        regime = "choked"
    else:
        bracket = (pressure_ratio ** (2.0 / gamma)
                   - pressure_ratio ** ((gamma + 1.0) / gamma))
        mdot = (discharge_coefficient * area * upstream_pressure_pa
                * math.sqrt(2.0 * gamma / (r_specific * temperature_k
                * (gamma - 1.0)) * bracket))
        regime = "unchoked"
    return float(mdot), regime
