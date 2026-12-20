import sys
from passman.cli import run

def main():
    try:
        run()
    except KeyboardInterrupt:
        print("\Cancelled.")
    sys.exit(1)

if __name__ == "__main__":
    main()