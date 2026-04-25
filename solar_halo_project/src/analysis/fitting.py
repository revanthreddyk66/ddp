import numpy as np
from iminuit import Minuit

def fit_modulation_parameter(models, data):
    E = data['spectrum']['E']
    flux = data['spectrum']['flux']
    err = data['spectrum']['err']

    def chi2(phi):
        model = models[int(phi)]
        m = model.spectrum_in_angular_bin(5,10,E)
        return np.sum(((flux - m)/err)**2)

    m = Minuit(chi2, phi=500)
    m.limits["phi"] = (0,1000)
    m.migrad()
    return m.values["phi"], m.errors["phi"]
