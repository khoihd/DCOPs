# Algorithm and computation definitions

Checks definition objects and the metadata used to construct algorithm computations. [test_algorithms_objects.py](test_algorithms_objects.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_objects.py`.

## Tests

### [`test_algo_def`](test_algorithms_objects.py#L40)

Creates `a` with `AlgorithmDef('maxsum', {'stability': 0.01}, 'min')`.

The test checks the following.

- `a.algo` equals `'maxsum'`.
- `a.mode` equals `'min'`.
- `a.param_names()` contains `'stability'`.
- `a.param_value('stability')` equals `0.01`.

### [`test_simple_repr`](test_algorithms_objects.py#L49)

Creates `a` with `AlgorithmDef('maxsum', {'stability': 0.01}, 'min')` and converts `a` to its simple representation in `r`.

Checks that the `'algo'` entry in `r` equals `'maxsum'`, the `'mode'` entry in `r` equals `'min'`, and the `'stability'` entry in `r['params']` equals `0.01`.

### [`test_from_repr`](test_algorithms_objects.py#L59)

Creates `a` with `AlgorithmDef('maxsum', {'stability': 0.01}, 'min')`, converts `a` to its simple representation in `r`, and reconstructs `a2` from `r`.

Checks that `a` equals `a2` and `a2.param_value('stability')` equals `0.01`.

### [`test_building_algodef_with_default_params`](test_algorithms_objects.py#L69)

Captures `AlgorithmDef.build_with_default_param('amaxsum')` in `a`.

Checks that the `'damping'` entry in `a.params` equals `0.5`.

### [`test_building_algodef_with_provided_and_default_params`](test_algorithms_objects.py#L75)

Captures `AlgorithmDef.build_with_default_param('dsa', {'variant': 'B'}, mode='max')` in `a`.

The test checks the following.

- The `'variant'` entry in `a.params` equals `'B'`.
- The `'probability'` entry in `a.params` equals `0.7`.
- `a.algo` equals `'dsa'`.
- `a.mode` equals `'max'`.

### [`test_load_algorithm`](test_algorithms_objects.py#L84)

Checks that for each `a` in `list_available_algorithms()`, `algo.algorithm_name` equals `a`, `algo` has the attribute `'communication_load'`, and `algo` has the attribute `'memory_footprint_estimate'`.
