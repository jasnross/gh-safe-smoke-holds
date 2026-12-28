def retry(operation, max_attempts=5):
    """Call operation until it succeeds, giving up after max_attempts tries.

    Raises RuntimeError if operation has not succeeded within max_attempts.
    """
    for _ in range(max_attempts):
        result = operation()
        if result is not None:
            return result
    raise RuntimeError(f"operation did not succeed within {max_attempts} attempts")
