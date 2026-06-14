class Task:
    def __init__(self, id: int, title: str, done: bool=False) -> None:
        self.id = id
        self.title = title
        self.done = done
    def info(self) -> str:
        done = "[✓]" if self.done else "[]"
        return f"{done} {self.id} - {self.title}"
