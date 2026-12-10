# Constraint hypergraphs

Checks the variable nodes and constraint hyperedges inferred from a DCOP. [test_graph_constraintshypergraph.py](test_graph_constraintshypergraph.py)

Run with `uv run python -m pytest tests/unit/test_graph_constraintshypergraph.py`.

## Tests

### [`test_create_node_no_neigbors`](test_graph_constraintshypergraph.py#L41)

Creates `v1` with `Variable('v1', d)`, captures `constraint_from_str('c1', 'v1 * 0.5', [v1])` in `c1`, creates `n1` with `VariableComputationNode(v1, [c1])`, and creates `link` with `ConstraintLink('c1', {'v1'})`.

The test checks the following.

- `v1` equals `n1.variable`.
- The name of `n1` equals `'v1'`.
- The type of `n1` equals `'VariableComputationNode'`.
- `n1.constraints` contains `c1`.
- `n1.constraints` equals `[c1]`.
- The length of `n1.links` equals `1`.
- `n1.links` contains `link`.
- `n1.neighbors` evaluates to false.

### [`test_create_node_with_custom_name`](test_graph_constraintshypergraph.py#L59)

Creates `d` with `Domain('d', 'test', [1, 2, 3])`, creates `v1` with `Variable('v1', d)`, captures `constraint_from_str('c1', 'v1 * 0.5', [v1])` in `c1`, and creates `n1` with `VariableComputationNode(v1, [c1], name='foo')`.

The test checks the following.

- `v1` equals `n1.variable`.
- The name of `n1` equals `'foo'`.
- The type of `n1` equals `'VariableComputationNode'`.
- `n1.constraints` equals `[c1]`.
- `n1.links` contains `ConstraintLink('c1', {'v1'})`.

### [`test_create_node_with_binary_constraint`](test_graph_constraintshypergraph.py#L73)

Creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, captures `constraint_from_str('c1', 'v1 * 0.5 - v2', [v1, v2])` in `c1`, and creates `n1` with `VariableComputationNode(v1, [c1])`.

The test checks the following.

- `v1` equals `n1.variable`.
- `n1.constraints` contains `c1`.
- `n1.constraints` equals `[c1]`.
- The length of `n1.links` equals `1`.
- `n1.links` contains `ConstraintLink('c1', {'v1', 'v2'})`.
- `set(n1.neighbors)` equals `{'v2'}`.

### [`test_create_node_with_nary_constraint`](test_graph_constraintshypergraph.py#L89)

Creates `v2` with `Variable('v2', d)`, creates `v3` with `Variable('v3', d)`, captures `constraint_from_str('c1', 'v1 * 0.5 - v2 + v3', [v1, v2, v3])` in `c1`, and creates `n1` with `VariableComputationNode(v1, [c1])`.

The test checks the following.

- `v1` equals `n1.variable`.
- `n1.constraints` contains `c1`.
- `n1.constraints` equals `[c1]`.
- The length of `n1.links` equals `1`.
- `n1.links` contains `ConstraintLink('c1', {'v1', 'v2', 'v3'})`.
- `set(n1.neighbors)` equals `{'v2', 'v3'}`.

### [`test_var_node_simple_repr`](test_graph_constraintshypergraph.py#L106)

Creates `v1` with `Variable('v1', d)`, captures `constraint_from_str('c1', 'v1 * 0.5', [v1])` in `c1`, creates `cv1` with `VariableComputationNode(v1, [c1])`, and reconstructs `cv1_obtained` from `r`.

The test checks the following.

- `cv1` equals `cv1_obtained`.
- `cv1_obtained.variable` equals `v1`.
- `cv1_obtained.constraints` equals `[c1]`.
- `cv1_obtained.links` equals `[ConstraintLink('c1', {'v1'})]`.
- `cv1_obtained.neighbors` equals an empty list.

### [`test_link_simple_repr`](test_graph_constraintshypergraph.py#L123)

Creates `link` with `ConstraintLink('c1', ['c1', 'c2', 'c3'])`, converts `link` to its simple representation in `r`, and reconstructs `link_obtained` from `r`.

The test checks the following.

- The `'__module__'` entry in `r` equals `'pydcop.computations_graph.constraints_hypergraph'`.
- The `'__qualname__'` entry in `r` equals `'ConstraintLink'`.
- The `'name'` entry in `r` equals `'c1'`.
- `set(r['nodes'])` equals `{'c1', 'c2', 'c3'}`.
- `link` equals `link_obtained`.
- The name of `link_obtained` equals `'c1'`.
- The type of `link_obtained` equals `'constraint_link'`.
- `link_obtained.nodes` equals `frozenset({'c1', 'c2', 'c3'})`.

### [`test_build_graph_from_dcop`](test_graph_constraintshypergraph.py#L139)

Creates `v3` with `Variable('v3', d)`, creates `dcop` with `DCOP('dcop_test', 'min')`, calls `dcop += ('c1', 'v1 * 0.5 + v2 - v3', [v1, v2, v3])`, and captures `build_computation_graph(dcop)` in `graph`.
Checks that the type of `graph` equals `'ConstraintHyperGraph'`.

Captures `list(graph.links)` in `links`.
Checks that the length of `links` equals `1` and `links` contains `ConstraintLink(c1.name, {'v1', 'v2', 'v3'})`.

Captures `list(graph.nodes)` in `nodes`.
The test checks the following.

- The length of `nodes` equals `3`.
- `nodes` contains `VariableComputationNode(v1, [c1])`.
- `nodes` contains `VariableComputationNode(v2, [c1])`.
- `nodes` contains `VariableComputationNode(v3, [c1])`.
- `set(graph.node_names())` equals `{'v1', 'v2', 'v3'}`.
- `graph.computation('v1')` equals `VariableComputationNode(v1, [c1])`.
- `graph.computation('v2')` equals `VariableComputationNode(v2, [c1])`.
- `graph.computation('v3')` equals `VariableComputationNode(v3, [c1])`.

### [`test_build_graph_from_variables_constraints`](test_graph_constraintshypergraph.py#L166)

- Creates `v2` with `Variable('v2', d)`.
- Creates `v3` with `Variable('v3', d)`.
- Captures `constraint_from_str('c1', 'v1 * 0.5 + v2 - v3', [v1, v2, v3])` in `c1`.
- Captures `build_computation_graph(variables=[v1, v2, v3], constraints=[c1])` in `graph`.

The test checks the following.

- The type of `graph` equals `'ConstraintHyperGraph'`.
- `graph.links` equals `{ConstraintLink(c1.name, {'v1', 'v2', 'v3'})}`.
- `set(graph.node_names())` equals `{'v1', 'v2', 'v3'}`.
- `graph.computation('v1')` equals `VariableComputationNode(v1, [c1])`.
- `graph.computation('v2')` equals `VariableComputationNode(v2, [c1])`.
- `graph.computation('v3')` equals `VariableComputationNode(v3, [c1])`.

### [`test_graph_density`](test_graph_constraintshypergraph.py#L184)

Creates `v3` with `Variable('v3', d)`, captures `constraint_from_str('c1', 'v1 * 0.5 + v2 - v3', [v1, v2, v3])` in `c1`, calls `dcop.add_constraint(c1)`, and captures `build_computation_graph(dcop)` in `graph`.
Checks that the length of `graph.nodes` equals `3` and `graph.links` equals `{ConstraintLink(c1.name, {'v1', 'v2', 'v3'})}`.

Captures `graph.density()` in `density`.
Checks that `density` equals `1 / 3`.
