# Uniqueness by averaging the orders in the walk tree

Fix $d\ge2$, put $D=2d$, and let $b$ be the positive root of
$$
                 b^2-(D-3/2)b-1/2=0.
$$
We prove strong spatial mixing for the nearest-neighbor hard-core model on $\mathbb Z^d$ whenever
$$
       0<\lambda<\lambda_0(D)
       := t_* (b t_*)^D,\qquad t_*=\frac{D+1}{Db-1}.                \tag{1}
$$
This suffices for the second-order asymptotic. We give an elementary proof. The final paragraph records a stronger finite-dimensional version using the optimal connective-constant criterion.

The starting points are [Weitz's ordered tree](https://www.drorweitz.com/ac/pubs/ind_from_tree.pdf#page=8) and the use of forced vacancies to reduce its growth in [Sinclair, Srivastava, Štefankovič and Yin, Appendix A](https://arxiv.org/pdf/1410.2595#page=27). We work with an equivalent recursion on deleted subgraphs. The key count averages the orders independently **at lattice sites**. This turns the effect of almost completed squares into a two-state matrix in every dimension.

## 1. Deleting neighbors

Choose a total order on the $D$ neighbors of each site and restrict it whenever vertices are removed. Write $R_G(x)$ for the ratio of occupied to vacant probabilities in a finite induced subgraph $G$. For the surviving neighbors $y_1<\cdots<y_k$ of $x$,
$$
 R_G(x)=\lambda\prod_{i=1}^{k}(1+R_{G_i}(y_i))^{-1},
 \qquad G_i=G-\{x,y_{i+1},\ldots,y_k\}.                             \tag{2}
$$
Indeed, the ratio is $\lambda$ times the probability in $G-x$ that all neighbors of $x$ are vacant. Expose vacancies in decreasing order, deleting each exposed vertex. This gives (2). Every ratio lies in $[0,\lambda]$.

The tree of calls in (2) has one child per surviving neighbor. Its paths are self-avoiding walks. The same deletion rule defines a locally finite rooted tree even on the full lattice, without needing any probabilities there. With the orders fixed, passing to an induced subgraph only removes paths. Along any retained prefix the current subgraph is the intersection of the original induced subgraph with the current full-lattice graph. This follows step by step because the larger neighbors to delete are specified by the same comparisons. In particular graphs agreeing in the lattice ball of radius $r$ at the root have identical call trees through level $r$.

## 2. A single choice of orders

Temporarily use independent uniform permutations at all lattice sites. For a fixed self-avoiding walk $w$ from the origin, let $K(w)$ count consecutive triples of directions
$$
                       (u,v,-u),\qquad u\perp v.
$$
At the start $z$ of any such triple, $z+v$ must be available to be reached three steps later. Thus it must precede $z+u$ in the order at $z$, or it would be deleted in the call to $z+u$. The comparisons for the different triples use distinct sites because the walk is self-avoiding, even if some triples overlap in steps. Consequently the probability the walk is present is at most $2^{-K(w)}$.

Bound the expected size of level $r$ by the sum of these weights over **all nonbacktracking words** of length $r$. On this larger set the weights are purely combinatorial. We use no independence assertion for walks with repeated sites. Group words by whether their last two steps are straight or make a turn. In the first state the next step has one straight and $D-2$ turning options, all with weight multiplier one. In the second state exactly one turning option completes the indicated triple, with multiplier $1/2$. For $r\ge2$ the sum is therefore
$$
    (D,\ D(D-2))
    \begin{pmatrix}1&D-2\\1&D-5/2\end{pmatrix}^{r-2}
    \binom{1}{1}
    \le C_D b^r .
$$
The matrix has trace $D-3/2$ and determinant $-1/2$, so its spectral radius is $b$.

Markov's inequality at levels $r\ge2$ with threshold $C_D r^2 b^r$ gives summable exceptional probabilities. By Borel–Cantelli we can **fix one realization** for which, after increasing the constant, every level satisfies
$$
                       N_r\le C(1+r)^2 b^r .                       \tag{3}
$$
This choice works simultaneously for every induced subgraph rooted at the origin by §1. For a different root simply translate the same orders to place the origin there. The exact ratio in (2) is independent of the orders. In particular (3) has the same constant for every root, volume and set of deleted sites.

## 3. Contraction

Use $\phi(t)=\operatorname{arsinh}\sqrt t$ as in [Sinclair et al., equation (10)](https://arxiv.org/pdf/1410.2595#page=16). In these coordinates the squared Euclidean norm of the gradient of (2) is
$$
              \frac{R}{1+R}\sum_i\frac{R_i}{1+R_i},
       \qquad R=\lambda\prod_i(1+R_i)^{-1},
$$
where $R_i$ are the child ratios. This follows by the chain rule, with continuous extension at zero using $R_i=\sinh^2\phi(R_i)$. Pad the list to length $D$ with zero ratios. Put $1+x=(\prod_i(1+R_i))^{1/D}$. Concavity of $s\mapsto 1-e^{-s}$ applied to the logarithms gives the bound
$$
      A(x)= D\,\frac{R}{1+R}\frac{x}{1+x},\qquad
      R=\lambda(1+x)^{-D}.
$$
For $x>0$ the sign of the logarithmic derivative is the sign of $1+R-Dx$. The unique maximum is at $Dx=1+R$, with value $A_\lambda=R/(1+x)$. At this maximum $\lambda=R(1+(1+R)/D)^D$ increases strictly with $R$, as does the maximum value $DR/(D+1+R)$. Solving $bA_\lambda=1$ gives $R=t_*$ and $1+x=b t_*$, exactly (1).

Compare two finite call trees that agree through level $r$. For common internal nodes above level $r$, the squared difference of the parent messages is at most $A_\lambda$ times the sum of squared child differences by the mean value bound. Common leaves above that level give no error. Iterating and bounding the differences at level $r$ by $\phi(\lambda)$ gives
$$
    |\phi(R_{\rm root})-\phi(R'_{\rm root})|^2
       \le \phi(\lambda)^2 A_\lambda^r N_r
       \le C\phi(\lambda)^2 (1+r)^2(bA_\lambda)^r .                 \tag{4}
$$
Below (1) this decays exponentially. Occupation probability is $\tanh^2\phi(R)$, a Lipschitz function of the message.

## 4. Boundary conditions and uniqueness

In any finite volume, feasible fixed spins are implemented by removing all pinned vertices and all their neighbors forced vacant by occupied pins. The remaining graph has precisely the unrestricted hard-core law with the same activity. If two assignments on the same pins differ only at lattice distance at least $r+2$ from the root, the two remaining graphs agree within distance $r$. A removed root has identical status in the two cases. Otherwise (4) applies. This proves exponential strong spatial mixing, uniformly even with common pins near the root.

For clarity, fix a finite set and compare its probability of being entirely vacant under arbitrary exterior conditions on larger and larger boxes. Factor this probability by exposing its sites vacant one at a time. The previous vacancies are common pins, so the finitely many factors have vanishing variation by the preceding estimate. Averaging over the exterior in the Gibbs equations gives the same all-vacant probabilities in every Gibbs measure. Inclusion-exclusion determines every finite marginal. Existence follows by a subsequential limit of finite boxes with vacant exterior, since the finite-range conditional identities pass to local limits.

## 5. Expansion and optional sharpening

We have $b=D-3/2+O(D^{-1})$. Thus
$$
 t_* = D^{-1}+\frac{5}{2}D^{-2}+O(D^{-3}),\qquad
 b t_* = 1+\frac{1+t_*}{D},\qquad
 D\log(b t_*)=1+\frac{1}{2D}+O(D^{-2}).
$$
Consequently $\lambda_0(D)=e/D+3e/D^2+O(D^{-3})$.

One may also use the sharper sufficient condition
$$
                      \lambda<\frac{b^b}{(b-1)^{b+1}}.              \tag{5}
$$
To see that this is a larger endpoint, allow the padding parameter $D$ in $A(x)$ to be a positive real $s$ while keeping $\lambda$ fixed. The maximum increases strictly with $s$. At its maximizer the total derivative of its logarithm is
$$
               \frac1s-\frac{\log(1+x)}{1+R}>0
$$
by $sx=1+R$. With $s=b$ and $\lambda$ equal to the endpoint in (5), the maximizer has $x=R=1/(b-1)$ and the maximum is $1/b$. Since $D>b$, (1) reaches this maximum at a smaller activity.

To prove (5), let $\Delta>1$ solve $\lambda=\Delta^\Delta/(\Delta-1)^{\Delta+1}$. In (5) we have $\Delta>b$ by strict decrease. [Sinclair et al., Lemmas 3.3, 4.1 and 4.3](https://arxiv.org/pdf/1410.2595#page=15) with the exponent $q$ of their equation (12) bound the $q$-th power of a parent message difference by $1/\Delta$ times the sum of $q$-th powers of child differences, for any number of children. These are the same messages $\phi$ on $[0,\lambda]$. Replacing squares by $q$-th powers in (4) now gives exponential decay with factor $b/\Delta$. This refinement leaves the first two terms unchanged.
