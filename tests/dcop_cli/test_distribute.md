# The distribute CLI

Exercises distribution as a subprocess. The cases cover graph and algorithm selection, successful mappings, and invalid combinations. [test_distribute.py](test_distribute.py)

Run with `uv run python -m pytest tests/dcop_cli/test_distribute.py`.

## `GraphColoring1`

### [`test_oneagent_pseudotree`](test_distribute.py#L41)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'oneagent'` on a `'pseudotree'` graph and sets `dist` from `result['distribution']`.

The test checks the following.

- For each `a` in `dist`, the length of `dist[a]` is at most `1`.
- `is_hosted(dist, 'v1')` evaluates to true.
- `is_hosted(dist, 'v2')` evaluates to true.
- `is_hosted(dist, 'v3')` evaluates to true.

### [`test_oneagent_factorgraph`](test_distribute.py#L54)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'oneagent'` on a `'factor_graph'` graph and sets `dist` from `result['distribution']`.

The test checks the following.

- For each `a` in `dist`, the length of `dist[a]` is at most `1`.
- `is_hosted(dist, 'v1')` evaluates to true.
- `is_hosted(dist, 'v2')` evaluates to true.
- `is_hosted(dist, 'v3')` evaluates to true.

### [`test_oneagent_constraints_hypergraph`](test_distribute.py#L67)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'oneagent'` on a `'constraints_hypergraph'` graph and sets `dist` from `result['distribution']`.

The test checks the following.

- For each `a` in `dist`, the length of `dist[a]` is at most `1`.
- `is_hosted(dist, 'v1')` evaluates to true.
- `is_hosted(dist, 'v2')` evaluates to true.
- `is_hosted(dist, 'v3')` evaluates to true.

### [`test_adhoc_pseudotree`](test_distribute.py#L80)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'adhoc'` on a `'pseudotree'` graph with algorithm `'dpop'` and sets `dist` from `result['distribution']`.

Checks that `is_hosted(dist, 'v1')` evaluates to true, `is_hosted(dist, 'v2')` evaluates to true, and `is_hosted(dist, 'v3')` evaluates to true.

### [`test_adhoc_factorgraph`](test_distribute.py#L89)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'adhoc'` on a `'factor_graph'` graph with algorithm `'maxsum'` and sets `dist` from `result['distribution']`.

Checks that `is_hosted(dist, 'v1')` evaluates to true, `is_hosted(dist, 'v2')` evaluates to true, and `is_hosted(dist, 'v3')` evaluates to true.

### [`test_adhoc_constraints_hypergraph`](test_distribute.py#L98)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'adhoc'` on a `'constraints_hypergraph'` graph with algorithm `'dsa'` and sets `dist` from `result['distribution']`.

Checks that `is_hosted(dist, 'v1')` evaluates to true, `is_hosted(dist, 'v2')` evaluates to true, and `is_hosted(dist, 'v3')` evaluates to true.

### [`test_ilp_fgdp_factorgraph`](test_distribute.py#L107)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'ilp_fgdp'` on a `'factor_graph'` graph with algorithm `'maxsum'` and sets `dist` from `result['distribution']`.

The test checks the following.

- For each `a` in `dist`, the length of `dist[a]` equals `1`.
- `is_hosted(dist, 'v1')` evaluates to true.
- `is_hosted(dist, 'v2')` evaluates to true.
- `is_hosted(dist, 'v3')` evaluates to true.

### [`test_ilp_fgdp_pseudotree`](test_distribute.py#L122)

Checks that `run_distribute('graph_coloring1.yaml', 'ilp_fgdp', 'pseudotree', algo='maxsum')` raises `CalledProcessError`.

### [`test_ilp_fgdp_constraints_hypergraph`](test_distribute.py#L128)

Checks that `run_distribute('graph_coloring1.yaml', 'ilp_fgdp', 'constraints_hypergraph', algo='maxsum')` raises `CalledProcessError`.

### [`test_ilp_compref_factorgraph`](test_distribute.py#L134)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'ilp_compref'` on a `'factor_graph'` graph with algorithm `'maxsum'`.

Checks that the subprocess exits successfully and its output can be loaded as YAML. The test makes no assertion about the contents.

### [`test_ilp_compref_constraints_hypergraph`](test_distribute.py#L140)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'ilp_compref'` on a `'constraints_hypergraph'` graph with algorithm `'dsa'`.

Checks that the subprocess exits successfully and its output can be loaded as YAML. The test makes no assertion about the contents.

## `DistAlgoOpionCompatibility`

### [`test_dist_with_only_algo_only`](test_distribute.py#L147)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'oneagent'` with algorithm `'maxsum'`.

Checks that the subprocess exits successfully and its output can be loaded as YAML. The test makes no assertion about the contents.

### [`test_dist_with_graph_only`](test_distribute.py#L151)

Asks the CLI to distribute `'graph_coloring1.yaml'` using `'oneagent'` on a `'factor_graph'` graph.

Checks that the subprocess exits successfully and its output can be loaded as YAML. The test makes no assertion about the contents.

### [`test_incompatible_graph_algo_must_fail`](test_distribute.py#L155)

Checks that `run_distribute('graph_coloring1.yaml', 'oneagent', algo='dsa', graph='factor_graph')` raises `CalledProcessError`.
