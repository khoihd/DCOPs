# Graph-coloring generator

Checks generated variables, relations, modes, and repeatable random generation. [test_generate_graphcoloring.py](test_generate_graphcoloring.py)

Run with `uv run python -m pytest tests/dcop_cli/test_generate_graphcoloring.py`.

## Tests

### [`test_random_soft`](test_generate_graphcoloring.py#L20)

Captures `run_generate('random', 10, 3, soft=True, p_edge=0.5)` in `dcop`.

Checks that the length of `dcop.variables` equals `10`.

### [`test_random_hard`](test_generate_graphcoloring.py#L25)

Captures `run_generate('random', 10, 3, soft=False, p_edge=0.5)` in `dcop`.

Checks that the length of `dcop.variables` equals `10`.

### [`test_grid_hard`](test_generate_graphcoloring.py#L30)

Captures `run_generate('grid', 9, 3, soft=False)` in `dcop`.

Checks that the length of `dcop.variables` equals `9`, the length of `dcop.constraints` equals `12`, and `dcop.agents['a00'].capacity` equals `999`.

### [`test_capacity_can_be_overridden`](test_generate_graphcoloring.py#L37)

Captures `run_generate('grid', 9, 3, soft=False, capacity=42)` in `dcop`.

Checks that `dcop.agents['a00'].capacity` equals `42`.

### [`test_grid_hard_max_objective`](test_generate_graphcoloring.py#L43)

Captures `run_generate('grid', 4, 3, soft=False, objective='max')` in `dcop`.
Checks that `dcop.objective` equals `'max'`.

Captures `next(iter(dcop.constraints.values()))` in `constraint`, sets `(var1, var2)` from `constraint.dimensions`, and sets `(color1, color2)` from `var1.domain.values[:2]`.
Checks that `constraint(**{var1.name: color1, var2.name: color1})` equals `-999999` and `constraint(**{var1.name: color1, var2.name: color2})` equals `0`.

### [`test_color_values_use_capital_english_letters`](test_generate_graphcoloring.py#L53)

Captures `run_generate('grid', 4, 12, soft=False)` in `dcop` and sets `domain` from `dcop.domains['colors']`.

Checks that `list(domain.values)` equals `list('ABCDEFGHIJKL')`.

### [`test_scalefree_hard`](test_generate_graphcoloring.py#L60)

Captures `run_generate('scalefree', 20, 3, soft=False, m_edge=2)` in `dcop`.

Checks that the length of `dcop.variables` equals `20`.

### [`test_seed_makes_random_soft_generation_reproducible`](test_generate_graphcoloring.py#L65)

Captures `run_generate_output('random', 10, 3, soft=True, p_edge=0.5, seed=12)` in `output1` and captures `run_generate_output('random', 10, 3, soft=True, p_edge=0.5, seed=12)` in `output2`.

Checks that `output1` equals `output2`.

### [`test_objective_is_required`](test_generate_graphcoloring.py#L72)

Sets `cmd` from `f'{pydcop_cmd()} generate graph_coloring --graph grid --variables_count 4 --colors_count 3'`.

Checks that `check_output(cmd, stderr=STDOUT, timeout=10, shell=True)` raises `CalledProcessError`.
