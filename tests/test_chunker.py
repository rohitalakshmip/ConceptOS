import pytest
from ai_engine.chunker import chunk_pages


def test_chunking_without_overlap():
    pages = [{"page": 1, "text": "ABCDEFGHIJ"}]

    chunks = chunk_pages(pages, 5, 0)

    assert len(chunks) == 2
    assert chunks[0]["text"] == "ABCDE"
    assert chunks[1]["text"] == "FGHIJ"


def test_chunking_with_overlap():
    pages = [{"page": 1, "text": "ABCDEFGHIJ"}]

    chunks = chunk_pages(pages, 5, 2)

    assert len(chunks) == 3
    assert chunks[0]["text"] == "ABCDE"
    assert chunks[1]["text"] == "DEFGH"
    assert chunks[2]["text"] == "GHIJ"


def test_multiple_pages():
    pages = [
        {"page": 1, "text": "Python"},
        {"page": 2, "text": "Machine Learning"}
    ]

    chunks = chunk_pages(pages, 50, 10)

    assert len(chunks) == 2
    assert chunks[0]["page"] == 1
    assert chunks[1]["page"] == 2
    assert chunks[0]["chunk_id"] == 1
    assert chunks[1]["chunk_id"] == 2


def test_empty_page():
    pages = [{"page": 1, "text": ""}]

    chunks = chunk_pages(pages)

    assert chunks == []


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        chunk_pages([], 0, 0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        chunk_pages([], 5, 5)