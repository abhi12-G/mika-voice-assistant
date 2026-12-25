class WakeWord:
    def __init__(self, names=("mika", "meeka", "mica", "mikha")):
        self.names = names  # mic ki alag-alag spellings
        self.awake = False

    def extract(self, heard):
        words = heard.split()
        called = any(w in self.names for w in words)
        if called:
            self.awake = True
        if not self.awake:
            return None
        command = " ".join(w for w in words if w not in self.names)
        if command in ("so jao", "go to sleep", "sleep"):
            self.awake = False
            return None
        return command