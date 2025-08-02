class Document:
    def __init__(self, id, type, title, content, timestamp, relevance, truth_value, author, target, linked_to, is_fake=False, clue_ids=None, summary_tags=None):
        self.id = id
        self.type = type
        self.title = title
        self.content = content
        self.timestamp = timestamp
        self.relevance = relevance
        self.relevance = truth_value
        self.author = author
        self.target = target
        self.linked_to = linked_to
        self.is_fake = is_fake
        self.clue_ids = clue_ids or []
        self.summary_tags = summary_tags or []
        