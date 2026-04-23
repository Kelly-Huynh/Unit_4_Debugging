import math
import pytest
from lib.diary_entry import DiaryEntry

"""
Given an empty title
Raises an error
"""
def test_errors_on_empty_title():
    with pytest.raises(Exception) as err:
        DiaryEntry("", "my contents")
    assert str(err.value) == "Diary entries must have a title and contents"

"""
Given an empty contents
Raises an error
"""
def test_errors_on_empty_contents():
    with pytest.raises(Exception) as err:
        DiaryEntry("My Title", "")
    assert str(err.value) == "Diary entries must have a title and contents"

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
def test_reading_time_with_two_wpm_and_two_words():
    diary_entry = DiaryEntry("My Title", "one two")
    print(diary_entry)
    result = diary_entry.reading_time(2)
    # print(result)
    assert result == 1

"""
Given a wpm of 2
And a text with 4 words
#reading_time returns 2 minutes
"""
def test_reading_time_with_two_wpm_and_four_words():
    diary_entry = DiaryEntry("My Title", "one two three four")
    result = diary_entry.reading_time(2)
    assert result == 2

"""
Given a wpm of 2
And a text with 3 words
#reading_time returns 2 minutes
"""
def test_reading_time_with_two_wpm_and_three_words():
    diary_entry = DiaryEntry("My Title", "one two three")
    result = diary_entry.reading_time(2)
    assert result == 2

"""
Given a wpm of 0
#reading_time raises an error
"""
def test_reading_time_with_wpm_of_zero():
    diary_entry = DiaryEntry("My Title", "one two three")
    with pytest.raises(Exception) as e:
        diary_entry.reading_time(0)
    assert str(e.value) == "Cannot calculate reading time with wpm of 0"

"""
Given a wpm of 2
And an empty contents
#reading_time raises an error
"""
def test_reading_time_with_wpm_of_zero():
    diary_entry = DiaryEntry("My Title", "one two three")
    with pytest.raises(Exception) as e:
        diary_entry.reading_time(0)
    assert str(e.value) == "Cannot calculate reading time with wpm of 0"

"""
Given a contents of six words
And a wpm of 2
And a minutes of 1
#reading_chunk returns the first two words
"""
def test_reading_chunk_with_two_wpm_and_one_minutes():
    diary_entry = DiaryEntry("My Title", "one two three four five six")
    result = diary_entry.reading_chunk(2, 1)
    assert result == "one two"

"""
Given a contents of six words
And a wpm of 2
And a minutes of 2
#reading_chunk returns the first four words
"""
def test_reading_chunk_with_two_wpm_and_two_minutes():
    diary_entry = DiaryEntry("My Title", "one two three four five six")
    result = diary_entry.reading_chunk(2, 2)
    assert result == "one two three four"

"""
Given a contents of six words
And a wpm of 2 and 1 minute
First time, #reading_chunk returns "one two"
Next time, "three four"
Next time, "five six"
"""
def test_reading_chunk_with_two_wpm_and_one_minute_called_multiple_times():
    diary_entry = DiaryEntry("My Title", "one two three four five six")
    assert diary_entry.reading_chunk(2, 1) == "one two"
    assert diary_entry.reading_chunk(2, 1) == "three four"
    assert diary_entry.reading_chunk(2, 1) == "five six"


"""
Given a contents of six words
If #reading_chunk is called repeatedly 
The last chunk is the last words in the text, even if shorter than could be read
The next chunk after that is at the start again 
"""
def test_reading_chunk_wraps_around_on_multiple_calls():
    diary_entry = DiaryEntry("My Title", "one two three four five six")
    assert diary_entry.reading_chunk(2, 2) == "one two three four"
    assert diary_entry.reading_chunk(2, 2) == "five six"
    assert diary_entry.reading_chunk(2, 2) == "one two three four"

"""
Given a contents of six words
If #reading_chunk is called repeatedly with an exact ending
The last chunk is the last words in the text
The next chunk after that is at the start again 
"""
def test_reading_chunk_wraps_around_on_multiple_calls_with_exact_ending():
    diary_entry = DiaryEntry("My Title", "one two three four five six")
    assert diary_entry.reading_chunk(2, 2) == "one two three four"
    assert diary_entry.reading_chunk(2, 1) == "five six"
    assert diary_entry.reading_chunk(2, 2) == "one two three four"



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