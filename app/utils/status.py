status_store = {}

def set_status(filename, status):
    status_store[filename] = status

def get_status():
    return status_store
