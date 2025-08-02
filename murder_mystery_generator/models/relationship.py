class Relationship:
    def __init__(self, person_a, person_b, type, strength=0.5, is_hidden=False, notes=""):
        self.person_a = person_a
        self.person_b = person_b
        self.type = type
        self.strength = strength
        self.is_hidden = is_hidden
        self.notes = notes
        
    def __str__(self):
        return f"{self.person_a} - {self.type} - {self.person_b} ({self.notes})"

    def __repr__(self):
        return f"Relationship({self.person_a}, {self.person_b}, {self.type})"
