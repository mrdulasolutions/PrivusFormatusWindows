# SPDX-License-Identifier: Apache-2.0
"""An empty hardware inventory cannot advertise an untested backend."""


def discover():
    return ()


def open_model(*, trained: bool):
    raise NotImplementedError("Windows inference has not passed native validation")


def train(dataset_id: str, *, step_limit: int, check):
    raise NotImplementedError("Windows training has not passed native validation")
