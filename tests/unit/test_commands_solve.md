# The solve command’s metrics collector

Checks how the result collector exits and whether the solve command shuts its metrics thread down. [test_commands_solve.py](test_commands_solve.py)

Run with `uv run python -m pytest tests/unit/test_commands_solve.py`.

## Tests

### [`test_collect_thread_stops_on_sentinel`](test_commands_solve.py#L10)

Calls `thread.start()`, calls `metrics_queue.put((0, {'cost': 0}))`, calls `metrics_queue.put(solve_cmd.METRICS_COLLECTOR_STOP)`, and calls `thread.join(timeout=1)`.

Checks that `thread.is_alive()` evaluates to false and `collected` equals `[{'cost': 0}]`.

### [`test_run_cmd_stops_metrics_collector`](test_commands_solve.py#L27)

- Captures `_FakeQueue()` in `fake_queue`.
- Replaces `solve_cmd.end_metrics` with `None`.
- Replaces `solve_cmd.output_file` with `None`.
- Creates `args` with `SimpleNamespace(infinity=float('inf'), output=None, collect_on='value_change', dcop_files=['problem.yaml'], algo='dsa', run_metrics=None, end_metrics=None, distribution='oneagent', algo_params=['variant:C'], mode='thread', period=None, delay=None, uiport=None)`.

The test checks the following.

- `solve_cmd.run_cmd(args)` raises `SystemExit`.
- `exc.value.code` equals `0`.
- `fake_queue.items` equals `[solve_cmd.METRICS_COLLECTOR_STOP]`.
- `fake_threads[0].started` evaluates to true.
- `fake_threads[0].joined` evaluates to true.
- `fake_threads[0].timeout` equals `1`.
- `capsys.readouterr().out` contains `'FINISHED'`.
