#!/usr/bin/env python3
"""译文自检：环境配对、英文残留、占位符、禁用命令。
用法: python3 tools/check.py [--allow-english] [--expect-labels N] files...
"""
import re, sys, os

BEGIN = re.compile(r'\\begin\{([a-zA-Z*]+)\}')
END = re.compile(r'\\end\{([a-zA-Z*]+)\}')

ALLOW = set("""the of and for with from this that these those is are was were be been being
in on at to by as an a or not no all any each every some such which who whom whose
Theorem Lemma Proposition Corollary Definition Remark Example Claim Fact Proof Section
Figure Table Algorithm Equation Appendix Conjecture Hypothesis
Alon Tarsi Drisko Stones Wanless Booker Hathi Mossinghoff Trudgian Bachmann
Juenemann Jünemann McBee Lean Mathlib arXiv Combinatorica Nagoya Ramanujan
SMT MST ST FST LLM CAD Du Hwang Gilbert Pollak Graham Chung Ivanov Tuzhilin
Ke Huang Shu He Gai Wang Tomar Zeng Moore Rubinstein Thomas Wu Zhong Savva Tao
Weiszfeld Johansson Arb FLINT Zenodo Hexagon CMU PKU ICML PMLR
""".split())

def strip_comments(s):
    out = []
    for line in s.split('\n'):
        i = 0; cut = len(line)
        while i < len(line):
            if line[i] == '\\':
                i += 2; continue
            if line[i] == '%':
                cut = i; break
            i += 1
        out.append(line[:cut])
    return '\n'.join(out)

def strip_verbatim(s):
    # remove lstlisting / verbatim / minted bodies (they can contain \begin{...} text)
    pat = re.compile(r'\\begin\{(lstlisting|verbatim|Verbatim|minted|comment)\}(?:\[[^\]]*\])?[\s\S]*?\\end\{\1\}')
    return pat.sub(' ', s)

def strip_math(s):
    s = re.sub(r'\\\[[\s\S]*?\\\]', ' ', s)
    s = re.sub(r'\\\([\s\S]*?\\\)', ' ', s)
    s = re.sub(r'\$\$[\s\S]*?\$\$', ' ', s)
    s = re.sub(r'\$[^$]*\$', ' ', s)
    s = re.sub(r'\\begin\{(equation|align|gather|multline|eqnarray|cases|matrix|pmatrix|bmatrix|vmatrix|array|tikzpicture|algorithmic)\*?\}[\s\S]*?\\end\{\1\*?\}', ' ', s)
    return s

def strip_cmds(s):
    s = re.sub(r'\\[a-zA-Z@]+\*?', ' ', s)
    s = s.replace('{', ' ').replace('}', ' ').replace('&', ' ').replace('\\\\', ' ')
    return s

def english_runs(text, minwords=5):
    hits = []
    for lineno, line in enumerate(text.split('\n'), 1):
        words = re.findall(r"[A-Za-z][A-Za-z'\-]*", line)
        run = []
        for w in words:
            if w in ALLOW:
                if run and len(run) < minwords:
                    run = []
                continue
            run.append(w)
            if len(run) >= minwords:
                hits.append((lineno, line.strip()[:180]))
                break
    return hits

def main(argv):
    allow_english = '--allow-english' in argv
    argv = [a for a in argv if a != '--allow-english']
    expect = None
    if '--expect-labels' in argv:
        k = argv.index('--expect-labels'); expect = int(argv[k+1]); del argv[k:k+2]
    files = argv[1:]
    rc = 0
    for f in files:
        if not os.path.exists(f):
            print(f'[MISS] {f}'); rc = 1; continue
        raw = open(f, encoding='utf-8').read()
        s = strip_comments(raw)
        s_nv = strip_verbatim(s)
        cnt = {}
        for m in BEGIN.finditer(s_nv):
            cnt.setdefault(m.group(1), [0, 0])[0] += 1
        for m in END.finditer(s_nv):
            cnt.setdefault(m.group(1), [0, 0])[1] += 1
        bad = {k: v for k, v in cnt.items() if v[0] != v[1]}
        nlab = len(re.findall(r'\\label\{', s_nv))
        ncite = len(re.findall(r'\\cite[pt]?\{', s_nv))
        nchar = len(re.findall(r'[\u4e00-\u9fff]', s_nv))
        print(f'== {f}: {len(raw.splitlines())} 行, 汉字={nchar}, label={nlab}, cite={ncite}, 环境种类={len(cnt)}, 不配对={len(bad)}')
        if bad:
            print('   [ENV] 环境计数不一致:')
            for k, v in sorted(bad.items()):
                print(f'      {k}: begin={v[0]} end={v[1]}')
            rc = 1
        if expect is not None and nlab != expect:
            print(f'   [LABEL] 期望 {expect} 个 label，实际 {nlab} 个'); rc = 1
        text = strip_cmds(strip_math(s_nv))
        if not allow_english:
            hits = english_runs(text)
            if hits:
                print(f'   [EN] 疑似未译英文 {len(hits)} 处（前 12 处）:')
                for ln, l in hits[:12]:
                    print(f'      L{ln}: {l}')
                rc = 1
        for pat, msg in [
            (r'\\chapter\b', '禁止 \\chapter（章标题由 Lead 负责）'),
            (r'\\usepackage\b', '禁止 \\usepackage'),
            (r'\\newcommand\b', '禁止 \\newcommand'),
            (r'\\begin\{document\}', '禁止 \\begin{document}'),
            (r'TODO|待补|占位|XXX|待填写|（略）|PLACEHOLDER', '存在占位/TODO'),
            (r'\\citet\b|\\citep\b', '第 3 章请将 \\citet/\\citep 改为 \\cite（或按 STYLE 处理）'),
        ]:
            m = re.search(pat, s_nv)
            if m:
                print(f'   [BAD] {msg}: 首次出现于 L{raw[:m.start()].count(chr(10))+1}')
                rc = 1
    return rc

if __name__ == '__main__':
    sys.exit(main(sys.argv))
