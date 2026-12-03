# A contextual event history without dynamical projection

For any finite circuit with specified interaction events, one can assign a single realized history of those events, recover every still-encoded pointer with probability one, and keep the unconditioned unitary prediction including interference. The construction below quantifies exactly how much an earlier branch prediction must change when a later measurement resolves interference. It is an additional stochastic law for a specified circuit and record algebras. Original RQM does not supply that law or single out these algebras. The distinction matters for the interpretation of the cross-perspective links of Adlam and Rovelli. [Adlam & Rovelli](https://arxiv.org/abs/2203.13342) · [Laudisa & Rovelli, *Relational Quantum Mechanics*](https://plato.stanford.edu/archives/sum2026/entries/qm-relational/)

## Physical inputs and event ontology

Specify an initial operational preparation \(\rho_0\), isometric gates \(U_t\), the actual ordering of interaction cuts, and the commuting records read at each cut. A joint PVM \(P_x^t\) describes all designated records at cut \(t\), extended by the identity on unexamined spectators. Degenerate, coarse records are allowed. The cuts refer to actual interventions or record interactions; the model assigns no outcomes to unperformed, incompatible alternatives. A known fresh memory can be included as an isometric input on its ready subspace. More generally restrict the input to a prepared code invariant under the input record PVM. All effects on that code have the corresponding compression. Purification, adding environments and a final readout include finite instruments. Classically controlled gates can be implemented coherently, with the controlling physical register included for as long as it is used. Physical records must also be kept when modeling an experiment which publishes their statistics.

**Memory convention at every cut.** Include as bookkeeping labels all still-encoded earlier carriers for which historical recovery is claimed, even when the new interaction has a single outcome and nobody interrogates those carriers. Transporting an existing label is not a new experienced flash. Append the actual newly registered labels and take a joint commuting refinement; when an operation destroys the final carrier its old value remains in the mathematical history only. This extra bookkeeping distinguishes an unnoticed but intact memory from an erased one. The construction applies when the actual flash labels admit the indicated refinement with all physically preserved carriers; incompatible putative readouts at the same cut require separate contexts.

Propagate the reference density as \(\rho_{t+1}=U_t\rho_tU_t^\dagger\) independently of the flashes. At each cut realize one value \(X_t=x\); its assigned physical location and time come from the specified interaction. Once realized each event belongs to the actual history, even if every memory of it is subsequently erased. A probability distribution over these histories is not an ensemble of physically collapsed joint density operators. A global preparation description enters the law as operational input. Interpreting it as a universally preferred ontic wavefunction would be an additional choice. State-independent, Lorentz-covariant event selection, independent stochastic locality at spacelike separation and invariance under arbitrary insertion of additional flash cuts are not requirements satisfied by this finite-circuit construction. Quantum-equilibrium hidden histories and the preservation of uncoupled blocks have earlier explicit realizations. [Aaronson](https://arxiv.org/abs/quant-ph/0408035) · [Dürr, Goldstein, Tumulka & Zanghì](https://arxiv.org/abs/quant-ph/0407116)

## The one-step law and its sharp cost

At one step denote the old record PVM by \(P_x\), the new one by \(Q_y\), and the gate by \(U\). Write
\[
 p_x={\rm tr}(P_x\rho),\quad q_y={\rm tr}(Q_yU\rho U^\dagger),\quad
 L_{xz}={\rm tr}(Q_z U P_x\rho P_x U^\dagger),\quad
 \bar q_z=\sum_x L_{xz}.                                             \tag{1}
\]
The nonnegative array \(L\) has row sums \(p\). Its rows describe the *hypothetical* readout after physical dephasing at the old flash. Its column sums can disagree with \(q\).

Build a bipartite graph on the two sets of record values using the nonzero blocks \(Q_yUP_x\), on the prepared input code if applicable. Its connected components \(C\) define exactly conserved sectors: \(Q_C U=U P_C\), with \(P_C,Q_C\) the sums on each side. Thus \(q(C)=\bar q(C)=p(C)\). In each component, couple the two nonnegative column laws \(\bar q,q\) by a transport \(T_{zy}\). First put \(\min(\bar q_y,q_y)\) on each diagonal. Then transfer residual supply to residual demand. If the device declares a registration or approximate copy label \(\beta(y)\), do this first within each common \(\beta\) and then across the remaining labels, always inside \(C\). Multiple approximate records can form one tuple. A specific symmetric rule for a partial transfer between residual arrays \(s_i,d_j\) is \(s_i d_j/\max(\sum_i s_i,\sum_j d_j)\) if the denominator is nonzero. This moves the smaller total mass exactly. The resulting coupling minimizes both the total probability that \(z\ne y\) and, inside each \(C\), the probability of a \(\beta\) mismatch.

Set the actual joint flux and transition to
\[
 F_{xy}=\sum_{z:\bar q_z>0}L_{xz}\,\frac{T_{zy}}{\bar q_z},
 \qquad K(y\mid x)=F_{xy}/p_x\quad(p_x>0).                         \tag{2}
\]
Zero-mass conditionals can be chosen arbitrarily. Start \(X_0\sim p^0\) and apply (2) in temporal order. Since \(F\) has row sums \(p\) and column sums \(q\), induction gives precisely the uncollapsed Born marginal at each cut. Decisions at later cuts do not enter earlier steps. A transition after an erased flash depends on the surrounding circuit and the preparation. Equation (2) does not identify a hidden row with the instrument obtained by physically measuring and storing \(x\).

Let \(d_{\rm TV}(a,b)=\frac12\sum_j|a_j-b_j|\). Among **all** stochastic kernels with the prescribed old and new Born marginals,
\[
 \min_{pK=q}\sum_{x:p_x>0}p_x\,d_{\rm TV}
       \big(K(\cdot\mid x),L_{x\cdot}/p_x\big)
       = d_{\rm TV}(q,\bar q).                                      \tag{3}
\]
The triangle inequality gives the lower bound. Equations (1)–(2) couple a branch output \(z\) and an actual output \(y\) with disagreement exactly \(1-\sum_y\min(q_y,\bar q_y)\), also after decomposing into components. Conditional total variation is bounded above by conditional disagreement. Averaging proves equality. Thus **all** old fine-record conditional Lüders predictions are simultaneously possible at this particular future PVM and preparation iff \(q=\bar q\). For all preparations this equality holds iff each compressed Heisenberg effect \(U^\dagger Q_y U\) commutes with every \(P_x\): the difference vanishes against every density iff the effect equals its block-diagonal part. Individual states can also cancel the interference terms accidentally. The criterion concerns the designated measurement; it does not make all other observables jointly definite.

## If every individual transition must have quantum support

There are two different requirements. Equation (2) preserves every exact **record sector expressible on the two PVMs**, including a perfectly copied register. Within one connected component it can assign positive \(F_{xy}\) even when \(Q_y U P_x=0\). A stricter history law forbids each such edge separately. It is always feasible, even with the smaller support
\[
                {\cal E}=\{(x,y):L_{xy}>0\}.
\]
For a set \(I\) of input labels let \(N(I)\) be its neighbors in this support. Purify \(\rho\) to \(\Psi\), leaving the reference implicit, and write \(w_I=UP_I\Psi,\ w=U\Psi\). Then \(Q_{N(I)}w_I=w_I\), because \(L_{xy}=\|Q_y U P_x\Psi\|^2\). Also \(w_I\perp w_{I^c}\). Therefore \(q(N(I))=\|Q_{N(I)}w\|^2=p(I)+\|Q_{N(I)}w_{I^c}\|^2\ge p(I)\). These are the fractional Hall inequalities. Apply max-flow/min-cut to source-to-row capacities \(p_x\), allowed row-to-column arcs of capacity one, and column-to-sink capacities \(q_y\). Every cut has capacity at least one, so a supported coupling exists. Structural support \(\{Q_y U P_x\ne0\}\) can instead be used for a preparation-independent graph.

For either support, the **exact optimal mean conditional cost** is the finite LP
\[
 \min \sum_{xy} d_{xy},\quad F_{xy},d_{xy}\ge0,\quad
 F{\bf1}=p,\quad F^T{\bf1}=q,\quad
 F_{xy}=0\ \text{off the support},\quad d_{xy}\ge F_{xy}-L_{xy}.
\]
The cost is \(\sum(F-L)_+=\tfrac12\sum|F-L|\). Equivalently give each allowed edge a free capacity \(L_{xy}\) and a parallel unit-cost excess arc. A fixed tie-break among minimizers, for instance the unique least squared-norm \(F\) on the optimal face, defines a history kernel. It remains contextual, causal in the circuit ordering and Born-equivariant. Its cost is at least (3), and vanishes iff \(q=\bar q\) since \(L\) itself then satisfies all constraints.

**Strict four-dimensional example.** Use \(\Psi=(1,1,1,1)/2,\ U=H\oplus H\), with \(H\) the normalized Hadamard, and the four old coordinate projectors. The new records are \(\ell=\{1\},m=\{2,3\},r=\{4\}\). Then \(p_x=1/4,\ \bar q=(1/4,1/2,1/4),\ q=(1/2,1/2,0)\). The first two rows of \(L\) have weights \((1/8,1/8,0)\) and the last two have \((0,1/8,1/8)\). All rows are in one connected component. Equation (2) puts weight \(1/8\) on each forbidden edge from a last row to \(\ell\), yielding the unrestricted cost \(1/4\). On the support, the first two rows must go entirely to \(\ell\) and the last two entirely to \(m\). The unique supported coupling costs \(1/2\). These two hidden-history extensions have identical observable Born marginals and agree on every permanently preserved label.

## Exact and approximate pointer recovery

Suppose old label \(b(x)\) is nondestructively encoded in a new label \(\beta(y)\), meaning
\[
 Q_{\beta\ne b(x)}\,U P_x=0
\]
on the prepared code. Every edge of the graph preserves this label. Hence each component fixes it, and \(b(X_t)=\beta(X_{t+1})\) almost surely. This holds simultaneously for any number of exactly preserved or relabeled records, without declaring any special priority. It covers a copy from a memory \(O\) to \(R\) on its ready subspace even if different labels apply arbitrary unitaries or isometries to a spectator lab. For an ideal readout,
\[
 V(|a\rangle_O|{\rm ready}\rangle_R|\xi\rangle)
  =|a\rangle_O|a\rangle_R V_a|\xi\rangle
\]
for every \(\xi\), with the corresponding subspace-intertwining condition for degenerate records. Linearity includes entangled superpositions of \(a\) and \(\xi\) and an arbitrary untouched reference. By induction the original flash can be recovered after any number of exact handoffs. A protected tuple can include previous comparison results as well as an agent's own memory.

There is a dimension-independent error estimate. Suppose on the prepared domain a unitary or isometric device satisfies \(\|U-V\|\le\delta\), where \(V\) is an ideal transfer of all the declared labels \(b(x)\) into \(\beta(y)\). Use the tuple of these labels in the transport. For a copy reporting both \(O\) and \(R\) take the old label \((a,a)\) and the new pair \((a_O,a_R)\). Then
\[
 \Pr[b(X_t)\ne\beta(X_{t+1})]\le \min(1,\delta+2\delta^2).          \tag{4}
\]
To see this, first draw \((x,z)\) from \(L\). The wrong-label probability is at most \(\delta^2\), because the wrong-sector amplitude on each old block is bounded by \(\|(U-V)P_x\|\). In each exact graph component \(C\) of positive probability use the input \(\rho_C=P_C\rho P_C/p(C)\). The actual conditional output coarse-label law comes from \(U\rho_C U^\dagger\), by exact conservation of \(C\). Its total variation from the input \(b\)-law in this component is at most \(\delta\): purify \(\rho_C\), compare the two isometric outputs in vector norm, then use trace distance and measurement contraction. The same comparison for the auxiliary branch law \(\bar q\), using its wrong-label probability, costs at most \(\delta^2\). The prioritized residual transport therefore creates at most \(\delta+\delta^2\) more wrong-label probability. This proves (4), even if other old fine labels are erased and their interferences are large inside each coarse block. Tensoring the device with an identity preserves its norm error. Several approximate handoffs obey the sum bound on the chance of any failure, without independence assumptions.

For clarity, the error bound (4) belongs to the sector-preserving construction (2). The following optional **capacity-constrained edge-supported** variant gives its own explicit robustness certificate. Put \(A_{xy}=\langle U\Psi,Q_y U P_x\Psi\rangle\) with the purification above and impose \(F_{xy}\le c_{xy}=\max(L_{xy},2|A_{xy}|)\) in the supported LP. These capacities vanish off \({\cal E}\). They are feasible: for subsets \(I\) of old and \(J\) of new records set \(u=UP_I\Psi,\ v=Q_J U\Psi,\ w=U\Psi\). Expanding \(\|w-u-v\|^2\ge0\) gives \(p(I)+q(J)-1\le 2\Re\langle v,u\rangle\le\sum_{I,J}c_{xy}\), the max-flow cut condition. Since \(|A_{xy}|\le\sqrt{q_yL_{xy}}\), every such flow satisfies, for the near-copy experiment,
\[
 \Pr[b(X_t)\ne\beta(X_{t+1})]\le
       \min(1,\delta^2+2\sqrt{n_{\rm old}}\,\delta).
\]
Indeed \(\sum_{\rm wrong}L_{xy}\le\delta^2\) by isometry closeness and \(\sum_{\rm wrong}q_y\le n_{\rm old}\), where \(n_{\rm old}\) counts positive-probability old labels. Cauchy–Schwarz bounds the sum of the wrong capacities. This estimate depends on the number of registered labels but not the Hilbert-space dimension of an unregistered reference. The capped LP can have a different optimum from the simple support LP. When \(q=\bar q\), all three constructions admit \(F=L\).

**Several-step CPL.** At each cut suppose the carried old record propositions form a commuting algebra \(\mathcal A_t\) contained in the chosen PVM algebra. It suffices to track the tuple labeling its joint atoms \(b_t\). Suppose every intervening gate intertwines each such atom with its next physical encoding on the prepared code, including any deterministic bijective relabeling. A new copy can enlarge the tuple by an equal component; an additional unrelated outcome can refine the PVM. Every supported edge has equal old and new encoded labels, since the nonmatching blocks vanish, and every component of (2) has the same property. The joint probability of any broken handoff is zero at each step. A finite union over cuts gives a single probability-one event on which the entire carried algebra agrees throughout. This covers entangled spectators and overlapping comparisons as long as all *simultaneously claimed* retained flags at each cut have a common commuting refinement. If a carrier is destructively overwritten at some intervening flash, an endpoint agreement alone need not track the intervening event. No history value is inferred for an incompatible unchosen pointer basis. For an explicit three-cut identity experiment take a fair physical Z-bit, an intervening operation whose newly reported outcome is constant, and a final rereading of Z. Carry the original bit as a bookkeeping label at that middle cut. Both transport steps are then diagonal on it and agreement is certain. If the middle cut is incorrectly represented by the singleton alone, the Markov construction forgets the bit and assigns agreement probability one half, although the physical register never changed.

## Conditional predictions that an agent can test

If an earlier record \(b\) has a surviving faithful carrier all the way to a later comparison, the historical value equals that carrier. For an additional final commuting record \(y\), conditioning on \(b\) therefore gives exactly the normalized joint Born law of the two present records. More explicitly, total intervening isometry \(W\) intertwining old \(P_b\) with final \(\widetilde P_b\) gives
\[
 \Pr(y\mid b)=\frac{{\rm tr}(Q_y\widetilde P_b W\rho W^\dagger)}
                         {{\rm tr}(P_b\rho)}
             =\frac{{\rm tr}(Q_y W P_b\rho P_b W^\dagger)}
                         {{\rm tr}(P_b\rho)} .
\]
This theorem applies to any still-encoded tuple and any later measurement performed on arbitrary spectators while preserving it, including a common observer comparing two entangled labs. It depends on actual preservation at every flash handoff if the asserted equality is *historical*. A calculation referring only to compatible present readouts needs just their single-cut Born law. The local branch state is thus fully predictive for interventions retaining the agent's conditioning evidence. Exporting it as a prediction conditioned on an inaccessible erased flash for every later interference test introduces the obstruction in (3).

For instance, a friend coherently correlates \(S\) and \(O\) into \((|00\rangle+|11\rangle)/\sqrt2\); the recorded \(O\) flash is a fair bit. An outside experimenter reverses the copy gate and measures \(X\) on \(S\). The \(+\) outcome has probability one. Conditional on the inaccessible older flash, this actual \(+\) remains certain for both rows. A physical global projection at the friend cut would have predicted \(1/2\) instead. Equation (3) gives exactly \(1/2\) as the unavoidable mean change from the branch predictions. If an isolated register has retained a perfect orthogonal copy of that old result, the same reversal and readout on the *other* systems yields \(+\) with probability \(1/2\); the register still returns the exact flash. More generally residual normalized marker states of overlap \(\gamma\) yield \(p_+=(1+\Re\gamma)/2\) in this phase convention and discrepancy \(|\Re\gamma|/2\).

The model assigns one history to the actual context. Different incompatible measurement settings can require different transports and different joint histories; a local, setting-independent factorization has not been postulated. A theory also requiring a single probability space realizing every contextual branch rule, or every erased factual conditioning as a universally usable quantum state, faces additional no-go constraints. The construction is an existence result under stated operational restrictions and a sharp diagnosis (3) of one obstruction to strengthening them. [Markiewicz & Żukowski](https://arxiv.org/abs/2312.07056) · [Open problems in RQM](https://arxiv.org/abs/1710.07556)

**Reproduction.** Run **python3 -I verify_history.py** (standard library). The [output](history_output.txt) checks the minimal discrepancy, exact copy with an entangled spectator and interference inside its erased fine labels, perturbed copies, and the friend's reversal with partial or perfect surviving evidence.
