from lib.task_tracker2 import Task
from lib.task_tracker2 import TaskTracker

class TestTask():
    def setup_method(self):
        self.task = Task("name", "task")

    def test_task_has_contents(self):
        assert self.task.content == "task"

    def test_task_has_false_as_default(self):
        assert self.task.is_complete is False

    def test_task_has_name(self):
        assert self.task.name == "name"

    def test_task_is_completable(self):
        task = Task("Task 1", "Some contents")
        task.complete_task()
        assert task.is_complete == True

class TestTaskTracker():
    def setup_method(self):
        self.task_tracker = TaskTracker()

    def test_view_all_tasks_empty(self):
        assert self.task_tracker.view_all_tasks() == {}

    def test_add(self):
        task = Task("Task 1", "Task contents")
        self.task_tracker.add(task)
        assert self.task_tracker.task_list == {task.name: task}
    
    def test_view_all_tasks_populated(self):
        task = Task("Task 1", "Task contents")
        task_2 = Task("Task 2", "Other contents")
        self.task_tracker.add(task)
        self.task_tracker.add(task_2)
        assert self.task_tracker.view_all_tasks() == {task.name: task, task_2.name: task_2}

    def test_get_task(self):
        task = Task("Task 1", "Task contents")
        self.task_tracker.add(task)
        assert self.task_tracker.get_task(task.name) == task

    def test_mark_as_complete(self):
        task = Task("Task 1", "Task contents")
        self.task_tracker.add(task)
        self.task_tracker.complete_task(task.name)
        assert self.task_tracker.get_task(task.name).is_complete == True


