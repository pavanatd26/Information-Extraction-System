from collections import Counter

def summarize(entities, relations, events, times, pos):
    entity_counts = Counter(entities["Type"]) if not entities.empty else Counter()
    relation_counts = Counter(relations["Relation"]) if not relations.empty else Counter()
    event_counts = Counter(events["Event type"]) if not events.empty else Counter()
    pos_counts = Counter(pos["POS"]) if not pos.empty else Counter()
    return {
        "entities": len(entities), "relations": len(relations), "events": len(events), "dates": len(times),
        "entity_counts": dict(entity_counts), "relation_counts": dict(relation_counts),
        "event_counts": dict(event_counts), "pos_counts": dict(pos_counts)
    }
