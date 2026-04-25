import matplotlib.pyplot as plt

def plot_all(models, data):
    E = data['spectrum']['E']
    plt.figure()
    for phi in [0,500,1000]:
        plt.loglog(E, models[phi].spectrum_in_angular_bin(5,10,E),
                   label=f"{phi} MV")
    plt.errorbar(E, data['spectrum']['flux'],
                 yerr=data['spectrum']['err'],
                 fmt='o', color='black')
    plt.legend()
    plt.xlabel("Energy (GeV)")
    plt.ylabel("E^2 dN/dE")
    plt.title("Spectrum")
    plt.show()

    plt.figure()
    plt.imshow(data['map']['data'], origin='lower', extent=[-45,45,-45,45])
    plt.colorbar()
    plt.title("Helioprojective Map")
    plt.show()
