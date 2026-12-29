"""Tiny test harness (no pytest needed).  Usage at bottom of each problem file:
    python 01_arrays_strings.py            # run all
    python 01_arrays_strings.py roman      # run problems whose test name OR function name contains 'roman'
                                           # (output shows both: [PASS] ransom_note (can_construct) -> either name works)
A stub that still raises NotImplementedError shows as TODO, not FAIL.
Your print() output is captured per case and shown under that case (a "printed:" block), so you can tell which input produced which line.
"""
import contextlib
import copy
import io
import os
import random
import sys
import time
import traceback


def _log(name, status, mode="all"):
    """Record one result in the progress database (.progress/progress.db, see tools/progress_db.py) - the dashboard reads this to show WHEN you solved things."""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
        import progress_db
        progress_db.log_run(os.path.basename(sys.argv[0]), name, status, mode)
    except Exception:
        pass                                     # logging must never break a test run


class T:
    def __init__(self, name, fn, cases, cmp=None):
        self.name, self.fn, self.cases, self.cmp = name, fn, cases, cmp


def _eq(a, b, cmp):
    return cmp(a, b) if cmp else a == b


def _function_names(n_expected):
    """The real function/class name of each problem, in file order. Problem functions are the ones whose docstring starts with
    'Title — LC 13 · Easy' (helpers/wrappers don't). Lets you filter by the function name you actually wrote (can_construct),
    not just the test name (ransom_note). Returns [None, ...] if the counts don't line up."""
    import inspect
    main, found = sys.modules.get("__main__"), []
    for name, obj in list(vars(main).items()):
        if (inspect.isfunction(obj) or inspect.isclass(obj)) and getattr(obj, "__module__", None) == "__main__":
            doc = inspect.getdoc(obj) or ""
            if " · " in (doc.splitlines()[0] if doc else ""):
                try:
                    line = obj.__code__.co_firstlineno if inspect.isfunction(obj) else inspect.getsourcelines(obj)[1]
                except (OSError, TypeError):
                    continue
                found.append((line, name))
    found.sort()
    return [n for _, n in found] if len(found) == n_expected else [None] * n_expected


def _printed(text, limit=25):
    """What your code print()ed during one case, as indented lines (capped), or [] if it printed nothing."""
    if not text.strip():
        return []
    lines = text.rstrip("\n").split("\n")
    if len(lines) > limit:
        lines = lines[:limit] + [f"... {len(lines) - limit} more lines"]
    return ["      printed:"] + [f"        | {l}" for l in lines]


def fuzz(ref, gen, n=150, seed=0):
    """Extra test cases from a trusted (slow, obviously-correct) reference: `gen(rng)` returns one args tuple, `ref(*args)` its answer.
    The seed is fixed, so the same cases run every time. Use it as `T("name", fn, [hand-written cases] + fuzz(ref, gen))`."""
    rng = random.Random(seed)
    return [(args, ref(*copy.deepcopy(args))) for args in (gen(rng) for _ in range(n))]


def run(*problems):
    try:                                              # many more random cases for the problems with short hand-written lists
        import more_cases
        more_cases.extend(problems)
    except ImportError:
        pass
    flt = sys.argv[1].lower() if len(sys.argv) > 1 else ""
    fnames = _function_names(len(problems))
    shown = [p.name if not f or f == p.name else f"{p.name} ({f})" for p, f in zip(problems, fnames)]
    keys = [{p.name.lower(), (f or "").lower()} - {""} for p, f in zip(problems, fnames)]
    # DASH_EXACT=1 (set by the dashboard's Run button): match the whole name, so running `search_matrix` never also runs `search_matrix_ii`
    match = (lambda k: flt == k) if os.environ.get("DASH_EXACT") else (lambda k: flt in k)
    if flt and not any(match(k) for ks in keys for k in ks):
        import difflib
        pool = sorted({k for ks in keys for k in ks})
        close = difflib.get_close_matches(flt, pool, n=3, cutoff=0.5)
        print(f"No problem matches '{sys.argv[1]}'.")
        if close:
            print("Did you mean: " + ", ".join(close) + "?")
        print("Names you can use (test name, with function name in brackets):")
        print("  " + ", ".join(shown))
        sys.exit(1)
    # how this run was started: 'single' = you named a problem (counts as a deliberate review), 'all' = whole file, 'refresh' = dashboard button
    mode = "refresh" if os.environ.get("DASH_REFRESH") else ("single" if flt else "all")
    done = todo = bad = 0
    for idx, p in enumerate(problems):
        if flt and not any(match(k) for k in keys[idx]):
            continue
        fails, blocks, status = [], [], "PASS"
        for i, (args, exp) in enumerate(p.cases):
            a = copy.deepcopy(args)
            msgs, buf = [], io.StringIO()
            try:
                t0 = time.time()
                with contextlib.redirect_stdout(buf):                  # your print()s are captured per case, then shown under that case
                    got = p.fn(*a)
                if time.time() - t0 > 2:
                    msgs.append(f"  case {i}: too slow ({time.time()-t0:.1f}s)")
                if not _eq(got, exp, p.cmp):
                    msgs.append(f"  case {i} {args!r}\n      expected {exp!r}\n      got      {got!r}")
            except NotImplementedError:
                status = "TODO"
                break
            except Exception:
                msgs.append(f"  case {i} {args!r}: raised\n" + traceback.format_exc(limit=-3))
            printed = _printed(buf.getvalue())
            if msgs:
                fails.append(i)
            if (msgs and len(fails) <= 3) or printed:                   # first 3 failures in full; any case that printed is always listed
                head = "\n".join(msgs) if msgs and len(fails) <= 3 else f"  case {i} {args!r}" + (" (failed)" if msgs else "")
                blocks.append(head + ("\n" + "\n".join(printed) if printed else ""))
        if status == "TODO":
            todo += 1
            print(f"[TODO] {shown[idx]}")
            _log(p.name, "TODO", mode)
        elif fails:
            bad += 1
            which = ", ".join(map(str, fails[:10])) + (", ..." if len(fails) > 10 else "")
            print(f"[FAIL] {shown[idx]}  ({len(fails)} of {len(p.cases)} cases failed: {which})")
            print("\n".join(blocks))
            _log(p.name, "FAIL", mode)
        else:
            done += 1
            print(f"[PASS] {shown[idx]}  ({len(p.cases)} cases)")
            if blocks:
                print("\n".join(blocks))
            _log(p.name, "PASS", mode)
    print(f"\n{done} passed, {bad} failed, {todo} todo")


def same_unordered(a, b):
    """Compare list-of-lists ignoring order of outer and inner lists."""
    norm = lambda x: sorted(sorted(i) for i in x)
    return norm(a) == norm(b)


def same_set(a, b):
    return sorted(a) == sorted(b)


# ---------- data-structure helpers ----------
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


def build_list(vals, cycle_pos=-1):
    head = tail = None
    nodes = []
    for v in vals:
        n = ListNode(v)
        nodes.append(n)
        if tail:
            tail.next = n
        else:
            head = n
        tail = n
    if cycle_pos >= 0 and tail:
        tail.next = nodes[cycle_pos]
    return head


def to_list(head, limit=10000):
    out = []
    while head and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def build_tree(level):
    """LeetCode level-order list, None = missing. [1,2,3,None,4]"""
    if not level or level[0] is None:
        return None
    root = TreeNode(level[0])
    q, i = [root], 1
    while q and i < len(level):
        node = q.pop(0)
        if i < len(level) and level[i] is not None:
            node.left = TreeNode(level[i]); q.append(node.left)
        i += 1
        if i < len(level) and level[i] is not None:
            node.right = TreeNode(level[i]); q.append(node.right)
        i += 1
    return root


def tree_to_level(root):
    out, q = [], [root]
    while q:
        n = q.pop(0)
        if n is None:
            out.append(None)
        else:
            out.append(n.val); q.append(n.left); q.append(n.right)
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root, val):
    if not root:
        return None
    if root.val == val:
        return root
    return find_node(root.left, val) or find_node(root.right, val)
