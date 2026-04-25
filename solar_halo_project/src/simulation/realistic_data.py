import numpy as np

def generate_realistic_1year_data(models, seed=42):
    np.random.seed(seed)
    E = np.logspace(-1.5, 2, 25)
    true = models[500].spectrum_in_angular_bin(5,10,E)
    flux = true * (1 + np.random.normal(0,0.2,len(E)))
    err = 0.2 * flux
    theta = np.linspace(3,45,20)
    radial = models[500].radial_profile_in_energy_bin(1,3,theta)
    Tx = np.linspace(-45,45,200)
    Ty = np.linspace(-45,45,200)
    TxG, TyG = np.meshgrid(Tx, Ty)
    r = np.sqrt(TxG**2 + TyG**2)
    halo = 80/(r+1)
    background = 200 + np.random.normal(0,15,halo.shape)
    disk = 500*np.exp(-r**2/4)
    return {
        "spectrum": dict(E=E, flux=flux, err=err),
        "radial": dict(theta=theta, flux=radial, err=0.2*radial),
        "map": dict(Tx=Tx, Ty=Ty, data=halo+background+disk)
    }
