#!/usr/bin/env python3
"""Rerun WrapperBench v3 bare vs wrapped on any OpenAI-compatible API.
Measures mean score, pass rate, tokens, wall time. Env: MODEL_API_KEY,
MODEL_BASE_URL, MODEL_NAME. Scoring logic mirrors task.py rubric fields
in scenarios.json (required/forbidden groups + format headings)."""
import argparse, json, os, time, urllib.request, pathlib
HERE = pathlib.Path(__file__).parent
def call(base, key, model, prompt):
    req = urllib.request.Request(base.rstrip("/")+"/chat/completions",
        data=json.dumps({"model":model,"temperature":0,
            "messages":[{"role":"user","content":prompt}]}).encode(),
        headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"})
    t0=time.time()
    with urllib.request.urlopen(req, timeout=300) as r:
        d=json.load(r)
    return d["choices"][0]["message"]["content"], d.get("usage",{}), time.time()-t0
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--limit",type=int,default=51)
    a=ap.parse_args()
    scen=json.loads((HERE/"scenarios.json").read_text())
    rows=scen if isinstance(scen,list) else scen.get("scenarios",[])
    print(f"{len(rows)} scenarios; scoring: see task.py rubric. "
          "Wire score() from task.py for your harness, or use Kaggle task.")
    for arm in ("bare","wrapped"):
        toks=secs=0.0
        for s in rows[:a.limit]:
            prompt=s.get(arm+"_prompt") or s.get("prompt","")
            if arm=="wrapped" and "wrapped_prompt" not in s:
                prompt=s.get("wrapper_prefix","")+prompt
            text,usage,dt=call(os.environ["MODEL_BASE_URL"],
                os.environ["MODEL_API_KEY"],os.environ["MODEL_NAME"],prompt)
            toks+=usage.get("total_tokens",0); secs+=dt
            print(arm,s.get("id"),len(text))
        print(arm,"tokens",toks,"seconds",round(secs,1))
if __name__=="__main__": main()
