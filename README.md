# AI Multi-Agent Marketing Automation System

See the included files. To run locally, split the sections in this file into separate files as named.

Requirements:
- Python 3.10+
- Install: `pip install -r requirements.txt`

Run:
- `python main.py` (this runs a simulated workflow producing outputs in ./output)

Notes:
- You must provide an LLM implementation for `tools/llm_client.py` or set environment variables for your provider.
- Google Search and metrics calls are simulated for Kaggle/demo purposes. Replace with real APIs for production.
