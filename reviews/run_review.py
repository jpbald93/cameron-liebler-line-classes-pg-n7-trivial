import json, sys, time, requests, os

ROOT = '/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7'
cfg = json.load(open('/home/work/.config/opencode/opencode.json'))
prompt = open(f'{ROOT}/reviews/prompt.md').read()
which = sys.argv[1]
out_path = f'{ROOT}/reviews/REVIEW_{which.upper()}_raw.md'
out = open(out_path, 'w')
t0 = time.time()

OPENAI = {
    'astra': ('genspark-llm-proxy', 'gpt-6.2-astra', 40000),
    'opus': ('genspark-llm-proxy', 'claude-opus-5', 40000),
}


def openai_style(provider, model, max_tokens):
    o = cfg['provider'][provider]['options']
    body = {"model": model, "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens, "stream": True}
    with requests.post(o['baseURL'] + '/chat/completions',
                       headers={'Authorization': 'Bearer ' + o['apiKey']},
                       json=body, stream=True, timeout=3600) as r:
        r.raise_for_status()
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
                t = ch.get('delta', {}).get('content') or ''
                if t:
                    out.write(t)
                    out.flush()


def neon():
    o = cfg['provider']['genspark-gemini-proxy']['options']
    body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"maxOutputTokens": 65536,
                                 "thinkingConfig": {"thinkingBudget": 16000}}}
    url = ('https://www.genspark.ai/api/llm_proxy/gemini/v1beta/models/'
           'gemini-4-neon:streamGenerateContent?alt=sse')
    with requests.post(url, headers={'x-goog-api-key': o['apiKey']},
                       json=body, stream=True, timeout=3600) as r:
        r.raise_for_status()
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
                        out.write(t)
                        out.flush()


try:
    if which == 'neon':
        neon()
    else:
        prov, model, mt = OPENAI[which]
        openai_style(prov, model, mt)
finally:
    out.close()
    n = len(open(out_path).read())
    print(which, 'done in %.0f s, %d chars' % (time.time() - t0, n))
