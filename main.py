import sys
from taskManager import taskManager

tm = taskManager()

tm.load()

command = sys.argv[1]

if command == "add":
    title = sys.argv[2]
    tm.add_task(title)
    tm.save()
elif command == "list":
    tm.list_tasks()
    tm.save()
elif command == "done":
    id = int(sys.argv[2])
    tm.done_task(id)
    tm.save()
elif command == "delete":
    id = int(sys.argv[2])
    tm.delete_task(id)
    tm.save()
else: 
    print("Please enter valid command")
