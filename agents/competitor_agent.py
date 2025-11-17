# CompetitorResearchAgent: uses GoogleSearchTool and LLM to summarize competitor signals.

from tools.google_search_tool import GoogleSearchTool
from tools.llm_client import LLMClient
from tools.brand_memory_tool import BrandMemory
from typing import List, Dict
import logging

class CompetitorAgent:
    def __init__(self, llm: LLMClient, memory: BrandMemory):
        self.search = GoogleSearchTool()
        self.llm = llm
        self.memory = memory

    def run(self, urls: List[str] = None, keywords: List[str] = None) -> Dict:
        # If urls provided, fetch and summarize. If not, run keyword searches.
        logging.info("CompetitorAgent: starting research")
        findings = []
        keywords = keywords or ["productivity app", "task management"]
        for kw in keywords:
            results = self.search.search(kw, num_results=5)
            # Summarize snippets via LLM
            prompt = f"Summarize common themes from these snippets: {results[:5]}\nProvide top 5 insights and top keywords."
            summary = self.llm.call(prompt)
            findings.append({"keyword": kw, "results": results, "summary": summary})
        # Save condensed summary to memory
        self.memory.set("last_research", findings)
        return {"findings": findings}
