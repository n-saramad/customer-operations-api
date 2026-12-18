import os

def ask_ai(text):
    if os.getenv('AI_MODE', 'mock') != 'claude':
        return 'Mock answer: ' + text
    from anthropic import Anthropic
    client = Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])
    response = client.messages.create(
        model=os.environ['CLAUDE_MODEL'],
        max_tokens=300,
        messages=[{'role': 'user', 'content': text}]
    )
    answer = ''
    for block in response.content:
        if block.type == 'text':
            answer += block.text
    return answer
