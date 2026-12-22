"""Keeps the portfolio pages honest: lists agree, links work, nothing is oversold."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
GITHUB = "https://github.com/prasanthbabu87/"
STATUSES = {"Planned", "In progress", "Finished"}
# | number | name or [name](link) | description | status |
ROW = re.compile(r"^\| (\d+) \| (.+?) \| .+ \| ([^|]+?) \|$", re.MULTILINE)
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def projects(page):
    """Return {project name: (status, link or None)} from a page's roadmap table."""
    found = {}
    for _, cell, status in ROW.findall((ROOT / page).read_text(encoding="utf-8")):
        link = LINK.search(cell)
        found[re.sub(r"^\[|\].*$", "", cell)] = (status, link and link.group(1))
    return found


def test_readme_and_roadmap_list_the_same_projects_and_statuses():
    readme, roadmap = projects("README.md"), projects("ROADMAP.md")

    assert len(roadmap) == 9
    assert readme == roadmap


@pytest.mark.parametrize("page", ["README.md", "ROADMAP.md"])
def test_only_started_projects_are_linked(page):
    for name, (status, link) in projects(page).items():
        assert status in STATUSES
        assert link == (None if status == "Planned" else GITHUB + name)


def test_links_between_pages_point_to_real_files():
    for page in ROOT.glob("*.md"):
        _assert_local_links_exist(page)
    for page in (ROOT / "docs").glob("*.md"):
        _assert_local_links_exist(page)


def _assert_local_links_exist(page):
    for target in LINK.findall(page.read_text(encoding="utf-8")):
        if not target.startswith(("http", "#")):
            assert (page.parent / target.split("#")[0]).exists(), f"{page.name} -> {target}"
