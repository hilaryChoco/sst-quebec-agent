import sys

import app


def test_python_version_is_3_13():
    assert sys.version_info[:2] == (3, 13)


def test_app_package_is_importable():
    assert app.__doc__ is not None
