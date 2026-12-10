from types import SimpleNamespace

import psutil

from zguardian.collectors.network import NetworkCollector
from zguardian.collectors.processes import ProcessCollector


def test_process_collector_returns_minimal_metadata(monkeypatch) -> None:
    process = SimpleNamespace(
        pid=42,
        info={
            "pid": 42,
            "ppid": 1,
            "name": "example",
            "status": "running",
            "create_time": 123.0,
        },
    )
    monkeypatch.setattr("psutil.process_iter", lambda attrs: [process])

    result = ProcessCollector().collect()

    assert result.errors == ()
    assert len(result.items) == 1
    assert result.items[0].pid == 42
    assert result.items[0].name == "example"
    assert not hasattr(result.items[0], "cmdline")
    assert not hasattr(result.items[0], "username")


def test_process_collector_preserves_access_denied(monkeypatch) -> None:
    process = SimpleNamespace(pid=7)
    process.info = property(lambda self: None)
    monkeypatch.setattr(
        "psutil.process_iter",
        lambda attrs: (_ for _ in ()).throw(psutil.AccessDenied(pid=7)),
    )

    result = ProcessCollector().collect()

    assert result.items == ()
    assert result.errors == ("process enumeration: AccessDenied",)


def test_process_collector_preserves_empty_inventory(monkeypatch) -> None:
    monkeypatch.setattr("psutil.process_iter", lambda attrs: [])

    result = ProcessCollector().collect()

    assert result.items == ()
    assert result.errors == ()


def test_process_collector_keeps_partial_results(monkeypatch) -> None:
    good_process = SimpleNamespace(
        pid=42,
        info={"pid": 42, "ppid": 1, "name": "example", "status": "running", "create_time": 123.0},
    )

    class DeniedProcess:
        pid = 43

        @property
        def info(self):
            raise psutil.AccessDenied(pid=self.pid)

    monkeypatch.setattr("psutil.process_iter", lambda attrs: [good_process, DeniedProcess()])

    result = ProcessCollector().collect()

    assert [item.pid for item in result.items] == [42]
    assert result.errors == ("process 43: AccessDenied",)


def test_network_collector_formats_socket_addresses(monkeypatch) -> None:
    connection = SimpleNamespace(
        pid=42,
        family=SimpleNamespace(name="AF_INET"),
        type=SimpleNamespace(name="SOCK_STREAM"),
        laddr=("127.0.0.1", 8080),
        raddr=("192.0.2.10", 443),
        status="ESTABLISHED",
    )
    monkeypatch.setattr("psutil.net_connections", lambda kind: [connection])

    result = NetworkCollector().collect()

    assert result.errors == ()
    assert result.items[0].local_address == "127.0.0.1:8080"
    assert result.items[0].remote_address == "192.0.2.10:443"
    assert result.items[0].pid == 42


def test_network_collector_preserves_empty_inventory(monkeypatch) -> None:
    monkeypatch.setattr("psutil.net_connections", lambda kind: [])

    result = NetworkCollector().collect()

    assert result.items == ()
    assert result.errors == ()


def test_network_collector_keeps_partial_results(monkeypatch) -> None:
    connection = SimpleNamespace(
        pid=42,
        family=SimpleNamespace(name="AF_INET"),
        type=SimpleNamespace(name="SOCK_STREAM"),
        laddr=("127.0.0.1", 8080),
        raddr=(),
        status="LISTEN",
    )

    def connections(kind):
        yield connection
        raise psutil.AccessDenied()

    monkeypatch.setattr("psutil.net_connections", connections)

    result = NetworkCollector().collect()

    assert len(result.items) == 1
    assert result.items[0].pid == 42
    assert result.errors == ("network enumeration: AccessDenied",)


def test_network_collector_preserves_permission_error(monkeypatch) -> None:
    monkeypatch.setattr(
        "psutil.net_connections",
        lambda kind: (_ for _ in ()).throw(psutil.AccessDenied()),
    )

    result = NetworkCollector().collect()

    assert result.items == ()
    assert result.errors == ("network enumeration: AccessDenied",)


def test_network_collector_preserves_windows_api_error(monkeypatch) -> None:
    monkeypatch.setattr(
        "psutil.net_connections",
        lambda kind: (_ for _ in ()).throw(RuntimeError("GetExtendedTcpTable failed")),
    )

    result = NetworkCollector().collect()

    assert result.items == ()
    assert result.errors == ("network enumeration: RuntimeError: GetExtendedTcpTable failed",)


def test_network_collector_preserves_windows_udp_api_error(monkeypatch) -> None:
    monkeypatch.setattr(
        "psutil.net_connections",
        lambda kind: (_ for _ in ()).throw(RuntimeError("GetExtendedUdpTable failed")),
    )

    result = NetworkCollector().collect()

    assert result.items == ()
    assert result.errors == ("network enumeration: RuntimeError: GetExtendedUdpTable failed",)


def test_network_collector_redacts_unknown_runtime_error(monkeypatch) -> None:
    monkeypatch.setattr(
        "psutil.net_connections",
        lambda kind: (_ for _ in ()).throw(RuntimeError("sensitive details")),
    )

    result = NetworkCollector().collect()

    assert result.items == ()
    assert result.errors == ("network enumeration: RuntimeError",)
