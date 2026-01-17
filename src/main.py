from copystatic import copy_static_files
from generatepage import generate_pages_recursive

def main() -> None:     
    copy_static_files()
    generate_pages_recursive("content/", "template.html", "public/")

if __name__ == "__main__":
    main()
