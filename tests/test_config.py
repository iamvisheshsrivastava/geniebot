"""Tests for utils.config.env_int, which reads RAG_TOP_K and RAG_CHUNK_SIZE (issue #36)."""

import pytest

from utils.config import env_int


def test_unset_or_empty_uses_default(monkeypatch):
    monkeypatch.delenv("GENIEBOT_TEST_INT", raising=False)
    assert env_int("GENIEBOT_TEST_INT", 7) == 7
    monkeypatch.setenv("GENIEBOT_TEST_INT", "   ")
    assert env_int("GENIEBOT_TEST_INT", 7) == 7


def test_valid_value_is_read(monkeypatch):
    monkeypatch.setenv("GENIEBOT_TEST_INT", " 5 ")
    assert env_int("GENIEBOT_TEST_INT", 7) == 5


@pytest.mark.parametrize("raw", ["abc", "2.5", "0", "-3"])
def test_invalid_value_falls_back_to_default(monkeypatch, raw):
    monkeypatch.setenv("GENIEBOT_TEST_INT", raw)
    assert env_int("GENIEBOT_TEST_INT", 7) == 7


def test_minimum_is_respected(monkeypatch):
    monkeypatch.setenv("GENIEBOT_TEST_INT", "0")
    assert env_int("GENIEBOT_TEST_INT", 7, minimum=0) == 0
