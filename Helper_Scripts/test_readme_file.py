"""Tests for ReadmeFile - replay line rewrite keeps line endings and UTF-8 text."""

import pytest
import sys
import os

# Helper_Scripts is the script directory; ensure imports resolve
sys.path.insert(0, os.path.dirname(__file__))

import readme_file


NEW_LINE = "### Replay Count = 2 (as of 02/02/26)\n"


def run_update(tmp_path, monkeypatch, original_bytes):
    path = tmp_path / "README.md"
    path.write_bytes(original_bytes)
    monkeypatch.setattr(readme_file, "process_replay_line", lambda line: NEW_LINE)
    with pytest.raises(SystemExit):
        readme_file.ReadmeFile(str(path))
    return path.read_bytes()


def test_crlf_file_keeps_crlf_terminator(tmp_path, monkeypatch):
    original = b"# Title\r\n### Replay Count = 1 (as of 01/01/26)\r\ntail \xc3\xa9\r\n"
    result = run_update(tmp_path, monkeypatch, original)
    assert result == b"# Title\r\n### Replay Count = 2 (as of 02/02/26)\r\ntail \xc3\xa9\r\n"


def test_lf_file_stays_lf_only(tmp_path, monkeypatch):
    original = b"# Title\n### Replay Count = 1 (as of 01/01/26)\ntail \xc3\xa9\n"
    result = run_update(tmp_path, monkeypatch, original)
    assert result == b"# Title\n### Replay Count = 2 (as of 02/02/26)\ntail \xc3\xa9\n"
    assert b"\r" not in result
