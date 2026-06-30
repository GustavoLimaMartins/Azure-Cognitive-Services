import os
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex, SimpleField, ComplexField, SearchableField, SearchFieldDataType
from dotenv import load_dotenv

load_dotenv()

search_service_name = os.getenv("search_service_name")
search_api_key = os.getenv("search_api_key")
search_index_name = os.getenv("search_index_name")

class SearchService:
    def __init__(self):
        # Create a SearchIndexClient
        endpoint = f"https://{search_service_name}.search.windows.net"
        credential = AzureKeyCredential(search_api_key)
        self.index_client = SearchIndexClient(endpoint=endpoint, credential=credential)
        self.search_client = SearchClient(endpoint=endpoint, index_name=search_index_name, credential=credential)

def erase_search_index(search_index_name : str = search_index_name):
    search = SearchService()
    try:
        search.index_client.delete_index(search_index_name)
        print(f"Index '{search_index_name}' deleted successfully.")
    except Exception as e:
        if "ResourceNotFound" in str(e):
            print(f"Index '{search_index_name}' does not exist.")
        else:
            print(f"Error occurred while deleting index: {e}")

def create_search_index():
    search = SearchService()

    # Define the index schema
    fields = [
        SimpleField(name="id", type=SearchFieldDataType.String, key=True),
        SearchableField(name="name", type=SearchFieldDataType.String, searchable=True),
        SearchableField(name="description", type=SearchFieldDataType.String, searchable=True),
        ComplexField(name="metadata", fields=[
            SimpleField(name="price", type=SearchFieldDataType.Double, filterable=True),
            SimpleField(name="category", type=SearchFieldDataType.String, filterable=True)
        ])
    ]

    try:
        index = SearchIndex(name=search_index_name, fields=fields)

        # Create the index
        search.index_client.create_index(index)
        print(f"Index '{search_index_name}' created successfully.")
    except Exception as e:
        if "ResourceNameAlreadyInUse" in str(e):
            print(f"Index '{search_index_name}' already exists.")
        else: 
            print(f"Error occurred while creating index: {e}")

def upload_documents(documents : dict = None):
    if documents is None:
        documents = [
            {
                "id": "1",
                "name": "Product 1",
                "description": "This is the description for Product 1.",
                "metadata": {
                    "price": "19.99",
                    "category": "Electronics"
                }
            },
            {
                "id": "2",
                "name": "Product 2",
                "description": "This is the description for Product 2.",
                "metadata": {
                    "price": "29.99",
                    "category": "Books"
                }
            }
        ]
    
    search = SearchService()
    result = search.search_client.upload_documents(documents)
    print(f"Uploaded {len(result)} documents to the index.")

def search_documents_with_query(query: str = 'Product'):
    search = SearchService()
    results = search.search_client.search(query)

    print(f"Search results for query '{query}':")
    for result in results:
        print(f"ID: {result['id']}, Name: {result['name']}, Description: {result['description']}, Price: {result['metadata']['price']}, Category: {result['metadata']['category']}")

def search_documents_with_filter(term: str = '*', filter_expression: str = "metadata/category eq 'Electronics'"):
    search = SearchService()
    results = search.search_client.search(term, filter=filter_expression)

    print(f"Search results for filter '{filter_expression}' and term '{term}':")
    for result in results:
        print(f"ID: {result['id']}, Name: {result['name']}, Description: {result['description']}, Price: {result['metadata']['price']}, Category: {result['metadata']['category']}")

    

if __name__ == "__main__":
    if False:
        erase_search_index()
    create_search_index()
    upload_documents()
    search_documents_with_query("Product 1")
    search_documents_with_filter()
