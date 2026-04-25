import numpy as np

def compute_radial_profile(map_data):
    Tx = map_data['Tx']
    Ty = map_data['Ty']
    data = map_data['data']
    TxG, TyG = np.meshgrid(Tx, Ty)
    r = np.sqrt(TxG**2 + TyG**2)
    bins = np.linspace(0,45,20)
    profile = []
    for i in range(len(bins)-1):
        mask = (r>=bins[i]) & (r<bins[i+1])
        profile.append(np.mean(data[mask]))
    return bins[:-1], np.array(profile)
