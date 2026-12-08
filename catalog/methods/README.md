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
