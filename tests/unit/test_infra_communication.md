# Runtime communication

Checks in-process and HTTP messaging, including dispatch, pending delivery, and failures. [test_infra_communication.py](test_infra_communication.py)

Run with `uv run python -m pytest tests/unit/test_infra_communication.py`.

## `TestMessaging`

### [`test_messaging_local_msg`](test_infra_communication.py#L64)

- Calls `local_messaging.discovery.register_computation('c1', 'a1')`.
- Calls `local_messaging.discovery.register_computation('c2', 'a1')`.
- Calls `local_messaging.post_msg('c1', 'c2', msg)`.
- Captures `local_messaging.next_msg()` in `((src, dest, o_msg, type), t)`.

Checks that `o_msg` equals `msg`, `dest` evaluates to true, and `src` evaluates to true.

### [`test_retry_when_posting_msg_to_unknown_computation`](test_infra_communication.py#L77)

Calls `local_messaging.discovery.register_computation('c1', 'a1')`, calls `local_messaging.post_msg('c1', 'c2', 'a msg')`, and captures `local_messaging.next_msg()` in `(full_msg, _)`.
Checks that `full_msg` is `None`.

Calls `local_messaging.discovery.register_computation('c2', 'a1')` and captures `local_messaging.next_msg()` in `((src, dest, full_msg, type), _)`.
Checks that `full_msg` equals `'a msg'`.

### [`test_raise_when_posting_msg_from_unknown_computation`](test_infra_communication.py#L92)

Calls `local_messaging.discovery.register_computation('c1', 'a1')` and calls `local_messaging.discovery.register_computation('c2', 'a2', 'addr2')`.

Checks that `local_messaging.post_msg('c3', 'c2', 'a msg')` raises `UnknownComputation`.

### [`test_next_message_returns_None_when_no_msg`](test_infra_communication.py#L101)

Calls `local_messaging.discovery.register_computation('c1', 'a1')` and captures `local_messaging.next_msg()` in `(full_msg, _)`.

Checks that `full_msg` is `None`.

### [`test_msg_to_computation_hosted_on_another_agent`](test_infra_communication.py#L107)

Calls `local_messaging.discovery.register_computation('c1', 'a1')`, calls `local_messaging.discovery.register_computation('c2', 'a2', 'addr2')`, and calls `local_messaging.post_msg('c1', 'c2', msg)`.
Checks that the most recent call to `local_messaging._comm.send_msg` uses `'a1', 'a2', ComputationMessage('c1', 'c2', msg, ANY), on_error=ANY`.

Captures `local_messaging.next_msg()` in `(full_msg, _)`.
Checks that `full_msg` is `None`.

### [`test__metrics_local_msg`](test_infra_communication.py#L125)

- Calls `local_messaging.discovery.register_computation('c1', 'a1')`.
- Calls `local_messaging.discovery.register_computation('c2', 'a1')`.
- Calls `local_messaging.discovery.register_computation('c3', 'a1')`.
- Calls `local_messaging.post_msg('c1', 'c2', msg)`.

Checks that `local_messaging.count_all_ext_msg` equals `0` and `local_messaging.size_all_ext_msg` equals `0`.

Sets `msg2.size` to `12` and calls `local_messaging.post_msg('c1', 'c3', msg2)`.
Checks that `local_messaging.count_all_ext_msg` equals `0` and `local_messaging.size_all_ext_msg` equals `0`.

### [`test__metrics_ext_msg`](test_infra_communication.py#L146)

- Calls `local_messaging.discovery.register_computation('c1', 'a1')`.
- Calls `local_messaging.discovery.register_computation('c2', 'a2', 'addr2')`.
- Calls `local_messaging.discovery.register_computation('c3', 'a1')`.
- Calls `local_messaging.post_msg('c1', 'c2', msg)`.

The test checks the following.

- The `'c1'` entry in `local_messaging.size_ext_msg` equals `42`.
- The `'c1'` entry in `local_messaging.count_ext_msg` equals `1`.
- `local_messaging.count_all_ext_msg` equals `1`.
- `local_messaging.size_all_ext_msg` equals `42`.

Sets `(msg2.size, msg3.size)` to `(12, 5)`, calls `local_messaging.post_msg('c1', 'c2', msg2)`, and calls `local_messaging.post_msg('c1', 'c3', msg3)`.
The test checks the following.

- The `'c1'` entry in `local_messaging.size_ext_msg` equals `12 + 42`.
- The `'c1'` entry in `local_messaging.count_ext_msg` equals `2`.
- `local_messaging.count_all_ext_msg` equals `2`.
- `local_messaging.size_all_ext_msg` equals `42 + 12`.

### [`test_do_not_count_mgt_messages`](test_infra_communication.py#L173)

Calls `local_messaging.discovery.register_computation('c1', 'a1')`, calls `local_messaging.discovery.register_computation('c2', 'a1')`, sets `msg.size` to `42`, and calls `local_messaging.post_msg('c1', 'c2', msg, msg_type=MSG_MGT)`.

Checks that `local_messaging.count_all_ext_msg` equals `0` and `local_messaging.size_all_ext_msg` equals `0`.

## `TestInProcessCommunictionLayer`

### [`test_address`](test_infra_communication.py#L188)

Creates `comm1` with `InProcessCommunicationLayer()`.

Checks that `comm1.address` equals `comm1`.

### [`test_addresses_are_not_shared_accross_instances`](test_infra_communication.py#L193)

Creates `comm1.discovery` with `Discovery('a1', 'addr1')`, creates `comm2` with `InProcessCommunicationLayer()`, creates `comm2.discovery` with `Discovery('a2', 'addr2')`, and calls `comm1.discovery.register_agent('a1', comm1)`.

Checks that `comm2.discovery.agent_address('a1')` raises `UnknownAgent`.

### [`test_msg_to_another_agent`](test_infra_communication.py#L205)

Calls `Messaging('a1', comm1)`, calls `Messaging('a2', comm2)`, calls `comm1.discovery.register_agent('a2', comm2)`, and calls `comm1.send_msg('a1', 'a2', full_msg)`.

Checks that the most recent call to `comm2.receive_msg` uses `'a1', 'a2', full_msg`.

### [`test_received_msg_is_delivered_to_messaging_queue`](test_infra_communication.py#L222)

Creates `comm1` with `InProcessCommunicationLayer()`, calls `Messaging('a1', comm1)`, and calls `comm1.receive_msg('a2', 'a1', ('c2', 'c1', 'msg', MSG_MGT))`.

Checks that the most recent call to `comm1.messaging.post_msg` uses `'c2', 'c1', 'msg', 10`.

### [`test_raise_when_sending_to_unknown_agent_fail_default`](test_infra_communication.py#L231)

Creates `comm1` with `InProcessCommunicationLayer(on_error='fail')`, creates `comm1.discovery` with `Discovery('a1', comm1)`, and sets `full_msg` to `('c1', 'c2', 'msg', MSG_MGT)`.

Checks that `comm1.send_msg('a1', 'a2', full_msg)` raises `UnknownAgent`.

### [`test_raise_when_sending_to_unknown_agent_fail_on_send`](test_infra_communication.py#L239)

Creates `comm1` with `InProcessCommunicationLayer()`, creates `comm1.discovery` with `Discovery('a1', comm1)`, and sets `full_msg` to `('c1', 'c2', 'msg')`.

Checks that `comm1.send_msg('a1', 'a2', full_msg, on_error='fail')` raises `UnknownAgent`.

### [`test_ignore_when_sending_to_unknown_agent_ignore_default`](test_infra_communication.py#L247)

Creates `comm1` with `InProcessCommunicationLayer(on_error='ignore')`, creates `comm1.discovery` with `Discovery('a1', comm1)`, and sets `full_msg` to `('c1', 'c2', 'msg', MSG_MGT)`.

Checks that `comm1.send_msg('a1', 'a2', full_msg)` evaluates to true.

### [`test_ignore_when_sending_to_unknown_agent_ignore_on_send`](test_infra_communication.py#L254)

Creates `comm1` with `InProcessCommunicationLayer()`, creates `comm1.discovery` with `Discovery('a1', comm1)`, and sets `full_msg` to `('c1', 'c2', 'msg')`.

Checks that `comm1.send_msg('a1', 'a2', full_msg, on_error='ignore')` evaluates to true.

### [`test_retry_when_sending_to_unknown_agent_retry_default`](test_infra_communication.py#L261)

Creates `comm1` with `InProcessCommunicationLayer(on_error='retry')`, creates `comm1.discovery` with `Discovery('a1', comm1)`, and sets `full_msg` to `('c1', 'c2', 'msg')`.
Checks that `comm1.send_msg('a1', 'a2', full_msg)` evaluates to false.

Captures `create_autospec(InProcessCommunicationLayer)` in `comm2` and calls `comm1.discovery.register_agent('a2', comm2)`.
Checks that `comm2.receive_msg` is called exactly once with `'a1', 'a2', full_msg` and `'a2'` is absent from `comm1._failed_msg`.

### [`test_retry_when_sending_to_unknown_agent_retry_on_send`](test_infra_communication.py#L274)

Creates `comm1` with `InProcessCommunicationLayer(None)`, creates `comm1.discovery` with `Discovery('a1', comm1)`, and sets `full_msg` to `('c1', 'c2', 'msg')`.
Checks that `comm1.send_msg('a1', 'a2', full_msg, on_error='retry')` evaluates to false.

Captures `create_autospec(InProcessCommunicationLayer)` in `comm2` and calls `comm1.discovery.register_agent('a2', comm2)`.
Checks that `comm2.receive_msg` is called exactly once with `'a1', 'a2', full_msg` and `'a2'` is absent from `comm1._failed_msg`.

## `TestHttpHandler`

### [`test_http_handler_one_message`](test_infra_communication.py#L301)

Creates `t` with `Thread(name='http_thread', target=httpd.serve_forever)`, calls `t.start()`, calls `requests.post('http://127.0.0.1:8001/test', json={'key': 'value'}, timeout=0.5)`, and calls `sleep(0.5)`.

Checks that `httpd.comm.on_post_message` is called exactly once with `'/test', None, None, ComputationMessage(src_comp=None, dest_comp=None, msg={'key': 'value'}, msg_type=MSG_ALGO)`.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_http_handler_several_messages`](test_infra_communication.py#L318)

- Calls `requests.post('http://127.0.0.1:8001/test', json={'key': 'value'}, timeout=0.5)`.
- Calls `requests.post('http://127.0.0.1:8001/test2', headers={'sender-agent': 'zero'}, json={'key': 'value2'}, timeout=0.5)`.
- Calls `requests.post('http://127.0.0.1:8001/test3', headers={'sender-agent': 'sender', 'dest-agent': 'dest', 'type': '15'}, json={'key': 'value3'}, timeout=0.5)`.
- Calls `sleep(0.5)`.

Checks that `httpd.comm.on_post_message` receives `[call('/test', None, None, ComputationMessage(src_comp=None, dest_comp=None, msg={'key': 'value'}, msg_type=MSG_ALGO)), call('/test2', 'zero', None, ComputationMessage(src_comp=None, dest_comp=None, msg={'key': 'value2'}, msg_type=MSG_ALGO)), call('/test3', 'sender', 'dest', ComputationMessage(src_comp=None, dest_comp=None, msg={'key': 'value3'}, msg_type=15))]` in that order.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

## `TestHttpCommLayer`

### [`test_one_message_between_two`](test_infra_communication.py#L375)

- Sets `(comm1, comm2)` from `http_comms`.
- Calls `comm1.discovery.register_computation('c2', 'a2', ('127.0.0.1', 10002))`.
- Calls `comm2.discovery.register_computation('c1', 'a1', ('127.0.0.1', 10001))`.
- Calls `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('test', 'test'), MSG_ALGO))`.

Checks that the most recent call to `comm2.messaging.post_msg` uses `'c1', 'c2', Message('test', 'test'), MSG_ALGO`.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_several_messages_between_two`](test_infra_communication.py#L389)

- Calls `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('test', 'test1'), MSG_ALGO))`.
- Calls `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('test', 'test2'), MSG_ALGO))`.
- Calls `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('test', 'test3'), MSG_MGT))`.
- Calls `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('test', 'test4'), MSG_ALGO))`.

Checks that `comm2.messaging.post_msg` receives `[call('c1', 'c2', Message('test', 'test1'), MSG_ALGO), call('c1', 'c2', Message('test', 'test2'), MSG_ALGO), call('c1', 'c2', Message('test', 'test3'), MSG_MGT), call('c1', 'c2', Message('test', 'test4'), MSG_ALGO)]` in that order.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_msg_to_unknown_computation_fail_mode`](test_infra_communication.py#L416)

Sets `(comm1, comm2)` from `http_comms`, calls `comm1.discovery.register_computation('c2', 'a2', ('127.0.0.1', 10002))`, and calls `comm2.discovery.register_computation('c1', 'a1', ('127.0.0.1', 10001))`.

Checks that `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('a1', 't1'), MSG_ALGO), on_error='fail')` raises `UnknownComputation`.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_msg_to_unknown_computation_ignore_mode`](test_infra_communication.py#L433)

Sets `(comm1, comm2)` from `http_comms`, calls `comm1.discovery.register_computation('c2', 'a2', ('127.0.0.1', 10002))`, and calls `comm2.discovery.register_computation('c1', 'a1', ('127.0.0.1', 10001))`.

Checks that `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('a1', 'test1'), MSG_ALGO))` evaluates to true.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_msg_to_unknown_agent_fail_mode`](test_infra_communication.py#L449)

Sets `(comm1, comm2)` from `http_comms`.

Checks that `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('a1', 't1'), MSG_ALGO), on_error='fail')` raises `UnknownAgent`.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_msg_to_unknown_agent_ignore_mode`](test_infra_communication.py#L459)

Sets `(comm1, comm2)` from `http_comms`.

Checks that `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('a1', 't1'), MSG_ALGO))` evaluates to true.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_msg_to_unreachable_agent_fail_mode`](test_infra_communication.py#L469)

Sets `(comm1, comm2)` from `http_comms`, calls `comm1.discovery.register_computation('c2', 'a2', ('127.0.0.1', 10006))`, and calls `comm2.discovery.register_computation('c1', 'a1', ('127.0.0.1', 10001))`.

Checks that `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('a1', '1'), MSG_ALGO), on_error='fail')` raises `UnreachableAgent`.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).

### [`test_msg_to_unreachable_agent_ignore_mode`](test_infra_communication.py#L483)

Sets `(comm1, comm2)` from `http_comms`, calls `comm1.discovery.register_computation('c2', 'a2', ('127.0.0.1', 10006))`, and calls `comm2.discovery.register_computation('c1', 'a1', ('127.0.0.1', 10001))`.

Checks that `comm1.send_msg('a1', 'a2', ComputationMessage('c1', 'c2', Message('a1', 't'), MSG_ALGO))` evaluates to true.
Skipped when `skip_http_tests()` (`'HTTP_TESTS == NO'`).
