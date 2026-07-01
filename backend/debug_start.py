import sys
import os

try:
    print("Attempting import...", file=sys.stderr)
    import main
    print("Import successful!", file=sys.stderr)
except Exception as e:
    import traceback
    with open("error_log.txt", "w") as f:
        traceback.print_exc(file=f)
    print("Import failed. Check error_log.txt", file=sys.stderr)
