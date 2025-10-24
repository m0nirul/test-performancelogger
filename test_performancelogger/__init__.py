import pytest
import time
import json
import os
import psutil

class PerformanceLoggerPlugin:
    """
    A pytest plugin to log and analyze performance metrics for test execution.
    It captures execution time and process memory usage for each test.
    """
    def __init__(self):
        self.performance_data = []
        self.log_file = None
        # Initialize psutil Process object for the current process
        self.process = psutil.Process(os.getpid())

    def pytest_addoption(self, parser):
        """Adds command-line options for the plugin."""
        group = parser.getgroup("performance-logger")
        group.addoption(
            "--performancelog-file",
            action="store",
            default=None,
            help="Path to a JSON file where performance metrics will be stored."
        )

    def pytest_configure(self, config):
        """Initializes the plugin if the --performancelog-file option is used."""
        self.log_file = config.getoption("--performancelog-file")
        if self.log_file:
            # Register the plugin itself to pytest hooks for activation
            config.pluginmanager.register(self, "performance-logger")
            print(f"\n[PerformanceLogger] Logging performance to: {self.log_file}")

    def pytest_unconfigure(self, config):
        """Writes the collected performance data to the file when pytest finishes."""
        if self.log_file:
            print(f"[PerformanceLogger] Writing report to {self.log_file}...")
            try:
                with open(self.log_file, "w", encoding="utf-8") as f:
                    json.dump(self.performance_data, f, indent=4)
                print(f"[PerformanceLogger] Report written successfully.")
            except IOError as e:
                print(f"[PerformanceLogger] Error writing report file {self.log_file}: {e}")
            # Unregister to clean up, though typically not strictly necessary at unconfigure
            config.pluginmanager.unregister(self, "performance-logger")

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(self, item, call):
        """
        Hook into test execution to capture duration and memory.
        This hook is called for setup, call, and teardown phases.
        We are interested in the 'call' phase (the actual test execution).
        """
        yield  # Execute the actual test function (setup/call/teardown)

        if call.when == "call" and self.log_file:
            duration_ms = (call.stop - call.start) * 1000.0

            # Capture memory after the test call phase completes.
            # This reflects the total process memory footprint after the test execution.
            # For true 'peak during test', more advanced OS-specific profiling or
            # subprocess isolation would be required. This is a reasonable approximation.
            try:
                # RSS (Resident Set Size) is the non-swapped physical memory a process has used.
                memory_bytes = self.process.memory_info().rss
                memory_mb = memory_bytes / (1024 * 1024) # Convert bytes to megabytes
            except psutil.NoSuchProcess:
                # In rare cases, the process might no longer exist (e.g., severe crash)
                memory_mb = 0.0

            self.performance_data.append({
                "nodeid": item.nodeid,
                "duration_ms": round(duration_ms, 3),
                "memory_mb": round(memory_mb, 3),
                "outcome": call.outcome # 'passed', 'failed', 'skipped', etc.
            })

# pytest automatically discovers plugins if they are installed and defined in entry_points
