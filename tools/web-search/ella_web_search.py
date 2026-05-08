#!/usr/bin/env python3
import os
import sys
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")
if not api_key:
    print("ERROR: Missing TAVILY_API_KEY in .env", file=sys.stderr)
    sys.exit(1)

query = " ".join(sys.argv[1:]).strip()
if not query:
    print("Usage: ella_web_search.py <search query>", file=sys.stderr)
    sys.exit(1)

client = TavilyClient(api_key=api_key)

response = client.search(
    query=query,
    max_results=5,
    search_depth="basic",
    include_answer=True
)

answer = response.get("answer")
if answer:
    print("ANSWER:")
    print(answer)
    print("\nSOURCES:")

for i, result in enumerate(response.get("results", []), start=1):
    print(f"\n{i}. {result.get('title')}")
    print(result.get("url"))
    print(result.get("content"))
