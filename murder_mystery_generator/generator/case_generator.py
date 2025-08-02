import json
import os

from models.case import Case
from models.victim import Victim
from models.suspect import Suspect
from models.clue import Clue
from models.document import Document
from models.event import Event
from models.relationship import Relationship

DATA_DIR = "data"

def load_json(filename: str):
    path = os.path.join(os.path.dirname(__file__), "..", "data", filename)
    print(f"🔍 Szukam pliku: {path}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
    
def load_case():
    victim_data = load_json("victim.json")
    suspects_data = load_json("suspects.json")
    clues_data = load_json("clues.json")
    documents_data = load_json("documents.json")
    timeline_data = load_json("timeline.json")
    relationships_data = load_json("relationships.json")

    victim = Victim(**victim_data)
    suspects = [Suspect(**s) for s in suspects_data]
    clues = [Clue(**c) for c in clues_data]
    documents = [Document(**d) for d in documents_data]
    timeline = [Event(**e) for e in timeline_data]
    relationships = [Relationship(**r) for r in relationships_data]

    return Case(
        id="001",
        title="Zabójstwo w operze",
        description="Podczas premiery musicalu doszło do morderstwa znanej piosenkarki",
        victim=victim,
        suspects=suspects,
        clues=clues,
        documents=documents,
        timeline=timeline,
        relationships=relationships,
        solution="Marek zabił Anne"
    )

