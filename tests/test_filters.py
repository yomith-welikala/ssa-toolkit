from types import SimpleNamespace

import numpy as np

from ssa_toolkit.filters import orbit_radii


def test_orbit_radii():
    StandIn = [SimpleNamespace(altp = 0.0, alta = 0.0), SimpleNamespace(altp = 0.05, alta = 0.10), SimpleNamespace(altp = 0.1, alta = 1.0)]
    expected_q = np.array([6378.135,6697.04175,7015.9485])
    expected_Q = np.array([6378.135,7015.9485,12756.27])

    q,Q = orbit_radii(StandIn)
    assert np.allclose(q,expected_q)
    assert np.allclose(Q,expected_Q)

