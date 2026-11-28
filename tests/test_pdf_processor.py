import pymupdf
import pytest

from ai_engine.pdf_processor import extract_text_from_pdf


def create_test_pdf(file_path, page_texts):
    document = pymupdf.open()

    for text in page_texts:
        page = document.new_page()
        page.insert_text((72, 72), text)

    document.save(file_path)
    document.close()


def test_extract_text_from_single_page_pdf(tmp_path):
    pdf_path = tmp_path / "single_page.pdf"

    create_test_pdf(pdf_path, ["Hello ConceptOS"])

    result = extract_text_from_pdf(pdf_path)

    assert len(result) == 1
    assert result[0]["page"] == 1
    assert "Hello ConceptOS" in result[0]["text"]

    # assert 1 ==2 # Temporary intentional failure


def test_extract_text_from_multiple_pages(tmp_path):
    pdf_path = tmp_path / "multi_page.pdf"

    create_test_pdf(
        pdf_path,
        ["Python Basics", "Machine Learning"]
    )

    result = extract_text_from_pdf(pdf_path)

    assert len(result) == 2
    assert result[0]["page"] == 1
    assert "Python Basics" in result[0]["text"]
    assert result[1]["page"] == 2
    assert "Machine Learning" in result[1]["text"]


def test_missing_pdf_raises_error(tmp_path):
    pdf_path = tmp_path / "missing.pdf"

    with pytest.raises(FileNotFoundError):
        extract_text_from_pdf(pdf_path)