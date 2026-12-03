# The exact price of a joint qubit history after the friend's record is erased

Suppose the earlier binary flash A and the later actual binary readout B both exist in each run, even after Wigner has erased the physical record of A. Ask how much the law of (A,B) must depend on the *preparation procedure* beyond its density matrix when preparations can be randomized. This question involves a single lab. It uses no distant choices, locality postulate or assumption that the past flash is itself a quantum instrument.

For a qubit of Bloch vector r, suppose the prescribed marginal means are a·r and b·r, with real vectors of lengths at most one. For example, take a=ẑ for the friend's original flash and let Wigner reverse the friend unitary and test the input in the sharp b direction. The two Born laws are marginals of this proposed history. A later joint laboratory readout of the erased and new records is not assumed. Orthogonal external records of an actual preparation choice can be discarded to realize different ensemble decompositions of the same state.

Assign each individual preparation with Bloch vector r a joint law J_r satisfying both marginals. Randomizing preparations gives the ordinary mixture of their hidden laws. More general dependence on the implementation of an individual preparation cannot improve the lower bound below; one can choose one fixed implementation for each of the four witnesses. Define D as the supremum of total variation distances between joint distributions obtained from any two such randomizations with the same average r. The exact minimum over assignments is

    D_min = ½ max(0, |a+b| + |a−b| − 2).                               (1)

Here |·| is Euclidean length and the horizon consists of the specified two events. This restricted cost quantifies the hidden distinguishability of different preparations of one density matrix. Related measures for ontological models and the known zero-cost joint-measurability criterion are discussed by Marvian and by Busch and Heinosaari. [Marvian](https://arxiv.org/abs/2003.05984) · [Busch and Heinosaari](https://www.rintonpress.com/xxqic8/qic-8-89/0797-0818.pdf)

Write c(r)=E[AB]. The only possible distributions are

    J_r(s,t) = [1+s a·r+t b·r+s t c(r)]/4,           s,t ∈ {−1,1}.

Positivity requires and suffices that ℓ(r)=|(a+b)·r|−1 ≤ c(r) ≤ h(r)=1−|(a−b)·r|. The interval is nonempty since |a·r|,|b·r|≤1. For mixtures with identical average r the distance equals half the absolute difference of their average correlations. Put L=max ℓ=|a+b|−1, H=min h=1−|a−b|.

* If L≤H, a constant c in [L,H] works for all states; the joint law is affine and the cost is zero.
* If L>H, compare an equal mixture of the two antipodal eigenstates along a+b with one along a−b. Both prepare the completely mixed qubit. The first joint correlation is at least L and the second at most H. This forces a discrepancy of at least (L−H)/2, without comparing alternative values of one future measurement.
* Conversely take c₀ halfway between H and L and clip it to [ℓ(r),h(r)] for each state. Every clipped c lies in [H,L], so every two preparations with equal average r differ by at most (L−H)/2 in total variation. This single construction attains the lower bound globally. When a+b or a−b vanishes the positive-cost case cannot occur.

For sharp readouts at angle θ the cost is cos(θ/2)+sin(θ/2)−1. For orthogonal sharp readouts the least possible hidden distance is **√2−1 ≈ 0.414214**. Orthogonal readouts of equal sharpness η permit an affine joint history exactly for η≤1/√2. The same-pointer sharp limit returns perfect agreement. These necessary and sufficient statements apply to this two-event marginal problem; further observers, causal restrictions or accessible witnesses impose further constraints. Genuine single-time state tomography sees no difference between the two preparations of the completely mixed state.

The checker compares (1) with a direct linear optimization over the four individual joint correlations for the two extremal decompositions, checks the upper construction on other equivalent preparations and tests direct positivity of all four probabilities. [Program](verify_preparations.py) · [Recorded results](preparations_output.txt)
