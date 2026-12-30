"""Run pinned model on public synthetic one-turn fixtures, not on private user text."""
import hashlib,json,pathlib,re,subprocess,time,sys
ROOT=pathlib.Path(__file__).resolve().parent
MODELS={
 "Q4_K_M":("Superintelligence-1-Q4_K_M.gguf","27dda5fd5c33a48975f37e8c9f767d706c5dbfe7fce4405491afe414f7da0bc2"),
 "Q8_0":("Superintelligence-1-Q8_0.gguf","9d826d3e620ebff1f0a158f1ba787153ff40a552f8b5ff2a5f4c1ea3acd310b8"),
 "F16":("Superintelligence-1-F16.gguf","4bba4a78d2a5f2b76885d59e2ec03f0112ff4e4163e7ab0b3fe292a4584a41b1")}
FIXTURES=[
 ("intent01","Classify the request as QUESTION, ORDER, WANT, or NOTE. Answer with one label only. Request: What is a capacitor?","QUESTION"),
 ("intent02","Classify the request as QUESTION, ORDER, WANT, or NOTE. Answer with one label only. Request: Close the window.","ORDER"),
 ("intent03","Classify the request as QUESTION, ORDER, WANT, or NOTE. Answer with one label only. Request: I would like an apple.","WANT"),
 ("intent04","Classify the request as QUESTION, ORDER, WANT, or NOTE. Answer with one label only. Request: Note that the blue box is empty.","NOTE"),
 ("intent05","Classify the request as QUESTION, ORDER, WANT, or NOTE. Answer with one label only. Request: where put charger?","QUESTION"),
 ("math01","Answer with just the number: what is 7 plus 9?","16"),
 ("math02","Answer with just the number: 8 times 6?","48"),
 ("math03","Answer with just the number: what is 93 minus 27?","66"),
 ("math04","Answer with just the number: A box contains 12 pencils. I add 7 and remove 4. How many are there?","15"),
 ("extract01","Return only the color word in this sentence: The green apple is on the table.","green"),
 ("extract02","Return only the animal word in this sentence: A cat sleeps on the chair.","cat"),
]
def run(q,prompt,effort="none",limit=64):
 name,digest=MODELS[q];path=ROOT/"assets"/name
 if not path.is_file():raise FileNotFoundError(path)
 before=time.monotonic()
 cmd=[str(ROOT/"sandbox.sh"),"/work/build/edge-runner","/work/assets/"+name,effort,str(limit)]
 proc=subprocess.run(cmd,input=prompt,text=True,capture_output=True,timeout=30)
 m=re.search(r"METRICS prompt_tokens=(\d+) generated_tokens=(\d+) init_prefill_ms=(\d+) decode_ms=(\d+) stopped=(\w+)",proc.stderr)
 return {"returncode":proc.returncode,"answer":proc.stdout.strip(),"metrics":dict(zip(("prompt_tokens","generated_tokens","init_prefill_ms","decode_ms","stopped"),m.groups())) if m else None,"elapsed_ms":round((time.monotonic()-before)*1000),"diagnostic":proc.stderr[-1500:] if not m else None}
def main():
 rows=[]
 for q,(name,digest) in MODELS.items():
  path=ROOT/"assets"/name
  if not path.exists(): print(q,"not acquired",flush=True);continue
  with path.open("rb") as f: assert hashlib.file_digest(f,"sha256").hexdigest()==digest
  for id,prompt,expected in FIXTURES:
   r=run(q,prompt)
   r.update(quant=q,id=id,prompt=prompt,expected=expected,exact=r["returncode"]==0 and r["answer"].casefold()==expected.casefold())
   rows.append(r)
   print(q,id,"PASS" if r["exact"] else "MISS",repr(r["answer"][:100]),r["elapsed_ms"],flush=True)
 result={"fixtures":len(FIXTURES),"scope":"synthetic single-turn public only; not independent benchmark or physical host proof","rows":rows}
 out=ROOT/"receipts"/"qualification.json"
 if out.exists():raise FileExistsError(out)
 out.write_text(json.dumps(result,indent=2)+"\n")
if __name__=="__main__":main()
