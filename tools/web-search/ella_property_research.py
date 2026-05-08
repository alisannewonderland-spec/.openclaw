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

subject = " ".join(sys.argv[1:]).strip()
if not subject:
    print("Usage: ella_property_research.py <address or APN>", file=sys.stderr)
    sys.exit(1)

client = TavilyClient(api_key=api_key)

queries = [
    f'{subject} owner APN assessor',
    f'{subject} LADBS permit applicant architect contractor',
    f'{subject} building permit architect builder general contractor',
    f'{subject} BuildZoom permit Scrafano Benedict Construction',
    f'{subject} Christian Burkholder 310-480-1111',
    f'site:buildzoom.com 10101 W Sunset Blvd Scrafano Benedict Construction',
    f'site:portal.assessor.lacounty.gov 4358005024',
    f'site:ladbsservices2.lacity.org 4358005024 10101 W Sunset Blvd permit',
]

seen_urls = set()
all_results = []

for q in queries:
    try:
        response = client.search(
            query=q,
            max_results=5,
            search_depth="advanced",
            include_answer=True
        )

        answer = response.get("answer")
        if answer:
            all_results.append({
                "query": q,
                "title": "Tavily answer",
                "url": "",
                "content": answer
            })

        for r in response.get("results", []):
            url = r.get("url", "")
            if url and url not in seen_urls:
                seen_urls.add(url)
                all_results.append({
                    "query": q,
                    "title": r.get("title", ""),
                    "url": url,
                    "content": r.get("content", "")
                })

    except Exception as e:
        all_results.append({
            "query": q,
            "title": "ERROR",
            "url": "",
            "content": str(e)
        })

print(f"PROPERTY / PERMIT RESEARCH FOR: {subject}")
print("=" * 80)

for i, r in enumerate(all_results, start=1):
    print(f"\n{i}. QUERY: {r['query']}")
    print(f"TITLE: {r['title']}")
    if r["url"]:
        print(f"URL: {r['url']}")
    print(f"CONTENT: {r['content']}")
