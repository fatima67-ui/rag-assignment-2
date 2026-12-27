import pytest

from rag import NO_ANSWER, Chunk, Hit, answer, build_index, build_prompt, chunk_text, cosine, retrieve


def fake_embed(text):
    return [1.0, 0.0]


INDEX = [Chunk("a.txt", "alpha", [1.0, 0.0]), Chunk("b.txt", "beta", [0.0, 1.0])]


def test_chunks_overlap():
    assert chunk_text("abcdefgh", 4, 2) == ["abcd", "cdef", "efgh"]


def test_empty_text():
    assert chunk_text("", 4, 1) == []


def test_bad_size():
    with pytest.raises(ValueError):
        chunk_text("abc", 0, 0)


def test_cosine_identical():
    assert cosine([1.0, 0.0], [1.0, 0.0]) == 1.0


def test_cosine_zero_vector():
    assert cosine([0.0, 0.0], [1.0, 0.0]) == 0.0


def test_retrieve_finds_match():
    assert [h.source for h in retrieve("q", INDEX, fake_embed)] == ["a.txt"]


def test_prompt_contains_question_and_chunk():
    prompt = build_prompt("why?", [Hit("a.txt", "alpha", 1.0)])
    assert "why?" in prompt and "alpha" in prompt and "a.txt" in prompt


def test_answer_returns_sources():
    result = answer("q", INDEX, fake_embed, lambda p: "ok")
    assert result.text == "ok"
    assert result.sources == ["a.txt"]


def test_answer_refuses_when_nothing_found():
    assert answer("q", [], fake_embed, lambda p: "ok").text == NO_ANSWER


def test_build_index():
    assert len(build_index({"a.txt": "abcdef"}, fake_embed, 3, 0)) == 2
