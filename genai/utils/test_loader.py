from file_handling import FileHandling
import os, sys


def main():
    if len(sys.argv) != 2:
         print("Usage: python test_loader.py <path_to_file>")
         sys.exit(1)

    path = sys.argv[1]

    if not os.path.exists(path):
         print("File not found: ", path)
         sys.exit(1)

    fh = FileHandling()
    content = fh.load(path)
    print("\n=== FILE SUMMARY ===")
    print(f"Path: {path}")
    print(f"Length: {len(content)} characters")
    print("First 500 characters:\n")
    print(content[:500])


if __name__ == "__main__":
    main()