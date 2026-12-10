# The run command

Checks that the run parser has no separate infinity flag and that local runners provide the default infinity value. [test_commands_run.py](test_commands_run.py)

Run with `uv run python -m pytest tests/unit/test_commands_run.py`.

## Tests

### [`test_run_parser_has_no_command_level_infinity_argument`](test_commands_run.py#L38)

- Creates `parser` with `argparse.ArgumentParser()`.
- Captures `parser.add_subparsers(dest='action')` in `subparsers`.
- Calls `run.set_parser(subparsers)`.
- Captures `parser.parse_args(['run', '-a', 'maxsum', '-d', 'oneagent', '-s', 'scenario.yaml', 'dcop.yaml'])` in `args`.

Checks that `args` lacks the attribute `'infinity'`.

### [`test_local_runners_provide_default_infinity`](test_commands_run.py#L59)

Sets `thread_default` from `inspect.signature(run_local_thread_dcop).parameters['infinity'].default` and sets `process_default` from `inspect.signature(run_local_process_dcop).parameters['infinity'].default`.

Checks that `thread_default` equals `float('inf')` and `process_default` equals `float('inf')`.
