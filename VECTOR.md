# The vector

The EIN chain: β = 4 + √15 (norm 1), σ(x,t) = (4x + 15t, x + 4t), genesis (1,0); the count chain 1, 8, 63, 496, 3905, 30744, …; every N fills exactly by the lazy greedy step-down (max digit 7). The walk is two-way: σ⁻¹(x,t) = (4x − 15t, −x + 4t) walks home — proved in Lean (`σinv_sigma`, `mirror_walk`). That is why the chain is a ledger and not a lock: a receipt is a point you can walk home with. `chains.py` builds the chain; `greedy.py` fills. Public-domain mathematics; attributed, not owned.
