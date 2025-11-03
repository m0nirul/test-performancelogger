from abc import ABC, abstractmethod
import time
from typing import Any, Dict

class Metric(ABC):
    """Abstract base class for performance metrics."""

    def __init__(self, name: str):
        self._name = name

    @property
    def name(self) -> str:
        """Returns the name of the metric."""
        return self._name

    @abstractmethod
    def start(self, *args, **kwargs):
        """Starts monitoring the metric."""
        pass

    @abstractmethod
    def stop(self, *args, **kwargs) -> Any:
        """Stops monitoring the metric and returns its value."""
        pass

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Returns a dictionary representation of the metric."""
        pass

class TimeMetric(Metric):
    """Metric for measuring elapsed time."""

    def __init__(self, name: str = "execution_time"):
        super().__init__(name)
        self._start_time: float = 0.0
        self._end_time: float = 0.0
        self._duration: float = 0.0

    def start(self):
        """Starts the timer."""
        self._start_time = time.perf_counter()

    def stop(self) -> float:
        """Stops the timer and calculates the duration."""
        self._end_time = time.perf_counter()
        self._duration = self._end_time - self._start_time
        return self._duration

    @property
    def duration(self) -> float:
        """Returns the measured duration."""
        return self._duration

    def to_dict(self) -> Dict[str, Any]:
        """Returns a dictionary representation of the time metric."""
        return {
            "name": self.name,
            "type": "time",
            "value": self.duration,
            "unit": "seconds"
        }
