# Factor graphs

Checks the variable and factor nodes and how a relation’s scope determines their links. [test_graph_factorgraph.py](test_graph_factorgraph.py)

Run with `uv run python -m pytest tests/unit/test_graph_factorgraph.py`.

## Tests

### [`test_one_var_one_factor`](test_graph_factorgraph.py#L44)

Creates `d1` with `Domain('d1', '--', [1, 2, 3])`, creates `v1` with `Variable('v1', d1)`, calls `dcop += ('c1', '0.5 * v1', [v1])`, and captures `build_computation_graph(dcop)` in `g`.

Checks that the length of `g.links` equals `1` and the length of `g.nodes` equals `2`.

### [`test_two_var_one_factor`](test_graph_factorgraph.py#L56)

Creates `v1` with `Variable('v1', d1)`, creates `v2` with `Variable('v2', d1)`, calls `dcop += ('c1', '0.5 * v1 + v2', [v1, v2])`, and captures `build_computation_graph(dcop)` in `g`.

Checks that the length of `g.links` equals `2` and the length of `g.nodes` equals `3`.

### [`test_density_two_var_one_factor`](test_graph_factorgraph.py#L69)

Creates `v1` with `Variable('v1', d1)`, creates `v2` with `Variable('v2', d1)`, calls `dcop += ('c1', '0.5 * v1 + v2', [v1, v2])`, and captures `build_computation_graph(dcop)` in `g`.

Checks that `g.density()` equals `4 / 6`.

### [`test_build_graph_slices_external_variables`](test_graph_factorgraph.py#L81)

Creates `v1` with `Variable('v1', d1)`, captures `constraint_from_str('c1', 'v1 + e1', [v1, e1])` in `c1`, sets `dcop._constraints` to `{c1.name: c1, external_only.name: external_only}`, and captures `build_computation_graph(dcop)` in `g`.

The test checks the following.

- `g.node_names()` equals `['v1', 'c1']`.
- `g.links` equals `{FactorGraphLink('c1', 'v1')}`.
- `g.computation('v1').constraints_names` equals `['c1']`.
- `g.computation('c1').variables` equals `[v1]`.
- `g.computation('c1').factor(v1=0)` equals `1`.

## `TestFactorGraphComputation`

### [`test_create_ok`](test_graph_factorgraph.py#L104)

Captures `constraint_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, creates `cv1` with `VariableComputationNode(v1, ['f1'])`, creates `cf1` with `FactorComputationNode(f1)`, and creates `cg` with `ComputationsFactorGraph([cv1], [cf1])`.

The test checks the following.

- The type of `cg` equals `'FactorGraph'`.
- `cg.nodes` equals `[cv1, cf1]`.
- `cg.node_names()` equals `['v1', 'f1']`.
- `cg.computation('v1')` is the same object as `cv1`.
- `cg.computation('f1')` is the same object as `cf1`.
- `cg.density()` equals `1`.
- The type of `cv1` equals `'VariableComputation'`.
- `cv1.variable` equals `v1`.
- `cv1.constraints_names` equals `['f1']`.
- The type of `cf1` equals `'FactorComputation'`.
- `cf1.factor` equals `f1`.
- `cf1.variables` equals `[v1]`.
- `cg.links` equals `{FactorGraphLink('f1', 'v1')}`.

### [`test_raise_when_duplicate_computation_name`](test_graph_factorgraph.py#L130)

Creates `v1` with `Variable('v1', d1)`, captures `constraint_from_str('v1', 'v1 * 0.5', [v1])` in `f1`, creates `cv1` with `VariableComputationNode(v1, ['f1'])`, and creates `cf1` with `FactorComputationNode(f1)`.

Checks that `ComputationsFactorGraph([cv1], [cf1])` raises `KeyError` and `str(error.exception)` contains `'duplicate computation names: v1'`.

## Standalone tests

### [`test_factornode_simple_repr`](test_graph_factorgraph.py#L143)

Captures `constraint_from_str('f1', 'v1 * 0.5', [v1])` in `f1`, creates `cf1` with `FactorComputationNode(f1)`, converts `cf1` to its simple representation in `r`, and reconstructs `obtained` from `r`.

Checks that `obtained` equals `cf1` and `cf1.factor` equals `obtained.factor`.

### [`test_variablenode_simple_repr`](test_graph_factorgraph.py#L157)

Creates `v1` with `Variable('v1', d1)`, creates `cv1` with `VariableComputationNode(v1, ['f1'])`, converts `cv1` to its simple representation in `r`, and reconstructs `obtained` from `r`.

Checks that `obtained` equals `cv1` and `cv1.variable` equals `obtained.variable`.
