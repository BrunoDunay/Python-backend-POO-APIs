class Task:
    def __init__(self, description):
        self.description = description
        self.complete = False

    def completed(self):
        self.complete = True


# t1 = Task("Washing dishes")
# print("Before: ", t1.complete)

# t1.completed()
# print("After: ", t1.complete)

# tasks = [
#     Task("Study POO"),
#     Task("Create my first class"),
#     Task("Create my first object"),
# ]

# for t in tasks:
#     print(t.description)