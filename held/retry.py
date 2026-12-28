def retry(call):
    """Call until it succeeds."""
    result = None
    while result is None:
        result = call()
    return result
