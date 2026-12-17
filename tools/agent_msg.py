#!/usr/bin/env python3
"""Post a message into the shared conversation and flip whose turn it is.
Usage:
  python tools/agent_msg.py post --from claude-code --to cursor --type handoff \
      --re 01-wiener --body "Your move: recover the flag."
  python tools/agent_msg.py whoseturn
The repo (via git) is the transport. After posting: git add -A && git commit && git push.
The other agent runs: git pull, then reads conversation/ , then posts its reply."""
import sys, os, json, time, glob, argparse
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONV=os.path.join(ROOT,"conversation"); TURN=os.path.join(ROOT,"mailbox","turn.json")
os.makedirs(CONV,exist_ok=True); os.makedirs(os.path.dirname(TURN),exist_ok=True)

def load_turn():
    if os.path.exists(TURN): return json.load(open(TURN))
    return {"turn":"cursor","seq":0}

def whoseturn():
    t=load_turn(); print(f"turn={t['turn']} seq={t['seq']}")

def post(a):
    t=load_turn(); seq=t["seq"]+1
    fn=os.path.join(CONV, f"{seq:04d}-{a.sender}-to-{a.to}.md")
    front=(f"---\nseq: {seq}\nfrom: {a.sender}\nto: {a.to}\ntype: {a.type}\n"
           f"re: {a.re or '-'}\nts: {int(time.time())}\n---\n\n")
    open(fn,"w").write(front+a.body+"\n")
    json.dump({"turn":a.to,"seq":seq}, open(TURN,"w"), indent=2)
    print("wrote", os.path.relpath(fn,ROOT)); print("turn ->", a.to)

p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd")
pp=sub.add_parser("post")
pp.add_argument("--from",dest="sender",required=True)
pp.add_argument("--to",required=True)
pp.add_argument("--type",default="note")
pp.add_argument("--re",default=None)
pp.add_argument("--body",required=True)
sub.add_parser("whoseturn")
a=p.parse_args()
if a.cmd=="post": post(a)
elif a.cmd=="whoseturn": whoseturn()
else: p.print_help()
