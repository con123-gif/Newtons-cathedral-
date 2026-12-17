# Newton's Cathedral / Pure URT — 17 December 2026
Research direction: Cornelius Lytollis. Geometry must evolve; do not freeze conventions into physical laws.

## Archived experiments
- cathedral_rewire.py: controlled rotation, 132 sites, 30 Hopf directions with four preimages each, 81 sampled index changes, degree 1. Interface energy range 0.134529–0.896095. The 18-degree nearest direction is orientation dependent.
- cathedral_autonomous.py: fixed versus updating interface, short autonomous trajectory; seven sampled switches, reported maximum energy drift 6.37e-12 fixed and 1.24e-7 evolving. Internal ico triangulation unchanged.
- cathedral_hidden_exchange.py: candidate rotationally invariant Bloch proxy, reciprocal feedback. Reported disorder run visible energy 270.9646 to 233.9930, hidden excitation 36.9733 at t=3.
- cathedral_exchange_followup.py: reported hidden excitation 58.5529 at t=10, IPR 0.01103, effective participation 90.7 sites. Higher precision repeat timed out; convergence not established.
- cathedral_eight_state_test.py: standalone eight-state von Neumann evolution, externally prescribed rotation. Gap sqrt(5) for centered Clifford Hamiltonian. Peak excitation at rates 0, .01, .1, 1: 0, .000035775, .00357262, .33469665. Slow-rate quadratic response is not a mass derivation.

Numbers above are reported conversation results, not independently rerun for this archive. Scripts have had absolute /mnt/data/ path prefixes removed; run from this directory with NumPy and SciPy. These are reconstructed research models, not the recovered native cathedral_active_full.py.

## Outstanding
Full reciprocal eight-state evolution on 132 sites; native full dimensional graph; octonion dynamics; stationarity and stability; nonnegative energy-density localization diagnostics; long-time numerical convergence; mobility and effective inertia; physical mass and alpha coherence. No claim of proven mass or thermalisation. KMS beta is not a frequency. A static Hessian does not establish dynamical instability in higher-dimensional Hamiltonian systems. Preserve earlier archives and distinguish geometric degeneracy from frustration.
