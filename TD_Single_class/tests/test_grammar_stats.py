import pytest
from lib.grammar_stats import GrammarStats

"""
Given an empty string
Raises an error
"""
def test_error_on_empty_string():
    # if not isinstance(text,str):
    with pytest.raises(Exception) as e:
        grammar_stats = GrammarStats()
        grammar_stats.check("")
    assert str(e.value) == "Please enter text to be checked"

"""
Given a string starting with a capital letter
#check Returns False
"""
def test_grammar_starts_check_text_starts_with_capital_and_no_punctuation_returns_false():
    grammar_stats = GrammarStats()
    result = grammar_stats.check("Hi")
    assert result is False

"""
Given a string with a sentence-ending punctuation mark
#check Returns False
"""
def test_grammar_starts_check_text_ends_with_punctuation_does_not_start_with_capital_returns_false():
    grammar_stats = GrammarStats()
    result = grammar_stats.check("hi!")
    assert result is False

"""
Given a string starting with a capital letter, ending with a sentence-ending punctuation mark
#check Returns True
"""
def test_grammar_starts_check_text_starts_with_capital_and_ends_with_punctuation_returns_true():
    grammar_stats = GrammarStats()
    result = grammar_stats.check("Hi!")
    assert result is True

"""
Given 2 strings both starting with a capital letter, ending with a sentence-ending punctuation mark
#check Returns True
#percentage_good returns 100 representing 100%
"""
def test_percentage_good_two_trues_returns_100():
    grammar_stats = GrammarStats()
    checked_result_1 = grammar_stats.check("Hi!")
    checked_result_2 = grammar_stats.check("Bye!")
    checked_results_list = [checked_result_1, checked_result_2]
    result = grammar_stats.percentage_good(checked_results_list)
    assert result == 100

"""
Given 2 strings both starting with a capital letter, ending with a sentence-ending punctuation mark
#check Returns True
#percentage_good returns 100 representing 100%
"""
def test_percentage_good_one_true_returns_50_percent():
    grammar_stats = GrammarStats()
    checked_result_1 = grammar_stats.check("Hi!")
    checked_result_2 = grammar_stats.check("Bye")
    checked_results_list = [checked_result_1, checked_result_2]
    result = grammar_stats.percentage_good(checked_results_list)
    assert result == 50

"""
Given 4 strings, first starting with a capital letter, ending with a sentence-ending punctuation mark. Three not
#check Returns True, False, False, False
#percentage_good returns 25 representing 25%
"""
def test_percentage_good_one_true_returns_50_percent():
    grammar_stats = GrammarStats()
    checked_result_1 = grammar_stats.check("Hi!")
    checked_result_2 = grammar_stats.check("b.b")
    checked_result_3 = grammar_stats.check("hi")
    checked_result_4 = grammar_stats.check("bye.")
    checked_results_list = [checked_result_1, checked_result_2, checked_result_3, checked_result_4]
    result = grammar_stats.percentage_good(checked_results_list)
    assert result == 25

"""
Given 2 strings both starting with a capital letter, ending with a sentence-ending punctuation mark
#check Returns True
#percentage_good returns 100 representing 100%, as an integer
"""
def test_percentage_good_two_trues_returns_100_as_integer():
    grammar_stats = GrammarStats()
    checked_result_1 = grammar_stats.check("Hi!")
    checked_result_2 = grammar_stats.check("Bye!")
    checked_results_list = [checked_result_1, checked_result_2]
    result = grammar_stats.percentage_good(checked_results_list)
    assert isinstance(result, int)

"""
Given 2 strings both starting with a capital letter, ending with a sentence-ending punctuation mark
#check Returns True
#percentage_good returns 100 representing 100%, not a float
"""
def test_percentage_good_two_trues_returns_100_as_not_float():
    grammar_stats = GrammarStats()
    checked_result_1 = grammar_stats.check("Hi!")
    checked_result_2 = grammar_stats.check("Bye!")
    checked_results_list = [checked_result_1, checked_result_2]
    result = grammar_stats.percentage_good(checked_results_list)
    assert not isinstance(result, float)