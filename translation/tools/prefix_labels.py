#!/usr/bin/env python3
r"""给一个章节组的所有 label / ref / cite / bibitem 加统一前缀。
用法: python3 tools/prefix_labels.py c3 parts/ch03/00-main.tex parts/ch03/appA.tex ...
说明：
- 只处理未注释部分；保留行尾注释。
- \ref/\eqref/\cref/\Cref/\autoref/\pageref/\nameref 的键若在本组 label 集合中则加前缀。
- \cite/\citep/\citet/\nocite 与 \bibitem 的键若在本组 bibitem 集合中则加前缀。
"""
import re, sys

REF_CMDS = r'(?:ref|eqref|cref|Cref|autoref|pageref|nameref|vref)'
CITE_CMDS = r'(?:cite|citep|citet|citealp|citealt|nocite)'

def split_comment(line):
    i = 0
    while i < len(line):
        if line[i] == '\\':
            i += 2; continue
        if line[i] == '%':
            return line[:i], line[i:]
        i += 1
    return line, ''

def main():
    prefix = sys.argv[1]
    files = sys.argv[2:]
    texts = {f: open(f, encoding='utf-8').read().splitlines() for f in files}
    # Collect labels and bibitems (uncommented)
    labels = []
    bibitems = []
    for f, lines in texts.items():
        for line in lines:
            code, _ = split_comment(line)
            labels += re.findall(r'\\label\{([^}]+)\}', code)
            bibitems += re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}', code)
    from collections import Counter
    ld = [k for k, v in Counter(labels).items() if v > 1]
    bd = [k for k, v in Counter(bibitems).items() if v > 1]
    if ld:
        print('DUPLICATE LABELS:', ld, file=sys.stderr)
    if bd:
        print('DUPLICATE BIBITEMS:', bd, file=sys.stderr)
    lset = set(labels)
    bset = set(bibitems)

    def pref(key):
        return key if ':' in key and key.startswith(prefix + ':') else prefix + ':' + key

    def do_keys(arg, keyset):
        parts = [p.strip() for p in arg.split(',')]
        return ','.join(pref(p) if p in keyset else p for p in parts)

    def transform(code):
        # labels
        code = re.sub(r'\\label\{([^}]+)\}',
                      lambda m: '\\label{' + pref(m.group(1)) + '}', code)
        # bibitem
        code = re.sub(r'(\\bibitem(?:\[[^\]]*\])?\{)([^}]+)(\})',
                      lambda m: m.group(1) + (pref(m.group(2)) if m.group(2) in bset else m.group(2)) + m.group(3), code)
        # refs
        def ref_repl(m):
            cmd, arg = m.group(1), m.group(2)
            return '\\' + cmd + '{' + do_keys(arg, lset) + '}'
        code = re.sub(r'\\(' + REF_CMDS + r')\*?\{([^}]+)\}', ref_repl, code)
        # cites: command optional [..] then {keys}
        def cite_repl(m):
            cmd, opt, keys = m.group(1), m.group(2) or '', m.group(3)
            return '\\' + cmd + opt + '{' + do_keys(keys, bset) + '}'
        code = re.sub(r'\\(' + CITE_CMDS + r')\*?(\[[^\]]*\])?\{([^}]+)\}', cite_repl, code)
        return code

    for f, lines in texts.items():
        out = []
        for line in lines:
            code, com = split_comment(line)
            if code.strip():
                code = transform(code)
            out.append(code + com)
        open(f, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(f'{prefix}: labels={len(labels)} bibitems={len(bibitems)} files={len(files)}')
    if ld or bd:
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
