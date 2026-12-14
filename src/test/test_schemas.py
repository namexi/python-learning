"""
author:        hanxi <406633257@qq.com>
date:          2026-12-14 20:00:33
Copyright © YourCompanyName All rights reserved
"""

import pytest
from pydantic import ValidationError

from src.hell_world.pydantic_std import Model


def test_valid() -> None:
    obj = Model(number=8)
    extra_fields = obj.model_extra
    assert extra_fields is not None
    assert obj.number == 8


def test_invalid() -> None:
    with pytest.raises(ValidationError):
        Model.model_validate({"number": 1})
