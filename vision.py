
import base64
from llm import chat_llm

def image_to_description(image_path):
    with open(image_path, "rb") as f:
        img_bytes = base64.b64encode(f.read()).decode()

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Describe the product briefly."},
                {
                    "type": "image",
                    "image_url": f"data:image/jpeg;base64,{img_bytes}"
                }
            ]
        }
    ]

    return chat_llm(messages, model="gpt-4o-mini")

