"""Run from the repository root with Python 3 and GNU C++20."""
import json
from pathlib import Path
import subprocess
import tempfile

if not __debug__:
    raise SystemExit('Run tests with assertions enabled')

fixture = Path('tests/empty_optional.json')
subprocess.run(['make'], check=True)
objects = sorted(p for p in Path('build/obj').glob('*.o') if p.name != 'main.o')
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp) / 'check'
    result = Path(tmp) / 'solution.json'
    mandatory = Path(tmp) / 'mandatory.json'
    subprocess.run(['g++', '-std=c++20', '-Isrc', 'tests/empty_optional.cpp',
                    *objects, '-o', exe], check=True)
    subprocess.run([exe, fixture, result], check=True)
    patients = json.loads(result.read_text())['patients']
    assert len(patients) == 2 and patients[0]['admission_day'] == 0
    assert patients[1] == {'id': 'p27', 'admission_day': 'none'}

    data = json.loads(fixture.read_text())
    data['patients'][1].update(mandatory=True, surgery_due_day=0)
    mandatory.write_text(json.dumps(data))
    control = subprocess.run([exe, mandatory, result], text=True, capture_output=True)
    assert control.returncode == 1, control
    assert 'Mandatory patient 1 has no allowed values' in control.stdout, control
    # No patient or nurse move exists. The CLI must terminate with the
    # only feasible schedule, including the elective omission penalty.
    data = json.loads(fixture.read_text())
    data['patients'] = data['patients'][1:]
    fixed = Path(tmp) / 'fixed.json'
    fixed.write_text(json.dumps(data))
    result.unlink()
    run = subprocess.run(['build/main', fixed, '123', result], text=True,
                         capture_output=True, check=True, timeout=10)
    assert run.stdout.splitlines()[-1] == str(data['weights']['unscheduled_optional'])
    assert json.loads(result.read_text())['patients'] == [patients[1]]
    print('PASS: omission, move generation, penalty, output, mandatory rejection and fixed schedule')
