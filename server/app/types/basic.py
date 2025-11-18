#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from typing import Mapping, Union

# Type aliases compatible with Python 3.11
Number = Union[int, float]
RawValueType = Union[Number, str, bool, None, list[str]]
HeadersMapping = Mapping[str, Union[str, bytes, None]]
