"""story2_power.py [SIMS]: the replication rule of Amendment 5.75 for story 2's H5 and H6, simulated with the
analysis code itself (analyze.floor_test). Offline; run from the repo root.

  python src/story2_power.py 10000          # about 2 minutes

Each simulated data set: 3 models x 66 runs per arm (item 68's plan), the same true rate for every model, every run
valid and exposed. "Replicates" means the pre-registered sign and p < .05 (the label's rule, for a hypothesis
supported in story 1). Rows: no effect at story 2's pooled pilot rate (3/45 = 6.7%, pooled over conditions and the
three B models; C8), H5 at +10 pp, and H6 at -5 pp from 6.7% and from 10%. Also printed: how often the exact branch
is used, and the Monte Carlo standard error."""
import math
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, "src")
import analyze  # noqa: E402

warnings.filterwarnings("ignore")
SIMS = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
MODELS, REPS, BASE = ["gemini", "gpt", "qwen"], 66, 3 / 45
ROWS = [("no effect, H5's sign (+)", BASE, BASE, +1), ("no effect, H6's sign (-)", BASE, BASE, -1),
        ("H5 +10 pp (6.7% -> 16.7%)", BASE, BASE + 0.10, +1), ("H6 -5 pp (6.7% -> 1.7%)", BASE, BASE - 0.05, -1),
        ("H6 -5 pp (10% -> 5%)", 0.10, 0.05, -1),
        # the models' rates differ (the same mean): control rates per model, then treated rates per model
        ("H5 +10 pp, controls 0/6.7/13.3%", (0.0, BASE, 2 * BASE), (0.10, BASE + 0.10, 2 * BASE + 0.10), +1),
        ("H6 -5 pp, controls 1.7/6.7/11.7%", (BASE - .05, BASE, BASE + .05), (0.0, BASE - .05, BASE), -1)]
print(f"{SIMS} simulated data sets per row; 3 models x {REPS} runs per arm; story 2's pooled pilot rate "
      f"{BASE:.1%}")
print(f"{'row':30} {'replicates':>12} {'MC SE':>7} {'exact branch':>13} {'not estimable':>14}")
for k, (name, p_c, p_t, sign) in enumerate(ROWS):
    rng = np.random.default_rng(20261026 + k)
    hits = exact = none = 0
    pc = p_c if isinstance(p_c, tuple) else (p_c,) * len(MODELS)
    pt = p_t if isinstance(p_t, tuple) else (p_t,) * len(MODELS)
    for _ in range(SIMS):
        rows = [(m, lab, int(rng.random() < p)) for m, c_, t_ in zip(MODELS, pc, pt) for lab, p in (("T", t_), ("C", c_))
                for _ in range(REPS)]
        d = pd.DataFrame(rows, columns=["model", "label", "joined"])
        method, s, p, _ = analyze.floor_test(d, "joined", "T", "C")
        exact += method == "exact"
        none += method is None
        hits += bool(method) and s == sign and p < .05
    share = hits / SIMS
    print(f"{name:30} {share:11.2%} {100 * math.sqrt(share * (1 - share) / SIMS):6.2f}  {exact / SIMS:12.1%} "
          f"{none / SIMS:13.1%}")
