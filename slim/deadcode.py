# Dead code in an owl widget: what nothing reads, removed until nothing more is found (a removal can leave what it read
# unread in turn). Found and removed:
#   - a `let` (at any depth) whose name nothing else reads;
#   - an `asset` or `source` nothing reads;
#   - a `state` nothing reads, with the lines that only set it;
#   - a text in `strings` that no `str.` reads, in every language's set.
# Then lists, for a person to judge, each `x == "word"` test whose word appears nowhere else in the file: a branch for a
# kind nothing has any more. Names are matched as whole words, not after a dot, so a record's field of the same name
# keeps a declaration (it errs on keeping).
#   python3 deadcode.py <widget.owl> [out.owl]      (no out: report only)
import re, sys

def span(t, i):
    """The end of the expression starting at i: the first newline outside brackets, strings and their ${...}."""
    st, k = ['code'], i
    while k < len(t):
        c, m = t[k], st[-1]
        if m == 'str':
            if c == '\\': k += 1
            elif c == '"': st.pop()
            elif t.startswith('${', k): st.append('interp'); k += 1
        else:
            if c == '"': st.append('str')
            elif c in '([{': st.append('br')
            elif c in ')]}':
                if m in ('br', 'interp'): st.pop()
            elif c == '\n' and st == ['code']: return k + 1
        k += 1
    return k

WORD = re.compile(r'(?<![\w.$])[A-Za-z_]\w*')

def reads(t, name, skip, words):
    """Places that read `name`, outside the spans in skip; words counts every name in t."""
    return words[name] - sum(len(re.findall(r'(?<![\w.$])' + re.escape(name) + r'\b', t[a:b])) for a, b in skip)

def strings_block(t):
    i = t.index('\n  strings {\n') + 1
    return i, span(t, i)

def one_pass(t, log):
    from collections import Counter
    si, sj = strings_block(t)
    words = Counter(WORD.findall(t)); read = set(re.findall(r'\bstr\.(\w+)', t))
    cut = []
    # lets, assets, sources
    for m in re.finditer(r'(?m)^([ \t]*)(let|asset|source) (\w+) = ', t):
        a = m.start(); b = span(t, m.end())
        if reads(t, m.group(3), [(a, m.end())], words) == 0:
            cut.append((a, b, '%s %s' % (m.group(2), m.group(3))))
    # states read nowhere: the declaration and each line that only sets them
    for m in re.finditer(r'(?m)^  state (\w+) = ', t):
        n = m.group(1); a = m.start(); b = span(t, m.end())
        sets = [(s.start(), span(t, s.end())) for s in re.finditer(r'(?m)^[ \t]*' + re.escape(n) + r' = ', t)]
        if reads(t, n, [(a, b)] + sets, words) == 0:
            cut.append((a, b, 'state ' + n)); cut += [(x, y, '  sets ' + n) for x, y in sets]
    # texts no str. reads
    for m in re.finditer(r'(?m)^      (\w+): ', t[si:sj]):
        k = m.group(1)
        if k not in read:
            a = si + m.start(); cut.append((a, span(t, si + m.end()), 'text ' + k))
    if not cut: return t, 0
    cut.sort()
    out, last, n = [], 0, 0
    for a, b, what in cut:
        if a < last: continue
        out.append(t[last:a]); last = b; n += 1; log.append((what, b - a))
    out.append(t[last:])
    return ''.join(out), n

def lone_words(t):
    """`== "word"` tests whose word is nowhere else: branches for kinds nothing has."""
    found = []
    for m in re.finditer(r'(\w[\w.]*) == "([\w-]+)"', t):
        w = m.group(2)
        if len(re.findall(r'"' + re.escape(w) + r'"', t)) - len(re.findall(r'== "' + re.escape(w) + r'"', t)) == 0:
            found.append((t.count('\n', 0, m.start()) + 1, m.group(0)))
    return found

if __name__ == '__main__':
    src = open(sys.argv[1]).read(); t = src; log = []
    while True:
        t, n = one_pass(t, log)
        if n == 0: break
    for what, size in log: print('%6d  %s' % (size, what))
    print('removed %d, %d bytes: %d -> %d' % (len(log), len(src.encode()) - len(t.encode()), len(src.encode()), len(t.encode())))
    for line, test in lone_words(t): print('lone word, line %d: %s' % (line, test))
    if len(sys.argv) > 2: open(sys.argv[2], 'w').write(t)

# ---- tests a variable can never pass: its values read off the code, where they can be
def _ternary_leaves(e):
    """The values an expression of ternaries can take: ('lit', w) or ('ref', name); None when any leaf is something else."""
    e = e.strip()
    while e.startswith('(') and span(e + '\n', 1) and _balanced_outer(e): e = e[1:-1].strip()
    q = _top_split(e, '?')
    if q is None:
        if re.fullmatch(r'"[\w -]*"', e): return [('lit', e[1:-1])]
        if re.fullmatch(r'[A-Za-z_]\w*', e): return [('ref', e)]
        m = re.fullmatch(r'(.+?) \?\? (.+)', e)
        if m and re.fullmatch(r'D\.\w+', m.group(1).strip()): return _ternary_leaves(m.group(2))   # D: the preview's pin
        return None
    cond, rest = q
    c = _top_split(rest, ':')
    if c is None: return None
    a, b = _ternary_leaves(c[0]), _ternary_leaves(c[1])
    return None if a is None or b is None else a + b

def _balanced_outer(e):
    d = 0
    for i, c in enumerate(e):
        d += c in '([{'; d -= c in ')]}'
        if d == 0 and i < len(e) - 1: return False
    return True

def _top_split(e, sep):
    """Split at the first top-level ` ? ` (or the ` : ` matching it), outside brackets and strings."""
    d, q, nest = 0, False, 0
    for i, c in enumerate(e):
        if q:
            if c == '"': q = False
            continue
        if c == '"': q = True
        elif c in '([{': d += 1
        elif c in ')]}': d -= 1
        elif d == 0 and e[i - 1:i + 2] == ' ? ':
            if sep == '?': return e[:i - 1], e[i + 2:]
            nest += 1
        elif d == 0 and e[i - 1:i + 2] == ' : ' and sep == ':':
            if nest == 0: return e[:i - 1], e[i + 2:]
            nest -= 1
    return None

def domains(t):
    ms = list(re.finditer(r'(?m)^[ \t]*let (\w+) = ', t))
    once = {n for n in {m.group(1) for m in ms} if sum(m.group(1) == n for m in ms) == 1}
    lets = {m.group(1): t[m.end():span(t, m.end()) - 1] for m in ms if m.group(1) in once}
    dom = {}
    def of(n, seen=()):
        if n in dom: return dom[n]
        if n in seen or n not in lets: return None
        leaves = _ternary_leaves(lets[n])
        if leaves is None: dom[n] = None; return None
        out = set()
        for k, v in leaves:
            if k == 'lit': out.add(v)
            else:
                s = of(v, seen + (n,))
                if s is None: dom[n] = None; return None
                out |= s
        dom[n] = out; return out
    for n in lets: of(n)
    # states set only to words (and their first value)
    for m in re.finditer(r'(?m)^  state (\w+) = "([\w -]*)"', t):
        n = m.group(1)
        sets = re.findall(r'(?<![\w.])' + n + r' = (.+)', t)
        if all(re.fullmatch(r'"[\w -]*"', s.strip()) for s in sets):
            dom[n] = {m.group(2)} | {s.strip()[1:-1] for s in sets}
    return {n: s for n, s in dom.items() if s}

def dead_tests(t):
    dom = domains(t); found = []
    for m in re.finditer(r'(?<![\w.])(\w+) (==|!=) "([\w -]*)"', t):
        n, w = m.group(1), m.group(3)
        if n in dom and w not in dom[n]:
            found.append((t.count('\n', 0, m.start()) + 1, m.group(0), sorted(dom[n])))
    return found
