# AnalyticsAgent: consumes metrics and produces insights & recommendations.

from typing import List, Dict
from tools.llm_client import LLMClient
from tools.metrics_tool import MetricsTool
import logging

class AnalyticsAgent:
    def __init__(self, llm: LLMClient, metrics_tool: MetricsTool):
        self.llm = llm
        self.metrics_tool = metrics_tool

    def analyze(self, metrics: List[Dict]) -> Dict:
        logging.info("AnalyticsAgent: analyzing %d metric entries", len(metrics))
        # Calculate simple aggregates
        avg_ctr = sum(m['ctr'] for m in metrics) / max(1, len(metrics))
        top = sorted(metrics, key=lambda x: x['ctr'], reverse=True)[:3]
        prompt = (
            f"You are a marketing analyst. Given these metrics: {metrics}, provide a concise analysis with 5 action items to improve CTR and engagement."
        )
        analysis = self.llm.call(prompt, max_tokens=300)
        return {"avg_ctr": avg_ctr, "top_items": top, "analysis": analysis}
