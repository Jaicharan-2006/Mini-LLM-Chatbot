from duckduckgo_search import DDGS

with DDGS() as ddgs:
    results = list(ddgs.text(
        "Elon Musk",
        backend="lite",
        max_results=5
    ))
    print(results)