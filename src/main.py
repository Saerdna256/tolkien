from sys import argv
from copystatic import copy_static_files
from generatepage import generate_pages_recursive

def main() -> None: 
    basepath = argv[1] if len(argv) > 1 else '/'
    copy_static_files()
    generate_pages_recursive("content/", "template.html", "docs/", basepath)

if __name__ == "__main__":
    main()
