from zguardian.core.platform import get_platform_info


def test_platform_info_has_required_fields() -> None:
    info = get_platform_info()
    assert info.system
    assert info.release
    assert info.machine
    assert info.python_version


def test_supported_platform_is_explicit() -> None:
    info = get_platform_info()
    assert info.supported is (info.system in {"Windows", "Linux"})
