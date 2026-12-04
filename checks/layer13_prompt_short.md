You are doing a blind re-formalisation for a verification record. You will be given three claims from a
mathematics paper, in prose only. For each, write the exact proposition you would state in Lean 4 (over ℤ,
with `th2 q = q^2+q+1` and `th3 q = q^3+q^2+q+1` given as ℤ-valued functions), with every quantifier and
hypothesis explicit. Do not prove anything. Do not guess at anything the prose does not say; if a hypothesis
is needed for the statement to be true and the prose leaves it implicit, say so explicitly after the
statement.

Claim 1 (a lemma in a paper on Cameron-Liebler line classes). "For real a, b define Q_{a,b}(c) = the sum over
the solids T through a fixed point P of (x_T - a)(x_T - b), evaluated through the two moment identities and
k_P = q*theta_2*c + C with c = c_P. Then Q_{a,b} is a polynomial of degree 2 in c, with leading coefficient
-q^4(q+1), whose coefficients depend only on q, a, b and C. At q = 7 the polynomial is
-19208c^2 + (19551 - 343a - 343b)c + 8C^2 - 57C(a+b) + 49C + 400ab."

Claim 2 (from the residue theorem). "The sum over the q+1 solids through a plane is an integer, hence
q/(q+1) times the difference of two plane counts is an integer, and since gcd(q, q+1) = 1, the two plane
counts are equal modulo q+1."

Claim 3 (from the two-parameter theorem). "Q_{a,b}(c_P) = 0 for every point P, and Q_{a,b} is a non-zero
quadratic, so the weights take at most two values."

Output: for each claim, one Lean `theorem` signature (name, binders, hypotheses, conclusion), then one line
"notes:" with anything the prose left implicit.
