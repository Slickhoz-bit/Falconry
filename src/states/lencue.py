"""Show cards in a state pack where the right answer stands out by length.
Usage: python3 lencue.py XX.json            -> stats + list of cards to fix
"""
import json,sys
p=sys.argv[1];d=json.load(open(p));cs=d['cards'];L=S=0;bad=[]
for i,c in enumerate(cs):
    la=len(c['a']);ld=[len(x) for x in c['d']]
    if la>max(ld):L+=1
    if la<min(ld):S+=1
    if la>max(ld)*1.15+5 or la>1.6*sum(ld)/3:bad.append(i)
n=len(cs)
print(f"{p}: {n} cards; right answer longest {L*100//max(1,n)}%, shortest {S*100//max(1,n)}%; {len(bad)} cards stand out")
if len(sys.argv)<3:
    for i in bad:c=cs[i];print(f"  [{i}] a({len(c['a'])}): {c['a']}\n       d: {[len(x) for x in c['d']]}")
