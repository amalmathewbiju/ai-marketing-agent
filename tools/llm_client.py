# A thin wrapper that calls an LLM. By default uses OpenAI completion (text-davinci / gpt-4) when env OPENAI_API_KEY is set.
# Replace or extend this file to use other providers or the agent framework you prefer.

import os
import openai
from dotenv import load_dotenv
load_dotenv()

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_KEY:
    openai.api_key = OPENAI_KEY

class LLMClient:
    def __init__(self):
        self.model = os.getenv("OPENAI_MODEL", "gpt-4")

    def call(self, prompt: str, max_tokens=512, temperature=0.2):
        if OPENAI_KEY:
            resp = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role":"user","content":prompt}],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            return resp.choices[0].message.content.strip()
        else:
            # Fallback: simple echo / deterministic stub for offline demo
            return "[LLM STUB] " + (prompt[:100].replace('\n',' '))
