# Acceptance test 2: the finite solver emits only legal plans and misses none, in its declared format (10 Dec 2026)

**The plain version.** For any problem written in the solver's tree format, two things hold. Everything it hands back is a plan the parts could actually carry out, and replaying that plan outside the solver gives exactly the numbers it reported. And no plan in the format's class is overlooked: every one of them is matched or beaten, on cost, loss and risk at once, by something on the solver's list. Both directions hold for deterministic plans and for a public draw over complete plans. They fail, as the format already says, for a fresh private coin at a choice a part can meet twice on one path. The counterexample is below.

This is a proof about `tools/design_solver.py` at main `69fde85a` (Theorem D's construction, `CORE.md:27-29`; the earlier sketch is at `theory/design-solver-2026-12-08/NOTE.md:15-19`). `tools/test_compilation.py` checks every step of the proof on seeded random cases. It does not verify the Python interpreter or the exact-fraction library.

## The declared class

The input format is set out at `tools/design_solver.py:5-18`. `normalize` (`:83-106`) accepts only exact fractions, chance branches that are nonnegative and sum to 1, nonempty menus, 0/1 ruin flags and a task root. `infosets` (`:130-149`) refuses a set whose nodes offer different action labels. `solve` refuses a negative stake (`:403-404`). Write \(\mathcal I\) for the information sets and \(A(I)\) for the menu at \(I\).

- A **deterministic legal plan** is a map \(\sigma\) with \(\sigma(I)\in A(I)\) for every \(I\in\mathcal I\). The part choosing at a node sees only the name \(I\) (`:8-11`), so a function of \(I\) uses exactly the observations the specification declares legal. If a set is mis-declared, for example one that gives a part information it could not have by the deadline, that is a modelling error the solver cannot see. Acceptance test 1 covers that.
- A **public lottery** (`"lottery": true`) is a finite-support distribution over deterministic legal plans, drawn once before play and seen by all. It is the only randomness in the declared class (`:26-29`).
- The **row** of a plan, \(v(\sigma)\), is its expected (charge, loss, ruin) for each task, path-weighted as in `evaluate` (`:271-289`). A row \(u\) **represents** \(v\) if \(u\le v\) in every coordinate.

## Direction 1: everything emitted is legal and replays exactly

**Claim S.** Every row \((v,\text{wit})\) returned by `all_rows` (`:247-256`) has a witness that assigns each information set at most once, from its own menu. Every completion \(\sigma\) of the witness (any legal action at the sets it omits) has \(v(\sigma)=v\).

*Proof.* `plan_enumeration` (`:152-161`) grows a set \(E\) of enumerated sets until the rest has perfect recall. Here perfect recall means that every node of a non-enumerated set carries the same sequence of earlier (non-enumerated set, action) pairs, with every branch of the enumerated sets kept (`:164-198`). Each round adds at least one new set, because the sets it adds are read off sequences that contain only non-enumerated sets. So the loop stops after at most \(|\mathcal I|\) rounds. For each assignment of \(E\), `frontier` (`:206-244`) runs `solve_group`.

(i) *One call per sequence.* The root call collects the items whose non-enumerated sequence is empty. The call made for group \(I\) and action \(a\) collects exactly the nodes reached after \((I,a)\) without passing another non-enumerated decision. By induction, every decision node met inside a call has the call's sequence \(s\), and distinct calls have distinct sequences. Under perfect recall, all nodes of a set share one sequence, so all of its nodes with positive weight lie in one call and form one group. The one action chosen for the group is therefore applied at every node of the set. The witness is consistent, including for a set met on several branches.

(ii) *No set in two summed groups.* `minkowski` (`:125-126`) concatenates the witnesses of different groups of one call. The sets below \((I,a)\) carry sequences that extend \(s+(I,a)\), and those below \((I',a')\) extend \(s+(I',a')\). Perfect recall gives each set one sequence, so the two collections are disjoint. A set met twice on one path has two sequences, so it is enumerated and never appears in a witness from the backward pass. The enumerated sets are prepended once, with legal labels (`:252-255`).

(iii) *Values.* Leaves add `weight × (charge, loss, ruin)` with the weight being the product of chance probabilities along the path (`:216-228`). That is `evaluate`'s weighting. A set reached only with weight zero is omitted from the witness and contributes zero under every completion.

`prune` (`:114-122`) drops rows but never changes one. ∎

**Claim S′ (objectives).** The deterministic answer is a row meeting every cap (`:422-425`, `:455-459`). The single-cap lottery is one row, or two rows with weights \(q,1-q\in[0,1]\) (`:367-394`). Its mixed risk is at most \(\epsilon\) by construction, and it carries a price \(\lambda\ge0\) for which \(j+\lambda(r-\epsilon)\ge V\) is asserted on every row (`:439-440`). A task family's lottery is a basic feasible solution of an equality system that forces the weights to be nonnegative and sum to 1 and each task's risk to stay within its cap (`:467-498`). So every emitted lottery is a public draw over legal plans that meets its caps. ∎

## Direction 2: every legal plan has a representative

**Claim C.** For every deterministic legal plan \(\sigma\), some returned row \(u\) has \(u\le v(\sigma)\).

*Proof.* Fix \(\sigma\). Its restriction to \(E\) is one of the enumerated assignments. Inside `frontier`, by induction on calls from the leaves up: a call's contribution under \(\sigma\) is its constant (the leaves it collects) plus, for each group \(I\), the contribution of the call for \((I,\sigma(I))\). That call's rows contain a representative of its contribution, by the induction hypothesis. The group's options are the union over actions, so they contain it too, and then `prune` keeps a representative of every row it drops. Sorting by coordinate sum (`:116`) puts any \(u\le v\) with \(u\ne v\) strictly earlier. So the kept list holds some \(k\le u\le v\), and dominance is transitive. Representatives add under the Minkowski sum: \(u_1\le v_1\) and \(u_2\le v_2\) give \(u_1+u_2\le v_1+v_2\). The final `prune` over all assignments (`:256`) keeps a representative of each. ∎

**Consequences.** Every objective the solver offers is monotone in each coordinate when \(w\ge0\): \(c+wd\), an upper cap on \(r\), the worst cost over tasks, and the worst regret against fixed baselines. So minimizing over the returned rows gives the same value as minimizing over every legal plan, and a cap is infeasible on the rows exactly when it is infeasible for every plan. A public lottery over plans is represented by the same lottery over their representatives, which is no worse in every coordinate. The single-cap price certificate then bounds every lottery: if \(E_q r\le\epsilon\), then \(E_qJ\ge E_qJ+\lambda(E_qr-\epsilon)\ge V\). The infeasible family case carries a Farkas multiplier (`:487-494`).

## What the tests check

`tools/test_compilation.py` covers 120 seeded random trees (at most seven information sets, labels reused on purpose) and 30 seeded two-task families. In both:

- every row's witness is legal and assigns no set twice, and **every** completion replays to its row through `evaluate`, outside the optimizer;
- **every** complete legal plan, enumerated directly, is represented;
- the deterministic and lottery values equal brute force at caps 0, 1/4 and 1/2;
- lottery weights lie in \([0,1]\) and sum to 1, and the replayed mixture meets the cap and has the reported value;
- the price certificate holds against every complete plan.

The run asserts at least five trees of each kind it needs: a set met twice on one path, a zero-probability branch, an exact tie between plans, an infeasible cap, a lottery that straddles the cap, and a recall-breaking team.

## Where a direction fails

- **A fresh private coin at a set met twice on one path (completeness fails outside the class).** A part meets the same choice \(X\) twice on one path. Exiting at the first meeting costs 4, exiting at the second costs 0, and never exiting costs 3. Every deterministic plan and every public lottery costs at least 3, and the solver reports 3. Continuing with probability \(2/3\), drawn afresh at each meeting, costs \(\tfrac13\cdot4+\tfrac29\cdot0+\tfrac49\cdot3=8/3\). This is Piccione and Rubinstein's absent-minded driver (1997), written in costs. It is `test_fresh_coin_at_a_revisited_set_is_outside_the_declared_class`. The format already excludes private randomization (`:29`; `CORE.md:29`). If such coins are legal for the real parts, the solver's value is an upper bound, not the optimum. When no set is met twice on a path, independent coins at the sets produce the same distribution of outcomes as a public lottery over complete plans. In that case they add nothing once `"lottery": true`. With `"lottery": false` and a cap, a coin can beat every deterministic plan: one choice, \((J,r)=(0,1)\) or \((1,0)\), cap \(1/2\), gives 1 deterministically and \(1/2\) with a coin. That is the declared deterministic class, not an error.
- **Ties are represented, not listed.** One witness is kept per row (`:115`). Another plan with the same row is considered but not returned. That is harmless for one objective and wrong for incentives, which is why `tools/strategic_design.py` compiles the unpruned table (`theory/strategic-design-2026-12-09/NOTE.md`).
- **Omitted sets.** A witness can omit sets reached with probability zero. Every completion has the same row, but not the same deviation incentives, so `deviation_check` refuses a partial plan (`tools/design_solver.py:556-578`).
- **Correct declaration is an input.** Legality is relative to the declared information sets, menus and deadlines. Whether those match the real system is acceptance test 1, not a property of the solver.
