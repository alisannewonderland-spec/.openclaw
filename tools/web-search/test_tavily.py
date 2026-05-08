import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise RuntimeError("Missing TAVILY_API_KEY in .env")

client = TavilyClient(api_key=api_key)

response = client.search(
    query="10101 W Sunset Blvd APN 4358005024 owner architect builder permit",
    max_results=5,
    search_depth="basic"
)

for i, result in enumerate(response.get("results", []), start=1):
    print(f"\n{i}. {result.get('title')}")
    print(result.get("url"))
    print(result.get("content"))
