# The orchestrator command

Exercises command-level loading and setup for orchestration, distribution, and metrics. [test_commands_orchestrator.py](test_commands_orchestrator.py)

Run with `uv run python -m pytest tests/unit/test_commands_orchestrator.py`.

## Tests

### [`test_collect_thread_stops_on_sentinel`](test_commands_orchestrator.py#L10)

Calls `thread.start()`, calls `metrics_queue.put((0, {'cost': 0}))`, calls `metrics_queue.put(orchestrator_cmd.METRICS_COLLECTOR_STOP)`, and calls `thread.join(timeout=1)`.

Checks that `thread.is_alive()` evaluates to false and `collected` equals `[{'cost': 0}]`.

### [`test_run_cmd_uses_orchestrator_default_infinity`](test_commands_orchestrator.py#L27)

- Replaces `orchestrator_cmd.run_metrics` with `None`.
- Replaces `orchestrator_cmd.end_metrics` with `None`.
- Replaces `orchestrator_cmd.output_file` with `None`.
- Creates `args` with `SimpleNamespace(output=None, collect_on='value_change', dcop_files=['problem.yaml'], period=None, run_metrics=None, end_metrics=None, distribution='oneagent', algo='dsa', scenario=None, algo_params=['variant:C'], ktarget=None, port=None, address=None, uiport=None)`.

Checks that `orchestrator_cmd.run_cmd(args)` raises `SystemExit` and `exc.value.code` equals `0`.

Sets `created` from `created_orchestrators[0]`.
The test checks the following.

- The argument list of `created` equals `('algo_def', 'cg', 'distribution', ('comm', (None, 9000)), dcop)`.
- `created.kwargs` contains `'collector'`.
- The `'collect_moment'` entry in `created.kwargs` equals `'value_change'`.
- The `'collect_period'` entry in `created.kwargs` is `None`.
- The `'ui_port'` entry in `created.kwargs` is `None`.
- `capsys.readouterr().out` contains `'FINISHED'`.

### [`test_load_modules_validates_distribution_module`](test_commands_orchestrator.py#L125)

Makes `orchestrator_cmd.import_module` return `SimpleNamespace()`.
Checks that `orchestrator_cmd._load_modules('broken_dist', 'dsa')` raises `SystemExit`.

Captures `capsys.readouterr()` in `captured`.
Checks that `captured.out` contains `'distribution method broken_dist does not expose required callable distribute'`.

### [`test_load_modules_validates_algorithm_graph_type`](test_commands_orchestrator.py#L142)

Makes `orchestrator_cmd.load_algorithm_module` return `SimpleNamespace()`.
Checks that `orchestrator_cmd._load_modules(None, 'broken_algo')` raises `SystemExit`.

Captures `capsys.readouterr()` in `captured`.
Checks that `captured.out` contains `'algorithm broken_algo does not expose required attribute GRAPH_TYPE'`.

### [`test_load_modules_validates_graph_module`](test_commands_orchestrator.py#L159)

Makes `orchestrator_cmd.load_algorithm_module` return `SimpleNamespace(GRAPH_TYPE='broken_graph')` and makes `orchestrator_cmd.import_module` return `SimpleNamespace()`.
Checks that `orchestrator_cmd._load_modules(None, 'algo')` raises `SystemExit`.

Captures `capsys.readouterr()` in `captured`.
Checks that `captured.out` contains `'computation graph type broken_graph does not expose required callable build_computation_graph'`.

### [`test_load_modules_returns_validated_modules`](test_commands_orchestrator.py#L181)

- Creates `graph_module` with `SimpleNamespace(build_computation_graph=lambda dcop: None)`.
- Replaces `orchestrator_cmd.import_module` with `import_module`.
- Makes `orchestrator_cmd.load_algorithm_module` return `algo_module`.
- Captures `orchestrator_cmd._load_modules('test_dist', 'test_algo')` in `(loaded_dist, loaded_algo, loaded_graph)`.

Checks that `loaded_dist` is the same object as `dist_module`, `loaded_algo` is the same object as `algo_module`, and `loaded_graph` is the same object as `graph_module`.
