"""Model Gaussian plume sederhana untuk screening dispersi gas netral."""
import math

# Parameter empiris Pasquill-Gifford rural (aproksimasi; x dalam meter).
def pasquill_sigma(x_m: float, stability_class: str):
    if x_m <= 0:
        raise ValueError("Jarak x harus > 0 m.")
    c = stability_class.upper()
    coeffs = {
        "A": (0.22, 0.0001, 0.20, 0.0),
        "B": (0.16, 0.0001, 0.12, 0.0),
        "C": (0.11, 0.0001, 0.08, 0.0002),
        "D": (0.08, 0.0001, 0.06, 0.0015),
        "E": (0.06, 0.0001, 0.03, 0.0003),
        "F": (0.04, 0.0001, 0.016, 0.0003),
    }
    if c not in coeffs:
        raise ValueError("Kelas stabilitas harus A, B, C, D, E, atau F.")
    a, b, cy, dy = coeffs[c]
    sigma_y = a * x_m / math.sqrt(1.0 + b * x_m)
    sigma_z = cy * x_m * ((1.0 + dy * x_m) ** -0.5)
    return sigma_y, sigma_z

def gaussian_centerline_concentration(
    mass_flow_kg_s: float,
    wind_speed_m_s: float,
    x_m: float,
    release_height_m: float,
    stability_class: str = "D",
):
    """Konsentrasi centerline di ground-level (z=0), kg/m3.

    Gaussian plume steady-state, refleksi permukaan tanah, tanpa deposisi/
    reaksi kimia. Untuk gas berat/reaktif atau kondisi transient gunakan model
    yang sesuai; persamaan ini tidak memodelkan dense-gas gravity spreading.
    """
    if mass_flow_kg_s < 0 or wind_speed_m_s <= 0 or x_m <= 0 or release_height_m < 0:
        raise ValueError("Input tidak valid.")
    if mass_flow_kg_s == 0:
        return 0.0
    sy, sz = pasquill_sigma(x_m, stability_class)
    denom = math.pi * wind_speed_m_s * sy * sz
    return mass_flow_kg_s / denom * math.exp(-(release_height_m**2) / (2.0 * sz**2))
