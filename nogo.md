# A three-friend no-go theorem with explicit causal premises

The GHZ contradiction applies to absolute *actual* friend outcomes when free interventions preserve specified joint distributions outside their future light cones. With that causal assumption the test needs no values for unperformed Wigner measurements. Without it, an explicit joint law of actual events reproduces every observable distribution of this experiment, preserves all intact pointer readings and quantifies the failure of the causal assumption. This distinction matters for the proposed absolute-flash interpretation of relational quantum mechanics (RQM).

## Which events are observed together?

Prepare three qubits in \((|000\rangle+|111\rangle)/\sqrt2\). At each site \(j\), a friend uses a unitary \(V_j\) mapping \(|y_\pm\rangle|0\rangle_F\) to \(|y_\pm\rangle|\pm\rangle_F\), where \(y_\pm\) are the Pauli \(Y\) eigenvectors and the two memory states are orthogonal. Call the earlier value experienced by that friend \(A_j=\pm1\), if the ontology supplies such a value. A later freely selected switch \(s_j\) chooses one of two physical operations:

- \(s_j=0\). Read the memory in its pointer basis and retain that result \(R_j\). The record is intact. Cross-perspective links (CPL) identify \(R_j=A_j\) in this run.
- \(s_j=1\). Apply \(V_j^\dagger\) to the entire coherent laboratory, including all relevant carriers of which-outcome information, then measure the system in the \(X\) basis. Call this new observed outcome \(B_j\). The old pointer has been reset. CPL supplies no identity between \(B_j\) and its value before the reset.

Delay communication until all three local results are fixed. One final observer can then receive and multiply the three *actually retained* outputs. The switches may be chosen independently; use the corresponding conditional tables. In particular there need be no common choice bit selecting the entire context. Let \(111\) denote three erasures and \(e_j\) denote erasure only at site \(j\). Unitary quantum theory gives
\[
  \langle B_1B_2B_3\rangle_{111}=+1,\qquad
  \langle B_j R_k R_l\rangle_{e_j}=-1,\quad \{j,k,l\}=\{1,2,3\}.
  \tag{1}
\]
These are the \(XXX,XYY,YXY,YYX\) expectations in the original GHZ state. The earlier coherent coupling followed by an intact pointer read implements \(Y\); coherent reversal followed by the complementary measurement implements \(X\). These four *global parity operators* commute. A joint nonlocal measurement of their parities is possible, but does not produce a joint fine-grained measurement of all six local \(X,Y\) values.

For a fully compound friend, one may store the earlier triple as a single one-to-one encoding in an eight-valued pointer and physically decode its components. A genuine comparison requires an apparatus interaction that makes the requested information available. Leaving an intact external copy of the full triple while claiming to have reversed the enclosing lab changes the interference experiment. Reading or encoding an entire one-context tuple does not identify a mixed tuple in a different intervention.

## What turns these predictions into a contradiction?

Assume that **performed observations have absolute outcomes**: conditionally on each complete switch vector, the actual observed events in that run admit a common probability law, even when some historical records are later erased. In the \(111\) context this supplies six jointly existing variables \(A_1,A_2,A_3,B_1,B_2,B_3\). All six interactions really occurred there. This premise alone supplies a different joint law for each switch vector. The following three equalities link the laws:
\[
 {\cal L}_{111}(B_j,A_k,A_l)={\cal L}_{e_j}(B_j,A_k,A_l).
 \tag{2}
\]
One sufficient physical premise for (2) is **Local Agency**. Choose each local intervention freely, after the friend observations, spacelike to the other sites' complementary measurements. Require the distribution of any joint set of absolute events outside the future light cone of a free choice to be invariant under that choice, with the other choices held fixed. Vary the two remote switches in turn. They are outside the causal past of \(B_j\) and of the earlier \(A_k,A_l\), which gives (2). This refers also to joint distributions of earlier flashes and a later complementary result which no experimenter can jointly retrieve in the \(111\) context. Ordinary observed no-signaling does not establish (2). No factorization into independent local outcomes given a hidden variable is being used. For a single timelike compound controller, spacelike separation supplies no such justification. There (2) would be a separate assumption about how changing the protocol leaves some historical correlations invariant.

On the one \(111\) probability space, pointwise,
\[
 B_1B_2B_3-B_1 A_2A_3-A_1B_2A_3-A_1A_2B_3\ \in\{-2,+2\}.
\]
This follows because the product of the three mixed monomials equals \(B_1B_2B_3\). Use (2) and CPL only at the two *read* sites of each mixed context. For the observable score one obtains
\[
 M:=\langle B_1B_2B_3\rangle_{111}-\sum_{j=1}^3
 \langle B_j R_k R_l\rangle_{e_j}\le 2 .                                \tag{3}
\]
Equation (1) gives \(M=4\). For the state with its GHZ off-diagonal entries multiplied by visibility \(\nu\in[0,1]\), the score is \(4\nu\), so the noisy test still rules out the conjunction for \(\nu>1/2\). Equivalently, on equally weighted tests of the four parities the classical success bound is \(3/4\). Requiring all four Born parity laws *directly* on the six historical variables in one run likewise yields the contradiction, even without specifying a spacetime arrangement. That requirement already includes the disputed transfer of correlations across contexts.

The parity contradiction is the GHZ/Mermin one. Brukner explicitly discussed three friends and three Wigners; Bong et al. formalized local friendliness, and Haddara and Cavalcanti characterized its multipartite polytopes. Equation (3) is the corresponding two-setting specialization with the required causal marginal identified. [Brukner](https://pmc.ncbi.nlm.nih.gov/articles/PMC7512869/) · [Bong et al.](https://arxiv.org/abs/1907.05607) · [Haddara and Cavalcanti](https://doi.org/10.1103/PhysRevA.111.012206)

## A sharp quantitative cost of retaining absolute records

Without imposing (2), define \(\delta_j\) to be the total-variation distance between its two distributions. Let \(\epsilon_j=\Pr_{e_j}(R_k R_l\ne A_k A_l)\) allow a failure in reading the parity of the two preserved records. For a sign observable the difference of expectations under two laws is at most twice their total-variation distance. Thus
\[
 M\le 2+2\sum_j(\delta_j+\epsilon_j).                                  \tag{4}
\]
The left side uses only reported outcomes. The \(\delta_j\) refer to correlations involving erased facts in the comparison context. They quantify what the absolute-event completion must give up, rather than three extra data sets available in the lab.

At exact CPL the **minimum possible sum of these three distances** for all eight observed noisy GHZ distributions is
\[
 \min\sum_j\delta_j=\max(0,2\nu-1).                                    \tag{5}
\]
The minimization is over context-indexed joint history laws with the specified three initial \(Y\) records, exact intact reads and the Born distributions of the observed triples. It measures the particular three equalities in (2), not an entire theory's distance from relativistic locality.

To prove attainability, draw the earlier \(A_j\) as independent fair signs before the switches. This is the correct joint \(YYY\) distribution. In \(111\) define
\[
 B_j=-A_kA_l\,\sigma_j
\]
using auxiliary signs independent of \(A\). For \(\nu\ge1/2\), use all positive signs with probability \((1-\nu)/2\); otherwise choose one uniformly random minus sign. Then \(\mathbb E[\sigma_1\sigma_2\sigma_3]=-\nu\) and each \(\mathbb E[\sigma_j]=(2-\nu)/3\). The observed \(B\) triple is uniform within each parity sector and has mean product \(+\nu\). In context \(e_j\) use the same local formula with a sign of mean \(\nu\) and report the two intact \(A\)'s. Every observed mixed triple has mean product \(-\nu\), with its remaining marginals uniform. The two distributions of \((B_j,A_k,A_l)\) differ only in the biased parity sign. Their distance is \((2\nu-1)/3\) for each \(j\). In contexts with exactly two erasures use the \(111\) prescription for the two outputs and report the surviving \(A\). All the observed triples there are uniform, as is \(YYY\): every nonempty proper product contains an uncanceled fair \(A\), as does each two-erasure triple product. This completes the eight contexts.

For \(\nu=1/2\) one may use the \(111\) sign law above unchanged in every context, since its single-sign mean is then \(\nu\). For \(\nu=0\) use three independent fair auxiliary signs in every context. Mixing those two setting-independent prescriptions with weights \(2\nu\) and \(1-2\nu\) covers the entire lower-visibility interval. In that interval a fully joint local table even for the unchosen alternatives is possible. Together with (4) this proves (5). In the ideal experiment \(\sum\delta_j=1\) is necessary and sufficient for this cost, and its three equal shares can be attained.

This construction preserves the distribution of the earlier flashes independently of all later switches, reproduces all public no-signaling marginals, and invokes no physical state projection at the friend interaction. For \(\nu>1/2\), the later outcomes depend conditionally on the remote choices when the erased earlier facts are included. It is an explicit completion **of this protocol**; it supplies no general dynamics of RQM flashes for other networks.

## The disagreement in the primary papers

Lawrence, Markiewicz and Żukowski impose GHZ constraints on the six relative values. Cavalcanti, Di Biagio and Rovelli give the undo-then-\(X\) construction and separate the four observer-accessible contexts. They explicitly discuss the option of treating all six events as real and relate its cost to local friendliness. Lawrence, Markiewicz and Żukowski reply that the Born constraints should apply to the relative outcomes themselves, and defend treating a multi-component apparatus as one observer. The later CPL paper by Markiewicz and Żukowski, Sec. IV and Appendix A, allows a single physical eight-outcome device and calls the three alternative pointer checks in Eqs. (16)–(18) counterfactual. It then imports their correlations into the all-complementary run of Eq. (15). Equation (2) states the specific extra marginal identification that validates this inference in the separated experiment. The existence of a single compound readout does not prove (2). [Original GHZ argument](https://doi.org/10.22331/q-2023-05-23-1015) · [Cavalcanti, Di Biagio and Rovelli](https://doi.org/10.1007/s13194-023-00551-8) · [Authors’ reply](https://arxiv.org/html/2310.18008) · [Markiewicz and Żukowski, Sec. IV](https://arxiv.org/pdf/2312.07056)

The same CPL paper, Sec. III, Eq. (10), separately predicts a nonzero pointer mismatch by inserting Alice's fixed outcome in Bob's unconditioned Born probabilities. Bob's state gives a marginal \(\Pr(B=b)=|c_b|^2\). It does not imply \(\Pr(B=b\mid A=a)=|c_b|^2\). The common law \(\Pr(A=a,B=b)=|c_a|^2\mathbf1_{a=b}\) has the requisite marginal and perfect preservation. A physical global projection is an additional dynamical hypothesis detectable by a later interference test. A choice of conditional law for actual flashes and an operational collapse of a coherent lab are distinct assumptions. [CPL paper, Sec. III](https://arxiv.org/pdf/2312.07056) · [Adlam and Rovelli](https://arxiv.org/abs/2203.13342)

The verifier applies the coherent \(Y\)-premeasurement and its inverse to a six-qubit state vector, evaluates all eight fine-grained distributions and independently enumerates the sign laws using exact rational probabilities. [Verification script](verify_nogo.py) · [Recorded output](nogo_output.txt)
