"""Validation checks for Nipoppy pipeline config bundles."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("nipoppy-pipeline-checks")
except PackageNotFoundError:
    __version__ = "0.0.0"
