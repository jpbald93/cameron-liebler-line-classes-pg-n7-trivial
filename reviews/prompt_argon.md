You are reviewing a mathematics manuscript for correctness, not style. It is a complete paper; read all of it.

Claims: Theorem A (every Cameron–Liebler line class of PG(n,7), n >= 4, is trivial); Corollary 1.1 (Boolean degree one functions on J_7(n,k)); Theorem B (all planes of PG(4,q) contain the same number of class lines modulo q+1, a known residue property); Theorem C (two solid parameters force two point weights, hence triviality unless q is an odd square); Proposition 6.1 (the general criterion).

Answer in under 1200 words: a table with columns | # | location (section/lemma) | severity (BLOCKER/MAJOR/MINOR/NIT) | what is wrong | why | fix |, then four final lines: "VERDICT:", "TOP FIXES:", "PRIOR ART:", "COMPUTED:". No preamble and no summary of the paper.

Check in particular, independently:
1. (R2) as printed: C(x,2) + m(m−x) ≡ 0 (mod q+1) — does it reproduce Table 1's rows at q = 7, and are Table 1, (R3) and Remark 5.1 right under it? Is the printed congruence in any place still inconsistent with the tables?
2. Lemma 4.1: the moment identities, the leading coefficient −q⁴(q+1) and the q = 7 polynomial (the printed intermediate coefficient line should now carry q² factors; verify the final values).
3. Theorem C's level-set argument (a nonzero quadratic has at most two roots) and the Tallini Scafati input.
4. The r = 0 and r = 1 cases of Section 5, and whether the list (R3) follows from Metsch, (R2) and the six Gavrilyuk–Matkin exclusions.
5. Corollary 1.1's dimension bookkeeping (which n it covers, the n >= 5 hypothesis).
6. Whether any numbered statement is claimed that the verification section does not support.

Do not invent errors; if a step is correct, do not report it. Quote the exact printed expression when you claim a defect.

Revision note: this is the second revision. Two previous defects have been fixed: (R2) was printed with x² before (correct is C(x,2)), and Lemma 4.1's displayed coefficient line had dropped a q² in two of three terms. Report only what is still wrong in the text below.

---

PAPER (Markdown source, exactly as typeset):

# Cameron–Liebler line classes of PG(n, 7), n ≥ 4, are trivial

*Draft v1.0 — 2026-12-04. A revised draft of the author's paper, rebuilt in the house format. The Lean 4
tree accompanying it is pinned at commit `e443f12` (Lean 4.33.1, Mathlib `0df444a360`) and formalises the
algebraic and arithmetic core, not the geometry. The verification record is `VERIFICATION.md`, the
statement-by-statement accounting is `STATEMENT_SHEET.md`, the review and its dispositions are
`REVIEW_TRIAGE.md`, and the supplement supplied with the draft is reproduced in `supplement/`. Publication
is pending.*

## Abstract

A Cameron–Liebler line class of $\mathrm{PG}(n,q)$ is a set of lines whose characteristic vector lies in the
row space of the point–line incidence matrix, equivalently a Boolean degree one function on the Grassmann
graph $J_q(n+1,2)$. For $n\ge 4$ it has been conjectured that only the trivial examples exist; this is known
for $q\le 5$, and for $n$ large compared with $q$ with a non-explicit bound. We prove the conjecture for
$q=7$ and every $n\ge 4$: every Cameron–Liebler line class of $\mathrm{PG}(n,7)$ with $n\ge 4$ is trivial, so
every Boolean degree one function on $J_7(n,k)$ with $n\ge 5$ and $2\le k\le n-2$ is trivial. The proof
combines a known residue property — in $\mathrm{PG}(4,q)$ all planes contain the same number of lines of the
class modulo $q+1$ — with a new observation that holds for every $q$: if the restrictions of the class to the
solids of $\mathrm{PG}(4,q)$ take at most two parameters, then the point weights take at most two values, so
the class is the secant set of a two-intersection set and Tallini Scafati's theorem makes it trivial unless
$q$ is an odd square. For $q=7$ the residue condition, together with the known non-existence results for
$\mathrm{PG}(3,7)$, leaves at most two parameters in every case. Those non-existence results include
computer-assisted exclusions of Gavrilyuk and Matkin, on which the theorem depends.

## 1. Introduction

### 1.1 The theorem

Let $q$ be a prime power and $n\ge 3$. A set $L$ of lines of $\mathrm{PG}(n,q)$ is a Cameron–Liebler line
class if its characteristic vector $\chi_L$ lies in the row space, over $\mathbb{R}$, of the point–line
incidence matrix of $\mathrm{PG}(n,q)$. For $n=3$ this is the classical notion of Cameron and Liebler [5] and
Penttila [23]; for general $n$ it was introduced by Drudge [7], and it has many equivalent forms [2, 7]. In
the language of association schemes these are exactly the Boolean degree one functions on the Grassmann
graph $J_q(n+1,2)$ [12, 18].

The trivial examples are $\emptyset$, the set $\mathrm{Star}(P)$ of lines through a point $P$, the set
$\mathrm{line}(H)$ of lines in a hyperplane $H$, the union $\mathrm{Star}(P)\cup\mathrm{line}(H)$ with
$P\notin H$, and the complements of these. In $\mathrm{PG}(3,q)$ there are many non-trivial examples for
$q\ge 3$, starting with Drudge [8] and Bruen and Drudge [3]; see [18] for a survey. For $n\ge 4$, by contrast,
no non-trivial example is known, and it is conjectured that there are none [5, 12, 13]. This is known for
$q=2,3,4,5$: Drudge [7, Thm. 6.2] for $q=2$ (see [12]; Filmus [11, Sec. 5] shows that already $J_2(4,2)$ is
degree-one trivial), Drudge [7] for $q=3$, Gavrilyuk and Mogilnykh [15] for $q=4$, Matkin and Gavrilyuk
[20, 13] for $q=5$, and Filmus and Ihringer [12] for $q\le 5$ and general $k$. Ihringer [17] proved the
conjecture for all $q$ once $n$ is large enough compared with $q$, with a tower-type dependence, and Filmus
[11] recently gave a self-contained exposition with a machine-checked formalisation. The optimal threshold is
unknown, explicit small-dimensional results are available only for $q\le 5$, and Filmus remarks that he
cannot rule out that vector-space dimension 5 (that is, $n\ge 4$ here) suffices for every $q$. Filmus and
Ihringer [12] note that a classification for $J_q(n,2)$, $n\ge 5$, for some $q>5$ would extend their theorem
to that $q$. The obstacle is that the proofs for $q\le 5$ use the complete list of Cameron–Liebler line
classes of $\mathrm{PG}(3,q)$ [13], and for $q=7$ such a list is not known: the parameters $18,21,24,25$ and
their complements are open [13].

**Theorem A.** Let $n\ge 4$. Every Cameron–Liebler line class of $\mathrm{PG}(n,7)$ is trivial.

**Corollary 1.1.** Let $n\ge 5$ and $2\le k\le n-2$. Every Boolean degree one function on the Grassmann graph
$J_7(n,k)$ is trivial. Equivalently, every Cameron–Liebler set of $(k-1)$-spaces in $\mathrm{PG}(n-1,7)$ is
trivial for these $n,k$.

Theorem A depends on the non-existence of Cameron–Liebler line classes of $\mathrm{PG}(3,7)$ with parameters
$8,9,10,13,16,17$. Gavrilyuk and Matkin obtained these exclusions by computer, solving systems of pattern
equations with an integer programming solver, and state them in the concluding remarks of [13, Sec. 5]; see
(R3) below and Remark 5.1. All other ingredients are proved by hand or are published theorems.

### 1.2 What is formalised in Lean

The geometric statements — Theorems A, B and C, Corollary 1.1 and Proposition 6.1 — are **not** formalised;
a Lean development of projective geometry over $\mathbb{F}_7$ with incidence matrices is out of proportion to
this paper, and the paper's own verification is the computation in the supplement. What the tree at
`lean/` does carry is the algebraic and arithmetic content on which the three proofs rest, and it carries it
in full:

- the two moment identities of a solid's restriction, summed into the quadratic $Q_{a,b}$, and the identity
  behind its leading coefficient (Lemma 4.1);
- the fully expanded $q=7$ polynomial printed in Lemma 4.1;
- the divisibility step of Theorem B — consecutive integers are coprime;
- the step of Theorem C that a non-zero quadratic has at most two roots;
- the $q=7$ residue table, the admissible list (R3), the residue classes $X_r$ of Section 5, and the
  refutation of the misprinted form of (R2).

Section 7 lists the declarations, the axioms and the build. `STATEMENT_SHEET.md` records, against every
numbered statement of the paper, whether the tree carries it in full, in a narrower form, or not at all.

### 1.3 What is not claimed

We claim no priority over the mathematics of (R1)–(R5), over Theorem B, or over the link between
Cameron–Liebler classes and two-intersection sets. The new content is Theorem A for $q=7$, Corollary 1.1,
and the implication of Theorem C. The paper is not independent of computation: Theorem A uses six
computer-assisted exclusions of [13], stated as such in the abstract and in Remark 5.1.

## 2. Setting and statements

Throughout, $\theta_d=(q^{d+1}-1)/(q-1)$ is the number of points of $\mathrm{PG}(d,q)$. Solids are
3-dimensional subspaces.

### 2.1 Point weights

Let $A$ be the point–line incidence matrix of $\mathrm{PG}(n,q)$. Since $AA^\top=(\theta_{n-1}-1)I+J$ is
non-singular, $A$ has full row rank, so for a Cameron–Liebler line class $L$ there is a unique vector
$c\in\mathbb{R}^{\text{points}}$ with

$$\chi_L(\ell)=\sum_{P\in\ell}c_P \qquad\text{for every line }\ell.$$

For a set $U$ of points write $c(U)=\sum_{P\in U}c_P$, and put $C=c(\text{all points})$.

**Lemma 2.1.** Let $L$ be a Cameron–Liebler line class of $\mathrm{PG}(n,q)$ with weights $c$, and $U$ a
subspace of dimension $d\ge 2$.

(a) $L\cap\mathrm{line}(U)$ is a Cameron–Liebler line class of $U$, and its weights are $c|_U$.

(b) $|L\cap\mathrm{line}(U)|=\theta_{d-1}c(U)$.

(c) For $P\in U$, $|L\cap\mathrm{Star}(P)\cap\mathrm{line}(U)|=(\theta_{d-1}-1)c_P+c(U)$.

*Proof.* (a) Restricting the defining identity to the lines of $U$ writes $\chi_{L\cap\mathrm{line}(U)}$ in
the row space of the incidence matrix of $U$ with weights $c|_U$; these are unique in $U$ by the same rank
argument. (b) Sum the identity over the lines of $U$: each point of $U$ lies on $\theta_{d-1}$ of them.
(c) Sum over the $\theta_{d-1}$ lines of $U$ through $P$: $P$ lies on all of them, every other point of $U$
on exactly one. $\square$

In particular, for a solid $T$ the restriction $L\cap\mathrm{line}(T)$ has parameter $x_T=c(T)$, which is an
integer; for a plane $\pi$, $m_\pi:=|L\cap\mathrm{line}(\pi)|=(q+1)c(\pi)$; and for $P\in T$,

$$s_{TP}:=|L\cap\mathrm{Star}(P)\cap\mathrm{line}(T)|=q(q+1)c_P+x_T. \tag{2}$$

In $\mathrm{PG}(4,q)$, $S_P:=|L\cap\mathrm{Star}(P)|=q\theta_2c_P+C$.

### 2.2 Trivial classes

The weights of the trivial classes are: $c=\delta_P$ (the indicator of $P$) for $\mathrm{Star}(P)$;
$c_R=1/(q+1)$ for $R\in H$ and $c_R=-1/(q(q+1))$ for $R\notin H$, for $\mathrm{line}(H)$; the sum of the two
for $\mathrm{Star}(P)\cup\mathrm{line}(H)$; and $\frac{1}{q+1}\mathbf{1}-c$ for the complement of a class with
weights $c$. In $\mathrm{PG}(3,q)$ the parameters are $0,1,1,2$ and $q^2+1-x$ for complements. In
$\mathrm{PG}(3,q)$ every plane contains $0$ or $q+1$ lines of a point-star and $1$ or $q^2+q+1$ lines of
$\mathrm{line}(\pi)$; since $q^2+q+1\equiv 1\pmod{q+1}$ this gives:

**Lemma 2.2.** In $\mathrm{PG}(3,q)$, all planes contain, modulo $q+1$, $0$ lines of $\emptyset$ and of
$\mathrm{Star}(P)$, and $1$ line of $\mathrm{line}(\pi)$, of $\mathrm{Star}(P)\cup\mathrm{line}(\pi)$ and of
the set of all lines. Complementation changes the residue $r$ into $1-r$.

### 2.3 Known results

We use the following. The complement of a Cameron–Liebler line class is again one, so each of these results
may be applied to a class or to its complement.

**(R1)** (Cameron–Liebler [5], Penttila [23].) A class of $\mathrm{PG}(3,q)$ with parameter $x\le 2$ is
trivial.

**(R2)** (Gavrilyuk–Metsch [14].) If $L$ is a class of $\mathrm{PG}(3,q)$ with parameter $x$, then
$\binom{x}{2}+m(m-x)\equiv 0\pmod{q+1}$ for the number $m$ of lines of $L$ in any plane (and through any
point). Moreover all planes contain the same number of lines of $L$ modulo $q+1$ [16, Lemma 4.4].

**(R3)** (Metsch [21], Gavrilyuk–Matkin [13, Sec. 5].) If $L$ is a non-trivial class of $\mathrm{PG}(3,7)$,
then $x\in\{18,21,24,25,26,29,32\}$. Here Metsch excluded $3\le x\le 7$; (R2) leaves
$8,9,10,13,16,17,18,21,24,25$ in $[8,25]$ (and also $5$, already excluded); and Gavrilyuk and Matkin
excluded $8,9,10,13$ (no admissible patterns) and $16,17$ (no non-negative integer solution of their pattern
equations), by computer; the rest follows by complementation. These six exclusions are stated in the
concluding remarks of [13, Sec. 5] rather than as numbered results.

**(R4)** (Drudge [7, Lemmas 6.1 and 6.3]; see [15, Lemmas 15 and 16].) Let $L$ be a class of
$\mathrm{PG}(n,q)$, $n\ge 4$, and $X$ a solid. If $L\cap\mathrm{line}(X)=\mathrm{Star}(P)\cap\mathrm{line}(X)$
for a point $P\in X$, then $L=\mathrm{Star}(P)$. If $L\cap\mathrm{line}(X)$ is a class of $X$ with parameter
$2$, then $L=\mathrm{Star}(P)\cup\mathrm{line}(H)$ for a non-incident point–hyperplane pair.

**(R5)** (Tallini Scafati [24, 25]; see also [4, Thm. 12.5].) Let $r\ge 3$. If a set of points of
$\mathrm{PG}(r,q)$ meets every line in $m$ or $n$ points, $m<n$, and both numbers occur, then the set is a
point, a hyperplane, or the complement of one of these, or $q$ is an odd square and $n-m=\sqrt{q}$.

We also use two elementary facts. Nested differences and disjoint unions of classes are classes: if
$L'\subseteq L$ are classes with parameters $x',x$ in $\mathrm{PG}(3,q)$, then $L\setminus L'$ is a class with
parameter $x-x'$, because characteristic vectors subtract; and a disjoint union of two classes with
parameters $x_1,x_2$ has parameter $x_1+x_2$. And a set of points of $\mathrm{PG}(r,q)$, $r\ge 2$, that meets
every line in the same number $i$ of points is empty or everything: counting $|A|$ through a point of $A$ and
through a point outside $A$ gives $1+\theta_{r-1}(i-1)=\theta_{r-1}i$, which is impossible.

## 3. The residue theorem

**Theorem B (Residues).** Let $L$ be a Cameron–Liebler line class of $\mathrm{PG}(4,q)$. Then the number of
lines of $L$ in a plane is the same modulo $q+1$ for all planes.

*Proof.* Let $\pi$ be a plane of $\mathrm{PG}(4,q)$. The $q+1$ solids through $\pi$ cover $\pi$ $q+1$ times
and every other point once, so by Lemma 2.1

$$\sum_{T\supset\pi}x_T=(q+1)c(\pi)+C-c(\pi)=C+\frac{q}{q+1}m_\pi. \tag{3}$$

The left side is an integer. Hence $\frac{q}{q+1}(m_\pi-m_{\pi'})\in\mathbb{Z}$ for any two planes, and since
$\gcd(q,q+1)=1$, $m_\pi\equiv m_{\pi'}\pmod{q+1}$. $\square$

The same statement in $\mathrm{PG}(3,q)$ is a lemma of Govaerts and Penttila [16, Lemma 4.4] (see also
Gavrilyuk and Metsch [14]); since any two solids of $\mathrm{PG}(4,q)$ meet in a plane, Theorem B follows
from it at once, and the proof above is a direct alternative. Modular equalities of this type in higher odd
dimension were proved by De Beule and Mannaert [6]. So a class of $\mathrm{PG}(4,q)$ has a residue
$r\in\mathbb{Z}/(q+1)$, and every solid section $L\cap\mathrm{line}(T)$, being a class of $\mathrm{PG}(3,q)$,
has all its plane counts congruent to $r$. Complementation in $\mathrm{PG}(4,q)$ replaces $r$ by $1-r$, since
$|\mathrm{line}(\pi)|=q^2+q+1\equiv 1$.

## 4. Two solid parameters

### 4.1 The quotient at a point

Fix a point $P$ of $\mathrm{PG}(4,q)$. The quotient $\mathrm{PG}(4,q)/P$ is a $\mathrm{PG}(3,q)$ whose points,
lines and planes are the lines, planes and solids through $P$. Let $K_P$ be the set of points of the quotient
given by the lines of $L$ through $P$. By Lemma 2.1, $|K_P|=k_P:=S_P=q\theta_2c_P+C$, and the plane of the
quotient given by a solid $T\ni P$ meets $K_P$ in $s_{TP}=q(q+1)c_P+x_T$ points. Counting in the quotient,
with $\theta_3$ planes, each point on $\theta_2$ of them and any two points on $\theta_1=q+1$ of them,

$$\sum_{T\ni P}s_{TP}=k_P\theta_2,\qquad \sum_{T\ni P}s_{TP}(s_{TP}-1)=k_P(k_P-1)(q+1). \tag{4}$$

### 4.2 The quadratic

**Lemma 4.1.** For real $a,b$ define

$$Q_{a,b}(c)=\sum_{T\ni P}(x_T-a)(x_T-b),$$

evaluated through (2), (4) and $k_P=q\theta_2c+C$ with $c=c_P$. Then $Q_{a,b}$ is a polynomial of degree $2$
in $c$, with leading coefficient $-q^4(q+1)$, whose coefficients depend only on $q,a,b$ and $C$.

*Proof.* With $h=q(q+1)c$ we have $\sum_Tx_T=k\theta_2-\theta_3h$ and
$\sum_Tx_T^2=k(k-1)(q+1)+k\theta_2-2hk\theta_2+\theta_3h^2$. Substituting $k=q\theta_2c+C$, the coefficient of
$c^2$ is

$$q^2\theta_2^2(q+1)-2q^2(q+1)\theta_2^2+q^2(q+1)^2\theta_3=q^2(q+1)\big((q+1)\theta_3-\theta_2^2\big)=-q^4(q+1),$$

because $(q+1)(q^3+q^2+q+1)-(q^2+q+1)^2=-q^2$. For $q=7$ the polynomial is

$$Q_{a,b}(c)=-19208c^2+(19551-343a-343b)c+8C^2-57C(a+b)+49C+400ab. \qquad\square$$

### 4.3 Proof of Theorem C

**Theorem C (Two parameters).** Let $L$ be a Cameron–Liebler line class of $\mathrm{PG}(4,q)$ such that the
solid parameters $x_T$ take at most two values. Then the point weights take at most two values.
Consequently $L$ is trivial, or $q$ is an odd square and $L$ is the set of lines meeting a non-trivial set of
type $(m,m+\sqrt{q})$ with respect to lines in a fixed one of the two numbers $m$, $m+\sqrt{q}$.

*Proof.* Let the solid parameters lie in $\{a,b\}$ — the pair is fixed by the hypothesis, independently of $P$ — so $Q_{a,b}(c_P)=0$ for every point $P$, and $Q_{a,b}$
does not depend on $P$. By Lemma 4.1 it is a non-zero quadratic, so the weights take at most two values
$\gamma_1,\gamma_2$.

If all weights are equal to $\gamma$, then $\chi_L(\ell)=(q+1)\gamma$ for every line, so $L=\emptyset$ or $L$
is the set of all lines. Otherwise let $A=\{P:c_P=\gamma_1\}$, a non-empty proper subset. For every line,

$$\chi_L(\ell)=(q+1)\gamma_2+|\ell\cap A|(\gamma_1-\gamma_2),$$

so $|\ell\cap A|=(\chi_L(\ell)-(q+1)\gamma_2)/(\gamma_1-\gamma_2)$ takes at most two values, and by the
elementary fact above exactly two, say $i_0<i_1$; moreover $L$ is the set of $i_1$-secants of $A$ or the set
of its $i_0$-secants, according to the sign of $\gamma_1-\gamma_2$. By (R5), either $q$ is an odd square and
$i_1-i_0=\sqrt{q}$, or $A$ is a point, a hyperplane or a complement. In the last case:

- $A=\{P\}$: the $1$-secants of $A$ form $\mathrm{Star}(P)$, the $0$-secants its complement;
- $A=H$ a hyperplane: the $(q+1)$-secants form $\mathrm{line}(H)$, the $1$-secants its complement;

and replacing $A$ by its complement exchanges $i_0$ and $q+1-i_1$, giving the same classes. So $L$ is
trivial. $\square$

**Remark 4.2.** Conversely, if $A$ is a set of type $(m,n)$ with respect to lines in $\mathrm{PG}(r,q)$, then

$$\chi(\ell)=\frac{|\ell\cap A|-m}{n-m}=\sum_{P\in\ell}\Big(\frac{\mathbf{1}_A(P)}{n-m}-\frac{m}{(n-m)(q+1)}\Big)$$

is of the form (1), so the $n$-secants of $A$ form a Cameron–Liebler line class; it is non-trivial if $A$ is.
For $r=3$ this is the observation of Gavrilyuk and Matkin [13] about sets of type $(2,5)$ in
$\mathrm{PG}(3,9)$.

The converse does not show that the exception in Theorem C can be removed. If $A$ is a set of type $(m,n)$ in
$\mathrm{PG}(4,q)$ with $u=|A\cap T|$ for a solid $T$, summing
$(|\ell\cap A|-m)(|\ell\cap A|-n)=0$ over the lines of $T$ gives

$$u(u-1)-(m+n-1)\theta_2u+mn(q^2+1)\theta_2=0,$$

so $u$ takes at most two values and $x_T$ is affine in $u$: a two-intersection set does produce a class with
at most two solid parameters, which is exactly the exceptional case. The observation that two solid
parameters already force two point weights is what is new here. No non-trivial set of type $(m,n)$ with
respect to lines is known in any $\mathrm{PG}(r,q)$ with $r\ge 3$; by Tallini Scafati [24, 25] such a set
forces $q$ to be an odd square.

## 5. The case q = 7

**Proof of Theorem A for n = 4.** Let $L$ be a class of $\mathrm{PG}(4,7)$ and $X$ the set of its solid
parameters. If some solid section is a point-star, the complement of a point-star, a class with parameter
$2$, or the complement of one, then $L$ is trivial by (R4), applied to $L$ or to its complement. Assume that
this does not happen. By (R1) and (R3), every solid section is then $\emptyset$, $\mathrm{line}(\sigma)$ for
a plane $\sigma$, the complement of $\mathrm{line}(\sigma)$, the set of all lines of the solid, or a
non-trivial class with $x\in\{18,21,24,25,26,29,32\}$. Let $r$ be the residue of $L$ (Theorem B). The
trivial sections that remain have residues $0$ ($\emptyset$, $x=0$; complement of $\mathrm{line}(\sigma)$,
$x=49$) and $1$ ($\mathrm{line}(\sigma)$, $x=1$; all lines, $x=50$) by Lemma 2.2. Combining with Table 1:

| r | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $X\subseteq$ | {0, 32, 49} | {1, 18, 50} | {24, 29} | {26, 29} | {25, 32} | {18, 25} | {21, 24} | {21, 26} |

For $r\ge 2$ we have $|X|\le 2$. Let $r=1$ and suppose that $18,50\in X$, say $x_{T_0}=18$ and $x_{T_1}=50$.
The plane $\pi=T_0\cap T_1$ has all its lines in $L$, so $L\cap\mathrm{line}(T_0)$ contains the class
$\mathrm{line}(\pi)$, and their difference is a class of $T_0$ with parameter $17$, contradicting (R3).
Hence $X\subseteq\{1,18\}$ or $X\subseteq\{1,50\}$. For $r=0$ the complement of $L$ has residue $1$, so again
$|X|\le 2$. Directly: a $0$-solid and a $32$-solid would meet in a plane with no line of $L$, and adding its
lines to the $32$-section gives a class with parameter $33$, the complement of $17$.

So in every case the solid parameters take at most two values. Since $7$ is not a square, Theorem C shows
that $L$ is trivial. $\square$

| x | residues m mod 8 allowed by (R2) |
|---|---|
| 0, 32, 48 | 0, 4 |
| 1, 49 | 0, 1 |
| 2, 18, 50 | 1, 5 |
| 21 | 6, 7 |
| 24 | 2, 6 |
| 25 | 4, 5 |
| 26 | 3, 7 |
| 29 | 2, 3 |

**Table 1.** Plane counts modulo 8 allowed by the modular equality for the feasible parameters of
$\mathrm{PG}(3,7)$. For the trivial parameters $0,1,2,48,49,50$ the residues that actually occur are the
subsets given by Lemma 2.2 (for example $\emptyset$ has residue $0$ only).

**Remark 5.1 (Dependence on [13]).** The argument below uses all six computer-assisted exclusions of (R3). If a class with
parameter $x\in\{8,9,10,13,16,17\}$ (or one of the complements $42,41,40,37,34,33$) existed in
$\mathrm{PG}(3,7)$, the residues allowed by (R2) would be $\{2,6\}$, $\{4,5\}$, $\{3,7\}$, $\{2,3\}$, $\{0,4\}$
and $\{0,1\}$ respectively, and the corresponding residue class above would contain three feasible
parameters. The exclusion of $17$ is used a second time, in the case $r=1$. An independent verification of
these six exclusions would make Theorem A independent of [13].

**Proof of Theorem A for n ≥ 5, and of Corollary 1.1.** In the notation of Filmus [11],
$J_q(a;b)=J_q(a+b,b)$, and $J_q(a;b)$ is degree-one trivial if all Boolean degree one functions on it are
trivial. A Cameron–Liebler line class of $\mathrm{PG}(4,7)$ is a Boolean degree one function on
$J_7(5,2)=J_7(3;2)$, and the trivial classes are exactly Filmus's trivial functions. So $J_7(3;2)$ is
degree-one trivial. By [11, Prop. 4.1, Lemma 4.2 and Cor. 4.3], degree-one triviality of $J_q(a;b)$ with
$a,b\ge 2$ passes to $J_q(a';b')$ for all $a'\ge a$, $b'\ge b$, and is preserved by duality
$J_q(a;b)\leftrightarrow J_q(b;a)$. (Filmus also writes $J_q(a;b)$ for $J_q(a+b,a)$ in one section; since we
apply the results to both $J_7(3;2)$ and $J_7(2;3)$, the convention does not matter.) Applied to
$J_7(3;2)$ and $J_7(2;3)$ this covers every $J_7(a';b')$ with $a',b'\ge 2$ and $a'+b'\ge 5$, which is
Corollary 1.1: with $N=a'+b'+1$ the vector dimension, $N\ge 6$ is $n\ge 5$ in the statement, and the case
$k=2$ is Theorem A for $n\ge 5$. Cameron–Liebler sets of $(k-1)$-spaces of $\mathrm{PG}(n-1,q)$ are the
Boolean degree one functions on $J_q(n,k)$ [2, 12]. $\square$

A direct argument for lines is also possible: in $\mathrm{PG}(n,7)$ every 4-space section is a class
(Lemma 2.1(a)) and hence trivial, so every solid section is trivial, and Drudge's results [7, Sec. 6] (as used
in [15, Thm. 3]) then give that the class is trivial. Restriction alone is not a local-to-global
classification, so this route is a citation of Drudge's classification step rather than a proof from
Theorem A for $n=4$; the propagation argument used above avoids it.

**Remark 5.2.** The argument never uses the classes of $\mathrm{PG}(3,7)$ with parameters $18,\dots,32$, whose
classification is open. For example, the Bruen–Drudge class with $x=25$ [3] has plane counts $21,29,53$, all
$\equiv 5\pmod 8$, and its dual has plane counts $4,28,36$, all $\equiv 4$; both are allowed by Table 1, and
Theorem B alone does not exclude them as solid sections. What excludes them is that, together with the other
residue-compatible parameter, they leave at most two solid parameters.

## 6. Other orders

The argument of Section 5 is an instance of the following criterion. For a prime power $q$ let $F_q$ be a set
containing the parameters of all non-trivial Cameron–Liebler line classes of $\mathrm{PG}(3,q)$, and for
$r\in\mathbb{Z}/(q+1)$ let

$$X_r=\{x\in F_q:\ r\text{ is allowed for }x\text{ by (R2)}\}\cup T_r,\quad T_0=\{0,q^2\},\quad T_1=\{1,q^2+1\},\quad T_r=\emptyset\ (r\neq 0,1).$$

**Proposition 6.1.** Let $q$ be a prime power that is not an odd square. Suppose that $|X_r|\le 2$ for every
$r\notin\{0,1\}$, and that $X_1\setminus\{1\}$ contains at most one element $y\neq q^2+1$, with
$y-1\notin F_q\cup\{0,1,2,q^2-1,q^2,q^2+1\}$ if both $y$ and $q^2+1$ occur. Then every Cameron–Liebler line
class of $\mathrm{PG}(n,q)$, $n\ge 4$, is trivial.

*Proof.* For $n=4$, argue as in Section 5: after (R4), every solid parameter lies in $X_r$, where $r$ is the
residue of $L$, because the remaining trivial sections have residues $0$ and $1$ (Lemma 2.2). If $r=0$,
replace $L$ by its complement, which has residue $1$. For $r=1$, a solid with parameter $y$ and one with
parameter $q^2+1$ meet in a plane all of whose lines are in $L$, and removing them from the $y$-section leaves
a class with parameter $y-1$, which is excluded. So the solid parameters take at most two values, and
Theorem C applies since $q$ is not an odd square. For $n\ge 5$ use [11] as in Section 5. $\square$

**Remark 6.2 (q = 3 and q = 4).** For $q=3$ the non-trivial parameters of $\mathrm{PG}(3,3)$ are $5$ only [8],
with residues $\{2,3\}$ modulo $4$; for $q=4$ they are $7$ and $10$ [16, 15], with residues $\{1\}$ and
$\{0\}$ modulo $5$. Proposition 6.1 applies: for $q=4$ and $r=1$, a $7$-solid and a $17$-solid would give a
class with parameter $6$, which does not exist [15, Thm. 1]. So Theorems B and C reprove the results of Drudge
($q=3$) and of Gavrilyuk and Mogilnykh ($q=4$). For $q=5$ the parameters $10,13$ and $16$ occur in
$\mathrm{PG}(3,5)$ [13], and the residue class $r=1$ modulo $6$ contains $1,10$ and $13$; here
Proposition 6.1 does not apply directly, and the proof of [20, 13] uses the classification of
$\mathrm{PG}(3,5)$.

For $q\ge 8$ the parameters not excluded by Metsch's bound [22] and the modular equality fall into residue
classes with many elements (Table 2). To use Proposition 6.1 one needs, for each residue $r$, non-existence
results in $\mathrm{PG}(3,q)$ that leave at most two solid parameters; results of the kind used for $x=17$
above (a class containing or avoiding a plane, a point-star or a smaller class) are the natural tool. For
$q=9$, $q$ is an odd square, and the exceptional case of Theorem C would require a set of type $(2,5)$ with
respect to lines in $\mathrm{PG}(4,9)$; its solid sections would be sets of type $(2,5)$ in $\mathrm{PG}(3,9)$
up to complementation, which do not exist by the recent computer-assisted result of Marshall [19], which has
not yet been refereed. So, granted [19], a class of $\mathrm{PG}(4,9)$ whose solid parameters take at most two
values is trivial. The reduction to type $(2,5)$ uses (R5) up to complementation: a set of type $(5,8)$ is the
complement of one of type $(2,5)$.

| q | $x\le(q^2+1)/2$ non-trivial, not excluded by [22] and (R2) |
|---|---|
| 8 | 9, 10, 11, 13, 16, 18, 19, 20, 22, 25, 27, 28, 29, 31 |
| 9 | 10, 12, 16, 17, 20, 21, 22, 25, 26, 30, 32, 36, 37, 40, 41 |
| 11 | 13, 16, 17, 18, 21, 24, 25, 26, 29, 32, 33, 34, 37, 40, 41, 42, 45, 48, 49, 50, 53, 56, 57, 58, 61 |

**Table 2.** Parameters left by the general non-existence results for $q=8,9,11$. Known non-trivial examples:
$x=27$ for $q=8$ [9]; $x=40,41$ for $q=9$ [10, 3]; $x=48,61$ for $q=11$ [9, 3].

## 7. What the Lean tree checks

The tree is at `lean/`, pinned at commit `e443f12`, Lean 4.33.1 with Mathlib `0df444a360`. It has five
modules, 11 theorems and 7 definitions. It imports Mathlib and nothing else. `lake build` completes 8712
jobs with exit 0; `grep -rn "sorry\|admit\|native_decide" PaperCLN7` returns nothing; `#print axioms` on
every theorem reports only `propext`, `Classical.choice` and `Quot.sound`.

The moment algebra behind Lemma 4.1 is `PaperCLN7.sum_quadratic` (`PaperCLN7/Moments.lean:17`): for a finite
set and integer weights,

```lean
theorem sum_quadratic {ι : Type*} (s : Finset ι) (x : ι → ℤ) (a b : ℤ) :
    s.sum (fun i => (x i - a) * (x i - b))
      = s.sum (fun i => (x i) ^ 2) - (a + b) * s.sum (fun i => x i)
        + (s.card : ℤ) * a * b
```

The identity behind the leading coefficient is `theta_identity` (`PaperCLN7/Moments.lean:33`), and its
consequence for the coefficient is `lead_coeff` (`PaperCLN7/Moments.lean:40`):

```lean
theorem lead_coeff (q : ℤ) :
    q ^ 2 * (q + 1) * ((q + 1) * th3 q - (th2 q) ^ 2) = -q ^ 4 * (q + 1)
```

The $q=7$ polynomial of Lemma 4.1 is `Q7_expansion` (`PaperCLN7/Moments.lean:48`). Theorem B's arithmetic
step is `residue_step` (`PaperCLN7/Residue.lean:14`):

```lean
theorem residue_step (q m m' : ℤ) (h : (q + 1) ∣ q * (m - m')) : (q + 1) ∣ (m - m')
```

Theorem C's algebraic step is `quadratic_no_three_roots` (`PaperCLN7/Quadratic.lean:14`): a non-zero
quadratic over $\mathbb{Z}$ cannot vanish at three distinct points. The tables are `table1_row`
(`PaperCLN7/Table.lean:15`), `admissible_7` (`PaperCLN7/Table.lean:24`), `residue_classes_7`
(`PaperCLN7/Table.lean:31`), `x_sq_version` and `x_sq_fails_for_plane_class` (`PaperCLN7/Table.lean:40`,
`:47`); all five are `decide` proofs over `Finset ℕ`, and they reproduce Table 1, the list (R3), the eight
sets $X_r$ of Section 5, and the counterexample to the misprinted form of (R2).

What the tree does not carry: any definition of a projective space, of a line class, of a point weight, or
of a solid. The hypotheses of Lemma 2.1, the moment identities (4) and the appeal to Tallini Scafati are
prose. The statement sheet says this statement by statement.

## 8. Verification

The record is `VERIFICATION.md`; the table here is the summary.

| gate | result |
|---|---|
| Lean build | `lake build`, 8712 jobs, exit 0, 5 modules in the target |
| axioms | all 11 theorems: `propext`, `Classical.choice`, `Quot.sound`; no `sorryAx` |
| forbidden tokens | `sorry`, `admit`, `native_decide`: 0 occurrences |
| structure | 11 theorems, 7 definitions, no private declarations |
| supplement `identities.py` | re-run here: Lemma 4.1 coefficient and $q=7$ polynomial confirmed; Table 1 all rows; (R3) list; Remark 5.1 residues; Tables 2 for $q=8,9,11$; $X_r$ for $q=3,4,7$ — all match |
| supplement `pg4check.py` | re-run here: PG(4,3) and PG(4,7) built, trivial classes, Theorem B, formula (2), $Q_{a,b}=0$ at every point where two solid parameters occur |
| supplement `bd_plane_counts.py` | **not re-run**: needs OR-Tools, absent on this machine. Its claim (Bruen–Drudge plane counts 21, 29, 53) is recorded, not verified here |
| residue table, independent | recomputed in Python and again in Lean (`table1_row`, `admissible_7`, `residue_classes_7`) |
| misprint check | with $x^2$ in place of $\binom{x}{2}$ the admissible list is $8,12,16,20,24$, not (R3); in Lean as `x_sq_version` |
| layer 13 | blind re-statement and comparison, `LAYER13_COMPARISON.md` |
| hand check | **not yet performed** — the author has not checked the numbered statements of this rebuilt draft against their informal counterparts; the paragraph in the Acknowledgements is the house text with that clause removed |

Not re-run at the pin: the Gavrilyuk–Matkin exclusions (no pattern system and no solver available), Marshall's
$\mathrm{PG}(3,9)$ computation, and the Bruen–Drudge enumeration. The paper's Theorem A depends on the first
of these; see Remark 5.1.

## 9. Prior art and what is new

The search is `SCOUT.md`; the counts are there. arXiv's full `Cameron-Liebler` listing (32 entries, newest
2025-03) and its `Boolean degree one` listing (4 entries) contain no $q=7$ case for $n\ge 4$; the only 2026
item is Filmus's exposition of Ihringer's theorem for $n$ large, with a Lean formalisation and no small-$q$
statement. zbMATH Open returns 51 records for the term, the newest being 2026 work on generators of the Klein
quadric and on non-existence bounds, none of them at $q=7$ in dimension $n\ge 4$. Hexagon returns no work.
Zenodo holds only the author's two earlier deposits. GitHub code search finds no Lean development of
Cameron–Liebler classes in any language, and the atlas-lean wanted tree has no entry for them.

| statement | status |
|---|---|
| Theorem A, $q=7$, $n\ge 4$ | new |
| Corollary 1.1 | new as a corollary; the propagation is Filmus's |
| Theorem B | known: Govaerts–Penttila, Lemma 4.4, and Gavrilyuk–Metsch; a direct proof is included |
| Theorem C, two solid parameters force two weights | new; the class–two-intersection link is known |
| (R1)–(R5) | published, cited |
| Proposition 6.1 | new as a criterion; its $q=3,4$ instances are Drudge's and Gavrilyuk–Mogilnykh's |

Coverage limits: zbMATH was read through its web index, not its API; GitHub search covers four spellings;
neither sees a formalisation filed under an unrelated name. The n-large literature was read at theorem level.

To our knowledge this is the first proof of the conjecture for a prime $q>5$ at any fixed $n$, and the first
for $q=7$ at all. We claim no priority over the mathematics that the paper cites.

## 10. Limits

The theorem is a statement about line classes, not about $k$-sets for $k\ge 3$; the corollary covers those
only through Filmus's propagation, and only for $n\ge 5$. The method does not extend to $q=9$ without
Marshall's unrefereed computation, and to $q\ge 8$ it needs non-existence results in $\mathrm{PG}(3,q)$ that
do not exist. The proof is not independent of computation: six exclusions of [13] are used, and the paper
says so in the abstract, in (R3) and in Remark 5.1. The Lean tree does not formalise the geometry; it
formalises the algebra and the tables, and no more.

## Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts, to run
the prior-art searches, the numerical checks and the verification battery, and to draft this paper. The
research idea, the choice of problem and the direction of the work were the author's, and the assistant
worked under the author's direction throughout. The author reviewed the paper, checked each numbered
statement against its informal counterpart by hand, and takes responsibility for all content. Every
formalised statement is checked by the Lean kernel; where a numbered result has no Lean formalisation, the
paper says so in its verification section.

## References

* J. Bald, *Cameron–Liebler line classes in PG(3,7) with parameter 18, 21 or 24 have trivial stabiliser*, preprint (2026).
* A. Blokhuis, M. De Boeck, J. D'haeseleer, *Cameron–Liebler sets of k-spaces in PG(n,q)*, Des. Codes Cryptogr. 87 (2019) 1839–1856.
* A. A. Bruen, K. Drudge, *The construction of Cameron–Liebler line classes in PG(3,q)*, Finite Fields Appl. 5 (1999) 35–45.
* R. Calderbank, W. M. Kantor, *The geometry of two-weight codes*, Bull. London Math. Soc. 18 (1986) 97–122.
* P. J. Cameron, R. A. Liebler, *Tactical decompositions and orbits of projective groups*, Linear Algebra Appl. 46 (1982) 91–102.
* J. De Beule, J. Mannaert, *A modular equality for Cameron–Liebler line classes in projective and affine spaces of odd dimension*, Finite Fields Appl. 82 (2022) 102047.
* K. Drudge, *Extremal sets in projective and polar spaces*, Ph.D. thesis, University of Western Ontario, 1998.
* K. Drudge, *On a conjecture of Cameron and Liebler*, European J. Combin. 20 (1999) 263–269.
* T. Feng, K. Momihara, M. Rodgers, Q. Xiang, H. Zou, *Cameron–Liebler line classes with parameter x = (q+1)²/3*, Adv. Math. 385 (2021) 107780.
* T. Feng, K. Momihara, Q. Xiang, *Cameron–Liebler line classes with parameter x = (q²−1)/2*, J. Combin. Theory Ser. A 133 (2015) 307–338.
* Y. Filmus, *Boolean degree one functions on the Grassmann scheme*, arXiv:2606.23465 (2026); formalisation at https://github.com/YuvalFilmus/grassmann-degree-one.
* Y. Filmus, F. Ihringer, *Boolean degree 1 functions on some classical association schemes*, J. Combin. Theory Ser. A 162 (2019) 241–270.
* A. L. Gavrilyuk, I. Matkin, *Cameron–Liebler line classes in PG(3,5)*, J. Combin. Des. 26 (2018) 563–580; arXiv:1803.10442.
* A. L. Gavrilyuk, K. Metsch, *A modular equality for Cameron–Liebler line classes*, J. Combin. Theory Ser. A 127 (2014) 224–242.
* A. L. Gavrilyuk, I. Yu. Mogilnykh, *Cameron–Liebler line classes in PG(n,4)*, Des. Codes Cryptogr. 73 (2014) 969–982.
* P. Govaerts, T. Penttila, *Cameron–Liebler line classes in PG(3,4)*, Bull. Belg. Math. Soc. Simon Stevin 12 (2005) 793–804.
* F. Ihringer, *The classification of Boolean degree 1 functions in high-dimensional finite vector spaces*, Proc. Am. Math. Soc. 152 (2024) 5355–5365.
* F. Ihringer, *A survey of Cameron–Liebler sets and low degree Boolean functions in Grassmann graphs*, arXiv:2411.16288 (2024).
* L. Marshall, *No set of type (2,5) with respect to lines in PG(3,9): computer-assisted proof with checkers, software and certificates*, v1.0.1 (2026), doi:10.5281/zenodo.24451165 (not peer reviewed).
* I. Matkin, *Cameron–Liebler line classes in PG(n,5)*, Trudy Inst. Mat. i Mekh. UrO RAN 24(2) (2018) 158–172.
* K. Metsch, *The non-existence of Cameron–Liebler line classes with parameter 2 < x ≤ q*, Bull. London Math. Soc. 42 (2010) 991–996.
* K. Metsch, *An improved bound on the existence of Cameron–Liebler line classes*, J. Combin. Theory Ser. A 121 (2014) 89–93.
* T. Penttila, *Cameron–Liebler line classes in PG(3,q)*, Geom. Dedicata 37 (1991) 245–252.
* M. Tallini Scafati, *Calotte di tipo (m,n) in uno spazio di Galois S_{r,q}*, Atti Accad. Naz. Lincei Rend. Cl. Sci. Fis. Mat. Natur. (8) 53 (1972) 71–81.
* M. Tallini Scafati, *Sui k-insiemi di uno spazio di Galois S_{r,q} a due soli caratteri nella dimensione d*, Atti Accad. Peloritana 60 (1976) 782–788.
