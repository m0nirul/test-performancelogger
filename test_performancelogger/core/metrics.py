"""Core module for performance metric tracking within the logger."""

import time
import resource
from typing import Dict, Any, Optional


class PerformanceMetrics:
    """Manages the collection and storage of performance metrics for a test.

    Attributes:
        start_time (float): The timestamp when the metric collection started.
        end_time (Optional[float]): The timestamp when the metric collection ended.
        peak_memory (Optional[int]): The peak memory usage in kilobytes.
        duration (Optional[float]): The calculated execution duration in seconds.
    """

    def __init__(self) -> None:
        """Initializes the PerformanceMetrics instance, setting the start time.
        """
        self.start_time: float = time.perf_counter()
        self.end_time: Optional[float] = None
        self.peak_memory: Optional[int] = None
        self.duration: Optional[float] = None

    def update_metrics(self) -> None:
        """Updates the metrics by recording the end time, calculating duration,
        and capturing peak memory usage.
        """
        self.end_time = time.perf_counter()
        self.duration = self.end_time - self.start_time
        # resource.getrusage returns peak memory in kilobytes on Unix-like systems
        self.peak_memory = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

    def to_dict(self) -> Dict[str, Any]:
        """Converts the collected metrics into a dictionary format.

        Returns:
            Dict[str, Any]: A dictionary containing the performance metrics.
        """
        return {
            "start_time": self.start_time,
            "end_time": self.end_time,
            "duration": self.duration,
            "peak_memory_kb": self.peak_memory,
        }
