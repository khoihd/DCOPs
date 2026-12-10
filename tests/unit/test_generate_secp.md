# SECP generator

Checks generated components and the effect of selecting a random seed. [test_generate_secp.py](test_generate_secp.py)

Run with `uv run python -m pytest tests/unit/test_generate_secp.py`.

## Tests

### [`test_seed_makes_secp_generation_reproducible`](test_generate_secp.py#L18)

Checks that `generate_seeded_secp()` equals `generate_seeded_secp()`.

### [`test_cli_parser_defaults_capacity`](test_generate_secp.py#L22)

- Creates `parser` with `argparse.ArgumentParser()`.
- Captures `parser.add_subparsers()` in `subparsers`.
- Calls `init_cli_parser(subparsers)`.
- Captures `parser.parse_args(['secp', '--lights', '2', '--models', '1', '--rules', '1'])` in `args`.

Checks that `args.capacity` equals `DEFAULT_AGENT_CAPACITY`.

### [`test_build_agents_defaults_capacity`](test_generate_secp.py#L34)

Captures `build_agents({'l1': object()}, {'lc1': object()})` in `agents`.

Checks that `agents['al1'].capacity` equals `DEFAULT_AGENT_CAPACITY`.
