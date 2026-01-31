documents = []

def add_document(name):
    documents.append(name)

def get_documents():
    return documents

def clear_documents():
    documents.clear()
def remove_document(name):
    if name in documents:
        documents.remove(name)