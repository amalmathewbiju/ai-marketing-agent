# A simulated Google Search tool. Replace with SerpAPI or Google Custom Search in production.
from typing import List

class GoogleSearchTool:
    def __init__(self, serpapi_key: str = None):
        self.key = serpapi_key

    def search(self, query: str, num_results: int = 5):
        # For demo, return fake results. Replace with real requests to SerpAPI or Google CSE.
        results = []
        for i in range(num_results):
            results.append({
                "title": f"{query} - competitor article {i+1}",
                "url": f"https://example.com/{query.replace(' ','-')}/{i+1}",
                "snippet": f"A short snippet about {query} from competitor {i+1}.",
            })
        return results
