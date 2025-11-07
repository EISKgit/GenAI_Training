import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    
    "formatters": {
        "verbose": {
            "format": "[{asctime}] {levelname} in {module}: {message}",
            "style": "{",
        },
        "simple": {
            "format": "{levelname}: {message}",
            "style": "{",
        },
    },

    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
        },
        "file_ai_core": {
            "class": "logging.FileHandler",
            "filename": os.path.join(LOG_DIR, "ai_core.log"),
            "formatter": "verbose",
        },
        "file_tracker_app": {
            "class": "logging.FileHandler",
            "filename": os.path.join(LOG_DIR, "tracker_app.log"),
            "formatter": "verbose",
        },
    },

    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": "WARNING",
            "propagate": True,
        },
        "ai_core": {
            "handlers": ["console", "file_ai_core"],
            "level": "INFO",
            "propagate": False,
        },
        "tracker_app": {
            "handlers": ["console", "file_tracker_app"],
            "level": "INFO",
            "propagate": False,
        },
    },
}
