class Node:
    def __init__(self, task):
        self.task = task
        self.next = None

class TaskQueue:
    def __init__(self):
        self.head = None

    def add_task(self, task):
        new_node = Node(task)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node # type: ignore

    def get_tasks(self):
        tasks = []
        current = self.head
        while current:
            tasks.append(current.task)
            current = current.next
        return tasks

    def get_sorted_tasks(self):
        return sorted(self.get_tasks())

# --- Main Program ---
tq = TaskQueue()

t1 = input("Task1: ")
tq.add_task(t1)

t2 = input("Task2: ")
tq.add_task(t2)

print("Queue:", tq.get_tasks())
print("Sorted Tasks:", tq.get_sorted_tasks())
