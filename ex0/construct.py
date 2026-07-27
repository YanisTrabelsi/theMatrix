import sys
import os


if (__name__ == "__main__"):
    envpath: str | None = os.getenv("VIRTUAL_ENV")
    if (sys.base_prefix == sys.prefix):
        print("\nMATRIX STATUS: You're still plugged in\n")
        print(f"Current Python: {sys.base_prefix}")
        print(f"Virtual Environment: {envpath} detected\n")
        print("WARNING: You’re in the global environment! "
              "The machines can see everything you install.\n")
        print("To enter the construct, run:")
        print("python3 -m venv matrix_env")
        print("source matrix_env/bin/activate #On Unix")
        print("matrix_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")
    else:
        print("MATRIX STATUS: Welcome to the construct")
        if (envpath is not None):
            print(f"Current Python: {sys.prefix}/bin/python")
            print("Virtual Environment: "
                  f"{os.path.basename(envpath)}")
            print("SUCCESS: You’re in an isolated environment!")
            print("Safe to install packages without"
                  "affecting the global system.")
            print("\nPackage installation path:"
                  f"{sys.prefix}/lib/python3.11/site-packages")
