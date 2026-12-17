NOTES = {
    "OR-410": ["Customer asked for a split shipment."],
    "OR-411": ["Gift wrap requested."],
}


def notes_for(order_id):
    return list(NOTES.get(order_id, []))
