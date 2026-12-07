"""Hợp đồng không cần import EHO hoặc GUI."""

from dataclasses import asdict, fields
import json
import os
from pathlib import Path
import subprocess
import sys

from ga_eho_tsp.algorithms.ga import solve
from ga_eho_tsp.domain.models import EHOConfig, GAConfig, RunResult, TSPProblem
from ga_eho_tsp.domain.protocols import Solver

ROOT = Path(__file__).resolve().parents[1]


def test_shared_contract_and_serialization():
    solver: Solver[GAConfig] = solve
    problem = TSPProblem('triangle', ((0,1,2),(1,0,3),(2,3,0)))
    result = solver(problem, GAConfig(generations=1))
    expected = {'algorithm','problem_name','best_route','best_distance','iterations_completed',
        'evaluations','elapsed_seconds','seed','history','config_snapshot','stopping_reason','is_valid','metadata'}
    assert {field.name for field in fields(RunResult)} == expected
    record = json.loads(json.dumps(asdict(result)))
    assert record['best_route'][0] == 0 and len(record['best_route']) == 3
    assert record['best_distance'] == 6
    assert EHOConfig().population_size == GAConfig().population_size == 80
    # Kiểm tra độc lập tiến trình để không bị ảnh hưởng thứ tự import của các test khác
    env = dict(os.environ, PYTHONPATH=str(ROOT / 'src'))
    check = subprocess.run(
        [
            sys.executable,
            '-c',
            (
                'import sys; '
                'import ga_eho_tsp.algorithms.ga; '
                'assert not any(n.startswith("ga_eho_tsp.algorithms.eho") for n in sys.modules); '
                'assert "tkinter" not in sys.modules and "matplotlib.pyplot" not in sys.modules'
            ),
        ],
        capture_output=True,
        text=True,
        env=env,
    )
    assert check.returncode == 0, check.stderr
