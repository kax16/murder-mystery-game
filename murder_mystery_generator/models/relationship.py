class Relationship:
    def __init__(self, person_a, person_b, type, strength=0.5, is_hidden=False, notes=""):
        self.person_a = person_a
        self.person_b = person_b
        self.type = type
        self.stength = strength
        self.is_hidden = is_hidden
        self.notes = notes
        