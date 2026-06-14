import json
from task import Task
class taskManager:
    def __init__(self):
        self.tasks: list= []
    def add_task(self, title: str) -> None:
        new_task = Task(id=len(self.tasks) + 1, title=title)
        self.tasks.append(new_task)
    def list_tasks(self) -> str:
        for item in self.tasks:
            print(item.info())
    def save(self) -> None:
        data = []
        for task in self.tasks:
            data.append({
                "id": task.id,
                "title": task.title,
                "done": task.done
            })
        with open("data.json", "w") as f:
            json.dump(data, f)
    def load(self) -> None:
        try:
            with open("data.json", "r") as f:
                data = json.load(f)
                for item in data:
                    task = Task(title=item["title"], id=item["id"], done=item["done"])
                    self.tasks.append(task)
        except (FileNotFoundError, json.JSONDecodeError):
            self.tasks = []
    def done_task(self, id: int) -> str:
        for task in self.tasks:
            if task.id == id:
                task.done = True
    def delete_task(self, id: int) -> None:
        for task in self.tasks:
            if task.id == id:
                self.tasks.remove(task)