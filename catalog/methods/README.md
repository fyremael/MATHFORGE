# Mathematical mechanism corpus: bounded v1

A method contract layer of the existing semantic catalogue, not a parallel provider registry, theorem prover, promotion controller or certification service. A method is a conditional mathematical implication with exact source context, derivation, typed applicability contract, failure witnesses and explicit transfer limitations. Provider is provenance, never authority. These elementary GCL reconstructions are prompted by the COGENTIC/SCC crosswalk; no priority claim.

## Contracts

**M-KL-DESCENT.** Finite nonempty sets X,Y, map pi:X→Y, reference probability p, q=pi_*p. For nu≪q, write L_p(nu)(x)=nu(pi(x)) p(x)/q(pi(x)) on positive reference fibers (zero otherwise). For every mu with pi_*mu=nu and finite KL,
D(mu||p)=D(nu||q)+D(mu||L_p(nu)).
This is the logarithmic density ratio identity. If admissible mu form a closed subset of the simplex restricted to reference support, the minimum over a nonempty fiber is attained by compactness/continuity. Its value equals D(nu||q) iff L_p(nu) is admissible: KL nonnegative and zero only at equality. Without closedness the infimum can equal coarse KL without the lift being admissible. Empty admissible fiber has value +infinity. Hence objectives and constraints factoring through pi, with reference conditional lifts allowed, preserve entropy-constrained optima. This is an explicit descent criterion, not merely data processing.

**M-KL-COMPOSE.** For X→Y→Z, with successively pushed reference laws, L_p(L_q(rho))=L_p^(composite)(rho). Multiplication and cancellation of intermediate positive reference masses proves equality; on zero-reference fibers all lifted mass is zero. Unrestricted conditional lifts compose. In a restricted problem, prove lift admissibility at every stage (or directly for the composite); separately feasible constraints do not imply joint feasibility.

**M-RANK-NOGO.** In a fixed n/n Boolean input split, affine operations free and AND charged, any nondecreasing universally sound rank-only lower bound L_n(rank S_f) is ≤n for every Boolean f. The inner-product mod 2 uses n ANDs, has maximum real sign rank 2^n by character orthogonality, so monotonicity and universal soundness force L_n(r)≤L_n(2^n)≤n. This does not bound actual complexity from above, exclude nonmonotone or target-sensitive invariants, or prove P≠NP.

## Contract execution

Registry records first-order typed atoms. Each rule shares an explicit substitution; engine matches a ground target backwards, seeks exact premises, and returns conditional proof trees or frontiers of unmet premises. Facts are explicit positive or negative caller-supplied hypotheses with local evidence identifiers, not independently validated evidence. Rational fixtures construct their own checked hypotheses from their problem data. A negative premise blocks a route, rather than being reported as merely missing. Conflicting facts are rejected. Rules have analytical-candidate status. No automatic promotion. Finite examples check actual rational probability lifts and rank witnesses, not merely labels. Exact lift equality and character orthogonality use rational/integer arithmetic. The analytical KL identity is justified in the derivation, not by floating-point comparisons. Search is bounded, not complete for arbitrary mathematics: no unification modulo arbitrary equivalences, quantifier synthesis, resource optimality or certification.

Joint compatibility is explicit: one predicate certifies the same problem's reference lift meets all constraints jointly. Separate feasibility is intentionally not a rule. For uniform p on four cells, pi constant, constraints mu(0)=1/2 and mu(0)=0 are separately feasible and jointly infeasible. Even mu(0)=1/2 alone is feasible but excludes the reference lift: minimum KL strictly positive. Neither separate feasibility nor data processing licenses exact descent.

## Evidence and transfer

COGENTIC context: MATHFORGE@ad1df181943f423c9b64c1cdc0c2a4c559269452 sources/COGENTIC-26/METHOD_AND_ARITHMETIC_CROSSWALK.md, blob edc19160198448aac749749982e97aa2740a9394.
Independent GCL context: MATHSOLVE@ba8f4e6b587ab1ca4f01f0b63037d77ef09476f9 research/SCC-001/SYZYGY_TRANSPORT.md, blob fb6e30d8fa733ebcc532bd5574cfa35ba829d63b.
Antecedent: MATHFORGE #717 comment 7510392006. These are contexts, not claims that source authors prove these contracts.

First transfer: exact nuisance-variable elimination in finite coarse-grained variational problems, including a nested partition fixture. Second: reject a proposed rank-only universal AND lower bound. SCC's remaining gate-local resource law is explicitly missing; entropy descent does not supply it. No COGENTIC comparative cohort launched. #717 provider admission remains separately governed.

Run from root (or supply a JSON request with goal, facts and optional depth using --request):
```sh
python catalog/methods/query.py --examples
python -m unittest discover -s tests -p test_method_corpus.py -v
```

An arbitrary new finite table can be submitted without adding code or a new rule:
```json
{"p":["1/6","1/3","1/2"],"mapping":[0,0,1],"nu":["2/3","1/3"],"constraints":[[0,"2/9"]]}
```
Save this as request.json and run `python catalog/methods/query.py --finite-request request.json`. This produces the exact lift (2/9,4/9,1/3), its problem-bound premises and the conditional route. Changing the constrained first mass to 1/3 produces a blocked route. An arbitrary mathematical statement still needs semantic modelling and sound method extraction; this is a working bounded substrate, not a general problem solver.

Subsequent intake should extract exact conditions, transformations, descent obligations, quantitative bounds, separating witnesses and composition compatibility from reviewed claims across every provider and GCL research. MATHFORGE owns candidate records; MATHSOLVE owns proof development and local status; MATHCERT owns separate certification. No cross-repository runtime adoption implied.

## M-ABELIAN-QUOTIENT-SEPARATION (v2)

The shared structure in COGENTIC's discrete-logarithm nonmembership certificate and OAI26 F003's ray-character dictionary is annihilation of a subgroup. This is a standard finite-abelian mechanism, reconstructed here to be reusable and executable, not a priority claim.

Let A be the product of cyclic groups Z/d_i Z, with positive integers d_i; H generated by the classes of h_j; x a given integer representative. Put D=diag(d_i) and L=D Z^n + sum_j Z h_j. Then x mod D is in H iff x is in L. A certificate of membership consists of integer coefficients for the original columns of [D | h_1 | ... | h_k] yielding x.

For nonmembership, perform unimodular integer column operations to produce a lower triangular basis B for L. At row i, combine the pivot a and a later entry b by the extended gcd g=sa+tb. The two new columns are sC+tC' and -(b/g)C+(a/g)C'; determinant sa/g+tb/g=1, so the span is preserved. Earlier rows are zero in both columns; no earlier elimination is undone. The diagonal D ensures full rank, hence a nonzero pivot at every row. After n rows, all extra columns vanish. Tracking the integer column operations expresses B in the original columns.

The rational coordinates y=B^{-1}x are integral iff x belongs to L. Otherwise pick a row r of B^{-1} whose evaluation on x is nonintegral. The character v↦rv mod Z annihilates every column of B, hence every column of [D | H]; it descends through D to A, is zero on H, and separates x. Conversely any such character rules out membership. This proves existence constructively. Exponentiating by exp(2πi rv) gives the equivalent unit-circle character. The independent verifier need not trust B or the elimination trace: it checks either integer reconstruction from the original generators, or rational phases on every original column and the target. Both certificates cannot hold for the same presentation.

This replaces enumeration over the finite group with integer gcd operations and rational triangular solves. No bit-complexity bound on intermediate coefficients, group presentation acquisition, or discrete logarithm algorithm is claimed. Exact cyclic-product coordinates are essential; they may themselves be difficult to acquire in an implicit group. The scalar-power criterion g^E=1, h^E≠1 is sound but not always complete in noncyclic groups: in C2×C2, take H generated by (1,0), target (0,1). Every exponent annihilating H is even and annihilates the target too, whereas the character r=(0,1/2) separates. The two techniques are not identical.

### Exact transfer to the OAI26 finite ray-character model

F003's protected review gives the Eisenstein residue-unit model at modulus 5: 24 units, six global units, quotient order four. In Z[omega]/5, omega²=-omega-1, the element 2+omega has order 24 (verified by enumerating its distinct powers, solely for this small source witness). The global units have exponents 0,4,8,12,16,20, so the subgroup becomes 4Z/24. Our generic certificate engine, supplied moduli [24], generators [[4]], target [1], returns character phase 1/4; all six unit exponents vanish modulo one, and the target does not. The same method returns a membership certificate on unit exponent 20. Thus the COGENTIC annihilation mechanism transfers to the actual finite arithmetic model; it does not establish the global idele-class correspondence, analytic continuation, or nonvanishing theorem. The protected F003 Lean source proves the quotient-character dictionary independently; we have not recompiled it.

Use a JSON request such as:
```json
{"moduli":[24],"generators":[[4]],"target":[1]}
```
Run `python catalog/methods/query.py --abelian-request request.json`. The result contains the exact certificate and a problem-bound conditional route; a member target blocks the nonmembership route. The arbitrary coordinate input is data, not a hand-coded family. Regression uses 1,710 exhaustive small-group queries, 150 seeded signed-coordinate queries, the exact modulus-five witness, large integer moduli and hostile certificate mutations. These are checks of the executable construction, not a replacement for its general mathematical proof.

## v3: Recognizable finite separation structures

The recognizer selects from a finite grammar of mathematical models, not supplied method names, domain labels or evidence assertions. The producer and verifier reconstruct the model separately; result identity is SHA256 of canonical JSON input. No arbitrary theorem interpretation, proof certification, source claim promotion or downstream adoption. Classical arguments below are GCL reconstructions prompted by the protected v2 quotient method, not novelty claims.

### M-LINEAR-ANNIHILATOR

For columns A and target b over Q or F2, either Ax=b or some y has y^T A=0 and y^T b nonzero. Row reduction of [A|b], tracking left multiplication by elementary invertible row matrices, supplies such a y from an inconsistent row. Otherwise assign free variables zero and recover a solution. The verifier checks original columns and target directly. Empty generator list allowed. Passing to Q does not preserve integral lattice membership (e.g. 1 in Q-span of 2 but not its Z-span).

### M-COHOMOLOGICAL-OBSTRUCTION

Generate all nonempty faces of supplied simplices, with increasing vertex orientation; boundary is alternating deletion. Check boundary squared zero and target chain's boundary. A noncycle is reported separately, not as a nonzero homology class. Over Q or F2 apply the linear mechanism to the upper boundary matrix and cycle. An annihilator of all upper boundaries is a cocycle, and nonzero pairing proves a nonzero homology class over that field. A membership witness gives a filling chain. Rational and mod-two results do not settle general integral torsion. This is finite simplicial homology, not arbitrary topology.

### M-CONVEX-SEPARATION

For a nonempty finite rational vertex set V and target b, let p be nearest to b in conv(V). Compactness gives existence, strict convexity of squared distance uniqueness. The directional condition is (b-p)·(v-p)<=0 for all v in V (and suffices by expanding squared distance). A minimal convex representation of p has positive weights on an affinely independent support: perturb along any affine dependence with coefficient sum zero until a weight vanishes, preserving p. Small perturbations in both directions along each affine difference remain feasible, so p is the orthogonal projection onto the support's affine span. Solve its rational Gram system and test nonnegative weights plus the directional condition at every vertex. Complete enumeration of supports of size <= dimension+1 therefore finds p. If p=b return weights; otherwise y=b-p and t=y·p, with y·v<=t<y·b by ||b-p||²>0. The verifier checks these exact equalities/inequalities. Degenerate supports skipped by nonsingularity check. Enumeration may be exponential; exceeding support budget yields SEARCH_BOUNDARY, not infeasibility. No infinite-dimensional or nonclosed-set transfer asserted.

### M-FINITE-UNION-EXCLUSION

For a finite complete cover of alternatives S_i=span(A_i), membership needs one branch witness; exclusion needs for every i a functional y_i annihilating A_i and nonzero on b. Independent verification requires exact branch coverage, not merely a count. A common annihilator need not exist: the union of two coordinate axes omits (1,1) although their sum spans the plane. Losing the disjunction loses essential structure.

For a Boolean circuit with free affine gates and at most one charged AND, every reachable function has form c+w·x+(u·x)(v·x) over F2. Constants in AND inputs and repeated factors contribute only affine terms; for a fixed pair of distinct nonzero homogeneous linear inputs the reachable functions form the span of the affine basis plus their product. All outputs form a union of these spans, including the affine branch. For n=4 this gives 1+choose(15,2)=106 branches (not necessarily distinct). Generic union verification provides a small-model reference.

### M-BOOLEAN-POLAR-OBSTRUCTION: compress the disjunction

Use the unique squarefree algebraic normal form (ANF) f=sum_S a_S product_{i in S} x_i; a_S is the XOR of truth-table values at all subsets of S, by Boolean Mobius inversion. Zero AND implies degree <=1; one AND implies degree <=2. For quadratic coefficients define alternating matrix M with zero diagonal and M_ij=a_{i,j}. One product of linear forms u,v gives M=uv^T+vu^T, hence rank<=2. For four distinct indices i,j,k,l the Pfaffian M_ij M_kl+M_ik M_jl+M_il M_jk vanishes (expand the products; each monomial occurs twice). A nonzero Pfaffian excludes every branch at once.

Conversely if degree<=2 and all these Pfaffians vanish: if M=0 the function is affine. Otherwise choose M_ij=1, set u to row i, v to row j. The Pfaffian equation implies M_kl=u_k v_l+u_l v_k for k,l outside i,j, and the equality holds for pairs touching i or j by the pivot and zero diagonal. Thus the matrix is decomposable; subtracting the product leaves an affine function (diagonal products contribute linear terms). This constructs a circuit. This is the exact one-AND criterion, not merely a necessary rank bound. For zero AND the degree criterion alone is exact.

A new input f=x1*x2+x3*x4 yields four-coordinate Pfaffian 1 and needs at least two ANDs; the displayed expression provides two, so exact minimum is two in this model. It is the sum of two one-AND outputs and lies in the linear span of the entire one-AND class: no single linear functional annihilating that class can detect it. The four-index nonlinear certificate replaces 106 branchwise exclusion witnesses. It persists with unused inputs. The engine recognizes degree/polar structure directly from truth-table data, not a supplied polynomial expression; its verifier independently computes requested coefficient parities or checks the returned circuit against every table value. Mobius transform O(n 2^n), minor search O(n^4) with constant-size parity queries; input itself exponential. Implemented n<=10 and budgets 0/1 only. This is not a resource lower bound for arbitrary AND budgets or SAT.

### Invocation and evidence limits

Run `python catalog/methods/query.py --recognize-request request.json`, or `python catalog/methods/recognize.py request.json`. Supported model grammars (exact keys, no extra method parameter):

- moduli,generators,target (finite cyclic-product coordinates; v2)
- field,generators,target (Q/F2 linear span)
- field,alternatives,target (finite union of spans)
- vertices,target (rational convex hull)
- field,simplices,dimension,chain (finite simplicial chains; chain terms have simplex and coefficient)
- inputs,and_budget,truth_table (Boolean truth tables indexed by integer bit masks).

Unsupported grammar returns NO_SUPPORTED_REPRESENTATION; invalid supplied model raises a diagnostic; convex enumeration budget returns SEARCH_BOUNDARY. No absence-of-proof inference from these boundaries. The rule registry adds five analytical candidate contracts, but generic backward queries continue to consume only explicit caller assumptions; a structured recognizer result is not itself an independently authenticated mathematical proof receipt. Method selection is grammar-bound plus exact algebraic construction, not open-ended autonomous recognition of mathematical prose. No original-to-model bridge is synthesized for an arbitrary problem. That is the next scientific objective. No new comparative experiment authorized.

## v4: acquisition of justified representations and exact quadratic AND cost

The successor candidate in #725 comment 7543999691 is implemented here. This is a classical finite mathematical mechanism reconstructed for GCL, not a novelty or certification claim.

### Semantic acquisition

Accept either an exact truth table (inputs,truth_table, n<=10) or a finite acyclic Boolean construction (inputs,gates,output, n<=128). Input wires are numbered 0..n-1; gate i produces wire n+i. Gates are const (value 0/1), xor/and (two args), not (one arg). References must point to earlier wires. The input model is exact; no user-supplied quadratic or polar hypothesis is accepted.

In the Boolean polynomial algebra F2[x_0,...,x_{n-1}]/(x_i²-x_i), monomials are squarefree. Addition is symmetric difference of monomial supports; multiplication is parity-counting unions of supports. Constants and NOT follow the same algebra (NOT a=1+a). By induction over the acyclic graph, every computed polynomial agrees with its wire on every Boolean input. The squarefree normal form is unique: evaluation on the indicator of each subset S yields the sum of coefficients indexed by subsets of S, inverted by Boolean Mobius inversion. Hence the presence or absence of higher-degree terms is an exact semantic statement, not a syntactic observation. The producer uses bit masks, the verifier independently reconstructs using sets of variable indices (truth-table verification uses direct subset parity). Both check dimensions and topological order. An AND count on the supplied graph is an upper bound only; dead gates may be counted. Input SHA256 binds the result.

Limits: 128 inputs, 256 gates, at most 8192 surviving monomials per wire, at most 1,000,000 accumulated monomial-pair products; exact truth-table route n<=10. Sparse normalization may grow exponentially; exceeding a limit returns SEARCH_BOUNDARY without a certificate. Higher-degree normal form returns MISSING_PREMISES with an exact nonzero higher-degree monomial, not a lower bound or proof that no other method applies.

### M-QUADRATIC-EXACT-AND-COST

Let f have degree <=2 on F2^n, and B(x,y)=f(x+y)+f(x)+f(y)+f(0) its alternating bilinear polar form, represented by symmetric zero-diagonal M. Its rank is 2r.

Lower bound for every finite acyclic circuit computing f with free affine operations and k binary AND gates: process ANDs topologically. Maintain a nonempty affine subspace on which all preceding AND outputs are affine. Each next input is affine there, since the remaining operations are affine. If either input is constant, the product is affine. Otherwise restrict one nonconstant affine input to zero, obtaining a nonempty affine hyperplane and losing exactly one dimension. Earlier outputs remain affine. After k gates the output is affine on a coset a+W with dim W>=n-k (the inequality is vacuous if k>n). For a quadratic function its second difference along u,v is B(u,v), independent of base point. Affineness on a+W therefore makes W isotropic. With radical R=ker M of dimension n-2r, W maps to an isotropic space in the nondegenerate 2r-dimensional quotient. There dim U+dim U^perp=2r, so dim U<=r; dim W<=n-r. Thus k>=r. This restriction argument allows arbitrary depth and does not assume intermediate gates are quadratic globally.

Upper bound: choose a nonzero off-diagonal entry M_ij=1 and rows u=M_i, v=M_j. Replace M by M+uv^T+vu^T. Its rows/columns i,j vanish; by simultaneous basis elimination (the invertible 2x2 pivot block), its rank decreases by exactly two: in block form [J C; C^T D], J=[[0,1],[1,0]], the residual block is D+C^T J^{-1} C, and congruence transforms the original into diag(J,residual). Repetition gives r pairs (u_l,v_l), so M=sum_l (u_l v_l^T+v_l u_l^T). The function sum_l (u_l·x)(v_l·x) has this polar matrix, and differs from f only by an affine function (the diagonal products give linear corrections). Return the corrected affine term and r products, a matching upper bound. Hence minimum AND count is rank(M)/2. The zero polynomial and affine functions have rank zero. No asymptotic superlinear lower bound or statement about arbitrary higher-degree functions follows.

The verifier independently reconstructs the exact normal form, computes rank by row elimination, expands the returned product-of-linear-forms circuit and compares all monomials. It verifies instance-level hypotheses and witnesses against the original graph; the above general argument justifies the lower bound. It is not an independently authenticated proof review or a Lean certificate.

### Example and scope

For a four-input graph computing (x0*x1)*x2 + x0*(x1*x2) + x0*x1 + x2*x3, the two cubic terms cancel. The original graph has five AND gates; the exact normal form has two quadratic monomials, polar rank four, and minimum AND count two. Run python catalog/methods/query.py --recognize-request request.json with the gate graph (see test_hidden_degree_cancellation). A 64-input sum of 32 disjoint products is resolved without constructing its truth table; rank 64, exact count 32. The engine applies the same law rather than enumerating possible circuits.

Tests: all 2048 quadratic Boolean functions on four inputs (32 affine, 1120 rank two, 896 rank four), 150 seeded gate graphs checked against direct Boolean evaluation, 64-input sparse family, hostile certificates, cubic cancellation, nonquadratic and resource boundaries. Prior methods retained. This is bounded automatic construction of a justified representation from explicit Boolean syntax, not automatic discovery of arbitrary mathematical models or of the theorem itself. The next mathematical obligation is to obtain useful restrictions for higher-degree targets without expanding their entire normal forms; any such new law needs a separate derivation and validation. No experimental cohort activation, cross-repository adoption or certification.

## v5: joint nonlinear dimension from parallel slices

Prior art: C. Calik, M. Sonmez Turan, R. Peralta, "Boolean Functions with Multiplicative Complexity 3 and 4," Cryptography and Communications 12 (2020), 935–946, DOI https://doi.org/10.1007/s12095-020-00445-z. The NIST publication record (https://csrc.nist.gov/pubs/journal/2020/07/boolean-functions-with-multiplicative-complexity-3/final, July 18 2020) explicitly attributes the global dimension lower bound to this work. We give a self-contained derivation and a local compositional acquisition construction. No claim of priority for the bound or the slice formulation.

For Boolean f on V=F2^n, L(f) consists of v for which f(x+v)+f(x) is constant in x. This is a subspace: translation differences for v+w add the two constants; zero belongs. The constant derivative is linear on L(f). In any k-AND circuit with free affine operations, write each AND input as a constant, a linear form of the original inputs, and a linear combination of earlier AND outputs. There are at most 2k original-input linear forms. Their common kernel K has codimension <=2k. For v in K every AND output is invariant under translation by v, inductively along gates. The final output can change only by its original-input affine term, so K subset L(f), yielding k >= ceil((n-dim L(f))/2).

### Local composition theorem

Choose a common direction space W <= V, and arbitrary observed parallel cosets a_i+W. For g_i(w)=f(a_i+w), define S_i as frequencies alpha in W* with nonzero unnormalized Walsh coefficient of (-1)^g_i. Each S_i nonempty by invertibility. Let D=span{alpha+beta : alpha,beta in union_i S_i}. For v in L(f) intersect W, translation by v changes every observed sign function by the same sign (-1)^lambda(v). Each nonzero coefficient has alpha(v)=lambda(v), hence v annihilates D. In particular K intersect W subset D^perp. Rank-nullity yields dim W-2k <= dim(K intersect W) <= dim W-dim D. Thus k >= ceil(dim D/2), for arbitrary f, and any nonempty subset of slices. This is a lower bound only. It can increase monotonically as additional slices are acquired.

An efficient representation is one anchor alpha_i in each S_i and a basis for D_i=span(S_i+alpha_i). Then D is the span of all D_i bases and alpha_i+alpha_0. Between-slice anchors are essential: f(z,x)=zx has affine slices 0 and x, each with zero within-slice dimension, but joint dimension one. Repeated identical slices do not increase dimension. Summing dimensions from distinct direction spaces is unsound: f=(x0+x2)(x1+x3) uses one AND but both coordinate-plane restrictions to (x0,x1) and (x2,x3) have dimension two. They cannot be stacked as though both impose constraints on the same W.

If all cosets of W are observed, choose a complementary coordinate space Z. The full Walsh coefficient at (alpha,beta) is the Walsh transform over z of the slice coefficients at alpha. Invertibility over Z implies that some full coefficient at (alpha,beta) is nonzero iff some slice coefficient at alpha is nonzero. Hence the union of slice supports is precisely the projection of the global support to W*, and D is the projection of its affine direction space. Partial acquisition gives a subspace of this projected direction space, not an equality claim. The global support differences annihilator is L(f), by the translation argument and Fourier inversion. This proves exactness of the projected information, not of the general AND lower bound.

### Acquisition without global normal form

For small W (dimension <=10), evaluate the explicit Boolean DAG on that slice by bit-parallel truth table arithmetic and compute exact integer Walsh transform. The checker evaluates each input directly and recomputes coefficients by character sums. For larger W, fix complementary inputs, propagate exact constants, then lazily normalize only live dependencies in the Boolean quotient. A known zero AND makes any expensive unused operand irrelevant; the constant propagation is sound gate-by-gate. If the restricted polynomial is quadratic, use v4 polar decomposition. For rank 2r its sign function is a linear phase times r product-pair signs of independent linear forms. These 2r forms span the polar row space: their span contains the polar image and has at most 2r dimensions, so equality follows. Each two-variable product sign has all four Fourier coefficients nonzero (direct four-point calculation); independence gives the tensor product on the quotient, with no cancellations. Therefore S_i is exactly an affine coset of the polar row space, shifted by the corrected affine term from the decomposition. The checker reconstructs the local polynomial with variable sets, verifies the decomposition and rank, and reconstructs the joint span. Neither route computes a global truth table or global ANF.

A slice exceeding the sparse normalization budget or large and nonquadratic is skipped with reason. If no slice succeeds, report SEARCH_BOUNDARY, not a zero lower bound. Model identities bind certificates; bounds apply to supplied DAG semantics. Constant propagation is shared by producer/checker; distinct arithmetic is a regression safeguard, not independent authentication.

### Family and results

For m=2^s let f(z,x,y)=x_j y_j where j is binary address z. Every fixed-address slice on common data space F2^(2m) has one AND and polar rank two. The m row spaces are independent coordinate pairs. Any t distinct addresses certify at least t ANDs globally; all m certify at least m. This is a general family, not a claim that m is optimal (the implemented multiplexer uses 2m-1 ANDs). A 69-input instance with 32 addresses automatically selects the five selector bits via direct nonlinear gate-input incidence and produces ranks 2,4,8,16,32,64 for 1,2,4,8,16,32 selected slices. The full bound is 32 although every individual slice needs only one AND. Adding an extra selector times a product of 14 complemented data bits gives a 70-input, 77-AND graph whose global normalization exceeds the 8192-term budget. On the 32 slices where the extra selector is zero, lazy local normalization skips the unused product and recovers the same 32-AND lower bound. No runtime speedup or exact optimum claimed; this demonstrates a successful bounded route despite a failed global reconstruction.

Supported grammar: inputs,gates,output,varying,slices (varying sorted original input indices, slices sorted distinct fixed bit masks with zero on varying coordinates), or inputs,gates,output,slice_budget (1..32, heuristic chooses up to floor(log2 budget) fixed inputs by direct AND-incidence, tie by index, for n>10; otherwise full small truth table). Both use --recognize-request. At most 128 inputs, 256 gates, 32 slices and v4 sparse budgets per slice. Heuristic selection is not mathematically authoritative; the bound follows only from verified observations. This method cannot certify superlinear bounds since dim D<=n. Beyond it, the scientific target is a resource law accounting for acquisition of nonlinear relationships within a shared computational history, not merely joint linear directions. No unrestricted problem recognition, new Lean replay, certification, downstream runtime adoption or COGENTIC experiment activation.

### Stronger composition: forbidden translations between slices

The same local data yields an additional constraint without further slice observations. Write V=W direct sum Z and P=projection_Z L(f). If t in P, some v=(u,t) is a global linear structure. For any observed pair of addresses a,a+t, f_(a+t)(w+u)=f_a(w)+lambda(v). Translation and constant phase preserve the Fourier support, so the two supports must be equal. Unequal support affine hulls already suffice to exclude t from P. Let F be the set of nonzero selector shifts with a witnessed unequal pair. If U<=Z is any subspace with U minus {0} subset F, then P intersect U={0}, hence dim P<=dim Z-dim U. The earlier joint rank d bounds dim(L(f) intersect W)<=dim W-d. By the exact kernel/image dimension identity for projection restricted to L(f), dim L(f)<=n-d-dim U. Consequently
C_AND(f) >= ceil((d+dim U)/2).
This holds for partial observations, with no assumption on unobserved slices. It combines kernel and image bounds on the SAME linear-structure subspace; simply summing ranks from different W is not valid.

Find forbidden shifts by comparing the affine hulls (equal direction spans and anchor difference in the span). Greedily construct U, accepting a new independent t only if the entire coset t+U lies in the witnessed forbidden set. The checker verifies rank and coverage of all nonzero U elements; a mere rank of F is not sound. Processing observed slices in canonical order preserves earlier choices when an observation prefix is extended; greedy choice is not a maximum-subspace guarantee. Equal hulls do not establish translation equivalence. Example: addresses {0,1,2,4} with distinct product slices give six forbidden shifts spanning dimension three, but cannot support a dimension-three U (shift 7 missing); the algorithm returns dimension two.

For the addressed-product family, all nonzero shifts among a full s-dimensional address subspace are forbidden, because distinct addresses have different polar support planes. Observing 2^j addresses in a j-dimensional address subspace gives d=2*2^j and dim U=j, hence lower bound 2^j+ceil(j/2). With all 32 addresses the 69-input family has d=64,h=5: L(f)=0, global nonlinear dimension exactly 69, AND count at least 35 (upper 63). In the 70-input nuisance graph, the observed slice addresses lie in the five-dimensional subspace with extra selector zero. The same h=5 is valid even without observing its other coset: dim L(f)<=1, dimension lower >=69, AND count >=35 (upper77). No extra observations and no global ANF. The previous within-slice bound of 32 remains valid, now strengthened to 35. For 1,2,4,8,16,32 observations the improved bounds are 1,3,5,10,18,35. Neither bound is a general optimum. This also cannot exceed ceil(n/2); the substantive advance is verified acquisition of a joint demand using a partial representation.
