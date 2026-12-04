import os
import json, sys, requests, time

ROOT = '/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7'
cfg = json.load(open('/home/work/.config/opencode/opencode.json'))

model = sys.argv[1]
prompt_file = sys.argv[2]
out_path = sys.argv[3]
max_tokens = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
prompt = open(prompt_file).read()
t0 = time.time()

if model == 'gemini-4-neon':
    o = cfg['provider']['genspark-gemini-proxy']['options']
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": max_tokens}}
    url = ('https://www.genspark.ai/api/llm_proxy/gemini/v1beta/models/'
           'gemini-4-neon:generateContent')
    r = requests.post(url, headers={'x-goog-api-key': o['apiKey']}, json=body, timeout=600)
    j = r.json()
    text = ''
    for c in j.get('candidates', []):
        for p in c.get('content', {}).get('parts', []):
            text += p.get('text') or ''
else:
    o = cfg['provider']['genspark-llm-proxy']['options']
    body = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens, "stream": False}
    r = requests.post(o['baseURL'] + '/chat/completions',
                      headers={'Authorization': 'Bearer ' + o['apiKey']}, json=body, timeout=600)
    j = r.json()
    text = j['choices'][0]['message']['content'] if 'choices' in j else ''

open(out_path, 'w').write(text)
print(model, os.path.basename(out_path), len(text), 'chars', round(time.time() - t0), 's')
