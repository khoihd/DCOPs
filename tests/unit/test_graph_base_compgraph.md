# Computation graph primitives

Checks computation nodes, links, neighbor lookups, and graph accessors. [test_graph_base_compgraph.py](test_graph_base_compgraph.py)

Run with `uv run python -m pytest tests/unit/test_graph_base_compgraph.py`.

## Tests

### [`test_node_creation_minimal`](test_graph_base_compgraph.py#L38)

Creates `n` with `ComputationNode('n1')`.

The test checks the following.

- The name of `n` equals `'n1'`.
- The type of `n` evaluates to false.
- `n.links` evaluates to false.
- `n.neighbors` evaluates to false.
- `repr(n)` equals `'ComputationNode(n1)'`.

### [`test_node_creation_with_links`](test_graph_base_compgraph.py#L48)

Creates `link` with `Link(['n1', 'n2'])` and creates `n1` with `ComputationNode('n1', node_type='test', links=[link])`.

The test checks the following.

- The type of `n1` equals `'test'`.
- `n1.neighbors` equals `['n2']`.
- `n1.links` equals `[link]`.
- `n1.links[0].has_node('n2')` evaluates to true.
- `repr(n1)` equals `'ComputationNode(n1, test)'`.

### [`test_node_creation_with_hyperlinks`](test_graph_base_compgraph.py#L59)

Sets `links` to `[Link(['n1', 'n2', 'n3']), Link(['n1', 'n4'])]` and creates `n1` with `ComputationNode('n1', links=links)`.

Checks that `set(n1.neighbors)` equals `{'n2', 'n3', 'n4'}` and `n1.links` equals `links`.

### [`test_node_creation_with_one_neighbor`](test_graph_base_compgraph.py#L67)

Creates `n1` with `ComputationNode('n1', neighbors=['n2'])`.

Checks that `n1.neighbors` equals `['n2']`, the length of `n1.links` equals `1`, and `n1.links[0]` equals `Link(['n1', 'n2'])`.

### [`test_node_creation_with_several_neighbors`](test_graph_base_compgraph.py#L75)

Creates `n1` with `ComputationNode('n1', neighbors=['n2', 'n3', 'n4'])`.

Checks that `n1.neighbors` equals `['n2', 'n3', 'n4']`, the length of `n1.links` equals `3`, and `set(n1.links)` equals `{Link(['n1', 'n2']), Link(['n1', 'n3']), Link(['n1', 'n4'])}`.

### [`test_node_creation_raises_when_giving_links_neighbors`](test_graph_base_compgraph.py#L87)

Checks that `ComputationNode('n1', links=[Link(['n2'])], neighbors=['n2'])` raises `ValueError`.

### [`test_node_simplerepr`](test_graph_base_compgraph.py#L92)

Creates `n1` with `ComputationNode('n1', 'test', neighbors=['n2', 'n3', 'n4'])`, converts `n1` to its simple representation in `r1`, and reconstructs `obtained` from `r1`.

The test checks the following.

- The `'__module__'` entry in `r1` equals `'pydcop.computations_graph.objects'`.
- The `'__qualname__'` entry in `r1` equals `'ComputationNode'`.
- The `'name'` entry in `r1` equals `'n1'`.
- The `'node_type'` entry in `r1` equals `'test'`.
- `'neighbors'` is absent from `r1`.
- `set(from_repr(r1['links']))` equals `{Link(['n1', 'n2']), Link(['n1', 'n3']), Link(['n1', 'n4'])}`.
- `n1` equals `obtained`.
- `set(obtained.neighbors)` equals `{'n2', 'n3', 'n4'}`.
- `set(obtained.links)` equals `set(n1.links)`.

### [`test_link_creation_and_simple_repr`](test_graph_base_compgraph.py#L113)

Creates `link` with `Link(['n1', 'n2'], link_type='neighbor')`, converts `link` to its simple representation in `r`, and reconstructs `obtained` from `r`.

The test checks the following.

- The type of `link` equals `'neighbor'`.
- `link.nodes` equals `frozenset({'n1', 'n2'})`.
- `link.has_node('n1')` evaluates to true.
- `link.has_node('n3')` evaluates to false.
- `repr(link).startswith('Link(neighbor, frozenset({')` evaluates to true.
- The `'link_type'` entry in `r` equals `'neighbor'`.
- `set(r['nodes'])` equals `{'n1', 'n2'}`.
- `obtained` equals `link`.

### [`test_computation_graph_accessors`](test_graph_base_compgraph.py#L129)

Creates `n1` with `ComputationNode('n1', neighbors=['n2'])`, creates `n2` with `ComputationNode('n2', neighbors=['n1'])`, and creates `graph` with `ComputationGraph('test', nodes=[n1, n2])`.

The test checks the following.

- The type of `graph` equals `'test'`.
- `graph.nodes` equals `[n1, n2]`.
- `graph.node_names()` equals `['n1', 'n2']`.
- `graph.computation('n1')` is the same object as `n1`.
- `graph.links` equals `{Link(['n1', 'n2'])}`.
- `graph.links_for_node('n1')` equals `n1.links`.
- `graph.neighbors('n1')` equals `['n2']`.

### [`test_computation_graph_accessors_raise_for_unknown_node`](test_graph_base_compgraph.py#L143)

Creates `graph` with `ComputationGraph(nodes=[ComputationNode('n1')])`.

The test checks the following.

- `graph.computation('missing')` raises `KeyError` with a message matching `'no computation named missing found'`.
- `graph.links_for_node('missing')` raises `KeyError` with a message matching `'No node named missing'`.
- `graph.neighbors('missing')` raises `KeyError` with a message matching `'No node named missing'`.

### [`test_base_computation_graph_density_is_abstract`](test_graph_base_compgraph.py#L154)

Creates `graph` with `ComputationGraph()`.

Checks that `graph.density()` raises `NotImplementedError` with a message matching `'Abstract class'`.
