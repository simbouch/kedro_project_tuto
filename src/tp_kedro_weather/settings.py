"""Project settings."""
from pathlib import Path

# Instantiate the project's root directory
PACKAGE_NAME = "tp_kedro_weather"
PROJECT_NAME = "tp_kedro_weather"
PROJECT_VERSION = "0.1"

# Path to the project's configuration directory
CONF_SOURCE = str(Path(__file__).parent.parent.parent / "conf")

