# Ising generator

Checks lattice structure, generated coupling and field relations, and seeded generation. [test_generate_ising.py](test_generate_ising.py)

Run with `uv run python -m pytest tests/unit/test_generate_ising.py`.

## Tests

### [`test_generate_unary_constraints`](test_generate_ising.py#L21)

Creates `domain` with `Domain('d', 'd', [0, 1])`, sets `k` to `0.05`, and captures `generate_unary_constraints(variables, k, extensive=True)` in `constraints`.

The test checks the following.

- The length of `constraints` equals `10`.
- For each `constraint` in `constraints.values()`, `constraint` is an instance of `Constraint`, `-k` is at most `constraint(0)` and `constraint(0)` is at most `k`, `-k` is at most `constraint(1)` and `constraint(1)` is at most `k`, and `-constraint(1)` equals `constraint(0)`.

### [`test_generate_unary_extensive_constraint`](test_generate_ising.py#L36)

Creates `domain` with `Domain('d', 'd', [0, 1])`, creates `variable` with `Variable('v', domain)`, sets `k` to `0.05`, and captures `generate_unary_extensive_constraint(variable, k)` in `constraint`.

The test checks the following.

- `constraint` is an instance of `Constraint`.
- `constraint` is an instance of `NAryMatrixRelation`.
- `-k` is at most `constraint(0)` and `constraint(0)` is at most `k`.
- `-k` is at most `constraint(1)` and `constraint(1)` is at most `k`.
- `-constraint(1)` equals `constraint(0)`.

### [`test_generate_unary_intentional_constraint`](test_generate_ising.py#L50)

Creates `domain` with `Domain('d', 'd', [0, 1])`, creates `variable` with `Variable('v', domain)`, sets `k` to `0.05`, and captures `generate_unary_intentional_constraint(variable, k)` in `constraint`.

The test checks the following.

- `constraint` is an instance of `Constraint`.
- `constraint` is an instance of `NAryFunctionRelation`.
- `-k` is at most `constraint(0)` and `constraint(0)` is at most `k`.
- `-k` is at most `constraint(1)` and `constraint(1)` is at most `k`.
- `-constraint(1)` equals `constraint(0)`.

### [`test_generate_binary_intentional_constraint`](test_generate_ising.py#L64)

- Creates `variable1` with `Variable('v1', domain)`.
- Creates `variable2` with `Variable('v2', domain)`.
- Captures `generate_binary_intentional_constraint(variable1, variable2, b)` in `constraint`.
- Calls `check_binary_constraint(constraint, bin_range=b)`.

Checks that `constraint` is an instance of `NAryFunctionRelation`.

### [`test_generate_binary_extensive_constraint`](test_generate_ising.py#L75)

- Creates `variable1` with `Variable('v1', domain)`.
- Creates `variable2` with `Variable('v2', domain)`.
- Captures `generate_binary_extensive_constraint(variable1, variable2, b)` in `constraint`.
- Calls `check_binary_constraint(constraint, bin_range=b)`.

Checks that `constraint` is an instance of `NAryMatrixRelation`.

### [`test_generate_binary_variables`](test_generate_ising.py#L87)

Captures `nx.grid_2d_graph(4, 5, periodic=True)` in `grid_graph`, creates `domain` with `Domain('d', 'd', [0, 1])`, and captures `generate_binary_variables(grid_graph, domain)` in `variables`.

Checks that the length of `variables` equals `4 * 5` and for each `(name, variable)` in `variables.items()`, the domain of `variable` equals `domain` and `name` equals `variable.name`.

### [`test_generate_binary_constraints`](test_generate_ising.py#L99)

- Captures `nx.grid_2d_graph(row_count, col_count, periodic=True)` in `grid_graph`.
- Creates `domain` with `Domain('d', 'd', [0, 1])`.
- Captures `generate_binary_variables(grid_graph, domain)` in `variables`.
- Captures `generate_binary_constraints(grid_graph, variables, bin_range, True)` in `constraints`.

Checks that the length of `constraints` equals `len(list(grid_graph.edges))` and for each `constraint` in `constraints.values()`, `constraint` is an instance of `NAryMatrixRelation`.

Captures `generate_binary_constraints(grid_graph, variables, bin_range, False)` in `constraints`.
Checks that the length of `constraints` equals `len(list(grid_graph.edges))` and for each `constraint` in `constraints.values()`, `constraint` is an instance of `NAryFunctionRelation`.

### [`test_seed_makes_ising_generation_reproducible`](test_generate_ising.py#L119)

- Captures `generate_ising(3, 3, 1.6, 0.05, True, False, True, True, random_generator=Random(12))` in `(dcop1, var_mapping1, fg_mapping1)`.
- Captures `generate_ising(3, 3, 1.6, 0.05, True, False, True, True, random_generator=Random(12))` in `(dcop2, var_mapping2, fg_mapping2)`.

Checks that `dcop_yaml(dcop1)` equals `dcop_yaml(dcop2)`, `var_mapping1` equals `var_mapping2`, and `fg_mapping1` equals `fg_mapping2`.

### [`test_ising_defaults_agent_capacity`](test_generate_ising.py#L132)

Captures `generate_ising(3, 3, 1.6, 0.05, True, False, True, True, random_generator=Random(12))` in `(dcop, _, _)`.

Checks that `dcop.agents['a_0_0'].capacity` equals `999`.

### [`test_ising_capacity_can_be_overridden`](test_generate_ising.py#L140)

Captures `generate_ising(3, 3, 1.6, 0.05, True, False, True, True, random_generator=Random(12), capacity=42)` in `(dcop, _, _)`.

Checks that `dcop.agents['a_0_0'].capacity` equals `42`.

### [`test_distribution_results_use_the_requested_mapping_and_graph`](test_generate_ising.py#L157)

- Sets `fg_mapping` to `{'a_0_0': ['v_0_0', 'cu_v_0_0', 'cb_v_0_0_v_0_1']}`.
- Sets `var_mapping` to `{'a_0_0': ['v_0_0']}`.
- Captures `dict(build_distribution_results('ising.yaml', fg_mapping, var_mapping, fg_dist=True, var_dist=True))` in `results`.

The test checks the following.

- The `'graph'` entry in `results['fgdist']['inputs']` equals `'factor_graph'`.
- The `'distribution'` entry in `results['fgdist']` equals `fg_mapping`.
- The `'graph'` entry in `results['vardist']['inputs']` equals `'constraints_graph'`.
- The `'distribution'` entry in `results['vardist']` equals `var_mapping`.
