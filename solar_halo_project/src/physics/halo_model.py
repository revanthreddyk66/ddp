import numpy as np
from .solar_modulation import apply_modulation

class SolarHaloModel:
    def __init__(self, phi):
        self.phi = phi

    def spectrum_in_angular_bin(self, tmin, tmax, E):
        base = (E + 0.1)**(-2)
        mod = apply_modulation(E, self.phi)
        return base * mod * (tmax - tmin)/10

    def radial_profile_in_energy_bin(self, Emin, Emax, theta):
        return 50 / (theta + 1)

def build_models_for_phi_values(phi_list, lis):
    return {phi: SolarHaloModel(phi) for phi in phi_list}
