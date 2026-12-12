# Reproducing Paper 2

From the workspace root:

    cd paper2
    time python3 -B verify_paper2.py

Allow about a minute on this machine (final run: 52.351 s wall, 36.248 s user). Tested with Python 3.13.5, NumPy 2.5.5,
SciPy 1.18.1, SymPy 1.14.0 and mpmath 1.3.0. Use an ordinary Python build
with assertions enabled (no -O). The entry point sets single-thread BLAS before
importing NumPy. It uses files beside itself, not the parent directories, prior
verification output or audit logs. It exits nonzero on a failure. The included
verification.log is the latest transcript, not an input. The earlier
verify_output.txt, paper2.tex.in and integration notes are historical.

## Which inputs are used?

- balanced.py uses fast time and conditional moments in (X,N) order ++,+-,-+,--.
  In a known orthogonal frame V with base stiffnesses k use coordinates
  diag(sqrt(k)) V^T Q, V^T sqrt(m) velocity. Otherwise take the right singular
  vectors of vertically stacked K+,K- and k = singular values / sqrt(2).
  The reversed chain equals the forward chain by detailed balance. The switched
  homogeneous covariance generator on symmetric entries supplies the spectral
  abscissa; there is no frozen filter. For a stable system solve centered
  covariances with thermal noise and the incoming mean-difference outer products.
  Equilibrate rows and refine using a long-double residual. Check positive
  definiteness, work, kinetic heat, the two terms of (12), and a second solve
  after a dense orthogonal transformation (seed 492). These are numerical
  diagnostics, not interval bounds; no indeterminate outcome counts as unstable.
- Run OPENBLAS_NUM_THREADS=1 python3 -B designs.py for the full 171-row stress
  ledger, then A--F. The generator preserves the audit t1 draw order including
  the unused draw (seed 20261212), without filtering. The nominal reading-ratio
  subset uses the two t1 groups tagged ratio, not the within-reading spread.
  E/F use the original QR rotation (seed 3) and perturbation (seed 5); both
  unrotated and rounded laboratory inputs are checked. B/C are auxiliary and
  not represented as bounded-heat families in Table 3.
- Run OPENBLAS_NUM_THREADS=1 python3 -B histories.py to regenerate
  history_results.txt on stdout. Columns: family, log10(nu), heat, spread,
  sampled ratio R4, trace, maximum score, maximum velocity second-moment
  operator norm, integrated mean ratio, standard error, absolute paired burn
  difference, seed-1 integrated ratio minus R4. Histories use default_rng seeds
  1--8, stationary initial labels, present-label moment Gaussians and three
  ordinary time units of burn. Seed 101 supplies the additional reversed past
  for the six-unit burn check with the same forward path. R4 retains the t2
  right-panel rule, including its possible bias. The replicate statistic instead
  integrates the full window by the frozen Lyapunov and log-determinant identities
  on p. 19. No history output is read by verification.
- proxy_2.json, proxy_3.json, proxy_5.json contain **parameters**, start indices
  and zero-based proposal indices, not fitted heats. proxy.py recomputes each endpoint and
  the Gaussian position error Phi_normal(-Mahalanobis_distance/2) using the
  pooled within-world covariance. To repeat optimization, run python3 -B proxy.py D
  separately for D = 2, 3, 5 **in a scratch copy of paper2** (overwrites the
  corresponding JSON). This repeats the t5 seed-1 protocol with a balanced
  objective, not the unrecoverable original endpoints. Twenty starts, up to
  31 proposals each, adaptive Nelder--Mead, 6000 evaluations, objective work
  plus 300 times positive proxy excess over .35. Search guards: parameter
  magnitudes <=100, stiffness singular values in [1e-3,1e8], Cholesky-positive
  centered covariances, positive work and kinetic consistency. These are
  proposal restrictions; full spectral and rotation checks apply to all returned
  endpoints. Trajectories may depend on numerical libraries. The published
  cutoff is .3501. Verification evaluates saved vectors without reoptimizing.
- check_C_{screen,refined,cross}.jsonl are bundled copies of the supplied track_C
  records. verify_lemmas.py selects retained designs, reassembles all six primary
  systems, solves for heat and full-state loss, and compares with the saved
  secondary-grid diagnostics. The original scan programs (track_C/check_C_scan.py,
  track_C/check_C_cross.py, track_B/check_B_recovery.py) are historical
  dependencies that are not bundled with this release; the commands below apply
  only where those directories are available. To optionally rerun the much larger scans from
  paper2, choose an unused prefix (exclusive creation), e.g.:

      OPENBLAS_NUM_THREADS=1 python3 -B ../track_C/check_C_scan.py replay01
      OPENBLAS_NUM_THREADS=1 python3 -B ../track_C/check_C_cross.py replay01

  Change the prefix for both commands on subsequent runs. The circle comparison
  is reproduced locally by verify_lemmas.recovery; the original standalone
  command here is OPENBLAS_NUM_THREADS=1 python3 -B ../track_B/check_B_recovery.py.

## Plots and typesetting

Run from paper2. Matplotlib (tested 3.11.2) is only needed for plotting.
figure_data.py derives curves from (3)--(5), (33), the magnetic impedance and
one verified two-dimensional proxy endpoint. The verifier independently
integrates the plot meshes and checks the markers, not rendered pixels.

    python3 -B make_figures.py
    export PATH=/workspace/tools/.TinyTeX/bin/x86_64-linux:$PATH
    pdflatex -halt-on-error paper2.tex
    bibtex paper2
    pdflatex -halt-on-error paper2.tex
    pdflatex -halt-on-error paper2.tex
    rg -n '^!|Warning|Error|Overfull|Underfull|undefined|Missing character|badness|multiply defined' paper2.log paper2.blg
    pdftoppm -r 70 -png paper2.pdf pages/p

No diagnostic matches (rg exit 1) is the expected result. The lowercase
info/warning/error string in infwarerr's package description is not a warning.
The PNG pages and six contact sheets in pages/ are for visual review.
