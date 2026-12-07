"""Elephant Herding Optimization cho bài toán TSP (Random-Key theo sách & D-EHO rời rạc)."""

from dataclasses import asdict
from math import fsum
from random import Random
from time import perf_counter

from ... import __version__
from ...domain.models import EHOConfig, IterationStat, RunResult, TSPProblem
from ...domain.objective import Route, validate_route
from ...domain.operators import random_permutation
from ...domain.protocols import ProgressCallback, StopRequested
from .clans import Clan
from .continuous_ops import (
    Position,
    clan_center_continuous,
    decode_random_key,
    random_position,
    separate_position_continuous,
    update_elephant_continuous,
    update_matriarch_continuous,
)
from .discrete_ops import move_toward_best, update_matriarch
from .separation import separate


def _preserve_global_best(
    clans: list[Clan],
    best_route: Route,
    best_distance: float,
) -> list[Clan]:
    """Đưa nghiệm tốt nhất vào clan đầu mà không loại matriarch của clan."""
    first = clans[0]
    if best_route in first.members:
        return clans

    leader_index = first.best_index()
    replacement_index = first.worst_indices(1, protected_indices=(leader_index,))[0]
    members = list(first.members)
    costs = list(first.costs)
    members[replacement_index] = best_route
    costs[replacement_index] = best_distance
    clans[0] = Clan(tuple(members), tuple(costs))
    return clans


def _worst_indices_fast(
    costs: list[float] | tuple[float, ...],
    count: int,
    protected_index: int,
) -> set[int]:
    """Chọn `count` chỉ số tệ nhất (bỏ qua `protected_index`), hòa ưu tiên chỉ số nhỏ."""
    if count <= 0:
        return set()
    eligible = [index for index in range(len(costs)) if index != protected_index]
    if count == 1:
        return {max(eligible, key=costs.__getitem__)}
    eligible.sort(key=lambda index: (-costs[index], index))
    return set(eligible[:count])


def _preserve_continuous_global_best(
    clans: list[tuple[list[Position], list[Route], list[float]]],
    best_position: Position,
    best_route: Route,
    best_distance: float,
) -> None:
    """Đưa pbest toàn cục vào clan đầu (tùy chọn elitism khi preserve_global_best=True)."""
    positions, routes, costs = clans[0]
    if best_position in positions and best_route in routes:
        return

    leader_index = min(range(len(costs)), key=costs.__getitem__)
    replacement_index = max(
        (index for index in range(len(costs)) if index != leader_index),
        key=costs.__getitem__,
    )
    positions[replacement_index] = best_position
    routes[replacement_index] = best_route
    costs[replacement_index] = best_distance


def _preserve_clan_best(clan: Clan, best_route: Route, best_distance: float) -> Clan:
    """Giữ matriarch tốt nhất clan từng đạt được qua các thế hệ."""
    if best_route in clan.members:
        return clan

    leader_index = clan.best_index()
    replacement_index = clan.worst_indices(1, protected_indices=(leader_index,))[0]
    members = list(clan.members)
    costs = list(clan.costs)
    members[replacement_index] = best_route
    costs[replacement_index] = best_distance
    return Clan(tuple(members), tuple(costs))


def _solve_random_key(
    problem: TSPProblem,
    config: EHOConfig,
    *,
    progress_callback: ProgressCallback | None = None,
    stop_requested: StopRequested | None = None,
) -> RunResult:
    """EHO liên tục dùng mã hóa Random-Key đúng Eq. (12.1)–(12.4) của Slowik Ch. 12.

    Mỗi voi là vector thực dài (n - 1) trong [lower_bound, upper_bound],
    được giải mã thành tour TSP hợp lệ bằng argsort với thành phố 0 cố định ở đầu.
    Mặc định (preserve_global_best=False) lưu pbest ở biến riêng giống sách,
    không chèn lại vào quần thể; bật preserve_global_best=True để thêm elitism.
    """
    start = perf_counter()
    rng = Random(config.seed)
    dimension = problem.dimension
    alpha = config.alpha
    beta = config.beta
    lb = config.lower_bound
    ub = config.upper_bound
    sep_count = config.separation_count_per_clan
    elephants_per_clan = config.elephants_per_clan
    route_length = problem.route_length

    clans: list[tuple[list[Position], list[Route], list[float]]] = []
    best_distance = float("inf")
    best_route: Route = ()
    best_position: Position = ()

    for _ in range(config.clan_count):
        positions = [
            random_position(dimension, lb, ub, rng, _validate=False)
            for _ in range(elephants_per_clan)
        ]
        routes = [decode_random_key(pos, _validate=False) for pos in positions]
        costs = [route_length(route) for route in routes]
        for index, cost in enumerate(costs):
            if cost < best_distance:
                best_distance = cost
                best_route = routes[index]
                best_position = positions[index]
        clans.append((positions, routes, costs))

    evaluations = config.population_size
    history: list[IterationStat] = []
    completed = 0
    partial_iteration = False
    pop_size = config.population_size

    def record(iteration: int) -> None:
        all_costs = [cost for _, _, clan_costs in clans for cost in clan_costs]
        stat = IterationStat(
            iteration=iteration,
            best_current=min(all_costs),
            best_so_far=best_distance,
            mean_fitness=fsum(all_costs) / pop_size,
            evaluations=evaluations,
            elapsed_seconds=perf_counter() - start,
            population_diversity=None,
        )
        history.append(stat)
        if progress_callback is not None:
            progress_callback(stat)

    def get_stop_reason() -> str | None:
        if stop_requested is not None and stop_requested():
            return "CANCELLED"
        if (config.time_limit_seconds is not None
                and perf_counter() - start >= config.time_limit_seconds):
            return "TIME_LIMIT"
        if config.max_evaluations is not None and evaluations >= config.max_evaluations:
            return "MAX_EVALUATIONS"
        return None

    record(0)
    stopping_reason = "MAX_ITERATIONS"
    iteration_limit = min(config.iterations, config.max_iterations)

    for iteration in range(1, iteration_limit + 1):
        stop_reason = get_stop_reason()
        if stop_reason is not None:
            stopping_reason = stop_reason
            break

        next_clans: list[tuple[list[Position], list[Route], list[float]]] = []
        partial_iteration = False

        for positions, _routes, costs in clans:
            leader_index = min(range(elephants_per_clan), key=costs.__getitem__)
            leader_position = positions[leader_index]
            center = clan_center_continuous(positions, _validate=False)
            separated = _worst_indices_fast(costs, sep_count, leader_index)

            next_positions: list[Position] = []
            next_routes: list[Route] = []
            next_costs: list[float] = []

            for index, position in enumerate(positions):
                stop_reason = get_stop_reason()
                if stop_reason is not None:
                    stopping_reason = stop_reason
                    partial_iteration = True
                    break

                if index == leader_index:
                    candidate_pos = update_matriarch_continuous(center, beta, _validate=False)
                elif index in separated:
                    candidate_pos = separate_position_continuous(
                        dimension,
                        lb,
                        ub,
                        rng,
                        _validate=False,
                    )
                else:
                    candidate_pos = update_elephant_continuous(
                        position,
                        leader_position,
                        alpha,
                        rng,
                        _validate=False,
                    )

                candidate_route = decode_random_key(candidate_pos, _validate=False)
                cost = route_length(candidate_route)
                evaluations += 1
                if cost < best_distance:
                    best_position = candidate_pos
                    best_route = candidate_route
                    best_distance = cost

                next_positions.append(candidate_pos)
                next_routes.append(candidate_route)
                next_costs.append(cost)

            if partial_iteration:
                break
            next_clans.append((next_positions, next_routes, next_costs))

        if partial_iteration:
            break

        clans = next_clans
        if config.preserve_global_best:
            if not any(best_route in clan_routes for _, clan_routes, _ in clans):
                _preserve_continuous_global_best(
                    clans,
                    best_position,
                    best_route,
                    best_distance,
                )

        completed = iteration
        if iteration % config.record_history_every == 0:
            record(iteration)

    if (not history or history[-1].iteration != completed
            or history[-1].evaluations != evaluations):
        record(completed)

    validate_route(best_route, dimension)
    return RunResult(
        algorithm="eho",
        problem_name=problem.name,
        best_route=best_route,
        best_distance=best_distance,
        iterations_completed=completed,
        evaluations=evaluations,
        elapsed_seconds=perf_counter() - start,
        seed=config.seed,
        history=tuple(history),
        config_snapshot=asdict(config),
        stopping_reason=stopping_reason,
        is_valid=True,
        metadata={
            "partial_iteration": partial_iteration,
            "version": __version__,
            "dataset_sha256": problem.metadata.get("sha256"),
            "initialization_atomic": True,
            "population_diversity": None,
            "eho_variant": "random_key",
            "encoding": "random_key",
            "clan_center": "arithmetic_mean",
            "clan_best_archive": False,
            "preserve_global_best": config.preserve_global_best,
            "lower_bound": lb,
            "upper_bound": ub,
        },
    )


def _solve_discrete(
    problem: TSPProblem,
    config: EHOConfig,
    *,
    progress_callback: ProgressCallback | None = None,
    stop_requested: StopRequested | None = None,
) -> RunResult:
    """Biến thể D-EHO rời rạc cũ: cập nhật clan bằng guided-swap, medoid Hamming và separation."""
    start = perf_counter()
    rng = Random(config.seed)
    clans: list[Clan] = []
    for _ in range(config.clan_count):
        members = tuple(
            random_permutation(problem.dimension, rng)
            for _ in range(config.elephants_per_clan)
        )
        costs = tuple(problem.route_length(route) for route in members)
        clans.append(Clan(members, costs))

    # Mỗi clan giữ archive matriarch riêng. Chỉ archive toàn cục là chưa đủ:
    # nếu clan mất route tốt nhất của chính nó, alpha sẽ bị kéo về leader kém hơn.
    clan_best_routes = [clan.members[clan.best_index()] for clan in clans]
    clan_best_costs = [clan.costs[clan.best_index()] for clan in clans]

    evaluations = config.population_size
    initial_candidates = [
        (clan.costs[index], clan.members[index])
        for clan in clans
        for index in range(clan.size)
    ]
    best_distance, best_route = min(initial_candidates, key=lambda item: item[0])

    history: list[IterationStat] = []
    completed = 0
    partial_iteration = False

    def record(iteration: int) -> None:
        costs = [cost for clan in clans for cost in clan.costs]
        stat = IterationStat(
            iteration=iteration,
            best_current=min(costs),
            best_so_far=best_distance,
            mean_fitness=fsum(costs) / len(costs),
            evaluations=evaluations,
            elapsed_seconds=perf_counter() - start,
            population_diversity=None,
        )
        history.append(stat)
        if progress_callback is not None:
            progress_callback(stat)

    def get_stop_reason() -> str | None:
        if stop_requested is not None and stop_requested():
            return "CANCELLED"
        if (config.time_limit_seconds is not None
                and perf_counter() - start >= config.time_limit_seconds):
            return "TIME_LIMIT"
        if config.max_evaluations is not None and evaluations >= config.max_evaluations:
            return "MAX_EVALUATIONS"
        return None

    record(0)
    stopping_reason = "MAX_ITERATIONS"
    iteration_limit = min(config.iterations, config.max_iterations)

    for iteration in range(1, iteration_limit + 1):
        stop_reason = get_stop_reason()
        if stop_reason is not None:
            stopping_reason = stop_reason
            break

        next_clans: list[Clan] = []
        partial_iteration = False

        next_clan_best_routes = list(clan_best_routes)
        next_clan_best_costs = list(clan_best_costs)

        for clan_index, clan in enumerate(clans):
            leader_index = clan.best_index()
            leader = clan.members[leader_index]
            center = clan.center()
            separated_indices = clan.worst_indices(
                config.separation_count_per_clan,
                protected_indices=(leader_index,),
            )
            separated_members = separate(
                clan.members,
                clan.costs,
                config.separation_count_per_clan,
                problem.dimension,
                rng,
                protected_indices=(leader_index,),
            )

            next_members: list[Route] = []
            next_costs: list[float] = []
            separated = set(separated_indices)

            for index, route in enumerate(clan.members):
                stop_reason = get_stop_reason()
                if stop_reason is not None:
                    stopping_reason = stop_reason
                    partial_iteration = True
                    break

                if index == leader_index:
                    candidate = update_matriarch(route, center, config.beta, rng)
                elif index in separated:
                    candidate = separated_members[index]
                else:
                    candidate = move_toward_best(route, leader, config.alpha, rng)

                cost = problem.route_length(candidate)
                evaluations += 1
                if cost < best_distance:
                    best_route, best_distance = candidate, cost
                if cost < next_clan_best_costs[clan_index]:
                    next_clan_best_routes[clan_index] = candidate
                    next_clan_best_costs[clan_index] = cost
                next_members.append(candidate)
                next_costs.append(cost)

            if partial_iteration:
                break
            next_clan = Clan(tuple(next_members), tuple(next_costs))
            if config.preserve_global_best:
                next_clan = _preserve_clan_best(
                    next_clan,
                    next_clan_best_routes[clan_index],
                    next_clan_best_costs[clan_index],
                )
            next_clans.append(next_clan)

        if partial_iteration:
            break

        clans = next_clans
        clan_best_routes = next_clan_best_routes
        clan_best_costs = next_clan_best_costs
        if config.preserve_global_best:
            # Per-clan archives retain the global best in its owning clan.
            # Inject into clan 0 only as a defensive fallback; duplicating it
            # across clans every generation would unnecessarily reduce diversity.
            if not any(best_route in clan.members for clan in clans):
                clans = _preserve_global_best(clans, best_route, best_distance)

        completed = iteration
        if iteration % config.record_history_every == 0:
            record(iteration)

    if (not history or history[-1].iteration != completed
            or history[-1].evaluations != evaluations):
        record(completed)

    validate_route(best_route, problem.dimension)
    return RunResult(
        algorithm="eho",
        problem_name=problem.name,
        best_route=best_route,
        best_distance=best_distance,
        iterations_completed=completed,
        evaluations=evaluations,
        elapsed_seconds=perf_counter() - start,
        seed=config.seed,
        history=tuple(history),
        config_snapshot=asdict(config),
        stopping_reason=stopping_reason,
        is_valid=True,
        metadata={
            "partial_iteration": partial_iteration,
            "version": __version__,
            "dataset_sha256": problem.metadata.get("sha256"),
            "initialization_atomic": True,
            "population_diversity": None,
            "eho_variant": "discrete",
            "encoding": "permutation",
            "clan_center": "hamming_medoid",
            "clan_best_archive": True,
        },
    )


def solve(
    problem: TSPProblem,
    config: EHOConfig,
    *,
    progress_callback: ProgressCallback | None = None,
    stop_requested: StopRequested | None = None,
) -> RunResult:
    """Giải TSP bằng EHO: mặc định Random-Key theo sách (Eq. 12.1–12.4) hoặc D-EHO rời rạc."""
    if not isinstance(problem, TSPProblem):
        raise ValueError("EHO yêu cầu TSPProblem.")
    if not isinstance(config, EHOConfig):
        raise ValueError("EHO yêu cầu EHOConfig.")

    if config.variant == "discrete":
        return _solve_discrete(
            problem,
            config,
            progress_callback=progress_callback,
            stop_requested=stop_requested,
        )
    return _solve_random_key(
        problem,
        config,
        progress_callback=progress_callback,
        stop_requested=stop_requested,
    )
