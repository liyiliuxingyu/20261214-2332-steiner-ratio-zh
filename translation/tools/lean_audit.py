#!/usr/bin/env python3
import os,re,collections,sys

def strip_comments(s):
    out=[]; i=0; depth=0; instr=False
    while i<len(s):
        if instr:
            if s[i]=='\\': i+=2; continue
            if s[i]=='"': instr=False
            i+=1; continue
        if s.startswith('/-',i): depth+=1; i+=2; continue
        if depth>0:
            if s.startswith('/-',i): depth+=1; i+=2; continue
            if s.startswith('-/',i): depth-=1; i+=2; continue
            i+=1; continue
        if s.startswith('--',i):
            j=s.find('\n',i)
            if j==-1: break
            i=j; continue
        if s[i]=='"': instr=True; i+=1; continue
        out.append(s[i]); i+=1
    return ''.join(out)

def main():
    root=sys.argv[1] if len(sys.argv)>1 else 'src/repo/steiner-ratio-bound'
    groups=[('lean/S43',),('lean/S43Core',),('lean/S43Data',),('lean/S43Pilot',),('lean',),('lean_kernel',)]
    for (grp,) in groups:
        if not os.path.isdir(os.path.join(root,grp)): continue
        skip = grp=='lean'
        files=[]; lines=0; cnt=collections.Counter()
        for dp,dn,fn in os.walk(os.path.join(root,grp)):
            for f in fn:
                if not f.endswith('.lean'): continue
                path=os.path.join(dp,f)
                if skip and any(path.startswith(os.path.join(root,p)+os.sep) for p in ['lean/S43','lean/S43Core','lean/S43Data','lean/S43Pilot']):
                    continue
                files.append(path)
                raw=open(path,encoding='utf-8',errors='ignore').read(); lines+=raw.count('\n')
                s=strip_comments(raw)
                for tok in ['sorry','admit','axiom','native_decide','implemented_by','extern','unsafe','opaque','partial']:
                    cnt[tok]+=len(re.findall(r'\b'+tok+r'\b',s))
        print(f'{grp:14s} files={len(files):4d} lines={lines:6d} sorry={cnt["sorry"]} admit={cnt["admit"]} axiom={cnt["axiom"]} native_decide={cnt["native_decide"]} partial={cnt["partial"]}')

if __name__=='__main__':
    main()
