from credit_risk import __version__ as version

def test_package_imports_and_exposes_version():
    parts = version.split(".")
    assert len(parts) == 3
    assert all(p.isdigit() for p in parts)
