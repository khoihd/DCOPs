# The mixed-problem generator CLI

Runs the generator as a subprocess and checks the YAML it produces for mixed DCOP instances. [test_generate_mixed_problem.py](test_generate_mixed_problem.py)

Run with `uv run python -m pytest tests/dcop_cli/test_generate_mixed_problem.py`.

## Tests

### [`test_mixed_problem_defaults_to_intentional_constraints`](test_generate_mixed_problem.py#L7)

Captures `run_generate_output()` in `output`.
Checks that `output` contains `b'type: intention'` and `b'type: extensional'` is absent from `output`.

Captures `load_dcop(output)` in `dcop`.
Checks that the length of `dcop.constraints` equals `2`.

### [`test_mixed_problem_extensive_flag_generates_extensional_constraints`](test_generate_mixed_problem.py#L16)

Captures `run_generate_output(extensive=True)` in `output`.
Checks that `output` contains `b'type: extensional'` and `b'type: intention'` is absent from `output`.

Captures `load_dcop(output)` in `dcop`.
Checks that the length of `dcop.constraints` equals `2`.

### [`test_mixed_problem_capacity_is_written_on_agents`](test_generate_mixed_problem.py#L25)

Captures `run_generate_output(capacity=25)` in `output` and captures `load_dcop(output)` in `dcop`.

Checks that `dcop.agents['a1'].capacity` equals `25` and `dcop.agents['a2'].capacity` equals `25`.

### [`test_mixed_problem_defaults_capacity_on_agents`](test_generate_mixed_problem.py#L33)

Captures `run_generate_output()` in `output` and captures `load_dcop(output)` in `dcop`.

Checks that `dcop.agents['a1'].capacity` equals `999` and `dcop.agents['a2'].capacity` equals `999`.
