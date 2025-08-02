class Clue:
    def __init__(self, id, type, description, location_found, timestamp_found, relevance, truth_value, linked_to, source=None, lab_result=None, attached_document_id=None, tags=None, contradicts=None, is_red_herring=False):
        self.id = id
        self.type = type
        self.description = description
        self.loaction_found = location_found
        self.timestamp_found = timestamp_found
        self.source = source
        self.relevance = relevance
        self.lab_result = lab_result or {}
        self.truth_value = truth_value
        self.linked_to = linked_to
        self.attached_document_id = attached_document_id
        self.tags = tags or []
        self.contradicts = contradicts or []
        self.is_red_herring = is_red_herring
        