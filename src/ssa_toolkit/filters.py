import numpy as np
from sgp4.earth_gravity import wgs72


def orbit_radii(sats):
    altp = np.array([s.altp for s in sats])
    alta = np.array([s.alta for s in sats])
    q = (altp + 1) * wgs72.radiusearthkm
    Q = (alta + 1) * wgs72.radiusearthkm
    return (q,Q)

