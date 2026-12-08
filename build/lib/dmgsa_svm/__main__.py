"""``python -m dmgsa_svm ...``"""
import sys

from .cli import main

if __name__ == "__main__":  # the guard is required on Windows for parallel jobs
    sys.exit(main())
