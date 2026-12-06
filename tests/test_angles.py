"""Geometry checks for compute_angle_3pts."""

from __future__ import annotations

import pytest

from src.angle_calculator import compute_angle_3pts


@pytest.mark.parametrize("a,b,c,expected", [
    ((1, 0), (0, 0), (0, 1), 90.0),          # right angle
    ((1, 0), (0, 0), (-1, 0), 180.0),        # straight limb
    ((1, 0), (0, 0), (2, 0), 0.0),           # folded back on itself
    ((1, 0), (0, 0), (1, 1), 45.0),
    ((1, 0, 0), (0, 0, 0), (0, 0, 1), 90.0),  # 3D
    ((1, 1, 1), (0, 0, 0), (-1, -1, -1), 180.0),
])
def test_known_angles(a, b, c, expected):
    assert compute_angle_3pts(a, b, c) == pytest.approx(expected, abs=1e-6)


def test_angle_does_not_depend_on_scale_or_order():
    a, b, c = (3.0, 1.0), (0.5, 0.2), (-1.0, 4.0)
    base = compute_angle_3pts(a, b, c)
    assert compute_angle_3pts(c, b, a) == pytest.approx(base)
    scaled = [tuple(v * 7 for v in p) for p in (a, b, c)]
    assert compute_angle_3pts(*scaled) == pytest.approx(base)


@pytest.mark.parametrize("a,c", [((0, 0), (1, 0)), ((1, 0), (0, 0)), ((0, 0), (0, 0))])
def test_point_on_the_vertex_returns_zero_not_nan(a, c):
    assert compute_angle_3pts(a, (0, 0), c) == 0.0


def test_rounding_noise_never_gives_nan():
    # nearly-collinear points can push the cosine a hair past 1.0
    assert compute_angle_3pts((1e9, 1e-9), (0, 0), (2e9, 2e-9)) == pytest.approx(0.0, abs=1e-6)
