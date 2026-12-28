# '''
# Code directly from the NVIDIA Build for this model.
# '''
# from langchain_nvidia_ai_endpoints import ChatNVIDIA

# client = ChatNVIDIA(
#   model = "qwen/qwen4-35b-a3b",
#   api_key = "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",
#   temperature = 0.5,
#   top_p = 1,
#   max_completion_tokens = 1024,
# )

# invoke_options = {
#   "chat_template_kwargs": {
#     "enable_thinking": True,
#   },
# }

# lc_messages = [
#   {
#     "role": "user",
#     "content": "Provide me an article for GenAI and machine learning.",
#   },
# ]

# for chunk in client.stream(lc_messages, **invoke_options):
#   if chunk.additional_kwargs and "reasoning_content" in chunk.additional_kwargs:
#     print(chunk.additional_kwargs["reasoning_content"], end="")
#   print(chunk.content, end="")
#   if chunk.tool_call_chunks:
#     print(chunk.tool_call_chunks)

import os
from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

load_dotenv()
api_key = os.environ["NVIDIA_API_KEY"]

candidates = [
    "nvidia/llama-3.2-nemoretriever-300m-embed-v2",
    "nvidia/llama-3.2-nv-embedqa-1b-v2",
    "nvidia/nv-embedqa-e5-v5",
    "baai/bge-m3",
    "snowflake/arctic-embed-l",
    "nvidia/nv-embed-v1",
]

for model_id in candidates:
    try:
        emb = NVIDIAEmbeddings(model=model_id, api_key=api_key)
        vec = emb.embed_query("test")
        print(f"OK: {model_id} (dim={len(vec)})")
        break
    except Exception as e:
        print(f"SKIP: {model_id} -> {e}")