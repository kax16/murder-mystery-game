class Event:
    def __init__(self, id, timestamp, description, location=None, people=None, linked_documents=None, is_crucial=False):
        self.id = id
        self.timestamp = timestamp
        self.description = description
        self.location = location
        self.people = people or []
        self.linked_documents = linked_documents or []
        self.is_crucial = is_crucial
        