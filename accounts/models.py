"""
INSTRUCTION FOR CONTRIBUTORS

Project model organization guidelines:

- Place all Django models in the app's `/models` directory, not a single
  `models.py` with many classes.
- Each model must live in its own file: `models/<model_name>.py`
  e.g. `models/user.py`.
- Import every model module in `models/__init__.py` so Django discovers them
  and migrations work correctly. Example `models/__init__.py`:
      from .user import *
      
      __all__ = ["User", ...]
"""

from django.db import models

# Do NOT create your models here.
