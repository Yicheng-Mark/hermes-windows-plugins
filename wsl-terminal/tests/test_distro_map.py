import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from hermes_wsl_terminal.config import parse_distro_map, resolve_distro_for_cwd  # noqa: E402


def test_parse_semicolon_entries():
    assert parse_distro_map(r"C:/work=Ubuntu;\\wsl.localhost\kali-linux\home\kali=kali-linux") == {
        "C:/work": "Ubuntu", r"\\wsl.localhost\kali-linux\home\kali": "kali-linux"}


def test_parse_json_and_malformed():
    assert parse_distro_map('{"C:/a": "Ubuntu", "bad": ""}') == {"C:/a": "Ubuntu"}
    assert parse_distro_map("bad;=x;y=") == {}
    assert parse_distro_map("[not json") == {}
    assert parse_distro_map("") == {}


def test_longest_prefix_wins_and_boundary():
    mapping = {"C:/work": "Ubuntu", r"C:\work\ad": "Debian"}
    assert resolve_distro_for_cwd(r"C:\work\ad\x", mapping) == "Debian"
    assert resolve_distro_for_cwd("C:/workshop", mapping) is None
    assert resolve_distro_for_cwd("C:/work", mapping) == "Ubuntu"


def test_unc_prefix_matches_unc_cwd():
    mapping = {r"\\wsl.localhost\kali-linux\home\kali": "kali-linux"}
    assert resolve_distro_for_cwd(r"\\wsl.localhost\kali-linux\home\kali\research", mapping) == "kali-linux"
