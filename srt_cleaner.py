import argparse, re, sys
CUE = re.compile(r"(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})")
def parse_srt(text):
    cues=[]
    for block in re.split(r"\n\s*\n", text.strip()):
        lines=[l.rstrip() for l in block.strip().splitlines() if l.strip()]
        if not lines: continue
        if lines[0].isdigit(): lines=lines[1:]
        if not lines: continue
        m=CUE.match(lines[0])
        if not m: continue
        body="\n".join(lines[1:]).strip()
        cues.append((m.group(1),m.group(2),body))
    return cues
def clean_cues(cues):
    out=[]
    for start,end,body in cues:
        if not body: continue
        if out and out[-1][2]==body and out[-1][1]==start:
            out[-1]=(out[-1][0],end,body); continue
        out.append((start,end,body))
    return out
def render_srt(cues):
    return "\n\n".join(f"{i}\n{s} --> {e}\n{b}" for i,(s,e,b) in enumerate(cues,1))+"\n"
def main(argv=None):
    p=argparse.ArgumentParser(description="Clean an SRT subtitle file")
    p.add_argument("input"); p.add_argument("-o","--output")
    a=p.parse_args(argv)
    text=open(a.input,encoding="utf-8-sig").read()
    result=render_srt(clean_cues(parse_srt(text)))
    if a.output: open(a.output,"w",encoding="utf-8").write(result)
    else: sys.stdout.write(result)
    return 0
if __name__=="__main__": raise SystemExit(main())
