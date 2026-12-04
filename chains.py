"""chains — the kernel of the Pell orbital, exact integers.

beta = 4 + sqrt(15), N(beta) = 1; sigma(x, t) = (4x + 15t, x + 4t) is multiplication by beta;
P(0) = (1, 0), P(n+1) = sigma(P(n)); x(n), t(n) the coordinates; s, d the twins; ta(a) the family.
The house chain t is the Lucas sequence U_n(8, 1); x = V_n(8, 1) / 2. Classical; no priority claimed.
"""
from math import isqrt, log, sqrt, cosh, sinh

BETA = 4 + sqrt(15)
THETA = log(BETA)  # 2.06344...; the log-ladder spacing (a reading)


def sigma(p):
    x_, t_ = p
    return (4 * x_ + 15 * t_, x_ + 4 * t_)


def sigma_inv(p):
    x_, t_ = p
    return (4 * x_ - 15 * t_, 4 * t_ - x_)


def norm(p):
    x_, t_ = p
    return x_ * x_ - 15 * t_ * t_


def chains(k):
    """Lists x[0..k], t[0..k], s[0..k], d[0..k] (s, d from index 1; index 0 is a placeholder 0)."""
    xs, ts = [1], [0]
    for _ in range(k):
        px, pt = sigma((xs[-1], ts[-1]))
        xs.append(px); ts.append(pt)
    ss = [0] + [ts[n] + ts[n - 1] for n in range(1, k + 1)]
    dd = [0] + [ts[n] - ts[n - 1] for n in range(1, k + 1)]
    return xs, ts, ss, dd


def x(n):
    return chains(n)[0][n]


def t(n):
    return chains(n)[1][n]


def s(n):
    return chains(n)[2][n]


def d(n):
    return chains(n)[3][n]


def ta(a, k):
    """The family: u_a(0) = 0, u_a(1) = 1, u_a(n+2) = a*u_a(n+1) - u_a(n); returns the list to index k."""
    u = [0, 1]
    for _ in range(max(0, k - 1)):
        u.append(a * u[-1] - u[-2])
    return u                    # length k + 1: indices 0..k


def closed_forms(k):
    """Float check of x(n) = cosh(n theta), t(n) = sinh(n theta)/sqrt(15) for n <= k. Non-deciding."""
    xs, ts, _, _ = chains(k)
    return max(abs(cosh(n * THETA) - xs[n]) for n in range(k + 1)), max(abs(sinh(n * THETA) / sqrt(15) - ts[n]) for n in range(k + 1))


def lattice_points(bound):
    """Positive solutions (x, t) of x^2 - 15 t^2 = 1 with 0 < x <= bound, by exact enumeration over x."""
    pts = []
    for xv in range(2, bound + 1):
        num = xv * xv - 1
        if num % 15:
            continue
        q = num // 15
        r = isqrt(q)
        if r * r == q:
            pts.append((xv, r))
    return pts
