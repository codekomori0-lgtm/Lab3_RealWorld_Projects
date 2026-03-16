def recursive_signal_strength(limit, current=0, total=0, calls=0):
    """
    Recursively computes signal strength (sum of squares for even numbers).
    
    Args:
        limit: Maximum value to process
        current: Current number being processed
        total: Running total of signal strength
        calls: Count of recursive calls made
    
    Returns:
        tuple: (total_signal_strength, total_recursive_calls)
    """
    calls += 1  # Increment call counter
    
    # Base case: when current >= limit, return results
    if current >= limit:
        return total, calls
    
    # Recursive case: add to total if even, then recurse
    if current % 2 == 0:
        total += current ** 2
    
    return recursive_signal_strength(limit, current + 1, total, calls)