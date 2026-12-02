# SPDX-License-Identifier: AGPL-3.0-or-later
import pytest

from eduwisp_protocol import ProtocolError, validate

BASE = {"protocol_version": "0", "birth_date": "2012-05-10"}


def test_matricola_oppure_nome():
    validate("student-assignment", BASE | {"internal_code": "A123"})
    validate("student-assignment", BASE | {"name": "Miky Tux"})
    for errato in (
        BASE,
        BASE | {"internal_code": "A123", "name": "Miky Tux"},
        {"protocol_version": "0", "internal_code": "A123"},
        BASE | {"internal_code": "A123", "email": "x"},
    ):
        with pytest.raises(ProtocolError):
            validate("student-assignment", errato)
