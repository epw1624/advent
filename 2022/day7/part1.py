import re

directories = set()

class Directory:
    name = "/"
    parent = None
    files = set()
    total_file_size = 0
    children_dirs = []

with open("input.txt") as file:
    lines = [line.rstrip() for line in file]

    home_dir = Directory()
    pwd = home_dir

    for line in lines:
        if re.search("^\$ cd ..$", line): # regex kinda unnecessary here
            pwd = pwd.parent
        elif re.search("^\$ cd [a-z]+$", line):
            child_dir_name = line.split()[-1]
            
            if child_dir_name not in pwd.children_names:
                child_dir = Directory()
                child_dir.parent = pwd
                directories.append(child_dir)

        elif re.search("^(?!\$)", line):
            filename = line.split()[1]
            if filename not in pwd.files:
                pwd.children.add(line.split[1])
                pwd.total_file_size += int(line.split()[0])
                