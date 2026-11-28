import json
from pathlib import Path

import pytest

from py_devtools.cli import compute_hash, count_loc, decode_jwt_payload, format_json, generate_password


def test_format_json():
    out = format_json('{"b":1,"a":2}', sort_keys=True)
    assert json.loads(out) == {"a": 2, "b": 1}
    assert out.index('"a"') < out.index('"b"')


def test_decode_jwt_payload():
    # eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJtZW1vbW1sIn0.sig
    token = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJtZW1vbW1sIn0.sig"
    decoded = decode_jwt_payload(token)
    assert decoded["header"] == {"alg": "HS256"}
    assert decoded["payload"] == {"sub": "memomml"}


def test_decode_jwt_invalid():
    with pytest.raises(ValueError):
        decode_jwt_payload("not-a-jwt")


def test_generate_password():
    pw = generate_password(length=24, symbols=False)
    assert len(pw) == 24
    assert pw.isalnum()


def test_compute_hash():
    assert compute_hash("hello", "sha256") == "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"


def test_count_loc(tmp_path: Path):
    (tmp_path / "sample.py").write_text("a = 1\n\nb = 2\n", encoding="utf-8")
    stats = count_loc(tmp_path)
    assert stats == {"files": 1, "lines": 3, "non_empty_lines": 2}
