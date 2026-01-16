from shutil import rmtree, copy
import os

def copy_static_files(initial:bool = True, publicdir:str = "", staticdir = "") -> None:        
    if initial:
        static_sub = "../static"
        public_sub = "../public"
        publicdir = os.path.dirname(__file__)
        staticdir = os.path.normpath(os.path.join(publicdir, static_sub))
        publicdir = os.path.normpath(os.path.join(publicdir, public_sub))
        
        if os.path.isdir(publicdir):
            print("There already is a public directoty, deleting...")
            rmtree(publicdir, True)
            print("Creating new public directory")
            os.mkdir(publicdir)
    # At this point, we can start copying files from staticdir to public_path    

    # List the directotry
    dir = os.listdir(staticdir)
    for entry in dir:
        newstatic = os.path.join(staticdir, entry)
        newpublic = os.path.join(publicdir, entry)        
        if(os.path.isfile(newstatic)):
            print(f"Copy {newstatic} -> {newpublic}")
            copy(newstatic, newpublic)
            # copy the file
        elif(os.path.isdir(newstatic)):
            os.mkdir(newpublic)
            copy_static_files(False, newpublic, newstatic)
        else:
            raise ValueError("Unknown object: " + newstatic)


    # Goal: Call this function again for any subdirectories of the static dir,
    # but of course without the deleting / creating of the public
    # main dir!
