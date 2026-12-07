"""Kiểm thử đơn vị cho EHO liên tục Random-Key theo Slowik Ch. 12 (Eq. 12.1–12.4)."""

import math
import random
from random import Random

import pytest

from ga_eho_tsp.algorithms.eho.continuous_ops import (
    ContinuousClan,
    clan_center_continuous,
    decode_random_key,
    random_position,
    separate_position_continuous,
    update_elephant_continuous,
    update_matriarch_continuous,
)
from ga_eho_tsp.domain.objective import validate_route


def test_decode_random_key_order_and_tie_break():
    # Khóa nhỏ hơn đi trước, thành phố 0 cố định ở đầu
    assert decode_random_key((0.9, 0.1, 0.5, 0.2)) == (0, 2, 4, 3, 1)
    # Khi các khóa bằng nhau, tie-break xác định theo chỉ số thành phố nhỏ hơn
    assert decode_random_key((0.0, 0.0, 0.0)) == (0, 1, 2, 3)
    assert decode_random_key((-2.5, 3.0, -2.5, 0.0)) == (0, 1, 3, 4, 2)


@pytest.mark.parametrize("n", [3, 4, 6, 15, 26, 42, 48])
def test_random_position_and_decode_valid_across_sizes(n):
    rng = Random(n * 17)
    for _ in range(10):
        pos = random_position(n, -5.0, 5.0, rng)
        assert type(pos) is tuple
        assert len(pos) == n - 1
        assert all(-5.0 <= v <= 5.0 for v in pos)
        route = decode_random_key(pos)
        assert type(route) is tuple
        validate_route(route, n)


def test_textbook_example3_equations_12_1_to_12_4():
    """Đối chiếu trực tiếp ví dụ số Example 3 trong sách (Slowik Ch. 12, trang 158–160)."""
    x1 = (-2.542, -2.146, 1.199, -2.403)
    x2 = (3.322, 4.943, 2.358, -1.599)
    x3 = (0.870, -4.016, 4.161, 3.888)  # best (matriarch)
    x4 = (3.254, -2.450, 0.966, -4.890)
    x5 = (-0.765, -1.918, -3.466, -3.290)

    # Eq. (12.3): trung bình cộng từng chiều của 5 voi trong clan
    center = clan_center_continuous([x1, x2, x3, x4, x5])
    assert center == pytest.approx((0.8278, -1.1174, 1.0436, -1.6588), abs=1e-4)

    # Eq. (12.2): matriarch = beta * center với beta = 0.1
    new_matriarch = update_matriarch_continuous(center, beta=0.1)
    assert new_matriarch == pytest.approx((0.08278, -0.11174, 0.10436, -0.16588), abs=1e-5)

    # Eq. (12.1): x1_new = x1 + alpha * (x3 - x1) * r với alpha = 0.5
    class FixedRng:
        def __init__(self, values):
            self._it = iter(values)

        def random(self):
            return next(self._it)

    r_vals = [0.671, 0.459, 0.036, 0.901]
    x1_new = update_elephant_continuous(x1, x3, alpha=0.5, rng=FixedRng(r_vals))
    expected_x1 = tuple(x1[d] + 0.5 * (x3[d] - x1[d]) * r_vals[d] for d in range(4))
    assert x1_new == pytest.approx(expected_x1, abs=1e-9)
    assert x1_new == pytest.approx((-1.397, -2.575, 1.252, 0.431), abs=2e-3)

    # Eq. (12.4): x2_new = LB + rand * (UB - LB + 1) với LB = -5.12, UB = 5.12
    rand_vals = [0.706, 0.032, 0.277, 0.046]
    x2_new = separate_position_continuous(5, -5.12, 5.12, FixedRng(rand_vals))
    expected_x2 = tuple(-5.12 + rand_vals[d] * (5.12 - (-5.12) + 1.0) for d in range(4))
    assert x2_new == pytest.approx(expected_x2, abs=1e-9)
    assert x2_new == pytest.approx((2.815, -4.760, -2.007, -4.603), abs=2e-3)


def test_continuous_ops_boundaries_immutability_and_rng_isolation():
    global_before = random.getstate()

    src = [0.2, 0.8, 0.5]
    best = [0.9, 0.1, 0.4]
    src_copy = list(src)
    best_copy = list(best)

    assert update_elephant_continuous(src, best, 0.0, Random(1)) == (0.2, 0.8, 0.5)
    assert update_matriarch_continuous((-1.0, 2.0, -3.0), 0.0) == (0.0, 0.0, 0.0)
    assert update_matriarch_continuous((-1.0, 2.0, -3.0), 1.0) == (-1.0, 2.0, -3.0)

    r1 = update_elephant_continuous(src, best, 0.5, Random(123))
    r2 = update_elephant_continuous(src, best, 0.5, Random(123))
    assert r1 == r2
    assert src == src_copy
    assert best == best_copy
    assert random.getstate() == global_before


def test_continuous_clan_invariants_and_center():
    positions = (
        (0.1, 0.9, 0.5),
        (0.7, 0.3, 0.1),
        (0.4, 0.6, 0.9),
    )
    routes = tuple(decode_random_key(p) for p in positions)
    costs = (30.0, 10.0, 20.0)
    clan = ContinuousClan(positions, routes, costs)

    assert clan.size == 3
    assert clan.dimension == 4
    assert clan.best_index() == 1
    assert clan.worst_indices(1) == (0,)
    assert clan.worst_indices(2, protected_indices=(1,)) == (0, 2)
    assert clan.center() == pytest.approx((0.4, 0.6, 0.5))


@pytest.mark.parametrize("bad_strength", [-0.1, 1.1, math.nan, math.inf, True, "0.5"])
def test_continuous_ops_reject_invalid_inputs(bad_strength):
    rng = Random(1)
    with pytest.raises(ValueError):
        update_elephant_continuous((0.1, 0.2), (0.3, 0.4), bad_strength, rng)
    with pytest.raises(ValueError):
        update_matriarch_continuous((0.1, 0.2), bad_strength)


def test_continuous_ops_reject_bad_positions_and_bounds():
    rng = Random(1)
    with pytest.raises(ValueError):
        decode_random_key((0.5,))
    with pytest.raises(ValueError):
        decode_random_key((0.5, float("nan")))
    with pytest.raises(ValueError):
        random_position(2, 0.0, 1.0, rng)
    with pytest.raises(ValueError):
        random_position(5, 1.0, 1.0, rng)
    with pytest.raises(ValueError):
        separate_position_continuous(5, 2.0, 1.0, rng)
    with pytest.raises(ValueError):
        clan_center_continuous([])
    with pytest.raises(ValueError):
        update_elephant_continuous((0.1, 0.2), (0.1, 0.2, 0.3), 0.5, rng)
