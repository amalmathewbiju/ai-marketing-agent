# Simulates campaign metrics for produced content.
import random
from typing import Dict, List

class MetricsTool:
    def simulate_metrics_for_content(self, content: Dict):
        # For each content item produce random CTR, impressions, clicks, likes
        metrics = []
        for item in content.get("social_posts", []) + content.get("ads", []):
            ctr = round(random.uniform(0.5, 5.0), 2)
            impressions = random.randint(1000, 20000)
            clicks = int(impressions * (ctr/100))
            likes = int(clicks * random.uniform(0.1, 0.6))
            metrics.append({
                "id": item.get("id"),
                "type": item.get("type"),
                "ctr": ctr,
                "impressions": impressions,
                "clicks": clicks,
                "likes": likes,
            })
        return metrics
