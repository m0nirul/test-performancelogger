import time
import sys

try:
    import resource
except ImportError:
    # resource module is Unix-specific
    resource = None

def track_execution_time(func):
    """Decorator to track the execution time of a function."""
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        duration = end_time - start_time
        return result, duration
    return wrapper

def get_peak_memory_usage():
    """
    Returns the peak memory usage (Resident Set Size - RSS) of the current process in megabytes (MB).
    Uses resource.getrusage(resource.RUSAGE_SELF).ru_maxrss on Unix-like systems.
    On Linux, ru_maxrss is typically reported in kilobytes, which is converted to MB.
    On Windows or if the resource module is unavailable/unsupported for this metric,
    it returns 0.0. A more robust cross-platform solution (e.g., using psutil) may be
    implemented in future commits.
    """
    if resource is not None and sys.platform != "win32":
        # ru_maxrss is the maximum resident set size utilized.
        # On Linux, this is in kilobytes.
        # On macOS, it's bytes.
        # For this stage, we primarily target Linux behavior where it's KB.
        # Future work might add specific handling for macOS (bytes to MB).
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0  # Convert KB to MB
    else:
        # On Windows, resource module does not provide ru_maxrss in a useful way
        # for process-level peak memory. psutil would be needed here.
        return 0.0
