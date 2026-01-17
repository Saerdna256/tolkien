import os
from markdowntohtmlnode import markdown_to_html_node

# Takes a markup document and returns the first occurance of an 
# h1-title without the # and leading/trailing whitespace
def extract_title(document:str) -> str:
    lines = document.splitlines()
    for line in lines:
        if(len(line) > 1 and line[0] == '#' and line[1] != '#'):
            return line[1:].strip()
    raise ValueError("No Heading 1 found")

# Takes the location of a markdown document, the path to a html template
# and creates a final html document with the markdown converted to html
# inserted in the templates. Writes the new html document to the given path
# Note: all paths are relatice to our working directory!
def generate_page(from_path: str, template_path:str, dest_path:str, rootpath:str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    base_dir = os.path.normpath(os.path.dirname(__file__) + "/..")

    # read the markdown file at from_path and store it's contents
    full_md_path = os.path.normpath(os.path.join(base_dir, from_path))    
    if (not os.path.exists(full_md_path)) or os.path.isdir(full_md_path):
        raise ValueError(f"{from_path} is not a valid file!")    
    with open(full_md_path, 'r', encoding='utf-8') as file:
        from_file = file.read()

    # read the template file and store it's contents
    full_template_path = os.path.normpath(os.path.join(base_dir, template_path))
    if (not os.path.exists(full_template_path)) or os.path.isdir(full_template_path):
        raise ValueError(f"{template_path} is not a valid file!")
    with open(full_template_path, 'r', encoding='utf-8') as file:
        template_file = file.read()        

    #extract the titel
    title = extract_title(from_file)

    # convert markdown into html
    md_html = markdown_to_html_node(from_file).to_html()    

    # replace placehoplders in template
    full_html = template_file.replace('{{ Title }}', title).replace('{{ Content }}', md_html)

    full_html = full_html.replace('href="/', f"href=\"{rootpath}").replace('src="/', f"src=\"{rootpath}")
    
    # write new html file, creating directories as needed
    full_dest_path = os.path.normcase(os.path.join(base_dir, dest_path))    
    os.makedirs(os.path.dirname(full_dest_path), exist_ok=True)
    with open(full_dest_path, "w", encoding='utf-8') as file:
        file.write(full_html)
    
    #all done

def generate_pages_recursive(dir_path_content:str, template_path:str, dest_dir_path:str, rootpath:str) -> None:
    base_dir = os.path.normpath(os.path.dirname(__file__) + "/..")
    content_dir = os.path.normpath(os.path.join(base_dir, dir_path_content))
    destination_dir = os.path.normpath(os.path.join(base_dir, dest_dir_path))    
    entries = os.listdir(content_dir)    

    for entry in entries:
        source = os.path.join(content_dir, entry)
        destination = os.path.join(destination_dir, entry)
        if(os.path.isfile(source)):
            destination = destination[:-2] + "html"
            generate_page(source, template_path, destination, rootpath)
        elif os.path.isdir(source):
            generate_pages_recursive(source, template_path, destination, rootpath)
        
            
