# First-pass success with no failures

For independent representative observations of an identical Bernoulli event at fixed conditions, define target success probability R and one-sided confidence C strictly between zero and one. For a fixed sample of n all passing, the chance of this event at the target is R^n. Solve R^n ≤ 1 − C. The smallest n is ceil(log(1 − C) / log(R)). The exact lower confidence bound after n successes out of n is (1 − C)^(1/n). Check neighboring integers to avoid roundoff.

For R = 0.95 and C = 0.90, 45 units suffice since 0.95^45 is about 0.0994, while 44 falls short. This rule is conditional on all passing. Require comparable exposure and no selective retests. A failure misses this plan. Preserve it and analyze the mechanism. A different plan allowing failures needs its own prespecified acceptance rule and power analysis.

Model repeated units, clustered lots, changing conditions, finite samples without replacement and time-to-failure separately. Define mission duration and censoring for lifetime claims. If evidence is missing or the independence model is untenable, report the gap instead of a confidence figure. This is a test design, never proof of perfect reliability.
