from src.physics.halo_model import build_models_for_phi_values
from src.physics.lis import CosmicRayLIS
from src.pipeline.data_loader import load_simulated_data
from src.analysis.fitting import fit_modulation_parameter
from src.analysis.profiles import compute_radial_profile
from src.visualization.plot_all_figures import plot_all

lis = CosmicRayLIS()
models = build_models_for_phi_values([0, 500, 1000], lis)

data = load_simulated_data(models)

phi_best, phi_err = fit_modulation_parameter(models, data)
print(f"Best-fit Φ = {phi_best:.1f} ± {phi_err:.1f} MV")

r, profile = compute_radial_profile(data['map'])

plot_all(models, data)
