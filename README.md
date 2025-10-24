# test-performancelogger

A Python tool designed to log and analyze performance metrics during test execution. It helps developers identify slow tests, performance regressions, and resource-heavy test cases by collecting execution time, memory usage, and other relevant metrics across test runs.

## Features

-   Integrates as a plugin with popular Python test frameworks (initially `pytest`).
-   Logs execution time and monitors process memory usage for individual test cases.
-   Stores performance data in a report for historical comparison.
-   Generates file-based reports (JSON) highlighting performance metrics.
-   Aims to identify and flag tests exceeding predefined performance thresholds (future work).

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-org/test-performancelogger.git
    cd test-performancelogger
    ```

2.  **Install dependencies:**
    It's recommended to use a virtual environment.

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    ```

    To install the plugin locally for development:
    ```bash
    pip install -e .
    ```

## Usage (with pytest)

To enable the performance logger plugin and generate a report, use the `--performancelog-file` option:

```bash
pytest --performancelog-file=performance_report.json my_tests/
```

This command will run your tests and output a JSON file (`performance_report.json`) containing performance metrics for each test.

### Example `performance_report.json` output:

```json
[
    {
        "nodeid": "my_tests/test_example.py::test_fast_calculation",
        "duration_ms": 1.23,
        "memory_mb": 5.78,
        "outcome": "passed"
    },
    {
        "nodeid": "my_tests/test_example.py::test_slow_io_operation",
        "duration_ms": 150.78,
        "memory_mb": 12.34,
        "outcome": "passed"
    }
]
```

## Contributing

Contributions are welcome! Please see the issue tracker for features or bugs.
