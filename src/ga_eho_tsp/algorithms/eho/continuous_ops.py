"""Toán tử EHO liên tục với mã hóa Random-Key theo Slowik Ch. 12 (Eq. 12.1–12.4).

Mỗi cá thể voi được biểu diễn bằng vector thực độ dài (n - 1) trong khoảng
[lower_bound, upper_bound] tương ứng với các thành phố 1..n-1. Khi đánh giá
TSP, vector được giải mã bằng argsort và cố định thành phố 0 ở đầu tour.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from math import fsum, isfinite
from random import Random

from ...domain.objective import Route, validate_route

Position = tuple[float, ...]


def _validate_finite_float(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise ValueError(f"{name} phải là số thực hữu hạn.")
    return float(value)


def _validate_strength(name: str, value: float) -> float:
    numeric = _validate_finite_float(name, value)
    if not (0.0 <= numeric <= 1.0):
        raise ValueError(f"{name} phải nằm trong đoạn [0, 1].")
    return numeric


def _validate_bounds(lower_bound: float, upper_bound: float) -> tuple[float, float]:
    lb = _validate_finite_float("lower_bound", lower_bound)
    ub = _validate_finite_float("upper_bound", upper_bound)
    if lb >= ub:
        raise ValueError("lower_bound phải nhỏ hơn upper_bound.")
    return lb, ub


def _validate_dimension(dimension: int) -> int:
    if type(dimension) is not int or dimension < 3:
        raise ValueError("Số thành phố phải là số nguyên >= 3.")
    return dimension


def _validate_position(name: str, position: Sequence[float]) -> Position:
    if not isinstance(position, Sequence) or isinstance(position, (str, bytes)):
        raise ValueError(f"{name} phải là dãy số thực hữu hạn.")
    if len(position) < 2:
        raise ValueError(f"{name} phải có độ dài >= 2 (tương ứng TSP n >= 3).")
    values: list[float] = []
    for value in position:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
            raise ValueError(f"Mọi phần tử trong {name} phải là số thực hữu hạn.")
        values.append(float(value))
    return tuple(values)


def decode_random_key(position: Sequence[float], *, _validate: bool = True) -> Route:
    """Giải mã vector thực độ dài n-1 sang tour TSP hợp lệ bắt đầu từ thành phố 0.

    Sắp xếp các thành phố 1..n-1 theo giá trị khóa tăng dần; do Timsort của
    Python bảo toàn thứ tự ổn định (stable), khi khóa bằng nhau thành phố có
    chỉ số nhỏ hơn luôn đứng trước.
    """
    keys = _validate_position("position", position) if _validate else position
    return (0, *(idx + 1 for idx in sorted(range(len(keys)), key=keys.__getitem__)))


def random_position(
    dimension: int,
    lower_bound: float,
    upper_bound: float,
    rng: Random,
    *,
    _validate: bool = True,
) -> Position:
    """Khởi tạo vị trí voi ngẫu nhiên đều trong [LB, UB] (Algorithm 11, dòng 8)."""
    if _validate:
        n = _validate_dimension(dimension)
        lb, ub = _validate_bounds(lower_bound, upper_bound)
    else:
        n = dimension
        lb, ub = lower_bound, upper_bound
    span = ub - lb
    rand = rng.random
    return tuple(lb + rand() * span for _ in range(n - 1))


def clan_center_continuous(
    positions: Sequence[Position],
    *,
    _validate: bool = True,
) -> Position:
    """Công thức (12.3): p_{center,c} = (1 / n_c) * sum_{j=1}^{n_c} p_{jc}^t."""
    if _validate:
        if not isinstance(positions, Sequence) or isinstance(positions, (str, bytes)) or not positions:
            raise ValueError("positions phải là danh sách vị trí không rỗng.")
        validated = [_validate_position("position", pos) for pos in positions]
        dim = len(validated[0])
        if any(len(pos) != dim for pos in validated):
            raise ValueError("Mọi vị trí trong clan phải có cùng số chiều.")
    else:
        validated = positions
        dim = len(validated[0])
    inv_count = 1.0 / len(validated)
    return tuple(fsum(pos[d] for pos in validated) * inv_count for d in range(dim))


def update_elephant_continuous(
    current: Position,
    pbest: Position,
    alpha: float,
    rng: Random,
    *,
    _validate: bool = True,
) -> Position:
    """Công thức (12.1): p_{jc}^{t+1} = p_{jc}^t + alpha * (p_{best} - p_{jc}^t) * r."""
    if _validate:
        src = _validate_position("current", current)
        best = _validate_position("pbest", pbest)
        if len(src) != len(best):
            raise ValueError("current và pbest phải có cùng số chiều.")
        strength = _validate_strength("alpha", alpha)
    else:
        src = current
        best = pbest
        strength = alpha
    if strength == 0.0:
        return src
    rand = rng.random
    return tuple(
        s + strength * (b - s) * rand()
        for s, b in zip(src, best)
    )


def update_matriarch_continuous(
    clan_center: Position,
    beta: float,
    *,
    _validate: bool = True,
) -> Position:
    """Công thức (12.2): p_{jc}^{t+1} = beta * p_{center,c}.

    Lưu ý với Random-Key: với mọi beta > 0, nhân vô hướng dương không làm đổi
    thứ tự argsort(center) ngay ở thế hệ hiện tại, nhưng làm co thang đo vector
    matriarch quanh gốc 0 và gián tiếp ảnh hưởng tới bước cập nhật Eq. (12.1)
    của các voi thường ở thế hệ kế tiếp; khi beta = 0, vector về 0.
    """
    if _validate:
        center = _validate_position("clan_center", clan_center)
        strength = _validate_strength("beta", beta)
    else:
        center = clan_center
        strength = beta
    if strength == 0.0:
        return (0.0,) * len(center)
    return tuple(strength * value for value in center)


def separate_position_continuous(
    dimension: int,
    lower_bound: float,
    upper_bound: float,
    rng: Random,
    *,
    _validate: bool = True,
) -> Position:
    """Công thức (12.4): p_{worst,jc}^{t+1} = p_{min,c} + rand * (p_{max,c} - p_{min,c} + 1)."""
    if _validate:
        n = _validate_dimension(dimension)
        lb, ub = _validate_bounds(lower_bound, upper_bound)
    else:
        n = dimension
        lb, ub = lower_bound, upper_bound
    scale = ub - lb + 1.0
    rand = rng.random
    return tuple(lb + rand() * scale for _ in range(n - 1))


@dataclass(frozen=True)
class ContinuousClan:
    """Một clan bất biến cho EHO liên tục (Random-Key): positions, routes và costs."""

    positions: tuple[Position, ...]
    routes: tuple[Route, ...]
    costs: tuple[float, ...]

    def __post_init__(self) -> None:
        if (
            not isinstance(self.positions, Sequence)
            or isinstance(self.positions, (str, bytes))
            or not self.positions
        ):
            raise ValueError("Clan không được rỗng và positions phải là danh sách hợp lệ.")
        if (
            not isinstance(self.routes, Sequence)
            or isinstance(self.routes, (str, bytes))
            or not isinstance(self.costs, Sequence)
            or isinstance(self.costs, (str, bytes))
        ):
            raise ValueError("routes và costs phải là danh sách hợp lệ.")

        positions = tuple(_validate_position("position", pos) for pos in self.positions)
        routes = tuple(tuple(route) for route in self.routes)
        costs = tuple(self.costs)

        if not (len(positions) == len(routes) == len(costs)):
            raise ValueError("Số vị trí, route và chi phí trong clan phải bằng nhau.")

        vector_dim = len(positions[0])
        if any(len(pos) != vector_dim for pos in positions):
            raise ValueError("Mọi vị trí trong clan phải có cùng số chiều.")

        dimension = vector_dim + 1
        for route in routes:
            validate_route(route, dimension)

        normalized_costs: list[float] = []
        for cost in costs:
            if isinstance(cost, bool) or not isinstance(cost, (int, float)):
                raise ValueError("Mọi chi phí trong clan phải hữu hạn và không âm.")
            numeric_cost = float(cost)
            if not isfinite(numeric_cost) or numeric_cost < 0:
                raise ValueError("Mọi chi phí trong clan phải hữu hạn và không âm.")
            normalized_costs.append(numeric_cost)

        object.__setattr__(self, "positions", positions)
        object.__setattr__(self, "routes", routes)
        object.__setattr__(self, "costs", tuple(normalized_costs))

    @property
    def size(self) -> int:
        """Số voi trong clan."""
        return len(self.positions)

    @property
    def dimension(self) -> int:
        """Số thành phố TSP."""
        return len(self.positions[0]) + 1

    def best_index(self) -> int:
        """Index matriarch có chi phí thấp nhất; hòa ưu tiên index nhỏ."""
        return min(range(self.size), key=lambda index: (self.costs[index], index))

    def worst_indices(
        self,
        count: int = 1,
        *,
        protected_indices: Sequence[int] = (),
    ) -> tuple[int, ...]:
        """Chọn `count` voi tệ nhất, bỏ qua index được bảo vệ."""
        if type(count) is not int or count < 0:
            raise ValueError("count phải là số nguyên không âm.")
        if (
            not isinstance(protected_indices, Sequence)
            or isinstance(protected_indices, (str, bytes))
        ):
            raise ValueError("protected_indices phải là dãy index.")

        protected: set[int] = set()
        for index in protected_indices:
            if type(index) is not int or not 0 <= index < self.size:
                raise ValueError("Index được bảo vệ phải thuộc phạm vi clan.")
            protected.add(index)

        eligible = [index for index in range(self.size) if index not in protected]
        if count > len(eligible):
            raise ValueError("count vượt số member không được bảo vệ.")
        return tuple(sorted(eligible, key=lambda index: (-self.costs[index], index))[:count])

    def center(self) -> Position:
        """Trả tâm clan theo công thức trung bình cộng Eq. (12.3)."""
        return clan_center_continuous(self.positions)
