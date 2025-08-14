import os
import aiohttp
import json
from typing import List, Dict, AsyncGenerator

class ChatModel:
    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.api_base = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com/v1")
        
    async def generate_response_stream(self, message: str) -> AsyncGenerator[str, None]:
        """
        Generate a streaming response using the DeepSeek API.
        """
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{self.api_base}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "messages": [{"role": "user", "content": message}],
                    "model": "deepseek-chat",
                    "temperature": 0.7,
                    "max_tokens": 1000,
                    "stream": True
                }
            ) as response:
                if response.status == 200:
                    buffer = ""
                    async for line in response.content:
                        if line:
                            try:
                                line = line.decode('utf-8').strip()
                                if line.startswith('data: '):
                                    line = line[6:]  # Remove 'data: ' prefix
                                if line == '[DONE]':
                                    if buffer:  # Yield any remaining buffered content
                                        yield buffer
                                    break
                                if line:
                                    try:
                                        data = json.loads(line)
                                        if len(data['choices']) > 0:
                                            delta = data['choices'][0].get('delta', {})
                                            if 'content' in delta:
                                                content = delta['content']
                                                buffer += content
                                                # If we have a complete word or punctuation, yield the buffer
                                                if content.endswith((' ', '.', '!', '?', '\n', '}', ']', ')')):
                                                    yield buffer
                                                    buffer = ""
                                    except json.JSONDecodeError:
                                        continue
                            except Exception as e:
                                print(f"Error processing line: {e}")
                                continue
                else:
                    yield f"Error: Unable to generate response. Status code: {response.status}"
