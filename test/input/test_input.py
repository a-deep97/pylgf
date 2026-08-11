import pytest

from pylgf.input import Input


def test_input_is_abstract():
    with pytest.raises(TypeError):
        Input()