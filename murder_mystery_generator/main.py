from generator.case_generator import load_case

case = load_case()

print(f"🕵️ Sprawa: {case.title}")
print(f"🔍 Ofiara: {case.victim.name} ({case.victim.age}) lat")
print(f"👥 Podejrzani: {[s.name for s in case.suspects]}")
print(f"🧪 Trop 1: {case.clues[0].description}")
print(f"📄 Dokumenty: {[d.content[:40] for d in case.documents]}")
print(f"📅 Wydarzenia: {[e.description for e in case.timeline]}")
print(f"🔗 Relacje jawne: {[r for r in case.relationships if not r.is_hidden]}")
print(f"🔗 Relacje ukryte: {[r for r in case.relationships if r.is_hidden]}")
