"""Model screening konsekuensi jet fire dan ledakan."""
import math

G = 9.80665

def jet_fire_radiation(
    mass_flow_kg_s: float,
    heat_of_combustion_j_kg: float,
    distance_m: float,
    combustion_efficiency: float = 0.2,
    view_factor: float = 0.15,
    atmospheric_transmissivity: float = 0.9,
):
    """Point-source screening: q'' = tau * F * Q / (4 pi r^2), W/m2."""
    if mass_flow_kg_s < 0 or heat_of_combustion_j_kg <= 0 or distance_m <= 0:
        raise ValueError("Input tidak valid.")
    if not (0 <= combustion_efficiency <= 1 and 0 <= view_factor <= 1
            and 0 <= atmospheric_transmissivity <= 1):
        raise ValueError("Efisiensi, view factor, dan transmissivity harus 0-1.")
    radiative_fraction = combustion_efficiency * view_factor
    heat_release_rate = mass_flow_kg_s * heat_of_combustion_j_kg
    return (atmospheric_transmissivity * radiative_fraction * heat_release_rate
            / (4.0 * math.pi * distance_m**2))

def tnt_equivalent(explosive_mass_kg: float, efficiency: float = 0.1):
    """Massa TNT ekuivalen (kg); efisiensi adalah asumsi skenario."""
    if explosive_mass_kg < 0 or not 0 <= efficiency <= 1:
        raise ValueError("Massa harus >=0 dan efisiensi harus 0-1.")
    return explosive_mass_kg * efficiency

def tno_multi_energy_peak_overpressure(
    scaled_distance_m_kg13: float,
    strength_index: int = 5,
):
    """Estimasi kasar ΔP dalam Pa memakai korelasi bentuk power-law.

    Bukan implementasi kurva TNO Multi-Energy resmi. Menggunakan hubungan
    pedagogis sederhana untuk demonstrasi sensitivitas. Untuk analisis desain,
    gunakan kurva/diagram TNO tervalidasi dan tentukan strength berdasarkan
    congestion, confinement, dan reaktivitas.
    """
    if scaled_distance_m_kg13 <= 0:
        raise ValueError("Scaled distance harus > 0.")
    if strength_index not in range(1, 11):
        raise ValueError("Strength index harus 1 sampai 10.")
    # Korelasi ilustratif monoton: semakin kuat ledakan, semakin tinggi tekanan.
    p0_kpa = 10.0 * (strength_index ** 1.5)
    scaled_overpressure_kpa = p0_kpa / (1.0 + scaled_distance_m_kg13**2)
    return scaled_overpressure_kpa * 1000.0

def tnt_scaled_distance(distance_m: float, tnt_mass_kg: float):
    """Hopkinson-Cranz scaled distance Z = R / W^(1/3), m/kg^(1/3)."""
    if distance_m <= 0 or tnt_mass_kg <= 0:
        raise ValueError("Jarak dan massa TNT harus > 0.")
    return distance_m / (tnt_mass_kg ** (1.0 / 3.0))
