import dataclasses
import datetime
from typing import Optional

@dataclasses.dataclass
class PerformanceMetric:
    """Base class for all performance metrics.

    Attributes:
        timestamp: The UTC timestamp when the metric was recorded.
        test_id: A unique identifier for the test case (e.g., 'module.class.method').
        value: The measured value of the metric.
        unit: The unit of measurement for the value (e.g., 'seconds', 'MB').
    """
    timestamp: datetime.datetime = dataclasses.field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc))
    test_id: str
    value: float
    unit: str

@dataclasses.dataclass
class ExecutionTimeMetric(PerformanceMetric):
    """Represents the execution time of a test case.

    The `value` attribute is expected to be in seconds.
    """
    value: float = dataclasses.field(default=0.0)
    unit: str = "seconds"

@dataclasses.dataclass
class MemoryUsageMetric(PerformanceMetric):
    """Represents the peak memory usage of a test case.

    The `value` attribute is expected to be in megabytes (MB).
    """
    value: float = dataclasses.field(default=0.0)
    unit: str = "MB"
