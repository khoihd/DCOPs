# Batch command configuration and execution

Checks how batch configurations expand parameters and variables into commands and how those commands are prepared and run. [test_batch.py](test_batch.py)

Run with `uv run python -m pytest tests/unit/test_batch.py`.

## Tests

### [`test_input_files_glob`](test_batch.py#L20)

Calls `tmpdir.join('dcop_ising_1.yaml').write('')`, calls `tmpdir.join('dcop_ising_2.yaml').write('')`, calls `tmpdir.join('dcop_coloring_3.yaml').write('')`, and captures `input_files_glob(f'{dir_path}/dcop_ising*.yaml')` in `files`.

Checks that `files` contains `f'{dir_path}/dcop_ising_1.yaml'`, `files` contains `f'{dir_path}/dcop_ising_2.yaml'`, and `f'{dir_path}/dcop_coloring_3.yaml'` is absent from `files`.

### [`test_input_files_re`](test_batch.py#L34)

- Calls `tmpdir.join('dcop_ising_2.yaml').write('')`.
- Calls `tmpdir.join('dcop_coloring_3.yaml').write('')`.
- Calls `tmpdir.join('dcop_coloring_3_dist.yaml').write('')`.
- Captures `input_files_re(dir_path, 'dcop_(?P<index>.*).yaml', ['dcop_{index}_dist.yaml'])` in `(files, extras, contexts)`.

Checks that `files` contains `'dcop_ising_1.yaml'`, `'dcop_ising_2.yaml'` is absent from `files`, and `files` contains `'dcop_coloring_3.yaml'`.

Captures `files.index('dcop_ising_1.yaml')` in `index`.
Checks that `extras[index]` contains `'dcop_ising_1_dist.yaml'` and for each `context` in `contexts`, `context` contains `'index'`.

### [`test_params_configuration_one_parameter`](test_batch.py#L58)

Captures `parameters_configuration({'param1': ['v1_1', 'v_1']})` in `confs`.

Checks that the length of `confs` equals `2` and for each `conf` in `confs`, the length of `conf` equals `1`, `conf` contains `'param1'`, and `['v1_1', 'v_1']` contains the `'param1'` entry in `conf`.

### [`test_params_configuration_two_parameters`](test_batch.py#L69)

Sets `p1_values` to `['v1_1', 'v1_2']`, sets `p2_values` to `['v2_1']`, and captures `parameters_configuration({'p1': p1_values, 'p2': p2_values})` in `confs`.

The test checks the following.

- The length of `confs` equals `2`.
- For each `conf` in `confs`, the length of `conf` equals `2`, `conf` contains `'p1'`, `p1_values` contains the `'p1'` entry in `conf`, `conf` contains `'p2'`, and `p2_values` contains the `'p2'` entry in `conf`.

### [`test_params_configuration_two_parameters_2_3`](test_batch.py#L86)

Sets `p1_values` to `['v1_1', 'v1_2']`, sets `p2_values` to `['v2_1', 'v2_1', 'v2_2']`, and captures `parameters_configuration({'p1': p1_values, 'p2': p2_values})` in `confs`.

The test checks the following.

- The length of `confs` equals `6`.
- For each `conf` in `confs`, the length of `conf` equals `2`, `conf` contains `'p1'`, `p1_values` contains the `'p1'` entry in `conf`, `conf` contains `'p2'`, and `p2_values` contains the `'p2'` entry in `conf`.

### [`test_params_configuration_two_parameters_with_dict`](test_batch.py#L103)

Sets `p1_values` to `['v1_1', 'v1_2']` and captures `parameters_configuration({'p1': p1_values, 'p2': p2_values})` in `confs`.

The test checks the following.

- The length of `confs` equals `8`.
- For each `conf` in `confs`, the length of `conf` equals `2`, `conf` contains `'p1'`, `p1_values` contains the `'p1'` entry in `conf`, `conf` contains `'p2'`, `conf['p2']` is an instance of `dict`, `['a', 'b']` contains the `'p21'` entry in `conf['p2']`, and `['c', 'd']` contains the `'p22'` entry in `conf['p2']`.

### [`test_params_configuration_list_with_single_element`](test_batch.py#L122)

Captures `parameters_configuration({'p1': ['1'], 'p2': ['2']})` in `confs`.

Checks that the length of `confs` equals `1`, the `'p1'` entry in `confs[0]` equals `'1'`, and the `'p2'` entry in `confs[0]` equals `'2'`.

### [`test_params_configuration_order`](test_batch.py#L130)

- Captures `parameters_configuration({'b': ['1', '2'], 'a': ['3', '4']})` in `conf1`.
- Captures `parameters_configuration({'b': ['2', '1'], 'a': ['3', '4']})` in `conf2`.
- Captures `parameters_configuration({'a': ['3', '4'], 'b': ['1', '2']})` in `conf3`.
- Captures `parameters_configuration({'a': ['4', '3'], 'b': ['1', '2']})` in `conf4`.

Checks that `conf1` equals `conf2`, `conf1` equals `conf3`, and `conf1` equals `conf4`.

### [`test_params_configuration_order_with_dict`](test_batch.py#L141)

- Captures `parameters_configuration({'b': {'A': ['1', '2']}, 'a': ['3', '4']})` in `conf1`.
- Captures `parameters_configuration({'a': ['3', '4'], 'b': {'A': ['1', '2']}})` in `conf2`.
- Captures `parameters_configuration({'a': ['4', '3'], 'b': {'A': ['2', '1']}})` in `conf3`.

Checks that `conf1` equals `conf2` and `conf1` equals `conf3`.

### [`test_regularize_parameters`](test_batch.py#L150)

Captures `yaml.load(params_yaml, Loader=yaml.FullLoader)` in `params` and captures `regularize_parameters(params['params'])` in `reg_params`.

The test checks the following.

- The length of `reg_params` equals `3`.
- The length of `reg_params['stop_cycle']` equals `1`.
- For each `v` in `reg_params['stop_cycle']`, `v` is an instance of `str`.
- The length of `reg_params['variant']` equals `3`.
- For each `v` in `reg_params['variant']`, `v` is an instance of `str`.
- The length of `reg_params['probability']` equals `6`.
- For each `v` in `reg_params['probability']`, `v` is an instance of `str`.

### [`test_regularize_parameters_imbricated`](test_batch.py#L176)

Captures `yaml.load(params_yaml, Loader=yaml.FullLoader)` in `params` and captures `regularize_parameters(params['command_options'])` in `reg_params`.

The test checks the following.

- The length of `reg_params` equals `2`.
- The length of `reg_params['algo']` equals `2`.
- For each `v` in `reg_params['algo']`, `v` is an instance of `str`.
- The length of `reg_params['algo_params']` equals `2`.
- The length of `reg_params['algo_params']['stop_cycle']` equals `2`.
- For each `v` in `reg_params['algo_params']['stop_cycle']`, `v` is an instance of `str`.
- The length of `reg_params['algo_params']['probability']` equals `2`.
- For each `v` in `reg_params['algo_params']['probability']`, `v` is an instance of `str`.

### [`test_build_option_for_parameters`](test_batch.py#L204)

Captures `build_option_for_parameters(params)` in `option_str`.

Checks that `option_str` equals `'--p1 v1 --p2 v2'`.

### [`test_build_option_for_parameters_with_dict_as_value`](test_batch.py#L212)

Captures `build_option_for_parameters(params)` in `option_str`.

Checks that `option_str` equals `'--p1 v1 --p2 p21:v21 --p2 p22:v22'`.

### [`test_build_option_for_algo_parameters`](test_batch.py#L220)

Captures `build_option_for_parameters({'algo_params': params})` in `option_str`.

Checks that `option_str` equals `'--algo_params p1:v1 --algo_params p2:v2'`.

### [`test_expand_variables_in_str`](test_batch.py#L228)

Checks that `expand_variables('a{v}c', {'v': 'b'})` equals `'abc'` and `expand_variables('{bar}', {'bar': 'foo'})` equals `'foo'`.

### [`test_expand_variables_in_str_with_subdir`](test_batch.py#L233)

Captures `expand_variables('a{d[a]}c', context)` in `obtained`.

Checks that `obtained` equals `'a_insubdict_c'`.

### [`test_expand_variables_in_list`](test_batch.py#L240)

Captures `expand_variables(to_expand, {'foo': 'bar', 'foo2': 'bar2'})` in `obtained`.

Checks that `obtained[0]` equals `'abc'`, `obtained[1]` equals `'expanded_bar'`, and `obtained[2]` equals `'bar2_expanded'`.

### [`test_expand_variables_in_list_with_subdict`](test_batch.py#L250)

Captures `expand_variables(to_expand, {'foo': 'bar', 'foo2': {'a': 'subdir'}})` in `obtained`.

Checks that `obtained[0]` equals `'abc'`, `obtained[1]` equals `'expanded_bar'`, and `obtained[2]` equals `'subdir_expanded'`.

### [`test_expand_variables_in_dict`](test_batch.py#L260)

Captures `expand_variables(to_expand, {'foo': 'bar', 'foo2': 'bar2'})` in `obtained`.

Checks that the `'a'` entry in `obtained` equals `'abc'`, the `'b'` entry in `obtained` equals `'expanded_bar'`, and the `'c'` entry in `obtained` equals `'bar2_expanded'`.

### [`test_build_final_command_file_only`](test_batch.py#L270)

Captures `build_final_command('cmd', {}, {}, {}, files=['file'])` in `(cmd, _)`.

Checks that `cmd` equals `'pydcop cmd file'`.

### [`test_build_final_command_with_global_options`](test_batch.py#L275)

Captures `build_final_command('cmd', {}, {'logs': 'log_file.conf', 'timeout': '10'}, {}, files=['file'])` in `(cmd, _)`.

Checks that `cmd` equals `'pydcop --logs log_file.conf --timeout 10 cmd file'`.

### [`test_build_final_command_with_command_options`](test_batch.py#L282)

Captures `build_final_command('solve', {}, {}, {'algo': 'dsa', 'algo_params': {'variant': 'A'}}, files=['file'])` in `(cmd, _)`.

Checks that `cmd` equals `'pydcop solve --algo dsa --algo_params variant:A file'`.

### [`test_build_final_command_with_command_options_and_expansion`](test_batch.py#L293)

Captures `build_final_command('solve', {}, {}, {'algo': 'dsa', 'algo_params': {'variant': 'A'}}, files=['file_{algo_params[variant]}.yaml'])` in `(cmd, _)`.

Checks that `cmd` equals `'pydcop solve --algo dsa --algo_params variant:A file_A.yaml'`.

### [`test_run_batches_iteration_only`](test_batch.py#L305)

Captures `yaml.load(definition, Loader=yaml.FullLoader)` in `conf` and calls `run_batches(conf, simulate=False)`.

Checks that the call count of `mock_run_batch` equals `5`.
Patches `'pydcop.commands.batch.run_batch'` for this test.

### [`test_run_batches_direct_and_iteration`](test_batch.py#L321)

Captures `yaml.load(definition, Loader=yaml.FullLoader)` in `conf` and calls `run_batches(conf, simulate=False)`.

Checks that the call count of `mock_run_batch` equals `3`.
Patches `'pydcop.commands.batch.run_batch'` for this test.

### [`test_generate_ising_5_iteration`](test_batch.py#L340)

Captures `yaml.load(definition, Loader=yaml.FullLoader)` in `batches_def` and calls `batch_module.run_batches(batches_def, simulate=False)`.

The test checks the following.

- The call count of `run_mock` equals `5`.
- `run_mock` receives `[call('pydcop --output ising_0.yaml generate ising --col_count 3 --row_count 3', '', None), call('pydcop --output ising_1.yaml generate ising --col_count 3 --row_count 3', '', None), call('pydcop --output ising_2.yaml generate ising --col_count 3 --row_count 3', '', None), call('pydcop --output ising_3.yaml generate ising --col_count 3 --row_count 3', '', None), call('pydcop --output ising_4.yaml generate ising --col_count 3 --row_count 3', '', None)]` in any order.

Patches `'pydcop.commands.batch.run_cli_command'` for this test.

### [`test_generate_ising_variable_row`](test_batch.py#L393)

Captures `yaml.load(definition, Loader=yaml.FullLoader)` in `batches_def` and calls `batch_module.run_batches(batches_def, simulate=False)`.

The test checks the following.

- The call count of `run_mock` equals `2`.
- `run_mock` receives `[call('pydcop --output ising_0_3_3.yaml generate ising --col_count 3 --row_count 3', '', None), call('pydcop --output ising_0_4_3.yaml generate ising --col_count 3 --row_count 4', '', None)]` in any order.

Patches `'pydcop.commands.batch.run_cli_command'` for this test.

### [`test_generate_ising_variable_row_with_dir`](test_batch.py#L432)

Captures `yaml.load(definition, Loader=yaml.FullLoader)` in `batches_def` and calls `batch_module.run_batches(batches_def, simulate=False)`.

The test checks the following.

- The call count of `run_mock` equals `2`.
- `run_mock` receives `[call('pydcop --output ising.yaml generate ising --col_count 3 --row_count 3', '~/tmp/ising/row3_col3/', None), call('pydcop --output ising.yaml generate ising --col_count 3 --row_count 4', '~/tmp/ising/row4_col3/', None)]` in any order.

Patches `'pydcop.commands.batch.run_cli_command'` for this test.

### [`test_simulate_warns_when_output_file_overlaps`](test_batch.py#L470)

Captures `yaml.load(definition, Loader=yaml.FullLoader)` in `batches_def`, calls `batch_module.run_batches(batches_def, simulate=True)`, and captures `capsys.readouterr()` in `captured`.

Checks that `captured.err` contains `'WARNING: simulated commands target the same --output path'` and `captured.err` contains `'ising.yaml'`.

### [`test_simulate_does_not_warn_when_output_file_is_unique`](test_batch.py#L494)

Captures `yaml.load(definition, Loader=yaml.FullLoader)` in `batches_def`, calls `batch_module.run_batches(batches_def, simulate=True)`, and captures `capsys.readouterr()` in `captured`.

Checks that `'WARNING: simulated commands target the same'` is absent from `captured.err`.

### [`test_solve_variable_row_with_dir`](test_batch.py#L518)

Captures `str(tmpdir.realpath())` in `dir_path`, calls `tmpdir.join('pb1.yaml').write('')`, calls `tmpdir.join('pb2.yaml').write('')`, and calls `batch_module.run_batches(batches_def, simulate=False)`.

Checks that `run_mock` receives `[call('pydcop solve --algo dsa ' + dir_path + '/pb1.yaml', '~/tmp/ising/dsa/', None), call('pydcop solve --algo dsa ' + dir_path + '/pb2.yaml', '~/tmp/ising/dsa/', None)]` in any order.
Patches `'pydcop.commands.batch.run_cli_command'` for this test.
