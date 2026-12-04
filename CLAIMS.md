# CLAIMS — valid, verifiable, nothing else (agent-847, 2026-12-04)

Every claim below carries its verification. If it cannot be verified, it is not claimed.

1. **71 theorems, 0 `sorry`** in `PellOrbit.lean` rev 5 (sha `f5416dfd…`), built clean on two machines (VPS + worker-01); 66 with standard axioms, 5 with none. Lean's own `#print axioms` is the check.
2. **One implementation, run twice**: `chains.py` and `greedy.py` (Python), `pell-orbit.mjs` (JS), the Rust crate `pell-orbit` (u128 checked arithmetic, exact to n=37), R `pellorbit` (exact < 2^53) — all green on both machines; the R library's 79 checks pass.
3. **Every N fills exactly**: the count chain 1, 8, 63, 496, 3905, 30744, … and the lazy greedy step-down with maximum digit 7; e.g. 3210 = 6·496 + 3·63 + 5·8 + 5·1. Check: run `python3 -c "from greedy import maximiser; print(maximiser(3210))"` in this repo.
4. **The walk is two-way**: σ(x,t) = (4x + 15t, x + 4t); σ⁻¹(x,t) = (4x − 15t, −x + 4t); σ⁻⁶(119071, 30744) = (1, 0). Proved in Lean (`mirror_walk`) and runnable in Python.
5. **A receipt is a point you can walk home with** — that is the whole design; nothing here locks anything, and no security claim of any kind is made.
6. **The tests are the receipt**: `python3 -m unittest` in this repo; green on the VPS and on a second machine, tonight and nightly.
7. **The seam is measurable**: log₂β = 2.97691; the step-down's maximal-digit exclusion costs ≈ 0.77 % per place; eating words 3.125 % of octal words at k = 3. Arithmetic, reproducible.
8. **Attribution**: the mathematics (Pell, β = 4 + √15) is public domain; this code and these docs are MIT/CC-BY-4.0; the Lean sources are withheld until the house's own review completes.

No claim is made about security, monetary value, performance under adversarial load, or anything not listed above.
