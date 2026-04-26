def maximize_deliveries(time_windows):
    
    time_windows.sort(key=lambda x: x[1])

    selected = []
    current_end = float('-inf')

    for start, end in time_windows:
        if start >= current_end:
            selected.append((start, end))
            current_end = end

    return selected
    
    def optimize_truck_load(packages, weight_limit):
        
    packages.sort(key=lambda x: x[0] / x[1], reverse=True)

    total_value = 0
    remaining_weight = weight_limit

    for value, weight in packages:
        if remaining_weight == 0:
            break

        if weight <= remaining_weight:
            total_value += value
            remaining_weight -= weight
        else:
            fraction = remaining_weight / weight
            total_value += value * fraction
            remaining_weight = 0

    return total_value
    import heapq

def minimize_drivers(deliveries):
    
    deliveries.sort(key=lambda x: x[0])

    heap = []

    for start, end in deliveries:
        if heap and heap[0] <= start:
            heapq.heappop(heap)  
        heapq.heappush(heap, end)

    return len(heap)
