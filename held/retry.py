def retry(operation, attempts=5):
    """Call until it succeeds, giving up after ``attempts`` tries."""
    for _ in range(attempts):
        result = operation()
        if result is not None:
            return result
    raise RuntimeError(f"operation did not succeed within {attempts} attempts")
