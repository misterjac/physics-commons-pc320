# What a compound observer can combine

Two operational questions arise when several systems serve as one observer. First, can their protected records and conditional predictions for a common target all be read as marginals of one report? Second, if the constituents are identical calibrated meters, how often can their readings disagree within an actual joint readout? Both admit sharp tests. Neither presupposes that facts about unperformed experiments are absolute.

## A common report with quantum predictions

Fix one external checking perspective, a finite-dimensional target \(S\), one preparation, and a time before any subsequent test on \(S\). Component \(j\) claims a record \(a\) with probability \({\rm tr}\,\sigma_{j,a}\) and predicts the joint probability of this report and later test effect \(E\) as \({\rm tr}(E\sigma_{j,a})\). The \(\sigma_{j,a}\) are positive subnormalized states. Allow all test effects on \(S\), with no choice-dependent dynamics between the reports and the test. For a common unconditional target state one must have \(\sum_a\sigma_{j,a}=\rho\) independent of \(j\).

**Criterion.** A single classical tuple \(\boldsymbol a=(a_1,\ldots,a_m)\) with a conditional *quantum* prediction for every later target test reproduces every constituent's report precisely when the following finite semidefinite feasibility problem has a solution:

\[
 R_{\boldsymbol a}\succeq0,\qquad
 \sum_{\boldsymbol a:a_j=a}R_{\boldsymbol a}=\sigma_{j,a}
              \quad\text{for all }j,a.                                      \tag{1}
\]

Necessity follows by multiplying each tuple's conditional state by its probability and marginalizing. Tomography identifies the operators in (1). Sufficiency follows by assigning probability \({\rm tr}R_{\boldsymbol a}\) to the tuple and normalized state \(R_{\boldsymbol a}/{\rm tr}R_{\boldsymbol a}\) to each positive-probability event. For an explicit coherent implementation, purify each \(R_{\boldsymbol a}\) into a vector \(|r_{\boldsymbol a}\rangle_{SB}\) of squared norm \({\rm tr}R_{\boldsymbol a}\). A further observer may assign the pure superposition \(\sum_{\boldsymbol a}|\boldsymbol a\rangle_{\rm flags}|r_{\boldsymbol a}\rangle_{SB}\). Measuring the commuting flags and then \(S\) gives (1); interference measurements on the entire collection need their own conditional predictions. Conversely, if commuting flags coexist in an actual joint state, their joint readout supplies (1) directly. These constructions describe the tested correlations. They do not identify an external readout with a first-person event without an interpretation postulate.

Conjugating (1) by \(\rho^{-1/2}\) on its support is a bijection to joint POVMs for \(F_{j,a}=\rho^{-1/2}\sigma_{j,a}\rho^{-1/2}\). For a restricted test set one should require equality only on its linear span, allowing all positive operator completions compatible with those measurements. The full-tomography criterion is the established steering–joint-measurability equivalence, here applied to the operational content of a compound report. [Uola, Budroni, Gühne and Pellonpää](https://arxiv.org/abs/1507.08633)

For example, after an ideal \(Z\)-measurement of a balanced qubit in a coherent Wigner–friend laboratory, a friend who saw \(b\) assigns the measured qubit \(|b\rangle\langle b|\). An uninformed component can assign \(I/2\). The table \(R_{*,b}=|b\rangle\langle b|/2\) reproduces both descriptions. Comparing conditional with conditional or marginal with marginal matters. If instead a proposed composite must use a **single normalized state on the same information** to give *both* forecasts for every test, two distinct states \(\rho_1,\rho_2\) fail that demand. Its least possible worst-case error in any effect probability is \(\|\rho_1-\rho_2\|_1/4\), by the triangle inequality and their midpoint. For \(|b\rangle\langle b|\) and \(I/2\) it is \(1/4\). Riedel raises this distinction between combining facts, states and interaction probabilities explicitly in §8. [Riedel 2025](https://doi.org/10.1007/s10701-025-00853-2)

### A three-component obstruction with an exact error threshold

For \(m=2\) or \(3\) orthogonal Pauli axes let \(\rho=I/2\), \(0\le\eta_j\le1\) and
\[
 \sigma_{j,s}=(I+s\eta_j P_j)/4,\qquad s=\pm1 .
\]
Then (1) holds **if and only if** \(\sum_j\eta_j^2\le1\). If it holds take \(R_{\boldsymbol s}=2^{-m-1}(I+\sum_j s_j\eta_j P_j)\). Its nonnegative eigenvalues and its marginals verify sufficiency. For necessity write each positive member as \(p_{\boldsymbol s}(I+\boldsymbol r_{\boldsymbol s}\cdot\boldsymbol P)/2\) with \(|\boldsymbol r_{\boldsymbol s}|\le1\). Each marginal fixes \(\sum_{\boldsymbol s}p_{\boldsymbol s}s_j r_{\boldsymbol s,j}=\eta_j\). Multiply by \(\eta_j\), sum and use Cauchy–Schwarz to obtain \(\sum_j\eta_j^2\le\sqrt{\sum_j\eta_j^2}\). The noisy-Pauli compatibility threshold is known. [Heinosaari, Reitzner and Stano](https://arxiv.org/abs/0811.0783)

At \(\eta_j=2/3\), every two constituents' reports have a positive joint quantum-state table, while no table combines all three. For equal visibility \(\eta\), the minimum operational distance to any combined prediction is exactly
\[
 \inf_{\text{tables }R}{1\over2m}\sum_{j,s}
  \left\|\sigma_{j,s}-\sum_{\boldsymbol u:u_j=s}R_{\boldsymbol u}\right\|_1
  ={1\over2}(\eta-1/\sqrt m)_+.                                      \tag{2}
\]
The table with all visibilities clipped to \(1/\sqrt m\) attains the upper estimate. On any table the score \(\sum_{j,s}{\rm tr}(sP_j R_{j,s})/m\) is at most \(1/\sqrt m\) by the Bloch-vector argument. On the given reports it equals \(\eta\). The score difference is bounded by twice the displayed distance by trace duality. This proves sharpness.

These constituent descriptions are individually realizable: measure the transpose of \(F_{j,s}\) on one member of a Bell pair and use the other as \(S\). The transpose handles the sign of the \(Y\) matrix. The choices \(j\) are different experimental contexts. The impossibility tests an additional rule that asks all those conditional quantum predictions to persist as simultaneously readable margins of one composite, including the same future tomography. A weaker ontology that merely assigns a contextual value to the measurement actually made need not obey that rule.

## Agreement of actual joint meters

Let \(G_{\boldsymbol s}\) be the POVM of \(m\ge2\) distinguishable, jointly readable, finite-outcome flags in one experiment. Suppose every flag is calibrated on **every input state** to the same marginal POVM \(E_a\). For two flags perfect agreement for every implementation and input is equivalent to
\[
 {\rm ran}\,E_a\cap{\rm ran}\,E_b=\{0\}\quad(a\ne b)                  \tag{3}
\]
in finite dimension. Indeed \(G_{ab}\preceq E_a,E_b\); thus an off-diagonal effect can occur only in a common range. Conversely one may put \(X=\epsilon|v\rangle\langle v|\preceq E_a,E_b\) in both off-diagonal entries and subtract it from both diagonal ones for any shared nonzero \(v\) and sufficiently small \(\epsilon>0\). For \(m>2\), apply the two-coordinate criterion to every pair; a violating pair extends to a larger readout by copying one coordinate. Sharp observables satisfy (3), as do some unsharp POVMs with distinct one-dimensional ranges. This is the finite-dimensional result of Umekawa, Ono and Arai, Theorem 2. Ozawa's sharp-observable theorem already supplies same-run agreement of two jointly readable probability-reproducing meters. Matched histograms on a single preparation do not establish this calibration. Reading the physical meters in one perspective still differs from postulating an equality of flashes in different perspectives. [Ozawa](https://doi.org/10.1038/s41598-024-65927-z) · [Umekawa, Ono and Arai](https://arxiv.org/html/2603.01575v1)

**Quantitative compound-meter bound.** For the binary qubit marginal \(E_\pm=(I\pm\eta Z)/2\), let \(D\) denote the POVM effect for disagreement somewhere in the tuple. Over all joint implementations and input states the exact maximal probability is
\[
 d_m(\eta)=\min\left(1,{1-\eta^2\over1-(1-2/m)^2}\right).            \tag{4}
\]
For \(m=2\) this is the complement of the sharp agreement value in Eq. (6) of Umekawa, Ono and Arai. Here the number of registered outcomes in a single run may be arbitrary. The question concerns the worst case over readouts with fixed marginals; copying one meter produces perfect agreement for every \(\eta\).

Write \(v_{\boldsymbol s}=\sum_j s_j/m\), \(t=1-2/m\). The calibration gives \(\sum v_{\boldsymbol s}G_{\boldsymbol s}=\eta Z\). Operator Schwarz, or compression of the diagonal register observable in a Naimark dilation, gives
\[
 \eta^2 I\preceq\sum v_{\boldsymbol s}^2G_{\boldsymbol s}
                \preceq I-(1-t^2)D,
\]
since an incongruent tuple has \(|v|\le t\). Also \(D\preceq I\).

For attainability when \(\eta>t\), set \(d=(1-\eta^2)/(1-t^2)\), \(d'=t^2 d/\eta^2\), \(D={\rm diag}(d,d')\) in the \(X\)-basis, \(C=I-D\). Use four positive effects
\[
 C_\pm=C^{1/2}(I\pm Z)C^{1/2}/2,\qquad
 D_\pm=D^{1/2}(I\pm Z)D^{1/2}/2 .
\]
On \(C_\pm\) give every constituent the corresponding sign. On \(D_\pm\) reverse a single sign at a uniformly selected position. Each meter's mean sign operator is \([\,\sqrt{(1-d)(1-d')}+t\sqrt{dd'}\,]Z=\eta Z\); indeed \(1-d'=(1-d)/\eta^2\). The state \(|+x\rangle\) realizes disagreement probability \(d\). For \(0\le\eta\le t\) and \(t>0\), use only disagreeing strings with majority sign selected by the POVM \((I\pm(\eta/t)Z)/2\), again reversing a uniformly chosen constituent. For \(m=2,\eta=0\) the two opposite strings with equal weight suffice.

On the specified input \(I/2\), the sharp worst case instead is \(\min(1,m(1-\eta)/2)\). Dephasing every joint effect in the \(Z\) basis leaves the objective and calibrations unchanged. For each eigenstate, a disagreeing string must have at least one sign differing from the true eigenvalue, so the probability is at most \(m(1-\eta)/2\). When that number is at most one, assigning exactly one uniformly selected wrong sign with that probability attains it. Above one, the desired mean wrong count belongs to \([1,m-1]\); mix adjacent integer counts in this interval and select their sites uniformly. The two diagonal constructions define one common POVM. These tests quantify joint-meter disagreement without proposing a physical mechanism that changes an earlier outcome.

## Source audit and scope of the no-go results

* The 2017 draft is Federico Laudisa's *Open Problems in Relational Quantum Mechanics*. Its third-person analysis concerns what a later physical interaction can establish. It predates the CPL proposal. The catalog's 2022 and 2023 CPL links refer to the preprint and journal versions of the same work by Emily Adlam and Carlo Rovelli. Their §4 restricts reading to the physical variable carrying preserved information, and §5 develops the absolute-event proposal. [Laudisa](https://arxiv.org/pdf/1710.07556) · [Adlam and Rovelli](https://doi.org/10.31389/pop.8)
* Pienaar's five no-go arguments address claims about measurement basis, interaction and the relation between accounts in original RQM. Di Biagio and Rovelli reply that Pienaar combines statements about different relational accounts in ways their interpretation does not license. Riedel's 2024 work concerns iteration of the relativity of facts. Adlam's separate combination paper and Riedel's 2025 reply address what facts and quantum predictions can be associated with composite systems. [Pienaar](https://arxiv.org/abs/2107.00670) · [Di Biagio and Rovelli](https://arxiv.org/abs/2110.03610) · [Riedel 2024](https://arxiv.org/abs/2403.04069) · [Adlam on combination](https://arxiv.org/abs/2401.15790) · [Riedel 2025, §8](https://doi.org/10.1007/s10701-025-00853-2)
* Lawrence, Markiewicz and Żukowski's GHZ analysis, the reply from Cavalcanti, Di Biagio and Rovelli, and the authors' rejoinder contest which joint probabilities may be used. In the later CPL-specific paper, Eqs. (15)–(18) explicitly pass from a complementary triple measured by Wigner to alternative readings of selected pairs of the earlier pointers. Multiplying the four equalities requires their shared symbols to retain common values across these contexts. The scope of that extra identification is the central issue. [Original argument](https://arxiv.org/abs/2208.11793) · [Reply](https://doi.org/10.1007/s13194-023-00551-8) · [Rejoinder](https://arxiv.org/abs/2310.18008) · [CPL-specific argument](https://arxiv.org/pdf/2312.07056)
* Bong et al. exclude the conjunction of absoluteness of observed events, locality and no-superdeterminism given the required coherent control. Walleghem and Catani formulate another impossibility with a noncontextual-agency hypothesis. Adlam's 2026 journal discussion acknowledges nonlocality and considers retrocausality. Her October 2026 preprint revision retains Wigner's unitary state while distinguishing CPL with completeness from an explicitly incomplete variant, ARQM*, which she describes as a research program. A physical prediction of universal state reduction is therefore an extra choice. Neither (1) nor a local-friendly impossibility supplies a complete law for unrestricted absolute flashes. [Bong et al.](https://doi.org/10.1038/s41567-020-0990-x) · [Walleghem and Catani](https://arxiv.org/abs/2502.02461) · [Adlam 2026](https://doi.org/10.1007/s13194-025-00709-6) · [Adlam, October 2026 revision, §3.2](https://arxiv.org/html/2604.12094v2#S3.SS2) · [Catalog's SEP source, §3.3](https://plato.stanford.edu/archives/sum2026/entries/qm-relational/#DebCroPerLin)

Lahti and Pellonpää argue that an all-party reading of the postulate suggests global projection of the interacting pair. In the coherent construction after (1), the unreduced flags can still interfere, which pinpoints the additional assumption that would lead to their concern: treating the diagonal conditional mixture as the state for all subsequent joint laboratory measurements. A separate recent agreement theorem of García Díaz, Brandenburger and Scarpa deals with common certainty about probability assignments for a property. Its agreement concerns an epistemic condition, whereas (3) and (4) concern actual meter outputs. [Lahti and Pellonpää](https://doi.org/10.1007/s10773-023-05416-7) · [García Díaz, Brandenburger and Scarpa](https://doi.org/10.1073/pnas.2613021123)

The [verification script](verify_perspectives.py) checks explicit positive and obstructed compound reports, exact two- and multi-meter outcome tables, and the distinct maximally mixed-input optimum. [Recorded results](perspectives_output.txt)
