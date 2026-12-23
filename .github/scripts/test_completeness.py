"""Tests of the completeness check: a gap, an exception, a stale exception and a new type of the schema."""

import copy
from pathlib import Path

from completeness import judge, read_lists, schema_universe, view_gaps

from proreq.schema import ProReqSchema, load_schema

WANTED = {"type:flow": "element type flow", "subkind:rule.safety": "subkind safety of rule"}


def test_a_gap_is_an_error_and_a_subkind_only_a_hint():
    errors, hints, listed = judge(WANTED, set(), {}, [])
    assert errors == ["no example: element type flow [type:flow]"]
    assert hints == ["no example: subkind safety of rule [subkind:rule.safety]"]
    assert listed == []


def test_an_exception_with_a_reason_silences_the_gap():
    errors, _, _ = judge(WANTED, set(), {"type:flow": "not part of the story"}, [])
    assert errors == []


def test_an_exception_needs_a_reason_and_something_that_still_exists():
    errors, _, _ = judge(WANTED, set(), {"type:flow": " ", "type:gone": "was never wanted"}, [])
    assert [line.split(":")[0] for line in errors] == ["exception type", "exception type"]
    assert "without a reason" in errors[0]
    assert "no such thing any more" in errors[1]


def test_a_known_gap_does_not_fail_but_has_to_leave_the_list_once_filled():
    errors, _, listed = judge(WANTED, set(), {}, ["type:flow"], base_known=["type:flow"])
    assert errors == []
    assert len(listed) == 1
    errors, _, _ = judge(WANTED, {"type:flow"}, {}, ["type:flow"], base_known=["type:flow"])
    assert "remove it from `known`" in errors[0]


def test_the_known_list_only_shrinks():
    errors, _, _ = judge(WANTED, set(), {}, ["type:flow"], base_known=[])
    assert "only shrinks" in errors[0]


def test_a_new_type_in_the_schema_is_a_gap():
    old = load_schema()
    document = copy.deepcopy(old.document)
    document["x-proreq"]["types"]["brand_new"] = document["x-proreq"]["types"]["assumption"]
    new = schema_universe(ProReqSchema(document))
    errors, _, _ = judge(new, set(schema_universe(old)), {}, [])
    assert errors == ["no example: element type brand_new [type:brand_new]"]


def test_an_empty_or_missing_page_of_the_book_is_a_gap(tmp_path: Path):
    need = tmp_path / "areas" / "business-processes" / "need.html"
    need.parent.mkdir(parents=True)
    need.write_text(
        '<li class="leaf empty"><a href="need.html">Need</a></li><li class="leaf"><a href="change.html">x</a></li>'
    )
    (need.parent / "change.html").write_text("")
    wanted, found = view_gaps(tmp_path)
    assert "page:business-processes/change" in found
    assert "page:business-processes/need" in wanted.keys() - found  # marked as empty
    assert "page:project-management/kanban" in wanted.keys() - found  # no page at all
    # a view that is off counts once
    assert "view:aspice" in wanted.keys() - found
    assert "view:aspice/SYS.1" in found


def test_the_list_file_of_the_demo_can_be_read():
    exceptions, known = read_lists((Path(__file__).parents[1] / "completeness.yml").read_text(encoding="utf-8"))
    assert all(str(reason).strip() for reason in exceptions.values())
    assert len(known) == len(set(known))
