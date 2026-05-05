# {{Task Tracker}} Class Design Recipe

Copy this into a `recipe.md` in your project and fill it out.

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

As a user
So that I can keep _track_ of my tasks
I want a program that I can _add_ todo tasks to and _see_ a list of them.

As a user
So that I can focus on tasks to complete
I want to _mark_ tasks as complete and have them _disappear_ from the list.

## 2. Design the Class Interface

_Include the initializer, public properties, and public methods with all parameters, return values, and side-effects._

```python
class Task():
    def __init__(self):
        # Parameters:
            # content: string
            # is_complete: bool
        # side-effects:
        #   initialises task with contents and status
        pass


class TaskTracker():
    def __init__(self):
        # Parameters:
        #   empty_task_list: list
        # side-effects:
        #   Initialises the empty task list
        pass

    def add(self, track):
        # Parameters:
        #   track_list: list
        # side-effects:
        #   adds a task(string) to the list
        pass

    def view_all_tasks(self):
        # Parameters:
        #   none 
        # side-effects:
        #   none
        # Returns:
        #   all tasks as a list 
        pass

    def mark_as_complete(self,task):
        # Parameters:
        #   task is moved from incomplete list to complete list





# EXAMPLE

class Reminder:
    # User-facing properties:
    #   name: string

    def __init__(self, name):
        # Parameters:
        #   name: string
        # Side effects:
        #   Sets the name property of the self object
        pass # No code here yet

    def remind_me_to(self, task):
        # Parameters:
        #   task: string representing a single task
        # Returns:
        #   Nothing
        # Side-effects
        #   Saves the task to the self object
        pass # No code here yet

    def remind(self):
        # Returns:
        #   A string reminding the user to do the task
        # Side-effects:
        #   Throws an exception if no task is set
        pass # No code here yet
```

## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
"""
Given a task
Adds to todo task list
"""

"""
Given I want to view my incomplete  task list
Returns incomplete tasks as list format 
"""

"""
Given I want to view my complete task list
Returns complete tasks as list format 
"""

"""
Marking a task as complete
Returns list without completed task - 'disappears'
"""

"""
Given an empty string as task to add
Returns error message
"""

"""
Given a non string as task to add
Returns error message
"""


# EXAMPLE

"""
Given a name and a task
#remind reminds the user to do the task
"""
reminder = Reminder("Kay")
reminder.remind_me_to("Walk the dog")
reminder.remind() # => "Walk the dog, Kay!"

"""
Given a name and no task
#remind raises an exception
"""
reminder = Reminder("Kay")
reminder.remind() # raises an error with the message "No task set."

"""
Given a name and an empty task
#remind still reminds the user to do the task, even though it looks odd
"""
reminder = Reminder("Kay")
reminder.remind_me_to("")
reminder.remind() # => ", Kay!"
```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
