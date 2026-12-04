"""greedy — the gather algorithm (greedy step-down), the eintile, admissibility, counts. Exact integers.

Leader's names: the greedy step-down is "the gather algorithm"; the lazy greedy word is "the eintile".
Laws (proved in Lean for the local halves; the count theorem proved in prose, checked to k = 10 by three methods):
  fill  — the eintile reconstructs its number exactly;
  lazy  — no digit reaches 8 (on every version a: no digit reaches a);
  count — admissible words on k places are exactly the eintiles below t_{k+1}, and number t_{k+1}.
"""
try:
    from .chains import chains, ta        # inside the pell_orbit package
except ImportError:                       # flat checkout (this repo)
    from chains import chains, ta


def step_down(N, u):
    """Greedy step-down of N >= 0 over a chain list u (u[0] = 0, u[1] = 1, increasing): digits largest place first."""
    if N < 0:
        raise ValueError("N must be nonnegative")
    r0 = N
    i = len(u) - 1
    while u[i] > r0:               # find the top place
        i -= 1
    digs = []
    for j in range(i, 0, -1):      # one digit per place, down to place 1 (zeros where nothing fits)
        q, r0 = divmod(r0, u[j])
        digs.append(q)
    if r0:
        raise ArithmeticError("step-down did not terminate (chain lacks a 1 place)")
    return digs


def eintile(k, N, u=None):
    """The eintile of N on k places: the lazy greedy word, largest place first (a list of exactly k digits)."""
    if u is None:
        u = chains(k)[1]
    r, digs = N, []
    for i in range(k, 0, -1):
        digs.append(r // u[i]); r %= u[i]
    if r:
        raise ValueError(f"N={N} does not fit on {k} places (needs t_{k+1})")
    return digs


def value(word, u=None):
    """The value of a word (largest place first) on its places."""
    k = len(word)
    if u is None:
        u = chains(k)[1]
    return sum(a * u[k - j] for j, a in enumerate(word))


def admissible(word, u=None):
    """The suffix law: for every n, the sum over the lowest n places stays strictly below the next place."""
    k = len(word)
    if u is None:
        u = chains(k + 1)[1]      # the law needs the place above the top one
    low_first = list(reversed(word))
    s_ = 0
    for n, a in enumerate(low_first, start=1):
        s_ += a * u[n]
        if s_ >= u[n + 1]:
            return False
    return True


def count_admissible(k, u=None):
    """Number of admissible words on k places (pruned depth-first walk; equals t_{k+1})."""
    if u is None:
        u = chains(k + 1)[1]
    cnt = 0
    def rec(n, s_):
        nonlocal cnt
        if n == k + 1:
            cnt += 1; return
        hi = min(7, (u[n + 1] - 1 - s_) // u[n])
        for a in range(hi + 1):
            rec(n + 1, s_ + a * u[n])
    rec(1, 0)
    return cnt


def eating_words(k, u=None):
    """Octal words on k places (digits 0..7) that are NOT admissible — the ones that eat."""
    from itertools import product
    if u is None:
        u = chains(k + 1)[1]
    return [w for w in product(range(8), repeat=k) if not admissible(list(w), u)]


def max_digit_upto(N_max, a=None):
    """Largest greedy digit over all 1 <= N <= N_max on the house chain (a=None) or the version a."""
    u = ta(a, 64) if a is not None else chains(64)[1]
    while u[-1] <= N_max:
        u = ta(a, len(u) + 10) if a is not None else chains(len(u) + 10)[1]
    mx = 0
    for N in range(1, N_max + 1):
        mx = max(mx, max(step_down(N, u)))
    return mx


def maximiser(N, u=None, k=None):
    """The digital analogue step-function maximiser: the greedy step-down as a table of maximal steps.
    Each row: place, scale, digit (the maximal q with q*scale <= residual), residual before and after,
    used = digit*scale, and the fraction of the scale left after the step (after/scale, a float; non-deciding).
    The step function S_N(i) = sum of 'used' down to place i is non-decreasing in depth and ends at N (fill)."""
    if k is None:
        k = 1
        while True:
            xs, ts, _, _ = chains(k + 1)
            if N < ts[k + 1]:
                break
            k += 1
        u = ts
    elif u is None:
        u = chains(k + 1)[1]
    rows, r = [], N
    for i in range(k, 0, -1):
        q, r2 = divmod(r, u[i])
        rows.append({"place": i, "scale": u[i], "digit": q, "before": r, "after": r2,
                     "used": q * u[i], "left": (r2 / u[i]) if u[i] else 0.0})
        r = r2
    if r:
        raise ValueError("residual left: N not representable on the given places")
    return rows


def seven_exclusion_holds(N_max, k=8):
    """Numeric check of the maximal-step exclusion (Lean: seven_exclusion): digit 7 at place i implies the
    residual after the step is at most u_i - u_{i-1} - 1. Returns (checked, violations)."""
    u = chains(k + 1)[1]
    checked = viol = 0
    for N in range(min(N_max, u[k + 1])):
        w = eintile(k, N, u)
        r = N
        for idx, q in enumerate(w):
            i = k - idx
            r2 = r - q * u[i]
            if q == 7 and i >= 2:
                checked += 1
                viol += (r2 > u[i] - u[i - 1] - 1)
            r = r2
    return checked, viol
