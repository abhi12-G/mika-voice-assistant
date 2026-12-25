import os

class Memory:
    def __init__(self, filename="memory.txt"):
        folder = os.path.dirname(os.path.abspath(__file__))
        self.path = os.path.join(folder, filename)

    def save(self, fact):
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(fact + "\n")

    def load(self):
        if not os.path.exists(self.path):
            return ""
        with open(self.path, encoding="utf-8") as f:
            return f.read()