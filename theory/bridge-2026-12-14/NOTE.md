# Formation width and the interface

*14 December 2026. A check of two claims for a later design paper. This note is not that paper. The claims were taken from an unverified note on branch `scratch/astra-2026-12-14` (`RUN2_STRATEGY_REPORT.md`, together with `recheck_formation.py` and `recheck_phys.py`) and re-derived here.*

Labels used below: **PROVED** means proved in the model stated in the same section. **NUMERICAL** means a computation, not a proof. **KNOWN** means a published result, cited where it is used. Nothing here is a claim about which real groups form.

## What holds

| Claim | Label |
|---|---|
| On one excludable record with a concave technology and coverage tolls, the strict-gain protocol below has one terminal club at each width. The clubs are nested, sit inside the smallest maximizer, and equal that maximizer at every width \(r\ge r_*\) and at no smaller width. Payments along any order stay in the core of the club reached so far. | **PROVED** |
| The same protocol can end at two different clubs when the savings table is not supermodular. Replacing the strict gain by a weak gain can add a neutral member and leave the smallest maximizer. | **PROVED** (counterexamples) |
| Four users, stake 6, due \(1/2\), cap \(1/8\): with no branch toll the width is 3; with toll \(2/5\) on each of two branches the width is 4; under a per-draw cap no club pays. | **PROVED** |
| Four equal users at stake 4, not the stake-6 menu above, on three heat frontiers under the hypotheses named in §1, with a per-member fan-out of \(0.13\), have illustrative widths 4, 3 and 2. The fan-out and the widths are not measured prices. | **NUMERICAL** |
| The due \(1/2\) and the fan-out \(0.13\) were picked so the widths would differ. They are not measurements. | statement, not a result |
| Two components have the same optimal cost under every linear continuation, and under every added linear cap, exactly when their convex upper sets of joint outcome charges agree. | **PROVED** (one shot). The separating-hyperplane step is **KNOWN**. |
| A one-number recursion can give two parents different optima from the same reported number. Marginal agreement does not fix a joint cap. A product of separate bit menus can price an outcome the component cannot produce. | **PROVED** (examples) |

## 1. Formation

### Definitions

Let \(N\) be a finite set of users, each with stake \(w_i>0\). A shared technology has a finite menu of safe rows \((c_u,d_u)\) with \(c_u\ge 0\) and \(d_u\ge 0\), independent of who joins. Write

\[
C(W)=\min_u\bigl(c_u+W d_u\bigr).
\]

Then \(C\) is concave and nondecreasing, and the menu is assumed to contain a row with fixed charge 0, so \(C(0)=0\). A user alone can self-supply at \(b_i=C(w_i)\). A club pays a due \(h_i\ge 0\) for each member and a toll \(\ell_e\ge 0\) for each delivery link \(e\) whose descendant set \(D_e\) meets the club:

\[
L(S)=\sum_e \ell_e\,1\{S\cap D_e\neq\varnothing\},\qquad
F(S)=\sum_{i\in S}(b_i-h_i)-C\!\left(\sum_{i\in S}w_i\right)-L(S)
\]

for \(S\neq\varnothing\), and \(F(\varnothing)=0\). The links need not form a tree for the argument below: any fixed collection of descendant sets will do. A tree is used only for the offer recursion in the checker. Savings \(F(S)\) are measured against universal self-supply. The team cost of serving \(S\) and leaving the others to self-supply is \(\sum_i b_i-F(S)\).

**Protocol.** Start at \(S=\varnothing\). A legal offer at width \(r\) is a nonempty block \(B\) of at most \(r\) outsiders such that \(F(S\cup B)>F(S)\) and no nonempty proper subset of \(B\) already satisfies that strict inequality. Incumbents keep the savings they already have. The increase is split equally among the entrants, so each entrant’s savings against self-supply are strictly positive. An entrant accepts a strict gain. An incumbent does not veto a revision that leaves that incumbent’s savings unchanged. Offers are searched until none remains. The savings numbers used in an offer are public. There is no charge for proposing, and one accepted block does not change the technology menu.

An *order* is any sequence of legal offers. Different orders may pick different blocks when several are legal.

Let \(O\) be the smallest maximizer of \(F\), if the maximizers have one.

### Theorem

Assume the menu, dues and tolls above. Then \(F\) is supermodular, the maximizers are closed under union and intersection, and \(O\) exists.

1. One club, together with self-supply outside it, attains the greatest total savings. Every accepted block gives each entrant a strict gain. At every club the protocol reaches, the savings vector is in the core of that club: it sums to \(F(S)\), and every subset of members gets at least its stand-alone \(F\). In the cost model each member’s payment \(b_i-y_i\) is nonnegative and the payments sum to the club’s technology, due and toll cost.
2. At each width \(r\) every order ends at the same club \(R_r\). These clubs are nested, \(R_r\subseteq R_{r+1}\), and \(R_r\subseteq O\). At \(R_r\), no coalition that brings in at most \(r\) outsiders can give every member a strict gain over the protocol’s savings (outsiders’ savings outside the club are 0).
3. If \(O=\varnothing\), set \(r_*=0\). Otherwise

\[
r_*=\max_{S\subsetneq O}\ \min\bigl\{\,|B|:\varnothing\neq B\subseteq O\setminus S,\ F(S\cup B)>F(S)\,\bigr\}.
\]

The minimum is attained and is at least 1. Then \(R_r=O\) if and only if \(r\ge r_*\). Below that width the terminal club is a proper subset of \(O\), so a strictly positive saving remains unused. At \(O\) the same payments withstand every coalition, of any size. Extending them by zero savings outside \(O\), the total is \(F(O)\). That extension lies in the core of \((N,F)\) only when \(F(N)=F(O)\).

These hypotheses suffice for the guarantee above. Dropping either can break the guarantee; neither is necessary in every instance. The game \(F(\{1,2\})=1\), \(F(\{1,2,3\})=-1\), and \(F=0\) on every other set is not supermodular, and every width has one terminal club. On two users, if both singletons save a strictly negative amount and the pair saves a strictly positive amount, the weak offer and the strict offer both accept that pair and no other block. A block that saves zero, and whose nonempty proper subsets save a strictly negative amount, is accepted by a weak offer and refused by a strict offer. On the four-user table with singleton saving \(-1\), \(F(\{1,2\})=1\), \(F(\{3,4\})=0\), and saving \(-1\) on every other nonempty set, the strict protocol opens only at \(\{1,2\}\) and the weak protocol may also open at \(\{3,4\}\).

### Proof

**Supermodularity.** For a concave \(g\) and \(a,b,c\ge 0\),

\[
g(c+a)-g(c)\ge g(c+a+b)-g(c+b),
\]

because the difference \(g(x+a)-g(x)\) falls as \(x\) rises. With \(c=W_{A\cap B}\), \(a=W_{A\setminus B}\) and \(b=W_{B\setminus A}\), the set function \(S\mapsto C(W_S)\) is submodular. It uses \(C(0)=0\) when the intersection is empty, through \(C(W_A)+C(W_B)\ge C(W_{A\cup B})+C(0)\).

For one descendant set \(D\), the indicator \(1\{S\cap D\neq\varnothing\}\) is submodular: if the intersection of \(A\) and \(B\) already meets \(D\), all four combinations do; if neither meets \(D\), all four are zero; if one meets \(D\), the union does and the intersection does not, so the two sides match; if both meet \(D\) but the intersection does not, the left side is 2 and the right side is 1. A nonnegative toll preserves the inequality, and a sum of such tolls is submodular. The sum \(\sum_{i\in S}(b_i-h_i)\) is modular. Therefore \(F\) is supermodular. With \(F(\varnothing)=0\), disjoint clubs satisfy \(F(A\cup B)\ge F(A)+F(B)\).

**Smallest maximizer.** If \(F(A)\) and \(F(B)\) both equal the maximum, supermodularity forces \(F(A\cup B)\) and \(F(A\cap B)\) to equal it as well, because neither can exceed the maximum. The family of maximizers is therefore closed under union and intersection, and the intersection \(O\) of all of them is the unique smallest maximizer. This lattice fact is standard for a supermodular set function (Topkis 1978).

**One club is enough.** The savings of a partition are the sum of \(F\) over participating clubs only; self-supply contributes zero. Merging two clubs does not lower that sum. The maximum is \(\max_S F(S)\), attained by \(O\) with everyone else self-supplying. Self-supply is the zero baseline; a singleton club has \(F(\{i\})=-h_i-L(\{i\})\le 0\), so a lone user never gains by joining an empty club under this technology. Counting a self-supplying user as a singleton club would add \(F(\{i\})=-h_i-L(\{i\})\le 0\). When that quantity is strictly negative, the total lies below the zero baseline.

**Invariant.** Every club \(S\) the protocol reaches satisfies \(F(S)>F(T)\) for every proper subset \(T\subset S\). The empty club has no proper subset. Suppose it holds for \(S\), and \(B\) is a legal block. For \(T\subseteq S\cup B\) write \(D=T\setminus S\). Supermodularity on \(T\) and \(S\) gives

\[
F(T)\le F(T\cap S)+F(S\cup D)-F(S).
\]

If \(D\) is a proper subset of \(B\), legality gives \(F(S\cup D)\le F(S)\), so \(F(T)\le F(T\cap S)\). When \(T\cap S\) is a proper subset of \(S\), the inductive hypothesis makes this strictly less than \(F(S)\), hence strictly less than \(F(S\cup B)\). When \(T\cap S=S\), one has \(T=S\cup D\) and \(F(T)=F(S\cup D)\le F(S)<F(S\cup B)\). If \(D=B\), then \(T\cap S\) is a proper subset of \(S\) (otherwise \(T\) is the whole new club), and the same display plus the inductive hypothesis gives \(F(T)<F(S\cup B)\).

**Payments.** Let \(y_i\) be savings against self-supply, and write \(y(T)=\sum_{i\in T}y_i\). The empty imputation is zero. On adding \(B\), set each entrant’s savings to \(\Delta/|B|\) with \(\Delta=F(S\cup B)-F(S)>0\), and leave incumbents unchanged. The new vector sums to \(F(S\cup B)\).

For \(T\subseteq S\cup B\) with \(T\cap B\) a proper subset of \(B\), the display in the invariant gives \(F(T)\le F(T\cap S)\). The inductive core inequality on \(T\cap S\), plus nonnegative entrant savings, gives \(y(T)\ge F(T)\). For \(T\) that contains all of \(B\), supermodularity on \(T\) and \(S\) gives \(F(T)\le F(T\cap S)+\Delta\), and \(y(T)=y(T\cap S)+\Delta\ge F(T)\). Any nonnegative split of the whole increase would preserve the core inequalities; equal split is used so that every entrant’s gain is strict. Incumbents’ savings never fall (Sprumont’s population monotonicity is the general existence result for convex games; the split here is proved directly for this protocol).

In the cost model the club’s all-in cost, including staked loss, is \(K(S)=C(W_S)+L(S)+\sum_{i\in S}h_i\), so \(\sum_{i\in S}(b_i-y_i)=K(S)\). Each \(b_i-y_i\) is an all-in burden. Cash subtracts that member’s staked loss. On the no-toll menu of four users the all-in total is \(21/2\) and the cash total is \(9/2\). For \(T=S\setminus\{i\}\), the core inequality \(y(T)\ge F(T)\) rearranges to \(y_i\le F(S)-F(T)\), hence

\[
b_i-y_i\ge h_i+\bigl(C(W_S)-C(W_T)\bigr)+\bigl(L(S)-L(T)\bigr)\ge 0,
\]

because \(C\) and \(L\) are nondecreasing and \(h_i\ge 0\).

**One terminal club.** A maximizer admits no strict offer, so \(O\) is terminal at width \(|N|\). Let \(R\) be terminal at width at least \(r\), and let \(S\) be a club on a width-\(r\) path with \(S\subseteq R\). If a legal block \(B\) is not contained in \(R\), supermodularity on \(S\cup B\) and \(R\) gives

\[
F(R\cup B)-F(R)\ge F(S\cup B)-F\bigl(S\cup(B\cap R)\bigr).
\]

Here \(B\cap R\) is a proper subset of \(B\), so legality yields \(F(S\cup(B\cap R))\le F(S)<F(S\cup B)\). Thus \(F(R\cup(B\setminus R))>F(R)\) with \(|B\setminus R|\le|B|\le r\), contradicting that \(R\) is terminal at a width of at least \(r\). Every width-\(r\) path therefore stays inside \(R\). Taking \(R=O\) shows that every reached club is contained in \(O\). Taking \(R\) to be any other width-\(r\) terminal club shows the two terminals contain each other. So the terminal club \(R_r\) is unique. Applying the same comparison to a terminal club at width \(r+1\) shows \(R_r\subseteq R_{r+1}\).

**Outsiders at termination.** If some outsider set \(D\) with \(|D|\le r\) had \(F(R_r\cup D)>F(R_r)\), a cardinality-minimal subset of \(D\) with that property would be a legal offer. So no such \(D\) exists. For members \(T\subseteq R_r\) and outsiders \(D\) of size at most \(r\), supermodularity gives \(F(T\cup D)\le F(T)+F(R_r\cup D)-F(R_r)\le F(T)\le y(T)\). The coalition cannot raise every member’s savings. When the club is the maximizer \(O\), the same comparison holds for an outsider set of any size. Extending those payments by zero savings outside \(O\), every coalition’s savings total at least \(F\) of that coalition, so none can give every member a strict gain. The extension sums to \(F(O)\). It lies in the core of \((N,F)\) only when \(F(N)=F(O)\). Shapley (1971) is the nonempty-core theorem for an arbitrary convex game. The vector written here is an explicit core vector of the club the protocol reached.

Three unit stakes, \(C(W)=\min(W,1)\), dues \(0,0,10\) and no tolls give the gap. Then \(O\) is the pair with zero dues, \(F(O)=1\) and \(F(N)=-8\). The protocol pays \(1/2\) to each member of that pair and \(0\) to the third user. The zero extension sums to \(1\), not to \(F(N)\).

**The cut width.** For \(S\subsetneq O\), \(F(S)<F(O)\): equality would make \(S\) a smaller maximizer. So \(B=O\setminus S\) improves \(S\), and \(r_*(S)\), the minimum size of an improving block inside \(O\setminus S\), is a well-defined integer at least 1. Set \(r_*=\max r_*(S)\).

If \(r\ge r_*\) and the terminal club \(R_r\) were a proper subset of \(O\), then \(r_*(R_r)\le r\), so some \(B\subseteq O\setminus R_r\) of size at most \(r\) improves \(R_r\). A cardinality-minimal subset of that \(B\) is a legal offer. Contradiction. Thus \(R_r=O\).

If \(r<r_*\), some cut \(S\subsetneq O\) has \(r_*(S)>r\). Suppose a width-\(r\) path reached \(O\). The clubs on the path are nested and contained in \(O\). Let \(U\) be the last club on the path that is still contained in \(S\), and let \(B\) be the next legal block. Then \(B\setminus S\) is nonempty and contained in \(O\setminus S\), and \(|B|\le r\). The same comparison as in the terminal-club argument, with the cut in the role of \(R\), gives

\[
F(S\cup B)-F(S)\ge F(U\cup B)-F\bigl(U\cup(B\cap S)\bigr)>0,
\]

the last step because \(B\cap S\) is a proper subset of the legal block \(B\). But \(S\cup B=S\cup(B\setminus S)\), so \(B\setminus S\) improves \(S\) and has size at most \(r\), contradicting \(r_*(S)>r\). Therefore no width-\(r\) path reaches \(O\). Since the terminal club is contained in \(O\), it is a proper subset, and \(F(O)>F(R_r)\).

### Where the argument stops

The protocol needs the savings of the current club and of the blocks under offer. If those numbers are not public, the offers are not defined, and the theorem does not apply.

A weak inequality \(F(S\cup B)\ge F(S)\) can add a neutral member. The table \(F(\varnothing)=0\), \(F(\{1\})=1\), \(F(\{2\})=0\), \(F(\{1,2\})=1\) is supermodular and uses a positive singleton, which this cost model excludes: a singleton club saves \(-h_i-L(\{i\})\le 0\). On that table the strict protocol stops at \(\{1\}\) and a non-strict step adds user 2. Inside the cost model, one user with zero due and zero toll has \(F(\{i\})=0\). The strict protocol stays empty; the weak protocol admits the user.

Dropping supermodularity can break the single-terminal guarantee. It is not necessary in every instance. Three users, unit stakes, self-supply cost 1, and shared cost \(C(W)=\min(W,1)\). The service must pick one of two networks: free on \(\{1,2\}\) with toll 3 on user 3, or free on \(\{2,3\}\) with toll 3 on user 1. For each club the cheaper network is used. Then \(F(\{1,2\})=F(\{2,3\})=1\), \(F(\{1,2,3\})=-1\), and the singletons and the pair \(\{1,3\}\) do not gain. Both named pairs are legal opening blocks at width 2, and each is terminal. The two maximizers are those pairs; their intersection is not a maximizer. A minimum over two submodular tolls need not be submodular. This is the “another terminal set” break, and it sits outside the theorem.

An insider block and a cheaper crossing of a cut were checked inside the hypotheses, not found. See the counts below. On the four-user menu with no toll, width 2 ends at the empty club. Pairs have negative savings, so they do not block that imputation, but a triple has savings \(1/2>0\) and does. The outsider bound of \(r\) members is tight.

The proof is for one service and the links it uses. It does not produce a hierarchy of separate designers, and it does not say what happens when reorganization itself has a charge, when users can wait for a better split, or when several clubs interact through a shared reserve.

A convex game can need a wider block later than the opening block. Take the unanimity game on \(\{1\}\) plus twice the unanimity game on \(\{1,2,3\}\): \(F\) is 1 on every set that contains 1, plus 2 on the full set. This is a nonnegative combination of unanimity games, hence supermodular. From the empty set the block \(\{1\}\) gains. From \(\{1\}\) only the pair \(\{2,3\}\) gains. So \(r_*=2\), while the opening block has size 1. The cost model can do the same. Five unit stakes, \(C(W)=\min(W,3/2)\), no dues, and toll \(5/2\) on one triple: the only legal opening block is the pair outside that triple, of size 2, and from that pair the only improving block inside the complement has size 3, so \(r_*=3\). The zero count in the 2400 draws below is a sample fact. It is not a structural claim that a later cut is never wider than the opening block.

### Four users, exact

Stake \(w_i=6\). Blind row \((c,d)=(0,1/2)\), ruin 0. Accurate service: charge 5, loss 0, ruin flag \(1/4\) on a draw, with the decision loss still scored on that draw. An ex ante cap of \(1/8\) allows the accurate service on at most half the draws, which is the row \((5/2,1/4)\). Then

\[
C(W)=\min\bigl(W/2,\ 5/2+W/4\bigr),\qquad C(6)=3,
\]

so a singleton stays blind. Due \(h_i=1/2\), chosen so that a pair loses and a triple gains. With no toll,

\[
F_m=\tfrac12(3m-5)_+-m/2:
\]

\[
F_1=F_2=-1/2,\quad F_3=1/2,\quad F_4=3/2.
\]

The smallest maximizer is all four users. The empty cut needs a block of size 3; every nonempty proper cut inside those four needs a block of size at most 2. Thus \(r_*=3\). Width 2 never leaves the empty club. Width 3 admits a triple, then the remaining user. One such imputation assigns savings \(1/6\) to each of the three and \(1\) to the last user. The savings sum to \(3/2\). The all-in burdens \(3-y_i\) are positive. Cash subtracts each member's staked loss of \(3/2\), so the cash charges are \(4/3\), \(4/3\), \(4/3\) and \(1/2\), totaling \(9/2\), not the all-in total \(21/2\).

Add toll \(2/5\) on each of two branches that cover disjoint pairs. Every triple meets both branches, so it pays \(4/5\) and its savings fall to \(1/2-4/5=-3/10\). The four users also pay \(4/5\), and their savings fall to \(3/2-4/5=7/10\). Every nonempty proper subset has negative savings; the empty set saves zero. The full set is a legal block and \(r_*=4\). The cheapest membership is still all four users. The toll was chosen to push the width from 3 to 4; it is not a measured tariff.

If the cap must hold on every draw and the tolls are removed, the accurate row is absent. Only the blind line remains, and \(F_m=-m/2<0\). The smallest maximizer is empty: no club pays. Tolls that remain make the savings still smaller.

### Three heat frontiers, numerical

For a coefficient \(C>0\) and a loss \(D\in(0,1/2]\), with \(x=1-2D\),

\[
H_C(D)=x\int_0^{2\operatorname{atanh} x}\exp\bigl(2\operatorname{asinh}(\sqrt{C}\cosh(z/2))\bigr)\,dz.
\]

The technology cost at stake \(W\) is \(\inf_{0<D\le 1/2}\bigl(H_C(D)+WD\bigr)\). The users in this table have stake 4, not the stake 6 of the menu above. Gross saving per user of an equal club of size \(m\), before any fan-out, is \(C(4)-C(4m)/m\). The three coefficients are the fast-jump value \(16/9\), the nonmagnetic value \(8/9\) under kinetic non-concentration (the \(\alpha=1\) case of \((16/9)\cdot 2/4\)), and the capped value \((16/9)\cdot 2/580\) (\(\alpha=1\), \(B_{\max}=24\)). The capped coefficient is the static-field bound in fixed dimension at least 2, over flat periodic and Euclidean geometries including products, for a common constant field, under \(\|F_0\|_\infty+\|f\|_\infty+\|\nabla f\|_\infty=o(\sqrt\nu)\). Quadrature and a grid-plus-local minimization give, to six digits:

| Frontier | Pair | Triple | Four | Least size whose gross saving exceeds \(0.13\) |
|---|---:|---:|---:|---:|
| Fast jump | 0.054850 | 0.108548 | 0.160638 | 4 |
| Nonmagnetic, \(\alpha=1\), kinetic non-concentration | 0.090106 | 0.175615 | 0.255293 | 3 |
| Capped field, dimension at least 2, common constant field, \(B_{\max}=24\) | 0.304537 | 0.516026 | 0.666045 | 2 |

These digits match the unverified note’s printed row. They are not proved rationals. The tolerance in the checker is \(5\times 10^{-5}\). The integral \(H_{16/9}(0.35)\) equals \(1.714907\). The integrand at \(z=0\) is 9.

The fan-out \(0.13\) per member was chosen for the illustration. Any per-member charge strictly between the jump triple and the jump quadruple, hence also above the nonmagnetic pair and below both the nonmagnetic triple and the capped pair, sorts the three frontiers into widths 4, 3 and 2. The number \(0.13\) is one point in that interval. It was not fit to an observation. The widths 4, 3 and 2 are illustrations from this quadrature, not measured prices. On these three computed curves the gross saving per user increases with club size. A general concave technology only guarantees that the saving never decreases, and a linear technology saves zero at every size. These optima are limits of the named heat models, not a finite machine menu.

### Counts from the checker

Exact rational checks, all inside the hypotheses unless noted:

- the four-user menu, both tolls, the per-draw cap, the wider-later unanimity game, the tie, the three-user dues gap \(F(O)=1\), \(F(N)=-8\), and the five-user cost menu with opening width 2 and \(r_*=3\)
- 2400 cost-model draws on 4, 5 and 6 users (positive stakes, a flat menu, a perfect row, zero dues, dues large enough that no club pays, equal users, zero tolls, and non-laminar coverage tolls)
- 800 convex games on 3 to 6 users, as nonnegative combinations of unanimity games on sets of size at least 2, plus an arbitrary modular part
- on all 3200 of those draws: one terminal club at each width, nested, inside the smallest maximizer, and equal to it exactly for widths at and above \(r_*\)
- the core inequalities, the strict entrant gains, the nonnegative prices on the cost-model draws, and the crossing test: every draw with at most 5 users, and the 160 six-user cost draws whose seed is divisible by 5. They were not run on the other 640 six-user cost draws or on the 200 six-user convex games. On the walks that ran, the cap of 8000 paths was not hit
- 800 comparisons of a subtree headcount recursion against exhaustive search of the least improving block

Of the 2400 cost-model draws, 250 had a nonempty smallest maximizer. Their widths were 2 (166), 3 (61), 4 (15), 5 (5) and 6 (3). None of those 2400 had a later cut wider than its opening block. That zero is a sample fact. The five-user menu above is a cost-model case in which the later cut is wider.

The network counterexample, outside supermodularity, ends at two clubs, as proved above. No inside-hypothesis draw produced another terminal set, an insider block, or a cheaper crossing.

The headcount recursion, for a fixed technology row, stores the best sum of \(b_i-h_i-d w_i\) minus newly used tolls for each number of additions in a subtree, then subtracts a toll once when the subtree is newly used. It matched exhaustive search on those 800 trees and on the four-user examples. That is a check of the implementation (**NUMERICAL**), not a second theorem.

## 2. Interface

### Theorem

A component has a finite menu of plans. Plan \(i\) induces a probability vector \(p_i\) on a finite set of outcomes that the parent’s continuation can score, and an expected internal charge \(c_i\) that is not charged again downstream. One shared draw at the start may mix the plans. The component may also waste charge. The convex upper set is

\[
\mathcal E=\operatorname{conv}\{(p_i,c_i)\}+\{(0,t):t\ge 0\}.
\]

A continuation is a bounded charge vector \(v\) on the same outcomes. The component’s minimized cost is \(\min_i(c_i+p_i\cdot v)=\min_{(p,c)\in\mathcal E}(c+p\cdot v)\).

**PROVED.** Two such components have the same minimized cost for every continuation \(v\) if and only if their upper sets agree. The same sets then have the same minimum under any common linear constraint on \(p\), including a cap on one coordinate, and the cheapest charge at a target \(p\) is the lowest \(c\) with \((p,c)\) in the set.

The “if” direction is immediate: the minimum is a function of the set. For the “only if” direction, suppose a point \(x=(p_x,c_x)\) lies in one set and not in the other. The other set is closed and convex in a finite-dimensional space, so a nonzero linear functional strictly separates \(x\) from it (Rockafellar, *Convex Analysis*, 1970). Write the functional as \((v,\mu)\) on \((p,c)\). Upward closure in the charge forces \(\mu\ge 0\): a negative coefficient would send the functional to \(-\infty\) along the ray. If \(\mu>0\), divide by \(\mu\). The normalized functional is a continuation, and the two minima differ. If \(\mu=0\), the separation is really a separation of \(p_x\) from the compact convex hull of the other menu’s probability vectors. A large multiple of that separating direction, used as a continuation, makes the gap dominate the bounded charges, so the minima differ again. Adding a constant to every coordinate of \(v\) adds that constant to every probability-weighted cost and does not change which component is cheaper; a large enough constant makes the continuation nonnegative.

Mixing is the shared draw over the legal menu. For the same complete deterministic profiles, independent private randomization gives products inside the public convex hull; it cannot splice incompatible rows. On the rows \((\mathrm{risk},\mathrm{cost})=(0,2)\) and \((1,0)\) with cap \(1/2\), the equal mixture costs 1 and the only feasible pure row costs 2. The argument above is for finite one-shot joint outcomes, one shared draw, and caps on outcome probabilities. It does not extend to interactive histories. If the parent acts during the play and the component sees those actions, the object to export is a controlled kernel that is consistent across histories, not one unconditional upper set. That dynamic case is not proved here.

### Examples where one number is not enough

**Stake mismatch.** Outcomes are scored by the probability \(q\) of a high loss. One component has a noisy plan \((q,c)=(1/2,0)\) and an accurate plan \((0,3)\). At a continuation slope of 2 the noisy plan costs 1 and the accurate plan costs 3, so the minimized number is 1 and the selected plan is the noisy one. At slope 10 the accurate plan costs 3 and the noisy plan costs 5. A second component has only the noisy plan. Both report the number 1 at slope 2. At slope 10 their minima are 3 and 5. Passing the slope-2 winner into the slope-10 parent costs 5, not 3. The upper sets differ, and the theorem’s continuation separates them.

**Common versus exclusive.** Two parts each have an outage with probability \(1/2\), at total charge 2. If the outages are the same draw, the joint blackout has probability \(1/2\). If they are mutually exclusive, the joint blackout has probability 0. A parent cap of \(1/4\) on joint blackout leaves the common design with no feasible plan and leaves the exclusive design feasible at charge 2. The one-number summary, “each outage has probability \(1/2\), charge 2”, agrees. The joint upper sets do not: a positive price on blackout separates them.

**Nonrectangular menu.** Legal plans produce \((1,1)\) at charge 1 or \((0,0)\) at charge 0. The parent pays 0 for the outcome \((1,0)\) and 10 otherwise. The legal minimum is 10, from \((0,0)\). A product of the separate bit menus offers \(a=1\) at charge 1 and \(b=0\) at charge 0, and prices \((1,0)\) at 1. That outcome is not on the menu. The witness recovered from the upper set is a legal plan. It does not read a sibling bit that the component was not given.

**Charge counted once.** On the copy plan below, the internal charge is 1 and the decision loss is 0, so the parent total is 1. Adding the internal charge a second time yields 2, which does not match the joint ledger.

**Tiny direct check.** A child may stay quiet (error probability \(1/2\), charge 0) or copy the bit (error 0, charge 1). At stake 4 the direct minimum is the copy plan, total 1. At stake 1 it is the quiet plan, total \(1/2\). Minimizing \(c+4q\) over the exported pairs returns the same 1, and the witness is the copy plan. Exporting only the stake-1 winner into the stake-4 parent returns the quiet plan and total 2.

On 300 random menus with a one-dimensional probability, duplicating the menu preserved the upper set and the support values on slopes \(-4,\ldots,8\). Lowering the charge of a point that actually sat on the lower boundary left the upper set, and an explicit slope produced from the strict inequalities separated the support values. Adding a dominated point (same probability, higher charge) did not change the set.

## 3. Prior art

**KNOWN, and not this theorem.**

- A supermodular (convex) cooperative game has a nonempty core, and the core is the convex hull of the greedy marginal vectors (Shapley, *International Journal of Game Theory* 1:11–26, 1971, doi 10.1007/BF01753431). That stabilizes a coalition once it exists. It does not give the least number of outsiders who must enter together, and it does not say that every order of size-capped strict offers ends at the same club.
- The maximizers of a supermodular set function form a lattice (Topkis, *Operations Research* 26:305–321, 1978, doi 10.1287/opre.26.2.305). The existence of \(O\) is that fact. Topkis’s theorem is about isotone optimizers of a parameterized submodular minimization, not about a width-capped offer protocol.
- Milgrom and Roberts (*Econometrica* 58:1255–1277, 1990, doi 10.2307/2938316) bound Nash equilibria, rationalizable play and adaptive learning in noncooperative games with strategic complements. Those bounds are not \(R_r\) and not \(r_*\). The protocol here is a cooperative offer rule with a hard cap on how many outsiders may enter at once.
- Sprumont (*Games and Economic Behavior* 2:378–394, 1990, doi 10.1016/0899-8256(90)90006-G) shows that a convex game has a population-monotonic allocation scheme; the extended Shapley value is one. Incumbents not losing when the club grows is that property along one path. The equal split of a simultaneous block, and the proof that it stays in the core of the current club, is elementary and is written above; it is not in general the Shapley value. Two identical users with \(C(W)=\min(W,1)\), unit stakes and no dues or tolls enter together and split 1 equally, which is their Shapley share, even though the block has size 2.
- Moulin and Shenker (*Economic Theory* 18:511–533, 2001, doi 10.1007/PL00004200) study strategy-proof cost shares for a submodular cost. Budget balance and efficiency come apart. The protocol here assumes public savings and acceptance of a strict gain. It does not claim that users report stakes truthfully.
- Feigenbaum, Papadimitriou and Shenker (*Journal of Computer and System Sciences* 63:21–41, 2001, doi 10.1006/jcss.2001.1754) already treat a priced delivery tree. When each user has a fixed path, the tree cost is monotone and submodular, which is the toll half of the supermodularity proof, and their marginal-cost mechanism selects a welfare-maximizing receiver set directly. Selecting that set by an unconstrained optimization does not require, and does not analyze, a cap on how many users may enter at once.
- Tanino, Moritani and Tatsumi (*Journal of Nonlinear and Convex Analysis* 9:273–281, 2008) form coalitions in a convex game from the population monotonicity of random-order values. The top-coalition partition is stable. There is no cap on simultaneous entry and no cut formula.
- Chen, Teng and Zhang (arXiv 1805.04436, 2018) define supermodular width as the size of the largest set that is needed before some marginal value jumps. That is a property of a set function. It is not \(r_*\), which is the least width of this protocol on the smallest maximizer.
- Club theory in the sense of Buchanan (*Economica* 32:1–14, 1965) asks how large a sharing group should be when the shared good congests. Congestion can destroy the concavity of \(C\). The width \(r_*\) is a different number: how many people must be able to commit at once for the strict-gain protocol to reach the cheapest club.

**What this note adds, and what it does not add.** The cut formula and the order-independence of \(R_r\) were not found stated in the sources above. Once \(F\) is supermodular and the offer rule is the one in §1, both are elementary; the proof does not use a technique beyond supermodularity, the lattice of maximizers, and the core inequalities. A search of those sources is not a proof that no other paper states the formula. The application in this repository is the judgment menu \(C(W)\) together with delivery tolls, and the exact four-user widths. The square-root club already proved as M6 (`theory/swarm-2026-11-27/MERGE.md`) is the special case of a concave technology with a due and no link tolls, and it identifies the stable groupings, not the entry width.

The interface statement is the support function of an epigraph, specialized to a finite menu and a parent continuation. The separation step is standard. The examples show why the parent cannot replace the upper set by the child’s minimized number, by a marginal outage probability, or by a product of coordinate menus.

## 4. Reproduce

```text
python3 theory/bridge-2026-12-14/code/bridge/formation_interface_checks.py
```

The script uses only the standard library. It exits 0 and prints `BRIDGE CHECKS PASS` when every inside-hypothesis check holds, the network counterexample has two terminal clubs, the interface examples match the fractions above, and the three gross-saving rows match the table to the stated tolerance.
