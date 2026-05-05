class Task():
    def __init__(self, name, content):
        self.name = name
        self.content = content
        self.is_complete = False

    def complete_task(self):
        self.is_complete = True
        
class TaskTracker():
    def __init__(self):
        self.task_list = {}

    def view_all_tasks(self):
        return self.task_list
    
    def add(self, task):
        if not isinstance(task, Task):
            return "Error message here"
        
        self.task_list.update({task.name: task})

    def get_task(self, task_name):
        return self.task_list[task_name] 

    def complete_task(self, task_name):
        self.task_list[task_name].is_complete = True       