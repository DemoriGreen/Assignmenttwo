def maximize_deliveries(time_windows):
    # Sort by end time
    time_windows.sort(key=lambda x: x[1])

    selected = []
    current_end = float('-inf')

    for start, end in time_windows:
        if start >= current_end:
            selected.append((start, end))
            current_end = end

    return selected
