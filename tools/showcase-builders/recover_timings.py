"""Map a local transcript of recovered provider audio onto the approved script words, then snap
post-pause word starts to measured silence ends. Usage: python3 recover_timings.py PROJECT_DIR"""
import json,re,difflib,subprocess,sys,os
P=sys.argv[1]; G=os.path.join(P,'assets/audio/generated')
FF=os.path.join(os.path.dirname(__file__),'../../node_modules/ffmpeg-static/ffmpeg')
T=json.load(open(os.path.join(G,'transcript.json'))); Wt=T if isinstance(T,list) else T['words']
norm=lambda s:re.sub(r"[^a-z0-9']","",s.lower())
H=[w for w in Wt if norm(w['text'])]
toks=open(os.path.join(P,'narration.txt')).read().split()
sm=difflib.SequenceMatcher(a=[norm(t) for t in toks],b=[norm(w['text']) for w in H],autojunk=False)
out=[None]*len(toks)
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op=='equal' or (a2-a1)==(b2-b1):
        for k in range(a2-a1): out[a1+k]=[H[b1+k]['start'],H[b1+k]['end']]
    else:
        s,e=H[b1]['start'],H[b2-1]['end'];L=[len(norm(toks[a])) for a in range(a1,a2)];t=s
        for k,a in enumerate(range(a1,a2)):
            d=(e-s)*L[k]/sum(L);out[a]=[t,t+d];t+=d
W=[{"word":w,"start":round(s,3),"end":round(e,3)} for w,(s,e) in zip(toks,out)]
log=subprocess.run([FF,'-hide_banner','-i',os.path.join(G,'narration-provider-original.mp3'),'-af','silencedetect=n=-40dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',log)];en=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',log)]
moved=[]
for s0,s1 in zip(st,en):
    # first word that begins at/after the silence start (the word before it began earlier and carries the pause)
    mid=(s0+s1)/2;cand=[k for k in range(1,len(W)) if s0-0.15<=W[k]['start']<=s1+0.25]
    if not cand: continue
    i=min(cand,key=lambda k:abs(W[k]['start']-mid))
    new=round(s1-0.02,3)
    if i+1<len(W): new=min(new,round(W[i+1]['start']-0.08,3))
    if abs(new-W[i]['start'])<0.04: continue
    moved.append((W[i]['word'],W[i]['start'],new));W[i]['start']=new
    W[i-1]['end']=min(W[i-1]['end'],round(s0,3)) if W[i-1]['end']>s0 else W[i-1]['end']
    W[i]['end']=max(W[i]['end'],round(new+0.1,3))
for k in range(1,len(W)):
    assert W[k]['start']>W[k-1]['start'],(k,W[k-1],W[k])
json.dump({"source":"local_transcription_parakeet_of_recovered_provider_audio",
 "note":"Provider audio recovered from account history (history returns no alignment). Timings from the pack's local transcription (parakeet-tdt-0.6b-v3) mapped onto the approved script words; word starts after pauses snapped to measured silence ends (ffmpeg silencedetect -40 dB / 0.12 s), since the transcriber places them ~0.2 s early. Cue on word starts.",
 "words":W},open(os.path.join(G,'word-timings.json'),'w'),indent=1)
for m in moved: print(m)
