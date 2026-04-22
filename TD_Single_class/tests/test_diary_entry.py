import pytest
from lib.diary_entry import DiaryEntry

"""
Given an empty title and contents
Raises an error
"""
def test_errors_on_empty_title_and_contents():
    with pytest.raises(Exception) as err:
        DiaryEntry("", "")
    assert str(err.value) == "Dairy entries must have a title or contents"


"""
Given a title and contents
#format returns a formatted entry, like:
"My Title: These are the contents"
"""
def test_formats_with_title_and_contents():
    diary_entry = DiaryEntry("My Title", "Some contents")
    result = diary_entry.format()
    assert result == "My Title: Some contents"

"""
Given a title and contents
#count_words returns the number of words in the title and contents
"""
def test_counts_words_in_both_title_and_contents():
    diary_entry = DiaryEntry("My Title", "Some contents")
    result = diary_entry.count_words()
    assert result == 4


"""
Given a wpm of 2
And a text with 2 words
#reading_time returns 1 minute
"""
def test_reading_time_with_two_words():
    diary_entry = DiaryEntry("My Title", "Some contents")
    result = diary_entry.reading_time(2)
    assert result == 1


# """
# Given title and contents
# We can see a diary with title, number of words, reading time for text and chunk of content
# """
# def test_diary_entry_with_title_and_contents():
#     diaryentry = DiaryEntry("My title", "diary entry contents")
#     diaryentry.format()
#     diaryentry.count_words()
#     diaryentry.reading_time(30)
#     result = diaryentry.reading_chunk(30,5)
#     assert result == "My title: diary entry contents"