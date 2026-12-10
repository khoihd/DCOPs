# Graph utilities

Checks adjacency, traversals, graph metrics, and other operations on example graphs. [test_graphs.py](test_graphs.py)

Run with `uv run python -m pytest tests/unit/test_graphs.py`.

## `AsGraphTests`

### [`test_1var_1rel`](test_graphs.py#L44)

Captures `list(range(10))` in `domain`, creates `l1` with `Variable('l1', domain)`, creates `rel_l1` with `UnaryFunctionRelation('rel_l1', l1, lambda x: x)`, and captures `as_bipartite_graph([l1], [rel_l1])` in `nodes`.
Checks that the length of `nodes` equals `2`.

Sets `var_nodes` from `[n for n in nodes if n.type == 'VARIABLE']` and sets `rel_nodes` from `[n for n in nodes if n.type == 'CONSTRAINT']`.
Checks that the length of `var_nodes` equals `1` and the length of `rel_nodes` equals `1`.

### [`test_3var_1rel`](test_graphs.py#L58)

Captures `list(range(10))` in `domain`, creates `l3` with `Variable('l3', domain)`, creates `rel` with `NAryFunctionRelation(lambda x, y, z: 0, [l1, l2, l3], name='rel')`, and captures `as_bipartite_graph([l1, l2, l3], [rel])` in `nodes`.
Checks that the length of `nodes` equals `4`.

Sets `var_nodes` from `[n for n in nodes if n.type == 'VARIABLE']` and sets `rel_nodes` from `[n for n in nodes if n.type == 'CONSTRAINT']`.
The test checks the following.

- The length of `var_nodes` equals `3`.
- The length of `rel_nodes` equals `1`.
- The length of `rel_nodes[0].neighbors` equals `3`.
- `rel_nodes[0].neighbors` contains `var_nodes[0]`.
- `rel_nodes[0].neighbors` contains `var_nodes[1]`.
- `rel_nodes[0].neighbors` contains `var_nodes[2]`.

## `FindFurthestInLoopyGrap`

In the shared setup, `self.n1` comes from `Node(Content('n1'))`, `self.n2` comes from `Node(Content('n2'))`, `self.n3` comes from `Node(Content('n3'))`, and `self.n4` comes from `Node(Content('n4'))`.

### [`test_from_n1`](test_graphs.py#L97)

Captures `find_furthest_node(self.n1, self.nodes)` in `(furthest, distance)`.

Checks that `furthest` equals `self.n4` or `furthest` equals `self.n5` and `distance` equals `2`.

### [`test_from_n2`](test_graphs.py#L102)

Captures `find_furthest_node(self.n2, self.nodes)` in `(furthest, distance)`.

Checks that `furthest` equals `self.n5` and `distance` equals `3`.

### [`test_from_n3`](test_graphs.py#L107)

Captures `find_furthest_node(self.n3, self.nodes)` in `(furthest, distance)`.

Checks that `furthest` equals `self.n2` and `distance` equals `2`.

### [`test_from_n4`](test_graphs.py#L112)

Captures `find_furthest_node(self.n4, self.nodes)` in `(furthest, distance)`.

Checks that `furthest` equals `self.n5` or `self.n1` equals `furthest` and `distance` equals `2`.

### [`test_from_n5`](test_graphs.py#L117)

Captures `find_furthest_node(self.n5, self.nodes)` in `(furthest, distance)`.

Checks that `furthest` equals `self.n2` and `distance` equals `3`.

## `GraphDiameterTests`

### [`test_furthest_node`](test_graphs.py#L124)

Calls `n1.add_neighbors(n2)`, calls `n2.add_neighbors(n3)`, calls `n2.add_neighbors(n4)`, and captures `find_furthest_node(n1, [n1, n2, n3, n4])` in `(_, d)`.
Checks that `d` equals `2`.

Captures `find_furthest_node(n2, [n1, n2, n3, n4])` in `(_, d)`.
Checks that `d` equals `1`.

### [`test_diameter`](test_graphs.py#L141)

Calls `n1.add_neighbors(n2)`, calls `n2.add_neighbors(n3)`, calls `n2.add_neighbors(n4)`, and sets `nodes` to `[n1, n2, n3, n4]`.

Checks that `calc_diameter(nodes)` equals `2`.

### [`test_diameter_5nodes`](test_graphs.py#L156)

Calls `n2.add_neighbors(n3)`, calls `n2.add_neighbors(n4)`, calls `n4.add_neighbors(n5)`, and calls `n5.add_neighbors(n6)`.

Checks that `calc_diameter(nodes)` equals `4`.

### [`test_diameter_loop`](test_graphs.py#L175)

Calls `n2.add_neighbors(n4)`, calls `n3.add_neighbors(n4)`, calls `n3.add_neighbors(n5)`, and captures `max((find_furthest_node(n, nodes)[1] for n in nodes))` in `diameter`.

Checks that `diameter` equals `3`.

## `NetworkXTests`

### [`test_pairs_2elt`](test_graphs.py#L196)

Captures `all_pairs(elts)` in `pairs`.

Checks that the length of `pairs` equals `1` and `pairs[0]` equals `('a', 'b')`.

### [`test_pairs_3elt`](test_graphs.py#L202)

Captures `all_pairs(elts)` in `pairs`.

The test checks the following.

- The length of `pairs` equals `3`.
- `pairs` contains `('a', 'b')`.
- `pairs` contains `('a', 'c')`.
- `pairs` contains `('b', 'c')`.

### [`test_pairs_delt`](test_graphs.py#L210)

Captures `all_pairs(elts)` in `pairs`.

The test checks the following.

- The length of `pairs` equals `6`.
- `pairs` contains `('a', 'b')`.
- `pairs` contains `('a', 'c')`.
- `pairs` contains `('a', 'd')`.
- `pairs` contains `('b', 'c')`.
- `pairs` contains `('b', 'd')`.
- `pairs` contains `('c', 'd')`.

### [`test_convert_graph_simple`](test_graphs.py#L221)

- Captures `list(range(10))` in `domain`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: 0, [l2, l3], name='r2')`.
- Creates `r3` with `NAryFunctionRelation(lambda x, y: 0, [l1, l3], name='r3')`.
- Captures `as_networkx_graph([l1, l2, l3], [r1, r2, r3])` in `graph`.

Checks that the length of `graph.nodes()` equals `3` and the length of `graph.edges()` equals `3`.

### [`test_convert_graph`](test_graphs.py#L238)

Captures `list(range(10))` in `domain`, creates `l4` with `Variable('l4', domain)`, creates `r1` with `NAryFunctionRelation(lambda x, y: 0, [l1, l2, l3, l4], name='r1')`, and captures `as_networkx_graph([l1, l2, l3], [r1])` in `graph`.

Checks that the length of `graph.nodes()` equals `4` and the length of `graph.edges()` equals `6`.

### [`test_count_cycle_none`](test_graphs.py#L256)

- Captures `list(range(10))` in `domain`.
- Creates `r1` with `NAryFunctionRelation(lambda x, y: 0, [l1, l2], name='r1')`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: 0, [l2, l3], name='r2')`.
- Captures `cycles_count([l1, l2, l3], [r1, r2])` in `n`.

Checks that `n` equals `0`.

### [`test_count_cycle_one`](test_graphs.py#L269)

- Captures `list(range(10))` in `domain`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: 0, [l2, l3], name='r2')`.
- Creates `r3` with `NAryFunctionRelation(lambda x, y: 0, [l1, l3], name='r3')`.
- Captures `cycles_count([l1, l2, l3], [r1, r2, r3])` in `n`.

Checks that `n` equals `1`.

### [`test_count_cycle_clique`](test_graphs.py#L283)

Captures `list(range(10))` in `domain`, creates `l4` with `Variable('l4', domain)`, creates `r1` with `NAryFunctionRelation(lambda x, y, z, w: 0, [l1, l2, l3, l4], name='r1')`, and captures `cycles_count([l1, l2, l3, l4], [r1])` in `n`.

Checks that `n` equals `3`.

### [`test_diameter_simple`](test_graphs.py#L297)

- Creates `l3` with `Variable('l3', [])`.
- Creates `r1` with `NAryFunctionRelation(lambda x, y: 0, [l1, l2], name='r1')`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: 0, [l2, l3], name='r2')`.
- Captures `graph_diameter([l1, l2, l3], [r1, r2])` in `d`.

Checks that the length of `d` equals `1` and `d[0]` equals `2`.

### [`test_diameter_simple2`](test_graphs.py#L308)

- Creates `r1` with `NAryFunctionRelation(lambda x, y: 0, [l1, l2], name='r1')`.
- Creates `r2` with `NAryFunctionRelation(lambda x, y: 0, [l2, l3], name='r2')`.
- Creates `r3` with `NAryFunctionRelation(lambda x, y: 0, [l1, l3], name='r3')`.
- Captures `graph_diameter([l1, l2, l3], [r1, r2, r3])` in `d`.

Checks that `d` equals `[1]` as a list.

### [`test_diameter_simple3`](test_graphs.py#L319)

Creates `l2` with `Variable('l2', [])`, creates `l3` with `Variable('l3', [])`, creates `r1` with `NAryFunctionRelation(lambda x, y: 0, [l1, l2], name='r1')`, and captures `graph_diameter([l1, l2, l3], [r1])` in `d`.

Checks that `sorted(d)` equals `[0, 1]` as a list.
