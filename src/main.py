from copystatic import copy_static_files
from generatepage import generate_page

def main() -> None:     
    copy_static_files()
    generate_page("content/index.md", "template.html", "public/index.html")

if __name__ == "__main__":
    main()
