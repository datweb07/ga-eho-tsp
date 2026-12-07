from dataclasses import asdict
import json
import os
from pathlib import Path
import subprocess
import sys

from ga_eho_tsp.cli import main
from ga_eho_tsp.experiments.benchmark import benchmark

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data/03Cities-6.txt'


def test_cli_subprocess_headless(tmp_path):
    output = tmp_path / 'result.json'
    environment = dict(os.environ, PYTHONPATH=str(ROOT/'src'), PYTHONIOENCODING='utf-8')
    result = subprocess.run([sys.executable,'-m','ga_eho_tsp.cli','solve','--algorithm','ga',
        '--dataset',str(DATA),'--generations','3','--json',str(output)],capture_output=True,text=True,encoding='utf-8',env=environment)
    assert result.returncode == 0, result.stderr
    assert 'distance=6' in result.stdout
    record = json.loads(output.read_text(encoding='utf-8'))
    assert record['best_route'][0] == 0 and len(record['best_route']) == 3
    assert record['iterations_completed'] == 3


def test_cli_errors_and_validate(capsys,tmp_path):
    assert main(['validate','--dataset',str(DATA)]) == 0
    assert main(['validate','--dataset',str(tmp_path/'missing')]) == 2
    assert main(['solve','--dataset',str(DATA),'--mutation-rate','-1']) == 2
    assert main(['solve','--dataset',str(DATA),'--algorithm','eho','--alpha','-1']) == 2
    assert main(['solve','--dataset',str(DATA),'--algorithm','eho','--lower-bound','5','--upper-bound','1']) == 2
    capsys.readouterr()

    assert main(['solve','--dataset',str(DATA),'--algorithm','eho','--max-iterations','3']) == 0
    out_rk = capsys.readouterr().out
    assert 'algorithm=eho' in out_rk and 'distance=6' in out_rk

    assert main(['solve','--dataset',str(DATA),'--algorithm','eho','--eho-variant','discrete','--max-iterations','3']) == 0
    out_disc = capsys.readouterr().out
    assert 'algorithm=eho' in out_disc and 'distance=6' in out_disc


def test_benchmark_exports(tmp_path):
    config = tmp_path/'config.json'
    config.write_text(json.dumps({'seeds':[11,23,37,53,71], 'datasets':[str(DATA)],
        'ga':{'population_size':5,'generations':2},'output_dir':'output'}))
    report = benchmark(config)
    assert report['summary'][0]['distance_mean'] == 6
    assert report['summary'][0]['distance_std'] == 0
    assert len((tmp_path/'output/raw.csv').read_text().splitlines()) == 6
    assert len(list((tmp_path/'output').glob('03Cities-6-*.json'))) == 5


def test_benchmark_keeps_failures(tmp_path, monkeypatch):
    import importlib
    module = importlib.import_module('ga_eho_tsp.experiments.benchmark')
    def fail(*args, **kwargs):
        raise ValueError('injected failure for test')
    monkeypatch.setattr(module, 'solve_ga', fail)
    config = tmp_path/'config.json'
    config.write_text(json.dumps({'seeds':[11,23,37,53,71], 'datasets':[str(DATA)],
        'ga':{'population_size':5,'generations':2},'output_dir':'output'}))
    report = benchmark(config)
    assert report['failed_runs'] == 5
    assert report['summary'][0]['distance_mean'] is None
    assert (tmp_path/'output/raw.csv').read_text().count('FAILED') == 5


def test_benchmark_eho_both_variants(tmp_path):
    config = tmp_path/'eho_config.json'
    config.write_text(json.dumps({
        'algorithm': 'eho',
        'seeds': [11, 23, 37, 53, 71],
        'datasets': [str(DATA)],
        'clan_count': 2,
        'elephants_per_clan': 4,
        'iterations': 2,
        'max_iterations': 2,
        'variants': [
            {'name': 'random_key', 'eho': {'variant': 'random_key'}},
            {'name': 'discrete', 'eho': {'variant': 'discrete'}},
        ],
        'output_dir': 'eho_output',
    }))
    report = benchmark(config)
    assert report['failed_runs'] == 0
    assert report['total_runs'] == 10
    variants = {row['variant'] for row in report['summary']}
    assert variants == {'random_key', 'discrete'}
    assert all(row['distance_mean'] == 6 for row in report['summary'])
