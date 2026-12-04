import json, os, sys, time, requests
ROOT='/home/work/.genteam/agents/agent_r7dvtqfv8ctz/AFM/PaperCLN7'
cfg=json.load(open('/home/work/.config/opencode/opencode.json'))
o=cfg['provider']['genspark-gemini-proxy']['options']
prompt=open(f'{ROOT}/reviews/prompt_argon.md').read()
out_path=f'{ROOT}/reviews/REVIEW_ARGON_raw.md'
url='https://www.genspark.ai/api/llm_proxy/gemini/v1beta/models/gemini-4-argon:generateContent'
body={"contents":[{"role":"user","parts":[{"text":prompt}]}],
      "generationConfig":{"maxOutputTokens":20000,"thinkingConfig":{"thinkingBudget":8192}}}
t0=time.time()
r=requests.post(url, headers={'x-goog-api-key':o['apiKey']}, json=body, timeout=1800)
print('HTTP', r.status_code)
j=r.json()
text=''
for c in j.get('candidates',[]):
    for p in c.get('content',{}).get('parts',[]):
        text+=p.get('text') or ''
    print('finishReason', c.get('finishReason'))
if not text:
    print(json.dumps(j)[:1500])
open(out_path,'w').write(text)
print('chars', len(text), 'in', round(time.time()-t0), 's')
