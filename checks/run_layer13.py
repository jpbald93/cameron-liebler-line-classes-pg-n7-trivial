import json, requests, time
cfg = json.load(open('/home/work/.config/opencode/opencode.json'))
o = cfg['provider']['genspark-llm-proxy']['options']
prompt = open('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7/checks/layer13_prompt.md').read()
for model in ('deep-seek-v4-pro', 'kimi-k3'):
    body = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 3000, "stream": True}
    text = ''
    try:
        with requests.post(o['baseURL'] + '/chat/completions',
                           headers={'Authorization': 'Bearer ' + o['apiKey']},
                           json=body, stream=True, timeout=400) as r:
            for line in r.iter_lines(decode_unicode=True):
                if not line or not line.startswith('data:'):
                    continue
                d = line[5:].strip()
                if d == '[DONE]':
                    break
                try:
                    j = json.loads(d)
                except Exception:
                    continue
                for ch in j.get('choices', []):
                    t = (ch.get('delta') or {}).get('content') or ''
                    if t:
                        text += t
    except Exception as e:
        print(model, 'exception', repr(e)[:100])
        continue
    print(model, len(text), 'chars')
    if len(text) > 200:
        open('/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7/checks/LAYER13_RAW.md', 'w').write(text)
        break
