import time
import os
import sys

# Attempt to import psutil for memory monitoring.
# If not available, memory-related functions will return 0.0 and log a warning.
try:
    import psutil
except ImportError:
    psutil = None
    # Log to stderr directly, as a logger might not be fully configured yet
    print(
        "WARNING: 'psutil' library not found. Memory usage monitoring will be unavailable.",
        file=sys.stderr
    )

def measure_execution_time(func):
    """
    Decorator to measure the execution time of a function.
    The decorated function will return its original result along with the execution time in seconds.
    """
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        return result, end_time - start_time
    return wrapper

def get_current_process_memory_usage() -> float:
    """
    Returns the current resident set size (RSS) memory usage of the current process in megabytes (MB).
    Returns 0.0 if 'psutil' is not available or if an error occurs during measurement.
    """
    if psutil is None:
        return 0.0
    try:
        process = psutil.Process(os.getpid())
        # Return RSS memory in MB
        return process.memory_info().rss / (1024 * 1024)
    except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError) as e:
        # Handle cases where the process might have exited, or permissions issues.
        # Log to stderr for immediate feedback.
        print(
            f"ERROR: Failed to get current memory usage for PID {os.getpid()}: {e}",
            file=sys.stderr
        )
        return 0.0

def get_peak_memory_usage_for_process(pid: int = None) -> float:
    """
    Attempts to get the current RSS memory usage for a given process ID (or current process).
    Note: True peak memory usage over a period usually requires continuous sampling.
    This function provides the current RSS, which can serve as a snapshot.
    Returns 0.0 if 'psutil' is not available, process not found, or an error occurs.
    """
    if psutil is None:
        return 0.0

    target_pid = pid if pid is not None else os.getpid()
    try:
        process = psutil.Process(target_pid)
        # Return RSS memory in MB. This is a snapshot, not peak over time.
        # Future work might involve tracking peak. For now, this makes the function robust.
        return process.memory_info().rss / (1024 * 1024)
    except psutil.NoSuchProcess:
        print(f"WARNING: Process with PID {target_pid} not found for memory measurement.", file=sys.stderr)
        return 0.0
    except (psutil.AccessDenied, AttributeError) as e:
        print(
            f"ERROR: Failed to get peak memory usage for PID {target_pid}: {e}",
            file=sys.stderr
        )
        return 0.0
