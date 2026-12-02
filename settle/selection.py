def posted_in_window(events, start, end):
    return [
        event
        for event in events
        if event["status"] == "posted" and start <= event["time"] < end
    ]
