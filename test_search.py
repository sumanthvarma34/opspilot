from search import search_policy

def test_finds_duplicate_rule():
    assert "Duplicate" in search_policy("I was charged twice")[0]["text"]

def test_unrelated_question_finds_nothing():
    assert search_policy("weather tomorrow") == []