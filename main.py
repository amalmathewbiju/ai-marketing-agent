# Entry point to run a simulated workflow. Splits into: research -> content -> analytics -> strategy.

import os
import json
from agents.competitor_agent import CompetitorAgent
from agents.content_agent import ContentAgent
from agents.analytics_agent import AnalyticsAgent
from agents.strategy_agent import StrategyAgent
from tools.brand_memory_tool import BrandMemory
from tools.metrics_tool import MetricsTool
from tools.llm_client import LLMClient
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO)
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

# Load or initialize memory
memory = BrandMemory(path="memory/memory_bank.json")
llm = LLMClient()
metrics_tool = MetricsTool()

# Instantiate agents
competitor_agent = CompetitorAgent(llm=llm, memory=memory)
content_agent = ContentAgent(llm=llm, memory=memory)
analytics_agent = AnalyticsAgent(llm=llm, metrics_tool=metrics_tool)
strategy_agent = StrategyAgent(llm=llm)

# 1. Research (parallel simulated)
logging.info("Starting Competitor Research...")
research = competitor_agent.run(urls=None, keywords=["task management app", "productivity app"])  # None -> agent uses simulated search
with open(OUTPUT_DIR / "research.json", "w") as f:
    json.dump(research, f, indent=2)

# 2. Content generation
logging.info("Generating Content...")
content = content_agent.generate_campaign_content(research=research, campaign_info={"brand":"Acme Co","tone":"friendly"})
with open(OUTPUT_DIR / "content.json", "w") as f:
    json.dump(content, f, indent=2)

# 3. Simulated metrics injection & analytics loop
logging.info("Simulating metrics and running analytics agent...")
# Simulate posting content and getting metrics
simulated_metrics = metrics_tool.simulate_metrics_for_content(content)
with open(OUTPUT_DIR / "metrics.json", "w") as f:
    json.dump(simulated_metrics, f, indent=2)

analytics = analytics_agent.analyze(simulated_metrics)
with open(OUTPUT_DIR / "analytics.json", "w") as f:
    json.dump(analytics, f, indent=2)

# 4. Strategy generation
logging.info("Generating Strategy...")
strategy = strategy_agent.create_strategy(research, content, analytics)
with open(OUTPUT_DIR / "strategy.json", "w") as f:
    json.dump(strategy, f, indent=2)

logging.info("Workflow finished. Check the output/ directory.")

print("Done. Outputs in ./output")
