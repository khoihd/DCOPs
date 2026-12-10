# Command output helpers

Checks how shared output helpers handle paths, output streams, and parent directories. [test_commands_utils.py](test_commands_utils.py)

Run with `uv run python -m pytest tests/unit/test_commands_utils.py`.

## Tests

### [`test_write_output_file_creates_parent_directories`](test_commands_utils.py#L10)

Sets `output` from `tmp_path / 'nested' / 'deeper' / 'result.txt'` and calls `utils.write_output_file(output, 'content')`.

Checks that `output.read_text(encoding='utf-8')` equals `'content'`.

### [`test_collect_thread_stops_on_sentinel`](test_commands_utils.py#L18)

Calls `thread.start()`, calls `metrics_queue.put((0, {'cost': 0}))`, calls `metrics_queue.put(utils.METRICS_COLLECTOR_STOP)`, and calls `thread.join(timeout=1)`.

Checks that `thread.is_alive()` evaluates to false and `collected` equals `[{'cost': 0}]`.

### [`test_stop_collect_thread_sends_sentinel_and_joins`](test_commands_utils.py#L35)

Creates `queue` with `FakeQueue()`, creates `thread` with `FakeThread()`, and calls `utils.stop_collect_thread(queue, thread)`.

Checks that `queue.items` equals `[utils.METRICS_COLLECTOR_STOP]` and `thread.joined_timeout` equals `1`.

### [`test_load_modules_validates_distribution_module`](test_commands_utils.py#L56)

Makes `utils.import_module` return `SimpleNamespace()`.
Checks that `utils._load_modules('broken_dist', 'dsa')` raises `SystemExit`.

Captures `capsys.readouterr()` in `captured`.
Checks that `captured.out` contains `'distribution method broken_dist does not expose required callable distribute'`.

### [`test_load_modules_validates_algorithm_graph_type`](test_commands_utils.py#L73)

Makes `utils.load_algorithm_module` return `SimpleNamespace()`.
Checks that `utils._load_modules(None, 'broken_algo')` raises `SystemExit`.

Captures `capsys.readouterr()` in `captured`.
Checks that `captured.out` contains `'algorithm broken_algo does not expose required attribute GRAPH_TYPE'`.

### [`test_load_modules_validates_graph_module`](test_commands_utils.py#L90)

Makes `utils.load_algorithm_module` return `SimpleNamespace(GRAPH_TYPE='broken_graph')` and makes `utils.import_module` return `SimpleNamespace()`.
Checks that `utils._load_modules(None, 'algo')` raises `SystemExit`.

Captures `capsys.readouterr()` in `captured`.
Checks that `captured.out` contains `'computation graph type broken_graph does not expose required callable build_computation_graph'`.

### [`test_load_modules_returns_validated_modules`](test_commands_utils.py#L112)

- Creates `graph_module` with `SimpleNamespace(build_computation_graph=lambda dcop: None)`.
- Replaces `utils.import_module` with `import_module`.
- Makes `utils.load_algorithm_module` return `algo_module`.
- Captures `utils._load_modules('test_dist', 'test_algo')` in `(loaded_dist, loaded_algo, loaded_graph)`.

Checks that `loaded_dist` is the same object as `dist_module`, `loaded_algo` is the same object as `algo_module`, and `loaded_graph` is the same object as `graph_module`.
