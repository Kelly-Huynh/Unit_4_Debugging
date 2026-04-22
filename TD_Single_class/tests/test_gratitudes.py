from lib.gratitudes import Gratitudes
"""
Given multiple gratitudes
We can see a nice list of them
"""
def test_multiple_gratitudes():
    gratitudes = Gratitudes()
    gratitudes.add("my cat")
    gratitudes.add("the sun")
    gratitudes.add("my friends")
    result = gratitudes.format()
    assert result == "I am grateful for: my cat, the sun, and my friends."

"""
When we add a gratitude
It is added to the list
"""
def test_multiple_gratitudes_added_to_list():
    gratitudes = Gratitudes()
    gratitudes.add("my cat")
    assert gratitudes.list == ["my cat"]