"""Phase 4 unit tests — offline, pure Python (no cloud, no report).

Test your RAG helpers in ``rag.py``. Run while coding:

    python -m pytest phase-4-chat-app/tests/test_units.py -p autograder.points -q

(40 points.)
"""

from __future__ import annotations

import rag
from autograder.points import points

# doc1 total = 0.5 + 0.5 = 1.0 ; doc2 = 0.9 ; doc3 = 0.1  -> order [1, 2, 3]
ROWS = [("a", 1, 0.5), ("b", 1, 0.5), ("a", 2, 0.9), ("c", 3, 0.1)]


@points(15)
def test_rank_topk_orders_by_summed_tfidf():
    assert rag.rank_topk(ROWS, k=3) == [1, 2, 3]


@points(10)
def test_rank_topk_limits_to_k():
    top = rag.rank_topk(ROWS, k=2)
    assert top == [1, 2] and len(top) == 2


@points(15)
def test_build_rag_prompt():
    prompt = rag.build_rag_prompt("what is love", ["doc one", "doc two"])
    assert "Context:" in prompt
    assert "doc one" in prompt and "doc two" in prompt
    assert "User: what is love" in prompt
    assert prompt.rstrip().endswith("Assistant:")


def test_rank_topk_breaks_ties_by_doc_id():
    rows = [("king", 9, 1.0), ("king", 2, 0.5), ("crown", 2, 0.5)]
    assert rag.rank_topk(rows) == [2, 9]


def test_rank_topk_handles_empty_and_nonpositive_k():
    assert rag.rank_topk([]) == []
    assert rag.rank_topk(ROWS, k=0) == []
    assert rag.rank_topk(ROWS, k=-1) == []
    assert rag.rank_topk(ROWS, k=10) == [1, 2, 3]


def test_build_rag_prompt_preserves_text_and_format():
    assert rag.build_rag_prompt(" king? ", ["doc one", "doc two"]) == (
        "Context:\ndoc one\n\ndoc two\n\nUser:  king? \nAssistant:"
    )
    assert rag.build_rag_prompt("hello", []) == (
        "Context:\n\n\nUser: hello\nAssistant:"
    )