import os

from crawlora_therealreal import TheRealRealClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TheRealRealClient(api_key=api_key) as client:
    categories = client.categories()
    print('categories', categories)
    search = client.search(query='gucci bag')
    print('search', search)
