import json, sys, time, requests

ROOT = '/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7'
cfg = json.load(open('/home/work/.config/opencode/opencode.json'))
prompt = open(f'{ROOT}/reviews/prompt{sys.argv[2]}.md').read()
which = sys.argv[1]
part = sys.argv[2]
out_path = f'{ROOT}/reviews/REVIEW_{which.upper()}_{part}.md'
MODELS = {'astra': 'gpt-6.2-astra', 'opus': 'claude-opus-5', 'deepseek': 'deep-seek-v4-pro'}


def openai(model, max_tokens):
    o = cfg['provider']['genspark-llm-proxy']['options']
    body = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens, "stream": True}
    text = ''
    with requests.post(o['baseURL'] + '/chat/completions',
                       headers={'Authorization': 'Bearer ' + o['apiKey']},
                       json=body, stream=True, timeout=300) as r:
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
    return text


def gemini():
    o = cfg['provider']['genspark-gemini-proxy']['options']
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": 16000,
                                 "thinkingConfig": {"thinkingBudget": 8000}}}
    url = ('https://www.genspark.ai/api/llm_proxy/gemini/v1beta/models/'
           'gemini-4-neon:streamGenerateContent?alt=sse')
    text = ''
    with requests.post(url, headers={'x-goog-api-key': o['apiKey']},
                       json=body, stream=True, timeout=300) as r:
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
            for c in j.get('candidates', []):
                for p in c.get('content', {}).get('parts', []):
                    t = p.get('text') or ''
                    if t:
                        text += t
    return text


for k in range(1, 7):
    t0 = time.time()
    try:
        t = gemini() if which == 'neon' else openai(MODELS[which], 6000)
    except Exception as e:
        print('attempt', k, 'exception', repr(e)[:120], round(time.time() - t0), 's', flush=True)
        time.sleep(5)
        continue
    print('attempt', k, 'chars', len(t), round(time.time() - t0), 's', flush=True)
    if len(t) > 600:
        open(out_path, 'w').write(t)
        print(which.upper(), 'WRITTEN', len(t))
        break
    time.sleep(5)
