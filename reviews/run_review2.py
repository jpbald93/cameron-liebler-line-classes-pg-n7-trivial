import json, sys, time, requests

ROOT = '/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7'
cfg = json.load(open('/home/work/.config/opencode/opencode.json'))
prompt = open(f'{ROOT}/reviews/prompt4.md').read()
which = sys.argv[1]
out_path = f'{ROOT}/reviews/REVIEW_{which.upper()}_raw.md'

MODELS = {'astra': 'gpt-6.2-astra', 'opus': 'claude-opus-5'}


def run_openai(model, max_tokens):
    o = cfg['provider']['genspark-llm-proxy']['options']
    body = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens, "stream": True}
    text, status = '', None
    with requests.post(o['baseURL'] + '/chat/completions',
                       headers={'Authorization': 'Bearer ' + o['apiKey']},
                       json=body, stream=True, timeout=3600) as r:
        status = r.status_code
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
            if 'error' in j:
                print('ERR', json.dumps(j)[:300], flush=True)
            for ch in j.get('choices', []):
                t = (ch.get('delta') or {}).get('content') or (ch.get('message') or {}).get('content') or ''
                if t:
                    text += t
    return text, status


def run_neon():
    o = cfg['provider']['genspark-gemini-proxy']['options']
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": 65536,
                                 "thinkingConfig": {"thinkingBudget": 16000}}}
    url = ('https://www.genspark.ai/api/llm_proxy/gemini/v1beta/models/'
           'gemini-4-neon:streamGenerateContent?alt=sse')
    text, status = '', None
    with requests.post(url, headers={'x-goog-api-key': o['apiKey']},
                       json=body, stream=True, timeout=3600) as r:
        status = r.status_code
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
    return text, status


for attempt in range(1, 4):
    t0 = time.time()
    try:
        text, status = run_neon() if which == 'neon' else run_openai(MODELS[which], 40000)
    except Exception as e:
        print('attempt', attempt, 'exception', repr(e), flush=True)
        time.sleep(20)
        continue
    print('attempt', attempt, 'status', status, 'chars', len(text), 'in %.0fs' % (time.time() - t0), flush=True)
    if len(text) > 800:
        open(out_path, 'w').write(text)
        print(which, 'written', len(text))
        break
    time.sleep(15)
