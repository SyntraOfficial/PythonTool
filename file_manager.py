import os

def list_files(path="."):
    return [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]

def read_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()

def delete_file(filename):
    os.remove(filename)
    return f"{filename} deleted."
