import numpy as np
from tau.physics.coords import equatorial_to_cartesian_m


def test_cardinal_directions():
    # (0°, 0°) -> +x
    v = equatorial_to_cartesian_m(0.0, 0.0, 10.0)
    assert np.allclose(v, [10.0, 0.0, 0.0])

    # (90°, 0°) -> +y
    v = equatorial_to_cartesian_m(90.0, 0.0, 10.0)
    assert np.allclose(v, [0.0, 10.0, 0.0])

    # dec = +90° -> +z
    v = equatorial_to_cartesian_m(45.0, 90.0, 10.0)
    assert np.allclose(v, [0.0, 0.0, 10.0], atol=1e-12)


def test_norm_equals_distance_and_shape():
    ra = np.array([0.0, 90.0, 180.0, 270.0])
    dec = np.array([-45.0, 0.0, 30.0, 90.0])
    dist = np.array([1.0, 2.5, 5.0, 10.0])

    xyz = equatorial_to_cartesian_m(ra, dec, dist)
    assert xyz.shape == (4, 3)

    norms = np.linalg.norm(xyz, axis=-1)
    assert np.allclose(norms, dist)


def test_broadcasting_shape():
    ra = np.array([[0.0, 90.0], [180.0, 270.0]])
    dec = 0.0
    dist = np.array([2.0, 4.0])[:, None]

    xyz = equatorial_to_cartesian_m(ra, dec, dist)
    assert xyz.shape == (2, 2, 3)
