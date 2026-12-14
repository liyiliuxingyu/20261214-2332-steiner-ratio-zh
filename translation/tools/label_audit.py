#!/usr/bin/env python3
import os,re,sys,collections

def strip_comments(s):
    out=[]
    for line in s.split('\n'):
        cut=len(line); i=0
        while i<len(line):
            if line[i]=='\\': i+=2; continue
            if line[i]=='%': cut=i; break
            i+=1
        out.append(line[:cut])
    return '\n'.join(out)

def collect(files):
    labels=[]; refs=[]; cites=[]; bibitems=[]
    for f in files:
        s=strip_comments(open(f,encoding='utf-8',errors='ignore').read())
        labels += re.findall(r'\\label\{([^}]+)\}',s)
        refs += re.findall(r'\\(?:ref|eqref|cref|Cref|autoref|pageref|nameref)\{([^}]+)\}',s)
        cites += re.findall(r'\\cite[pt]?\{([^}]+)\}',s)
        bibitems += re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',s)
    return labels,refs,cites,bibitems

def main():
    files=[]
    for root,dirs,fs in os.walk('parts'):
        for f in sorted(fs):
            if f.endswith('.tex'): files.append(os.path.join(root,f))
    labels,refs,cites,bibitems=collect(files)
    ld=[k for k,v in collections.Counter(labels).items() if v>1]
    bd=[k for k,v in collections.Counter(bibitems).items() if v>1]
    missing_refs=sorted(set(r for ref in refs for r in [x.strip() for x in ref.split(',')])-set(labels))
    missing_cites=sorted(set(c for cite in cites for c in [x.strip() for x in cite.split(',')])-set(bibitems))
    unused_labels=sorted(set(labels)-set(r for ref in refs for r in [x.strip() for x in ref.split(',')]))
    print(f'files={len(files)} labels={len(labels)} refs={len(refs)} cites={len(cites)} bibitems={len(bibitems)}')
    print('duplicate labels:',ld)
    print('duplicate bibitems:',bd)
    print('undefined refs:',missing_refs)
    print('undefined cites:',missing_cites)
    print('unused labels:',unused_labels[:50], ('...' if len(unused_labels)>50 else ''))
    return 1 if (ld or bd or missing_refs or missing_cites) else 0

if __name__=='__main__':
    sys.exit(main())
