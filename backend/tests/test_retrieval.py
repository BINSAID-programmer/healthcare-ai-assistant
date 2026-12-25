from app import retrieval

DOCUMENTS = [{"title": "Malaria", "content": "The disease is spread by mosquitoes."}]


def test_common_words_do_not_match(monkeypatch):
    monkeypatch.setattr(retrieval, "load_documents", lambda: DOCUMENTS)
    assert retrieval.retrieve_documents("what is the best car and why") == []


def test_partial_words_do_not_match(monkeypatch):
    monkeypatch.setattr(retrieval, "load_documents", lambda: DOCUMENTS)
    assert retrieval.retrieve_documents("ease") == []


def test_topic_word_matches(monkeypatch):
    monkeypatch.setattr(retrieval, "load_documents", lambda: DOCUMENTS)
    assert retrieval.retrieve_documents("How does malaria spread?") == DOCUMENTS
