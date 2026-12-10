# Infinity defaults in the runtime

Checks the symbolic infinity value and how the API solver gets the default from the local runner. [test_infra_run.py](test_infra_run.py)

Run with `uv run python -m pytest tests/unit/test_infra_run.py`.

## Tests

### [`test_default_infinity_is_symbolic`](test_infra_run.py#L58)

Checks that `run.DEFAULT_INFINITY` equals `float('inf')` and `run.INFINITY` equals `run.DEFAULT_INFINITY`.

Sets `thread_default` from `inspect.signature(run_local_thread_dcop).parameters['infinity'].default` and sets `process_default` from `inspect.signature(run_local_process_dcop).parameters['infinity'].default`.
Checks that `thread_default` equals `run.DEFAULT_INFINITY` and `process_default` equals `run.DEFAULT_INFINITY`.

### [`test_solve_uses_local_runner_default_infinity`](test_infra_run.py#L73)

Captures `object()` in `graph`, captures `object()` in `distribution`, creates `dcop` with `SimpleNamespace(objective='min')`, and solves `dcop` using `timeout=0` and records the result as `assignment`.

Checks that `assignment` equals `{'x': 1}`, the `'args'` entry in `captured` equals `(algo_def, graph, distribution, dcop)`, and `'infinity'` is absent from `captured['kwargs']`.
