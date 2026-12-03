# When the earlier flash can itself be a quantum instrument

A classical fact in an interpretation need not be the accessible outcome of a quantum instrument. Imposing that extra condition yields an exact quantitative obstruction, including for a coherent superobserver with an entangled reference.

## Exact obstruction and sharp distance at specified readout errors

Let U map a d-dimensional input code isometrically into the full friend–system lab. Its branch vectors are |uⱼ⟩=U|j⟩, orthogonal. An external observer can in principle implement arbitrary coherent tests on the output lab. Suppose that a candidate observer-independent flash y is an ordinary completely positive (CP) instrument Tᵧ on that same code, with trace-preserving sum T. On the definite branch input |j⟩ its calibration is p(y|j)=tr Tᵧ(|j⟩⟨j|). Arbitrary outcome-dependent quantum back-action, additional output dimensions, and arbitrary entanglement with an input reference are allowed. A physically readable copy outside the coherent lab has exactly this description when discarded. A never-accessible ontological variable is not automatically a CP instrument.

For each column of the confusion matrix set bⱼ=(√p(y|j))ᵧ and let Bⱼₖ=bⱼ·bₖ. Write Δ for the simplex of probability vectors. With the convention that channel distance is one-half the diamond norm, the smallest possible change to the external observer's channel is exactly

    min_T  ½ ‖T − U(·)U†‖◇  =  1 − min_{w∈Δ} wᵀ B w.                 (1)

Thus one may find the point closest to the origin in the convex hull of the known classical vectors bⱼ. The right side vanishes precisely when *all* the columns coincide. An exactly unitary/isometric lab permits no input-dependent global CP outcome. In fact at exact equality Tᵧ(ρ)=cᵧ UρU† even on superpositions: the positive Choi matrices for the separate outcomes sum to a matrix of rank one, hence are proportional to it.

For the lower bound in (1), prepare |Ω_w⟩=Σⱼ√wⱼ |j⟩|j⟩ on the code and a reference. Test the output against the ideal pure state (U⊗I)|Ω_w⟩. For Kraus operators Kᵧₗ the passing probability is

    Σᵧₗ |Σⱼ wⱼ ⟨uⱼ|Kᵧₗ|j⟩|²  ≤  Σᵧ (Σⱼ wⱼ √p(y|j))² = wᵀ B w.

For each outcome, apply the triangle inequality to vectors indexed by l; their norms are at most the square roots of the calibrated probabilities. The binary test detects a change of probability at least 1−wᵀBw for every instrument.

For achievability take Kᵧ=U diag(√p(y|j)). Discarding y multiplies each input matrix entry by Bⱼₖ before applying U. On any pure input with an arbitrary reference write |Ψ⟩=Σⱼ√wⱼ |j⟩|eⱼ⟩ where nonzero eⱼ are unit vectors. The tagged vectors |j⟩|eⱼ⟩ are orthonormal, irrespective of reference overlaps. The difference of the two output states in this basis is

    D_w = diag(√w)(J−B)diag(√w),    Jⱼₖ=1.

It has trace zero and at most one positive eigenvalue, since it is a rank-one positive matrix minus a positive semidefinite matrix. Its half trace norm is its largest eigenvalue. Its entries are nonnegative, so a unit real nonnegative vector x may be used in the eigenvalue maximum. Put qⱼ=xⱼ√wⱼ, with Σqⱼ≤1 by Cauchy–Schwarz. Maximizing qᵀ(J−B)q over this set gives precisely max_{q∈Δ}[1−qᵀBq], since the matrix is entrywise nonnegative and every q∈Δ is attained with w=q, xⱼ=√qⱼ. Pure inputs with a reference suffice to discriminate quantum channels; mixed inputs follow by convexity. This gives the matching upper bound even when Wigner chooses the most sensitive coherent test.

## How accurate, readable facts limit outside interference

For d outcomes with symmetric error rate e, the correct basis label has probability 1−e and each incorrect label probability e/(d−1). Symmetry gives w uniform, hence the sharp disturbance is

    1 − [√(1−e)+√((d−1)e)]²/d.

The same expression is a lower bound if only the mean decoding error under equal priors is known. First combine outcomes with the same decoded label, which gives another admissible instrument with unchanged discarded channel. Its off-diagonal Bhattacharyya overlaps can only grow under simultaneous permutation averaging of the rows and columns, after averaging the summed overlaps over the input labels, by concavity of the geometric mean. Equivalently, symmetrize the whole instrument over label permutations (conjugating U on the code and its output image); diamond distance is convex and invariant under those conjugations. The resulting symmetric channel has that mean error. Thus the symmetric example attains the best possible result when only the mean is known.

An error-free 2-, 3- or d-way CP record forces a distance at least 1/2, 2/3 or 1−1/d. For a 99%-correct binary record the optimal distance is about 0.40050. For nonsymmetric calibration, take the three square-root columns (1,0,0), (0,1,0), (3/5,0,4/5). The closest point has weights (5/18,4/9,5/18), squared norm 4/9, and the sharp distance is 5/9. In the proof the test on the weighted entangled input gives exactly that probability difference for the best instrument. [Numerical and rational checks](instrument_output.txt)

The exact no-information-without-disturbance principle and information–disturbance tradeoffs are established results. Equation (1) keeps the entire specified classical error matrix and uses a coherent code-and-reference experiment. Its role here is to identify exactly the additional instrument assumption needed for an unconditional single-lab obstruction. [Hashagen and Wolf, Universality and optimality in the information-disturbance tradeoff](https://arxiv.org/abs/1802.09893) · [Englert, Fringe visibility and which-way information](https://doi.org/10.1103/PhysRevLett.77.2154)

## When averaging relative predictions is legitimate

For a single ideal pointer decomposition Pⱼ on the logical input, replacing all of a friend's branch-conditioned state assignments by one absolute unconditional mixture amounts to Δ_P(ρ)=ΣⱼPⱼρPⱼ. A subsequent external measurement effect E, pulled back through the lab isometry and all known later unitaries, gives identical probabilities for ρ and Δ_P(ρ) on *every* input exactly when E=ΣⱼPⱼEPⱼ. This follows by duality against all density matrices. In particular every faithful read of the preserved pointer qualifies, including independently copied, coexisting reports. A complementary interference effect generally fails. If the external observer tests the encoded superposition of two equally weighted branches, the coherent prediction is one and the globally projected mixture gives one half.

There is also a no-go without a quantum output disturbance metric. Assume that the joint law of an absolute earlier flash and a later incompatible sharp test is affine in *every* prepared density matrix, with correct sharp Born marginals. Positivity and affineness give joint POVM effects Gⱼₖ. Then 0≤Gⱼₖ≤Pⱼ implies Gⱼₖ=PⱼGⱼₖPⱼ. Each second marginal ΣⱼGⱼₖ commutes with every Pⱼ, contradicting a later complementary sharp logical test. An intact pointer read implements the first marginal. In the complementary protocol Wigner coherently undoes the friend interaction and measures a different logical basis to implement the second marginal. A retained outside copy would change this protocol. One must justify operational access to a joint law, or separately postulate its preparation affineness, before applying this argument across an erased record. The presence of an absolute but inaccessible flash alone supplies neither condition. [Guérin et al., persistent reality of the friend's perception](https://doi.org/10.1038/s42005-021-00589-1)
