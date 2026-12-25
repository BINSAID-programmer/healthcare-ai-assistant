from app.chat_service import answer_question


SAMPLE_DOCUMENTS = [
    {
        "document_id": "test-001",
        "title": "Test Medical Reference",
        "content": "This is reviewed test material.",
        "publisher": "Test Publisher",
        "url": "https://example.com/test",
        "reviewed_on": "2026-12-24"
    }
]


def test_grounded_answer_with_evidence(monkeypatch):
    monkeypatch.setattr(
        "app.chat_service.retrieve_documents",
        lambda message: SAMPLE_DOCUMENTS
    )

    monkeypatch.setattr(
        "app.chat_service.generate_grounded_answer",
        lambda message, documents: "Grounded test response."
    )

    result = answer_question("Explain this test material")

    assert result["evidence_found"] is True
    assert result["answer"] == "Grounded test response."
    assert len(result["sources"]) == 1


def test_gemini_not_called_without_evidence(monkeypatch):
    monkeypatch.setattr(
        "app.chat_service.retrieve_documents",
        lambda message: []
    )

    def unexpected_call(message, documents):
        raise AssertionError("Gemini should not be called")

    monkeypatch.setattr(
        "app.chat_service.generate_grounded_answer",
        unexpected_call
    )

    result = answer_question("Explain a medical topic")

    assert result["evidence_found"] is False
    assert result["sources"] == []


def test_gemini_failure_is_handled(monkeypatch):
    monkeypatch.setattr(
        "app.chat_service.retrieve_documents",
        lambda message: SAMPLE_DOCUMENTS
    )

    def failed_gemini(message, documents):
        raise RuntimeError("Simulated API failure")

    monkeypatch.setattr(
        "app.chat_service.generate_grounded_answer",
        failed_gemini
    )

    result = answer_question("Explain this test material")

    assert result["evidence_found"] is False
    assert result["sources"] == []
    assert "temporarily unavailable" in result["answer"]


def test_urgent_message_skips_gemini(monkeypatch):
    def unexpected_call(message):
        raise AssertionError("Retrieval should not run")

    monkeypatch.setattr(
        "app.chat_service.retrieve_documents",
        unexpected_call
    )

    result = answer_question("I cannot breathe")

    assert result["safety_flags"]
    assert result["sources"] == []
