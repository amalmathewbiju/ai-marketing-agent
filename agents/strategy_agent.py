# StrategyAgent: synthesizes everything into a weekly plan.

from tools.llm_client import LLMClient
import logging

class StrategyAgent:
    def __init__(self, llm: LLMClient):
        self.llm = llm

    def create_strategy(self, research: dict, content: dict, analytics: dict) -> dict:
        logging.info("StrategyAgent: creating strategy")
        prompt = (
            "Create a 1-week marketing strategy for the brand. Use research summaries, the campaign content, and analytics. "
            f"Research: {research['findings']}. Content summary: social_posts={len(content['social_posts'])}, ads={len(content['ads'])}. Analytics: {analytics}"
        )
        strategy_text = self.llm.call(prompt, max_tokens=400)
        return {"strategy": strategy_text}
