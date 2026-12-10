# The replica distribution command

Checks how the command selects an algorithm and delegates computation-replica placement. [test_commands_replica_dist.py](test_commands_replica_dist.py)

Run with `uv run python -m pytest tests/unit/test_commands_replica_dist.py`.

## Tests

### [`test_parser_accepts_algo_params_and_has_no_infinity_argument`](test_commands_replica_dist.py#L12)

- Creates `parser` with `argparse.ArgumentParser()`.
- Captures `parser.add_subparsers(dest='action')` in `subparsers`.
- Calls `replica_dist.set_parser(subparsers)`.
- Captures `parser.parse_args(['replica_dist', '-k', '2', '-r', 'dist_ucs', '-a', 'dsa', '-p', 'variant:C', '-p', 'probability:0.5', '-d', 'dist.yaml', 'problem.yaml'])` in `args`.

Checks that `args.algo_params` equals `['variant:C', 'probability:0.5']` and `args` lacks the attribute `'infinity'`.

### [`test_aggregate_replication_metrics_sums_external_message_metrics`](test_commands_replica_dist.py#L40)

Sets `metrics` to `{'a1': {'count_ext_msg': 2, 'size_ext_msg': 30}, 'a2': {'count_ext_msg': 3, 'size_ext_msg': 40}}`.

Checks that `aggregate_replication_metrics(metrics)` equals `(5, 70)`.

### [`test_format_replica_distribution_sorts_computations_and_hosts`](test_commands_replica_dist.py#L49)

Sets `replica_hosts` to `{'c2': {'a3', 'a1'}, 'c1': {'a2'}}`.

Checks that `format_replica_distribution(replica_hosts)` equals `{'c1': ['a2'], 'c2': ['a1', 'a3']}`.

### [`test_build_result_includes_inputs_metrics_and_replica_distribution`](test_commands_replica_dist.py#L61)

- Creates `args` with `SimpleNamespace(dcop_files=['problem.yaml'], algo='dsa', algo_params=['variant:C'], replication='dist_ucs', ktarget=3, distribution='dist.yaml')`.
- Captures `build_result(args, duration=1.25, msg_count=5, msg_size=70, replica_dist={'c1': ['a2']})` in `result`.

Checks that `result` equals `{'inputs': {'dcop': ['problem.yaml'], 'algo': 'dsa', 'algo_params': ['variant:C'], 'replication': 'dist_ucs', 'k': 3, 'distribution': 'dist.yaml'}, 'metrics': {'duration': 1.25, 'msg_count': 5, 'msg_size': 70}, 'replica_dist': {'c1': ['a2']}}`.

### [`test_run_cmd_uses_algo_params_and_runner_default_infinity`](test_commands_replica_dist.py#L97)

Makes `replica_dist.import_module` return `graph_module`, makes `replica_dist.load_dist_from_file` return `'distribution'`, replaces `replica_dist.run_local_thread_dcop` with `run_local_thread_dcop`, and calls `replica_dist.run_cmd(args)`.

Checks that when handling `SystemExit`, `exc.code` equals `0`, `build_algo_calls` equals `[(algo_module, 'dsa', 'min', ['variant:C'])]`, and `runner_calls` equals `[(('algo_def', 'cg', 'distribution', dcop), {'replication': 'dist_ucs'})]`.
