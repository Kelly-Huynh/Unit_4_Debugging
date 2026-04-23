from lib.phone_book import Phonebook

"""
Initially, there are no phone numbers
"""
def test_initially_has_no_numbers():
    phone_book = Phonebook()
    assert phone_book.list_numbers() == []


"""
When we add a diary entry with no phone number in it
There are no phone numbers reflected in the list
"""
def test_adds_entry_with_no_numbers():
    phone_book = Phonebook()
    phone_book.extract_numbers("My friend's number is not relevant here.")
    assert phone_book.list_numbers() == []

"""
When we add a diary entry with a phone number in it
The phone number is reflected in the list
"""
def test_extracts_numbers_from_single_entry():
    phone_book = Phonebook()
    phone_book.extract_numbers("My friend's number is 07800000000")
    assert phone_book.list_numbers() == ["07800000000"]

"""
When we add three diary entries with phone numbers in them
We see all phone numbers reflected in the list
"""
def test_extracts_numbers_from_multiple_entries():
    phone_book = Phonebook()
    phone_book.extract_numbers("Sarah's number is 07800000003")
    phone_book.extract_numbers("Geoff's number is 07800000001")
    phone_book.extract_numbers("Alex's number is 07800000002")
    assert phone_book.list_numbers() == [
        "07800000003", "07800000001", "07800000002"]
    
"""
When we add an entry with multiple numbers in it
We see all phone numbers reflected in the list
"""
def test_extracts_multiple_numbers_from_single_entry():
    phone_book = Phonebook()
    phone_book.extract_numbers("Sarah's number is 07800000000 and Geoff's number is 07800000001")
    assert phone_book.list_numbers() == [
        "07800000000", "07800000001"]
    
"""
When we add an entry with an 11-digit number that does not start with a zero
It is ignored in the numbers list
"""
def test_ignores_numbers_that_do_not_start_with_zero():
    phone_book = Phonebook()
    phone_book.extract_numbers("My friend's number is 178000000000")
    assert phone_book.list_numbers() == []

"""
When we add an entry with non-11 digit numbers
They are ignored
"""
def test_ignores_non_11_digit_numbers():
    phone_book = Phonebook()
    phone_book.extract_numbers("Not good: 01 0 07800000000000000000 7700")
    assert phone_book.list_numbers() == []