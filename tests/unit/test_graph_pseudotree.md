# Pseudotrees

Checks pseudotree generation and the parent, child, and pseudo-edge relationships exposed to algorithms. [test_graph_pseudotree.py](test_graph_pseudotree.py)

Run with `uv run python -m pytest tests/unit/test_graph_pseudotree.py`.

## `DfsTreeGenerationTests`

### [`test_find_neighbors_relations`](test_graph_pseudotree.py#L45)

- Captures `_BuildingNode(Variable('x1', domain))` in `n1`.
- Captures `_BuildingNode(Variable('x2', domain))` in `n2`.
- Captures `_BuildingNode(Variable('x3', domain))` in `n3`.
- Creates `r1` with `NAryFunctionRelation(lambda x, y: x + y, [n1.variable, n2.variable], name='r1')`.

Checks that `_find_neighbors_relations(n1, relations, nodes)` equals `([n2], [r1])`, `_find_neighbors_relations(n2, relations, nodes)` equals `([n1], [r1])`, and `_find_neighbors_relations(n3, relations, nodes)` equals `([], [])`.

### [`test_root`](test_graph_pseudotree.py#L65)

- Creates `x1` with `Variable('x1', domain)`.
- Creates `r1` with `NAryFunctionRelation(lambda x, y: x + y, [x1, x2], name='r1')`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: x - y, [x2, x3], name='r2')`.
- Captures `_generate_dfs_tree(variables, relations, x1)` in `tree_root`.

Checks that `tree_root.variable` equals `x1`.

Captures `_generate_dfs_tree(variables, relations)` in `tree_root`.
Checks that `variables` contains `tree_root.variable`.

### [`test_2nodes_tree`](test_graph_pseudotree.py#L82)

Creates `x1` with `Variable('x1', domain)`, creates `r1` with `NAryFunctionRelation(lambda x, y: x + y, [x1, x2], name='r1')`, sets `relations` to `[r1]`, and captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`.
The test checks the following.

- `root.variable` equals `x1`.
- `root.parent` is `None`.
- The length of `root.children` equals `1`.
- The length of `root.relations` equals `1`.

Sets `node` from `root.children[0]`.
The test checks the following.

- `node.variable` equals `x2`.
- `root.pseudo_children` equals an empty list.
- `root.pseudo_parents` equals an empty list.
- `node.parent` equals `root`.
- `node.children` equals an empty list.
- `node.pseudo_children` equals an empty list.
- `node.pseudo_parents` equals an empty list.
- `node.relations` equals `[r1]`.

### [`test_3nodes_tree`](test_graph_pseudotree.py#L110)

- Creates `x1` with `Variable('x1', domain)`.
- Creates `r1` with `NAryFunctionRelation(lambda x, y: x + y, [x1, x2], name='r1')`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: x + y, [x1, x3], name='r1')`.
- Captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`.

Checks that `root.variable` equals `x1`, `root.parent` is `None`, and the length of `root.children` equals `2`.

Sets `c1` from `root.children[0]` and sets `c2` from `root.children[1]`.
The test checks the following.

- `[x2, x3]` contains `c1.variable`.
- `[x2, x3]` contains `c2.variable`.
- `c1` differs from `c2`.
- `root.pseudo_children` equals an empty list.
- `root.pseudo_parents` equals an empty list.
- `c1.parent` equals `root`.
- `c1.children` equals an empty list.
- `c1.pseudo_children` equals an empty list.
- `c1.pseudo_parents` equals an empty list.
- `c2.parent` equals `root`.
- `c2.children` equals an empty list.
- `c2.pseudo_children` equals an empty list.
- `c2.pseudo_parents` equals an empty list.

### [`test_3nodes_tree_cycle`](test_graph_pseudotree.py#L146)

- Creates `x1` with `Variable('x1', domain)`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: x + y, [x1, x3], name='r2')`.
- Creates `r3` with `NAryFunctionRelation(lambda x, y: x + y, [x2, x3], name='r3')`.
- Captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`.

Checks that `root.variable` equals `x1`, `root.parent` is `None`, and the length of `root.children` equals `1`.

Sets `c1` from `root.children[0]`.
The test checks the following.

- `[x2, x3]` contains `c1.variable`.
- The length of `root.pseudo_children` equals `1`.
- `root.pseudo_parents` equals an empty list.
- `c1.parent` equals `root`.
- The length of `c1.children` equals `1`.

Sets `c2` from `c1.children[0]`.
Checks that `c2.children` equals an empty list, `c2.pseudo_children` equals an empty list, and `c2.pseudo_parents` equals `[root]`.

### [`test_3nodes_tree_cycle_3ary`](test_graph_pseudotree.py#L177)

Creates `x1` with `Variable('x1', domain)`, creates `r1` with `NAryFunctionRelation(lambda x, y, z: x + y + z, [x1, x2, x3], name='r1')`, sets `relations` to `[r1]`, and captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`.
The test checks the following.

- `root.variable` equals `x1`.
- `root.parent` is `None`.
- The length of `root.children` equals `1`.
- The length of `root.relations` equals `1`.

Sets `c1` from `root.children[0]`.
The test checks the following.

- `[x2, x3]` contains `c1.variable`.
- The length of `root.pseudo_children` equals `1`.
- `root.pseudo_parents` equals an empty list.
- `c1.parent` equals `root`.
- The length of `c1.children` equals `1`.

Sets `c2` from `c1.children[0]`.
The test checks the following.

- `c2.children` equals an empty list.
- `c2.pseudo_children` equals an empty list.
- `c2.pseudo_parents` equals `[root]`.
- The length of `c1.relations` equals `1`.
- The length of `c2.relations` equals `1`.

### [`test_4nodes`](test_graph_pseudotree.py#L212)

Creates `x1` with `Variable('x1', domain)`, sets `relations` to `[r1, r2, r3, r4]`, captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`, and calls `check_tree(root)`.

The test checks the following.

- `root.variable` equals `x1`.
- `root.parent` is `None`.
- The length of `root.children` equals `1`.
- The length of `root.relations` equals `2`.

### [`test_visit_tree`](test_graph_pseudotree.py#L244)

- Sets `variables` to `[x1, x2, x3, x4]`.
- Creates `r3` with `NAryFunctionRelation(binary_func, [x2, x3], name='r3')`.
- Creates `r4` with `NAryFunctionRelation(binary_func, [x2, x4], name='r4')`.
- Captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`.

Checks that for each `node` in `_visit_tree(root)`, `variables` contains `node.variable` and the length of `variables` equals `0`.

## `PseudoTreeGeneration`

### [`test_build_single_var`](test_graph_pseudotree.py#L299)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `dcop` with `DCOP('test', 'min')`, sets `dcop.variables` to `{'v1': v1}`, and captures `build_computation_graph(dcop)` in `cg`.

Checks that the length of `cg.nodes` equals `1`, `cg.computation('v1').variable` equals `v1`, and the length of `cg.links` equals `0`.

### [`test_build_two_var`](test_graph_pseudotree.py#L310)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `v2` with `Variable('v2', [1, 2, 3])`, calls `dcop.add_constraint(c1)`, and captures `build_computation_graph(dcop)` in `cg`.

The test checks the following.

- The length of `cg.nodes` equals `2`.
- `cg.computation('v1').variable` equals `v1`.
- `cg.computation('v2').variable` equals `v2`.
- The length of `cg.links` equals `2`.

### [`test_3nodes_tree_cycle`](test_graph_pseudotree.py#L326)

Calls `dcop.add_constraint(r1)`, calls `dcop.add_constraint(r2)`, calls `dcop.add_constraint(r3)`, and captures `build_computation_graph(dcop)` in `cg`.
The test checks the following.

- The length of `cg.nodes` equals `len(variables)`.
- The length of `cg.roots` equals `1`.
- `[x1, x2, x3]` contains `cg.roots[0].variable`.
- `cg.roots[0].parent` is `None`.

Captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`.
Checks that `root.variable` equals `x1` and `root.parent` is `None`.

## `DfsTreeDpopTests`

### [`test_2nodes_tree_relation_at_bottom`](test_graph_pseudotree.py#L358)

Creates `x1` with `Variable('x1', domain)`, sets `relations` to `[r1]`, captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`, and calls `_filter_relation_to_lowest_node(root)`.
The test checks the following.

- `root.variable` equals `x1`.
- `root.parent` is `None`.
- The length of `root.children` equals `1`.
- The length of `root.relations` equals `0`.

Sets `node` from `root.children[0]`.
The test checks the following.

- `node.variable` equals `x2`.
- `root.pseudo_children` equals an empty list.
- `root.pseudo_parents` equals an empty list.
- `node.parent` equals `root`.
- `node.children` equals an empty list.
- `node.pseudo_children` equals an empty list.
- `node.pseudo_parents` equals an empty list.
- `node.relations` equals `[r1]`.

### [`test_3nodes_tree_cycle_3ary_rel_bottom`](test_graph_pseudotree.py#L387)

Creates `x1` with `Variable('x1', domain)`, sets `relations` to `[r1]`, captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`, and calls `_filter_relation_to_lowest_node(root)`.
The test checks the following.

- `root.variable` equals `x1`.
- `root.parent` is `None`.
- The length of `root.children` equals `1`.
- The length of `root.relations` equals `0`.

Sets `c1` from `root.children[0]`.
The test checks the following.

- `[x2, x3]` contains `c1.variable`.
- The length of `root.pseudo_children` equals `1`.
- `root.pseudo_parents` equals an empty list.
- `c1.parent` equals `root`.
- The length of `c1.children` equals `1`.

Sets `c2` from `c1.children[0]`.
The test checks the following.

- `c2.children` equals an empty list.
- `c2.pseudo_children` equals an empty list.
- `c2.pseudo_parents` equals `[root]`.
- `len(c1.relations) + len(c2.relations)` equals `1`.

### [`test_4nodes`](test_graph_pseudotree.py#L422)

Creates `x1` with `Variable('x1', domain)`, captures `_generate_dfs_tree(variables, relations, root=x1)` in `root`, calls `_filter_relation_to_lowest_node(root)`, and calls `check_tree(root)`.

The test checks the following.

- `root.variable` equals `x1`.
- `root.parent` is `None`.
- The length of `root.children` equals `1`.
- The length of `root.relations` equals `0`.

## `TestPseudoTreeSimpleRepr`

### [`test_node`](test_graph_pseudotree.py#L457)

Creates `v1` with `Variable('v1', [1, 2, 3])`, creates `link` with `PseudoTreeLink('parent', 'v1', 'v2')`, creates `node` with `PseudoTreeNode(v1, [], [link])`, and reconstructs `node2` from `r`.

The test checks the following.

- `node` equals `node2`.
- The name of `node2` equals `'v1'`.
- `node2.variable` equals `v1`.
- `node2.constraints` equals an empty tuple.
- `node2.links` equals `[link]`.
- `node2.neighbors` equals `['v2']`.

### [`test_link_simple_repr`](test_graph_pseudotree.py#L472)

Creates `l1` with `PseudoTreeLink('parent', 'v1', 'v2')` and converts `l1` to its simple representation in `r`.

The test checks the following.

- The `'__module__'` entry in `r` equals `'pydcop.computations_graph.pseudotree'`.
- The `'__qualname__'` entry in `r` equals `'PseudoTreeLink'`.
- The `'type'` entry in `r` equals `'parent'`.
- The `'source'` entry in `r` equals `'v1'`.
- The `'target'` entry in `r` equals `'v2'`.

### [`test_link_from_repr`](test_graph_pseudotree.py#L483)

Creates `l1` with `PseudoTreeLink('parent', 'v1', 'v2')`, converts `l1` to its simple representation in `r`, and reconstructs `l2` from `r`.

The test checks the following.

- `l1` equals `l2`.
- The type of `l2` equals `'parent'`.
- `l2.source` equals `'v1'`.
- `l2.target` equals `'v2'`.

## `TestMetrics`

### [`test_density_two_var_one_factor`](test_graph_pseudotree.py#L495)

Creates `v2` with `Variable('v2', d1)`, captures `relation_from_str('c1', '0.5 * v1 + v2', [v1, v2])` in `c1`, calls `dcop.add_constraint(c1)`, and captures `build_computation_graph(dcop)` in `g`.

Checks that `g.density()` equals `2 / 2`.
