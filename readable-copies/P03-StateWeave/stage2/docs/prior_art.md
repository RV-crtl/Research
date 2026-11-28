# Closest prior art — preliminary map, not exhaustive full-text clearance

- Välimäki & Laakso (1998), Suppression of Transients in Variable Recursive Digital Filters with a Novel and Efficient Cancellation Method, IEEE TSP 46(12), 3408–3414. https://research.aalto.fi/en/publications/suppression-of-transients-in-variable-recursive-digital-filters-w/ — direct competing transient suppression; implement paper exactly before submission.
- Casini, Garulli & Vicino (2003), On Worst-Case Approximation of Feasible System Sets via Orthonormal Basis Functions. https://usiena-air.unisi.it/handle/11365/21924 — worst-case basis selection already established.
- Hespanha, Santesso & Stewart (2007), Optimal Controller Initialization for Switching between Stabilizing Controllers. https://web.ece.ucsb.edu/~hespanha/published/CDC07_1431_FI.pdf — optimized initial state and arbitrary-switching ISS in closed-loop controllers.
- Pour Safaei, Hespanha & Stewart (2012), On Controller Initialization in Multivariable Switching Systems. https://doi.org/10.1016/j.automatica.2012.08.034 — performance-based reset maps, stability with switching constraints.
- Balanced truncation for linear switched systems. https://doi.org/10.1007/s10444-018-9610-z — coupled Gramians and reduction/error bounds.
- A time-varying Gramian based model reduction approach for Linear Switched Systems. https://www.sciencedirect.com/science/article/pii/S2405896320321765 — relevant to time-varying Gramians.
- Foucart & Liao (2024), Radius of Information for Two Intersected Centered Hyperellipsoids and Implications in Optimal Recovery from Inaccurate Data. https://doi.org/10.1016/j.jco.2024.101841 — minimax recovery from exact and inaccurate observations is established.
- Ettehad & Foucart (2021), Instances of Computational Optimal Recovery: Dealing with Observation Errors. https://doi.org/10.1137/20M1328476 — broader optimal recovery framework.
- Transient Time Reduction in Time-Varying Digital Filters via Second-Order Section Optimization (2025). https://www.mdpi.com/2076-3417/15/12/6512 — contemporary direct competing DSP methodology.
- Reduced realizations and model reduction for switched linear systems: a time-varying approach (2022). https://research.rug.nl/en/publications/reduced-realizations-and-model-reduction-for-switched-linear-syst/ — switched reachability/observability Gramians.

The candidate difference is the actual approximate outgoing state treated as a known schedule-conditioned linear observation, combined with online weighted input energy and a conditional counterfactual output-error certificate. These sources establish related ingredients; no exhaustive claim that the combination is new. Full-text reading and exact baseline reproduction remain outstanding.

Journal: IEEE Transactions on Signal Processing scope https://signalprocessingsociety.org/publications-resources/ieee-transactions-signal-processing/about-ieee-transactions-signal-processing ; fees https://signalprocessingsociety.org/publications-resources/publications-faq (traditional route, mandatory charges beyond 10 published pages). Reconfirm before submission.
