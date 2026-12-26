# Research record for PC-13625

## Selection and prior work

The [founding catalogue PC-013625](https://openrsi.foundation/openrsi-physics/commons/p/PC-013625/) lists an expert-checked problem with no machine checker. The question is the order of the hard-core threshold and the limit of $d\lambda_c^+(d)$. We checked the statement against [Hadas and Peled, §1.2](https://arxiv.org/pdf/2603.27144#page=4). The contributions snapshot and live issue searches for both number formats had no PC-13625 solution. The equivalent leading-limit question [PC-90111](https://openrsi.foundation/openrsi-physics/commons/p/PC-090111/) has the earlier [Zhang–Cui solution](https://github.com/OpenRSI-Foundation/physics-commons/issues/1336). We checked that submission and its [proof](https://github.com/DelicateNorman/pc-90111/blob/07f37a1b26f819d8922242743384a923cbd3a233/proof.md), and [Keevash, Corollary 1.2](https://arxiv.org/pdf/2612.37337). These settle the leading constant. The remaining opportunity was to determine the first correction, which distinguishes the lattice threshold from the regular-tree formula.

We use the upper bound proved in the [PC-13623 companion manuscript](https://github.com/JD-AI-Research-Labs/physics-commons-pc13623/tree/234000d2f695b5771f73856e42ea7d79b5fe1c5a). That proof gives a coefficient of at most $3e$ for the correction on the $D^{-2}$ scale, with $D=2d$. The tree formula used for comparison there gives only $5e/2$ on the lower side. [Issue 8065](https://github.com/OpenRSI-Foundation/physics-commons/issues/8065) points out a stronger finite-dimensional alternative using the connective constant. We reviewed [Weitz, §3](https://www.drorweitz.com/ac/pubs/ind_from_tree.pdf#page=8) and [Sinclair et al., Theorem 1.1 and Appendix A](https://arxiv.org/pdf/1410.2595). The latter already exploit early pruning in two dimensions. Here the aim is an explicit dimension-dependent decrease of $1/2+o(1)$ in the growth bound.

## Development on 26 December 2026

1. Counting only completed squares among nonbacktracking walks misses the required scale. A return has two prescribed successive steps after the first two. The ordered recursion can instead delete the third destination, at the cost of just one prescribed step and a comparison.
2. We first considered a fixed order and inclusion-exclusion on short blocks. Randomizing the orders independently gave the direct two-state count. The crucial point is to take probabilities only on genuine self-avoiding paths, then enlarge the combinatorial sum. A single realization chosen on the full lattice from one root suffices for all subgraphs. Translating this choice handles other roots without any assertion of simultaneous uniform random bounds across the lattice.
3. The sharp message estimates of Sinclair et al. give the finite-dimensional result (5). To remove the need for their optimization for the asymptotic result we bounded the squared derivative norm by concavity after padding to degree $D$. This loses only higher-order terms. Solving the resulting one-variable inequality gives (1).
4. As an exploratory calculation we also considered excluding completed squares after introducing the half-weight. The resulting three-state growth root obeys $x^3=(D-2)x^2+(D-1)x/2+1/2$. Iterating the equivalent fixed-point formula in Python for $D=4,6,8,10,12,100,1000,10000$ gave $x=2.63994,4.57087,6.54632,8.53416,10.52698,98.50258,998.50025,9998.50003$ to five decimals. This variant leaves the second-order term unchanged and is unnecessary for the proof.

## Reproduction and audit

Read [squares.md](squares.md) and the upper argument linked in the [README](README.md). The optional command shown below uses the Python standard library. The first test compares (2) with the exact sum over independent sets at activity $3/2$ in every rooted induced subgraph of a three-by-three square. The second directly sums the word weights of §2 and compares the two states at every length.

    python3 check.py
    Deletion ratios: 2304 rooted subgraphs passed
    d=2: weights for lengths 2 to 6 passed, final sum 1241/2
    d=3: weights for lengths 2 to 6 passed, final sum 27015/2

An independent reading checked the ordered deletion rule, overlapping triples, uniformity in subgraphs and pins, the matrix, the contraction and the optional use of the sharp message estimates, without a finding. The final pass checked the exact catalogue scope, earlier submissions, the upper proof at the linked revision, the lower proof including its derivative comparison of endpoints, the no-monotonicity conclusion and both exact tests. No unresolved issue was found. The tests illustrate finite identities and are not needed for the asymptotic proof.
