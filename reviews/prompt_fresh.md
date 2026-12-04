You are reviewing a mathematics manuscript for correctness, not style. Claims: Theorem A (every CL line class of PG(n,7), n >= 4, is trivial); Corollary 1.1; Theorem B (all planes of PG(4,q) carry the same number of class lines mod q+1); Theorem C (two solid parameters force two point weights, hence triviality unless q is an odd square).

Find mathematical errors, gaps, unjustified steps and overclaims. Under 900 words: a table | # | location | severity (BLOCKER/MAJOR/MINOR/NIT) | what is wrong | why | fix |, then "VERDICT:", "TOP FIXES:", "PRIOR ART:", "COMPUTED:". Do not invent errors.

Check: identity (3) and the integrality step; Lemma 4.1's moments, leading coefficient and q = 7 polynomial; Theorem C's level-set argument and Tallini Scafati; whether the printed (R2) reproduces Table 1 at q = 7; the r=0 and r=1 cases; whether (R3) follows from Metsch, (R2) and the six exclusions.

Source (Sections 2-5 of the revised paper) follows.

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

(R1)-(R5) are cited results: (R1) a class of PG(3,q) with x <= 2 is trivial; (R2) the modular equality C(x,2)+m(m-x) = 0 mod (q+1) and all planes equal mod q+1; (R3) a non-trivial class of PG(3,7) has x in {18,21,24,25,26,29,32}; (R4) Drudge's solid lemmas; (R5) Tallini Scafati on sets meeting every line in m or n points.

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

$$q^2\theta_2^2(q+1)-2(q+1)\theta_2^2+(q+1)^2\theta_3=q^2(q+1)\big((q+1)\theta_3-\theta_2^2\big)=-q^4(q+1),$$

because $(q+1)(q^3+q^2+q+1)-(q^2+q+1)^2=-q^2$. For $q=7$ the polynomial is

$$Q_{a,b}(c)=-19208c^2+(19551-343a-343b)c+8C^2-57C(a+b)+49C+400ab. \qquad\square$$

### 4.3 Proof of Theorem C

**Theorem C (Two parameters).** Let $L$ be a Cameron–Liebler line class of $\mathrm{PG}(4,q)$ such that the
solid parameters $x_T$ take at most two values. Then the point weights take at most two values.
Consequently $L$ is trivial, or $q$ is an odd square and $L$ is the set of lines meeting a non-trivial set of
type $(m,m+\sqrt{q})$ with respect to lines in a fixed one of the two numbers $m$, $m+\sqrt{q}$.

*Proof.* Let the solid parameters lie in $\{a,b\}$. Then $Q_{a,b}(c_P)=0$ for every point $P$, and $Q_{a,b}$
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

**Remark 5.1 (Dependence on [13]).** All six computer-assisted exclusions of (R3) are needed. If a class with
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

