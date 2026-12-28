def retry(operation, attempts=3):
    """Call until it succeeds, up to `attempts` times."""
    for _ in range(attempts):
        result = operation()
        if result is not None:
            return result
    raise RuntimeError(f"operation did not succeed within {attempts} attempts")
