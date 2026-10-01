"""The partner inbox (docs/COMMUNICATION.md): a local bare repo stands in for the shared mailbox on GitHub, and
`root` is a TradeLab repo of its own, so we can check it stores the message files themselves."""
from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from tradelab import partner as P

DRAFT = """---
protocol: tradelab-messages/1
id: TL-M003
from: tradelab
to: trading_bot_v1
in_reply_to: [TB-M002]
sent: null
---
# TradeLab → TRADING_BOT_V1 · not sent yet

## What's new with us
Hi!

## Items

### 1 · FINDING · something
"""


def sh(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout


def ident(where: list[str]) -> None:
    for kv in (("user.email", "test@example.invalid"), ("user.name", "test")):
        subprocess.run(["git", *where, "config", *kv], check=True)


def push_theirs(theirs: Path, msg: str) -> None:
    sh(theirs, "add", "-A")
    sh(theirs, "commit", "-q", "-m", msg)
    sh(theirs, "push", "-q", "origin", "main")


@pytest.fixture
def world(tmp_path):
    """(our TradeLab root, the partner's clone): the mailbox holds our M001 (read) and their unread M002."""
    remote = tmp_path / "mailbox.git"
    sh(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    sh(tmp_path, "clone", "-q", str(remote), "theirs")
    theirs = tmp_path / "theirs"
    ident(["-C", str(theirs)])
    (theirs / "tradelab").mkdir()
    (theirs / "trading_bot").mkdir()
    (theirs / "tradelab" / "TL-M001-READ.md").write_text("ours, read\n", encoding="utf-8")
    (theirs / "trading_bot" / "NEW-TB-M002.md").write_text("theirs, unread\n", encoding="utf-8")
    push_theirs(theirs, "start")
    root = tmp_path / "tradelab"
    root.mkdir()
    sh(root, "init", "-q", "-b", "main")
    assert P.setup(root, str(remote))["setup"] == "cloned"
    ident([f"--git-dir={root / P.GIT_DIR}"])
    return root, theirs


def test_setup_keeps_the_repo_hidden_and_tradelab_stores_the_files(world):
    root, _ = world
    assert not (root / P.FOLDER / ".git").exists()
    assert (root / P.FOLDER / "trading_bot" / "NEW-TB-M002.md").exists()
    sh(root, "add", P.FOLDER)
    staged = sh(root, "ls-files", "-s", P.FOLDER)
    assert "NEW-TB-M002.md" in staged and "160000" not in staged          # files, not a link to another repo
    assert P.setup(root)["setup"] == "already"


def test_setup_moves_an_existing_clones_git_folder_out(tmp_path, world):
    root2 = tmp_path / "other_pc"
    root2.mkdir()
    sh(root2, "clone", "-q", str(tmp_path / "mailbox.git"), P.FOLDER)
    assert P.setup(root2)["setup"] == "moved"
    assert not (root2 / P.FOLDER / ".git").exists() and (root2 / P.GIT_DIR / "HEAD").exists()
    assert P.sync(root2)["unread"] == ["NEW-TB-M002.md"]


def test_sync_brings_their_new_messages(world):
    root, theirs = world
    (theirs / "trading_bot" / "NEW-TB-M003.md").write_text("again\n", encoding="utf-8")
    push_theirs(theirs, "M003")
    assert P.sync(root)["unread"] == ["NEW-TB-M002.md", "NEW-TB-M003.md"]
    assert P.status(root)["next_id"] == "TL-M004"


def test_send_pushes_the_draft_and_renumbers_it_when_the_partner_was_first(world):
    root, theirs = world
    (root / "DRAFT - TL-M003.md").write_text(DRAFT, encoding="utf-8")
    (theirs / "trading_bot" / "NEW-TB-M003.md").write_text("they wrote again\n", encoding="utf-8")
    push_theirs(theirs, "M003")
    r = P.send(root, today="2026-10-01")
    assert r["sent"] == "NEW-TL-M004.md" and r["renumbered_from"] == "DRAFT - TL-M003.md"
    assert not (root / "DRAFT - TL-M003.md").exists()
    sh(theirs, "pull", "-q")
    text = (theirs / "tradelab" / "NEW-TL-M004.md").read_text(encoding="utf-8")
    assert "id: TL-M004" in text and "sent: 2026-10-01" in text and "· 2026-10-01" in text
    assert (root / P.FOLDER / "tradelab" / "NEW-TL-M004.md").exists()


def test_send_refuses_a_secret_and_names_the_line(world):
    root, _ = world
    (root / "DRAFT - TL-M003.md").write_text(DRAFT + "write to someone@example.com\n", encoding="utf-8")
    with pytest.raises(P.PartnerError, match="line 17: an e-mail address"):
        P.send(root)
    assert (root / "DRAFT - TL-M003.md").exists()


def test_read_renames_their_message_and_pushes_it(world):
    root, theirs = world
    assert P.read(root) == {"read": "TB-M002-READ.md"}
    sh(theirs, "pull", "-q")
    assert (theirs / "trading_bot" / "TB-M002-READ.md").exists()
    assert (root / P.FOLDER / "trading_bot" / "TB-M002-READ.md").exists()
    with pytest.raises(P.PartnerError, match="no unread"):
        P.read(root)


def test_status_without_a_mailbox_on_this_pc(tmp_path):
    (tmp_path / P.FOLDER / "trading_bot").mkdir(parents=True)
    (tmp_path / P.FOLDER / "trading_bot" / "NEW-TB-M002.md").write_text("x", encoding="utf-8")
    (tmp_path / "DRAFT - TL-M003.md").write_text(DRAFT, encoding="utf-8")
    s = P.status(tmp_path)                                                         # a cloud session: files only
    assert s["unread_from_them"] == ["NEW-TB-M002.md"] and s["next_id"] == "TL-M003"
    assert s["draft"]["items"] == 1 and s["draft"]["secret_scan"] == "clean"
    with pytest.raises(P.PartnerError, match="isn't set up"):
        P.sync(tmp_path)
