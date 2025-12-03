from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("test-performancelogger")
except PackageNotFoundError:
    # package is not installed
    __version__ = "0.0.0.dev0"
