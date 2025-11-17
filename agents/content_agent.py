# ContentAgent: generates social posts, blog outlines, emails, and ad copy using an LLM.

from tools.llm_client import LLMClient
from tools.brand_memory_tool import BrandMemory
import uuid
import logging

class ContentAgent:
    def __init__(self, llm: LLMClient, memory: BrandMemory):
        self.llm = llm
        self.memory = memory

    def generate_campaign_content(self, research: dict, campaign_info: dict) -> dict:
        brand = campaign_info.get("brand", "MyBrand")
        tone = campaign_info.get("tone", "professional")
        logging.info("ContentAgent: creating content for brand %s", brand)
        social_posts = []
        for i in range(5):
            prompt = (
                f"Create a short social media post (1-2 sentences) for {brand} in a {tone} tone. "
                f"Use insights: {research['findings'][i%len(research['findings'])]['summary']}"
            )
            text = self.llm.call(prompt, max_tokens=200)
            social_posts.append({"id": str(uuid.uuid4()), "type": "social", "text": text})

        blog_ideas_prompt = (
            f"Based on the research summaries, suggest 3 blog post titles and short outlines for {brand}."
            f"Research: {[f['summary'] for f in research['findings']]}"
        )
        blog_outlines = self.llm.call(blog_ideas_prompt, max_tokens=400)

        email_prompt = f"Write a short email campaign subject + body for {brand} promoting a new feature. Tone: {tone}."
        email = self.llm.call(email_prompt, max_tokens=300)

        ads = []
        for i in range(2):
            ad_prompt = f"Write an ad headline and description for {brand} targeting users interested in productivity tools."
            ad_text = self.llm.call(ad_prompt, max_tokens=150)
            ads.append({"id": str(uuid.uuid4()), "type": "ad", "text": ad_text})

        campaign = {
            "brand": brand,
            "tone": tone,
            "social_posts": social_posts,
            "blog_outlines": blog_outlines,
            "email": email,
            "ads": ads,
        }

        # Store content summary to memory for continuity
        self.memory.set("last_campaign_content", {"brand": brand, "social_count": len(social_posts)})
        return campaign
