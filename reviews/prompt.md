You are reviewing a mathematics manuscript for correctness, not for style. The manuscript is

  "Cameron-Liebler line classes of PG(n,7), n >= 4, are trivial"
  by Josh Bald (8 pp, revised 4 December 2026), LaTeX source below.

It is a finite-geometry paper. It claims:
  Theorem A: every Cameron-Liebler line class of PG(n,7), n >= 4, is trivial.
  Corollary 1.1: every Boolean degree one function on J_7(n,k) with n >= 5, 2 <= k <= n-2 is trivial.
  Theorem B (residues): in a class of PG(4,q), the number of class lines in a plane is the same modulo q+1 for all planes.
  Theorem C: in PG(4,q), if the solid parameters x_T take at most two values then the point weights take at most two values; hence the class is trivial unless q is an odd square and it is the secant set of a set of type (m, m+sqrt(q)).
  Proposition 6.1: a general criterion, applied to q = 3, 4, 7.

Your job: find MATHEMATICAL errors, gaps, unjustified steps, false statements, and overclaims. Read every proof line by line. For each theorem check that the hypotheses are used, that each step follows, and that the conclusion is exactly what is claimed.

Report as a table with one row per finding:

| # | Location (section/lemma/theorem) | Severity (BLOCKER / MAJOR / MINOR / NIT) | What is wrong or unjustified | Why (the precise gap or counterexample) | Suggested fix |

Rules:
- BLOCKER = a proof step that does not follow and would invalidate a headline theorem.
- MAJOR = a statement that is false or overclaimed, or a proof with a real gap that is probably fixable.
- MINOR = imprecision, missing hypothesis that is easily supplied, wrong constant, citation mismatch.
- NIT = typo-level.
- Do not invent errors. If a step is correct but terse, say it is fine; only report real problems.

Specific things to check, in addition to a full read:
1. The point-weight model (Section 2.1): is the uniqueness argument (AA^T = (theta_{n-1}-1)I + J nonsingular) correct, is (2) s_TP = q(q+1)c_P + x_T right, and is S_P = q*theta_2*c_P + C right?
2. Lemma 2.1(b): |L cap line(U)| = theta_{d-1} c(U). Check the counting for a d-space, and that the restriction to U is a class of U with parameter c(U).
3. Theorem B: verify identity (3), sum over the q+1 solids through a plane of x_T = C + q m_pi/(q+1). Check that every point outside the plane lies in exactly one solid through it, and that the integrality step (q/(q+1))(m_pi - m_pi') in Z forces m_pi = m_pi' mod q+1.
4. Lemma 4.1: rederive the two moments in (4) (sum s_TP and sum s_TP(s_TP-1)) in the quotient PG(4,q)/P; redo the algebra giving leading coefficient -q^4(q+1); check the q = 7 polynomial printed there, term by term.
5. Theorem C: check that Q_{a,b} is a nonzero quadratic, that the weights take at most two values, that |l cap A| takes exactly two values, that L is exactly the set of i_1-secants or i_0-secants, and the application of Tallini Scafati's theorem in PG(4,q). Check every case A = point, hyperplane, complement. Is the exception "q an odd square" used correctly?
6. Section 5, Table 1: recompute the residues. In particular, take the modular equality as printed in (R2) and check whether it reproduces Table 1 for q = 7 — if it does not, say so precisely and state what congruence does. Then check the case analysis for r = 0 and r = 1 (the arguments with a 17-class, and with adding or removing a plane), and whether every solid section is really in the listed set after (R4).
7. (R1)-(R5): are these stated correctly and applied with the right hypotheses? In particular (R3): is the feasible set {18,21,24,25,26,29,32} of non-trivial parameters in PG(3,7) really what Metsch's bound, the modular equality and the Gavrilyuk-Matkin exclusions give, and are all six computer-assisted exclusions (8,9,10,13,16,17) really needed and correctly attributed?
8. Proposition 6.1: is the criterion sufficient? Check the r = 1 condition, the exclusion of y-1, and the derivation for q = 3 and q = 4 in Remark 6.2. Check Table 2's lists for q = 8, 9, 11.
9. Corollary 1.1: from degree-one triviality of J_7(3;2), do Filmus's propagation and duality statements really give every J_7(a',b') with a',b' >= 2, a'+b' >= 5? Is the case k = 2 exactly Theorem A for n >= 5? Is the J_q(a;b) convention issue harmless?
10. The Theorem A reduction: does the paper actually prove the statement for every n >= 4, or only n = 4 plus a citation chain? Is the "direct argument" in Section 5 (every solid section trivial, then Drudge) complete?
11. Overclaims: the abstract and introduction say "we prove the conjecture for q = 7 and every n >= 4". Is that exactly what is proved, given the dependence on [13] and on Filmus [11]?

At the end give: (a) a verdict "no mathematical error found" or a list of blockers; (b) the three most important things to fix; (c) any statement you believe is already in the literature (with a precise reference if you know one), especially for Theorem B and Theorem C; (d) which steps depend on computers or unpublished work, and what would break if those inputs were wrong.

The LaTeX source of the paper follows.

\documentclass[11pt]{amsart}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amssymb,amsmath,amsthm}
\usepackage[margin=1in]{geometry}
\usepackage{booktabs}
\usepackage{hyperref}

\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem*{theoremA}{Theorem A}
\newtheorem*{theoremB}{Theorem B}
\newtheorem*{theoremC}{Theorem C}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}

\newcommand{\PG}{\mathrm{PG}}
\newcommand{\Star}{\mathrm{Star}}
\newcommand{\lin}{\mathrm{line}}
\newcommand{\F}{\mathbb{F}}
\newcommand{\Z}{\mathbb{Z}}
\newcommand{\R}{\mathbb{R}}

\title{Cameron--Liebler line classes of $\PG(n,7)$, $n\ge 4$, are trivial}
\author{Josh Bald}
\date{Revised draft, 4 December 2026}

\begin{document}

\begin{abstract}
A Cameron--Liebler line class of $\PG(n,q)$ is a set of lines whose characteristic vector lies in the row space of
the point--line incidence matrix; equivalently, a Boolean degree one function on the Grassmann graph $J_q(n+1,2)$. For
$n\ge 4$ it has been conjectured that only the trivial examples exist. This was known for $q\le 5$, and Ihringer proved
it for $n$ large compared with $q$, with a non-explicit bound. We prove the conjecture for $q=7$ and every $n\ge 4$, so
every Boolean degree one function on $J_7(n,k)$ with $n\ge 5$ and $2\le k\le n-2$ is trivial. The proof combines a
known residue property of the plane counts, which forces all planes of $\PG(4,q)$ to contain the same number of lines
of the class modulo $q+1$, with a new observation that holds for every $q$: if the restrictions of the class to the
solids of $\PG(4,q)$ take at most two parameters, then the point weights take at most two values, so the class comes
from a two-intersection set with respect to lines, and by Tallini Scafati's theorem it is trivial unless $q$ is an odd
square. For $q=7$ the residue condition, together with the known non-existence results for $\PG(3,7)$, leaves at
most two parameters in every case. Those non-existence results include computer-assisted exclusions of Gavrilyuk and
Matkin, on which our theorem depends.
\end{abstract}

\maketitle

\section{Introduction}

Let $q$ be a prime power and $n\ge 3$. A set $\mathcal L$ of lines of $\PG(n,q)$ is a \emph{Cameron--Liebler line
class} if its characteristic vector $\chi_{\mathcal L}$ lies in the row space, over $\R$, of the point--line incidence
matrix of $\PG(n,q)$. For $n=3$ this is the classical notion of Cameron and Liebler~\cite{CL82} and
Penttila~\cite{Pe91}; for general $n$ it was introduced by Drudge~\cite{Dr98}, and it has many equivalent
forms~\cite{BDD19,Dr98}. In the language of association schemes these are exactly the Boolean degree one functions on
the Grassmann graph $J_q(n+1,2)$~\cite{FI19,Ih24}.

The \emph{trivial} examples are $\emptyset$, the set $\Star(P)$ of lines through a point $P$, the set $\lin(H)$ of
lines in a hyperplane $H$, the union $\Star(P)\cup\lin(H)$ with $P\notin H$, and the complements of these. In
$\PG(3,q)$ there are many non-trivial examples for $q\ge 3$, starting with Drudge~\cite{Dr99} and Bruen and
Drudge~\cite{BD99}; see~\cite{Ih24} for a survey. For $n\ge 4$, by contrast, no non-trivial example is known, and it is
conjectured that there are none~\cite{CL82,FI19,GM18}. This is known for $q=2,3,4,5$: Drudge~\cite[Thm.~6.2]{Dr98}
for $q=2$ (see~\cite{FI19}; Filmus~\cite[Sec.~5]{Fi26} shows that already $J_2(4,2)$ is degree-one trivial),
Drudge~\cite{Dr98} for $q=3$, Gavrilyuk and Mogilnykh~\cite{GMo14} for $q=4$, Matkin and Gavrilyuk~\cite{Ma18,GM18}
for $q=5$, and Filmus and Ihringer~\cite{FI19} for $q\le 5$ and general $k$. Ihringer~\cite{Ih23} proved the conjecture
for all $q$ once $n$ is large enough compared with $q$, with a tower-type dependence, and Filmus~\cite{Fi26} recently
gave a self-contained exposition with a machine-checked formalisation. The optimal threshold is unknown, explicit
small-dimensional results are available only for $q\le 5$, and Filmus remarks that he cannot rule out that vector-space
dimension $5$ (that is, $n\ge 4$ here) suffices for every $q$. Filmus and Ihringer~\cite{FI19} note that a
classification for $J_q(n,2)$, $n\ge 5$, for some $q>5$ would extend their theorem to that $q$. The obstacle is that the
proofs for $q\le 5$ use the complete list of Cameron--Liebler line classes of $\PG(3,q)$~\cite{GM18}, and for $q=7$ such
a list is not known: the parameters $18$, $21$, $24$, $25$ and their complements are open~\cite{GM18}.

We settle the case $q=7$ without that list.

\begin{theoremA}
Let $n\ge 4$. Every Cameron--Liebler line class of $\PG(n,7)$ is trivial.
\end{theoremA}

\begin{corollary}\label{cor:grass}
Let $n\ge 5$ and $2\le k\le n-2$. Every Boolean degree one function on the Grassmann graph $J_7(n,k)$ is trivial.
Equivalently, every Cameron--Liebler set of $(k-1)$-spaces in $\PG(n-1,7)$ is trivial for these $n,k$.
\end{corollary}

Theorem~A depends on the non-existence of Cameron--Liebler line classes of $\PG(3,7)$ with parameters
$8,9,10,13,16,17$. Gavrilyuk and Matkin obtained these exclusions by computer, solving systems of pattern equations with
an integer programming solver, and state them in the concluding remarks of~\cite[Sec.~5]{GM18}; see (R3) below and
Remark~\ref{rem:dependence}. All other ingredients are proved by hand or are published theorems.

The proof uses two facts that hold for every $q$. Write $\chi_{\mathcal L}(\ell)=\sum_{P\in\ell}c_P$; the point weights
$c_P$ are unique (Section~\ref{sec:prelim}). Every solid $T$ of $\PG(4,q)$ meets $\mathcal L$ in a Cameron--Liebler line
class of $T$ with some parameter $x_T$.

\begin{theoremB}[Residues]
Let $\mathcal L$ be a Cameron--Liebler line class of $\PG(4,q)$. Then the number of lines of $\mathcal L$ in a plane is
the same modulo $q+1$ for all planes.
\end{theoremB}

In $\PG(3,q)$ the corresponding statement is a lemma of Govaerts and Penttila~\cite[Lemma~4.4]{GP05} (see also
Gavrilyuk and Metsch~\cite{GMe14}); since any two solids of $\PG(4,q)$ meet in a plane, Theorem~B follows from it at
once. We include a short direct proof in Section~\ref{sec:residue}.

\begin{theoremC}[Two parameters]
Let $\mathcal L$ be a Cameron--Liebler line class of $\PG(4,q)$ such that the solid parameters $x_T$ take at most two
values. Then the point weights take at most two values. Consequently $\mathcal L$ is trivial, or $q$ is an odd square
and $\mathcal L$ is the set of lines meeting a non-trivial set of type $(m,m+\sqrt q)$ with respect to lines in a fixed
one of the two numbers $m,m+\sqrt q$.
\end{theoremC}

No non-trivial set of type $(m,n)$ with respect to lines is known in any $\PG(r,q)$ with $r\ge 3$; by Tallini
Scafati~\cite{TS72,TS76} such a set forces $q$ to be an odd square. Conversely, if such a set exists in $\PG(4,q)$, its
$n$-secants form a non-trivial Cameron--Liebler line class (Remark~\ref{rem:converse}); so the exception in Theorem~C
cannot be removed by our method. The link between Cameron--Liebler classes and two-intersection sets is known in
general~\cite{Ih23,Ih24}; what is new here is that two solid parameters already force it.

For $q=7$, Theorem~B and the modular equality of Gavrilyuk and Metsch~\cite{GMe14} split the feasible parameters of
$\PG(3,7)$ into eight residue classes. With two lemmas of Drudge and the non-existence of a class with parameter $17$
in $\PG(3,7)$~\cite{GM18}, each class leaves at most two possible solid parameters, and Theorem~C applies
(Section~\ref{sec:q7}). Proposition~\ref{prop:criterion} states the general criterion behind this argument; it also
reproves the cases $q=3$ and $q=4$ (Remark~\ref{rem:q34}), while for $q=5$ and $q\ge 8$ the residue classes are too large
(Section~\ref{sec:other}).

\section{Preliminaries}\label{sec:prelim}

Throughout, $\theta_d=(q^{d+1}-1)/(q-1)$ is the number of points of $\PG(d,q)$. Solids are $3$-dimensional subspaces.

\subsection{Point weights}
Let $A$ be the point--line incidence matrix of $\PG(n,q)$. Since $AA^\top=(\theta_{n-1}-1)I+J$ is non-singular, $A$
has full row rank, so for a Cameron--Liebler line class $\mathcal L$ there is a unique vector $c\in\R^{\text{points}}$
with
\begin{equation}\label{eq:weights}
\chi_{\mathcal L}(\ell)=\sum_{P\in\ell}c_P\qquad\text{for every line }\ell.
\end{equation}
For a set $U$ of points write $c(U)=\sum_{P\in U}c_P$, and put $C=c(\text{all points})$.

\begin{lemma}\label{lem:sub}
Let $\mathcal L$ be a Cameron--Liebler line class of $\PG(n,q)$ with weights $c$, and $U$ a subspace of dimension
$d\ge 2$.
\begin{enumerate}
\item[(a)] $\mathcal L\cap\lin(U)$ is a Cameron--Liebler line class of $U$, and its weights are $c|_U$.
\item[(b)] $|\mathcal L\cap\lin(U)|=\theta_{d-1}\,c(U)$.
\item[(c)] For $P\in U$, $|\mathcal L\cap\Star(P)\cap\lin(U)|=(\theta_{d-1}-1)c_P+c(U)$.
\end{enumerate}
In particular, for a solid $T$ the restriction $\mathcal L\cap\lin(T)$ has parameter $x_T=c(T)$, which is an integer;
for a plane $\pi$, $m_\pi:=|\mathcal L\cap\lin(\pi)|=(q+1)c(\pi)$; and for $P\in T$,
\begin{equation}\label{eq:sTP}
s_{TP}:=|\mathcal L\cap\Star(P)\cap\lin(T)|=q(q+1)c_P+x_T.
\end{equation}
In $\PG(4,q)$, $S_P:=|\mathcal L\cap\Star(P)|=q\theta_2c_P+C$.
\end{lemma}

\begin{proof}
(a) Restricting \eqref{eq:weights} to the lines of $U$ writes $\chi_{\mathcal L\cap\lin(U)}$ in the row space of the
incidence matrix of $U$, with weights $c|_U$; these are unique in $U$ by the same rank argument. (b) Sum
\eqref{eq:weights} over the lines of $U$: each point of $U$ lies on $\theta_{d-1}$ of them. (c) Sum over the
$\theta_{d-1}$ lines of $U$ through $P$: $P$ is on all of them and every other point of $U$ on exactly one. A class of
$\PG(3,q)$ with parameter $x$ has $x\theta_2$ lines~\cite{CL82,Pe91}, so $x_T=c(T)$ by (b); the parameter is an
integer.
\end{proof}

\subsection{Trivial classes}\label{sec:trivial}
The weights of the trivial classes are: $c=\delta_P$ (the indicator of $P$) for $\Star(P)$; $c_R=1/(q+1)$ for $R\in H$
and $c_R=-1/(q(q+1))$ for $R\notin H$, for $\lin(H)$; the sum of the two for $\Star(P)\cup\lin(H)$; and
$\frac1{q+1}\mathbf 1-c$ for the complement of a class with weights $c$. In $\PG(3,q)$ the parameters are $0,1,1,2$ and
$q^2+1-x$ for complements. In $\PG(3,q)$, every plane contains $0$ or $q+1$ lines of a point-star and $1$ or
$q^2+q+1$ lines of $\lin(\pi)$; since $q^2+q+1\equiv 1\pmod{q+1}$ this gives:

\begin{lemma}\label{lem:trivres}
In $\PG(3,q)$, all planes contain, modulo $q+1$, $0$ lines of $\emptyset$ and of $\Star(P)$, and $1$ line of
$\lin(\pi)$, of $\Star(P)\cup\lin(\pi)$ and of the set of all lines. Complementation changes the residue $r$ into
$1-r$.
\end{lemma}

\subsection{Known results}
We use the following. The complement of a Cameron--Liebler line class is again one, so each of these results may be
applied to a class or to its complement.
\begin{enumerate}
\item[(R1)] (Cameron--Liebler~\cite{CL82}, Penttila~\cite{Pe91}.) A class of $\PG(3,q)$ with parameter $x\le 2$ is
trivial.
\item[(R2)] (Gavrilyuk--Metsch~\cite{GMe14}.) If $\mathcal L$ is a class of $\PG(3,q)$ with parameter $x$, then
$\binom x2+m(m-x)\equiv 0\pmod{q+1}$ for the number $m$ of lines of $\mathcal L$ in any plane (and through any point).
Moreover all planes contain the same number of lines of $\mathcal L$ modulo $q+1$~\cite[Lemma~4.4]{GP05}.
\item[(R3)] (Metsch~\cite{Me10}, Gavrilyuk--Matkin~\cite[Sec.~5]{GM18}.) If $\mathcal L$ is a non-trivial class of
$\PG(3,7)$, then $x\in\{18,21,24,25,26,29,32\}$. Here Metsch excluded $3\le x\le 7$; (R2) leaves $8,9,10,13,16,17,18,21,
24,25$ in $[8,25]$ (and also $5$, already excluded); and Gavrilyuk and Matkin excluded $8,9,10,13$ (no admissible
patterns) and $16,17$ (no non-negative integer solution of their pattern equations), by computer; the rest follows by
complementation. These six exclusions are stated in the concluding remarks of~\cite[Sec.~5]{GM18} rather than as
numbered results.
\item[(R4)] (Drudge~\cite[Lemmas~6.1 and~6.3]{Dr98}; see~\cite[Lemmas~15 and~16]{GMo14}.) Let $\mathcal L$ be a class
of $\PG(n,q)$, $n\ge 4$, and $X$ a solid. If $\mathcal L\cap\lin(X)=\Star(P)\cap\lin(X)$ for a point $P\in X$, then
$\mathcal L=\Star(P)$. If $\mathcal L\cap\lin(X)$ is a class of $X$ with parameter $2$, then
$\mathcal L=\Star(P)\cup\lin(H)$ for a non-incident point--hyperplane pair.
\item[(R5)] (Tallini Scafati~\cite{TS72,TS76}; see also~\cite[Thm.~12.5]{CK86}.) Let $r\ge 3$. If a set of points of
$\PG(r,q)$ meets every line in $m$ or $n$ points, $m<n$, and both numbers occur, then the set is a point, a hyperplane,
or the complement of one of these, or $q$ is an odd square and $n-m=\sqrt q$.
\end{enumerate}
We also use two elementary facts. Differences and unions of classes are classes: if $\mathcal L'\subseteq\mathcal L$
are classes with parameters $x',x$ in $\PG(3,q)$ then $\mathcal L\setminus\mathcal L'$ is a class with parameter
$x-x'$, because characteristic vectors subtract. And a set of points of $\PG(r,q)$, $r\ge 2$, that meets every line in
the same number $i$ of points is empty or everything: counting $|A|$ through a point of $A$ and through a point outside
$A$ gives $1+\theta_{r-1}(i-1)=\theta_{r-1}i$, which is impossible.

\section{The residue lemma}\label{sec:residue}

\begin{proof}[Proof of Theorem~B]
By (R2), within each solid all planes have the same number of lines of $\mathcal L$ modulo $q+1$, and two solids meet
in a plane; this proves Theorem~B. Here is a direct argument. Let $\pi$ be a plane of $\PG(4,q)$. The $q+1$ solids
through $\pi$ cover $\pi$ $q+1$ times and every other point once, so by Lemma~\ref{lem:sub}
\begin{equation}\label{eq:sumT}
\sum_{T\supset\pi}x_T=(q+1)c(\pi)+C-c(\pi)=C+\frac q{q+1}\,m_\pi .
\end{equation}
The left side is an integer. Hence $\frac q{q+1}(m_\pi-m_{\pi'})\in\Z$ for any two planes, and since
$\gcd(q,q+1)=1$, $m_\pi\equiv m_{\pi'}\pmod{q+1}$.
\end{proof}

Modular equalities of the type (R2) in higher odd dimension were proved by De Beule and Mannaert~\cite{DM21}.
So a class of $\PG(4,q)$ has a \emph{residue} $r\in\Z/(q+1)$, and every solid section $\mathcal L\cap\lin(T)$, being a
class of $\PG(3,q)$, has all its plane counts congruent to $r$. Complementation in $\PG(4,q)$ replaces $r$ by $1-r$,
since $|\lin(\pi)|=q^2+q+1\equiv 1$.

\section{Two solid parameters}\label{sec:two}

Fix a point $P$ of $\PG(4,q)$. The quotient $\PG(4,q)/P$ is a $\PG(3,q)$ whose points, lines and planes are the
lines, planes and solids through $P$. Let $K_P$ be the set of points of the quotient given by the lines of
$\mathcal L$ through $P$. By Lemma~\ref{lem:sub}, $|K_P|=k_P:=S_P=q\theta_2c_P+C$, and the plane of the quotient given
by a solid $T\ni P$ meets $K_P$ in $s_{TP}=q(q+1)c_P+x_T$ points. Counting in the quotient, with $\theta_3$ planes,
each point on $\theta_2$ of them and any two points on $\theta_1=q+1$ of them,
\begin{equation}\label{eq:quot}
\sum_{T\ni P}s_{TP}=k_P\theta_2,\qquad \sum_{T\ni P}s_{TP}(s_{TP}-1)=k_P(k_P-1)(q+1).
\end{equation}

\begin{lemma}\label{lem:Q}
For real $a,b$ define
\[
Q_{a,b}(c)=\sum_{T\ni P}(x_T-a)(x_T-b),
\]
evaluated through \eqref{eq:sTP}, \eqref{eq:quot} and $k_P=q\theta_2c+C$ with $c=c_P$. Then $Q_{a,b}$ is a polynomial
of degree $2$ in $c$, with leading coefficient $-q^4(q+1)$, whose coefficients depend only on $q$, $a$, $b$ and $C$.
\end{lemma}

\begin{proof}
With $h=q(q+1)c$ we have $\sum_Tx_T=k\theta_2-\theta_3h$ and
$\sum_Tx_T^2=k(k-1)(q+1)+k\theta_2-2hk\theta_2+\theta_3h^2$. Substituting $k=q\theta_2c+C$, the coefficient of $c^2$ is
\[
q^2\bigl(\theta_2^2(q+1)-2(q+1)\theta_2^2+(q+1)^2\theta_3\bigr)=q^2(q+1)\bigl((q+1)\theta_3-\theta_2^2\bigr)=-q^4(q+1),
\]
because $(q+1)(q^3+q^2+q+1)-(q^2+q+1)^2=-q^2$. (For $q=7$:
$Q_{a,b}(c)=-19208c^2+(19551-343a-343b)c+8C^2-57C(a+b)+49C+400ab$; the script \texttt{identities.py} checks this.)
\end{proof}

\begin{proof}[Proof of Theorem~C]
Let the solid parameters lie in $\{a,b\}$. Then $Q_{a,b}(c_P)=0$ for every point $P$, and $Q_{a,b}$ does not depend
on $P$. By Lemma~\ref{lem:Q} it is a non-zero quadratic, so the weights take at most two values $\gamma_1,\gamma_2$.

If all weights are equal to $\gamma$, then $\chi_{\mathcal L}(\ell)=(q+1)\gamma$ for every line, so
$\mathcal L=\emptyset$ or $\mathcal L$ is the set of all lines. Otherwise let $A=\{P:c_P=\gamma_1\}$, a non-empty
proper subset. For every line,
\[
\chi_{\mathcal L}(\ell)=(q+1)\gamma_2+|\ell\cap A|(\gamma_1-\gamma_2),
\]
so $|\ell\cap A|=(\chi_{\mathcal L}(\ell)-(q+1)\gamma_2)/(\gamma_1-\gamma_2)$ takes at most two values, and by the
elementary fact above exactly two, say $i_0<i_1$; moreover $\mathcal L$ is the set of $i_1$-secants of $A$ or the set
of its $i_0$-secants, according to the sign of $\gamma_1-\gamma_2$. By (R5), either $q$ is an odd square and
$i_1-i_0=\sqrt q$, or $A$ is a point, a hyperplane or a complement. In the last case:
\begin{itemize}
\item $A=\{P\}$: the $1$-secants of $A$ form $\Star(P)$, the $0$-secants its complement;
\item $A=H$ a hyperplane: the $(q+1)$-secants form $\lin(H)$, the $1$-secants its complement;
\end{itemize}
and replacing $A$ by its complement exchanges $i_0$ and $q+1-i_1$, giving the same classes. So $\mathcal L$ is
trivial.
\end{proof}

\begin{remark}\label{rem:converse}
Conversely, if $A$ is a set of type $(m,n)$ with respect to lines in $\PG(r,q)$, then
\[
\chi(\ell)=\frac{|\ell\cap A|-m}{n-m}=\sum_{P\in\ell}\Bigl(\frac{\mathbf 1_A(P)}{n-m}-\frac m{(n-m)(q+1)}\Bigr)
\]
is of the form \eqref{eq:weights}, so the $n$-secants of $A$ form a Cameron--Liebler line class; it is non-trivial if
$A$ is. For $r=3$ this is the observation of Gavrilyuk and Matkin~\cite{GM18} about sets of type $(2,5)$ in
$\PG(3,9)$.
\end{remark}

\section{The case $q=7$}\label{sec:q7}

\begin{proof}[Proof of Theorem~A for $n=4$]
Let $\mathcal L$ be a class of $\PG(4,7)$ and $X$ the set of its solid parameters. If some solid section is a
point-star, the complement of a point-star, a class with parameter $2$, or the complement of one, then $\mathcal L$ is
trivial by (R4), applied to $\mathcal L$ or to its complement. Assume that this does not happen. By (R1) and (R3),
every solid section is then $\emptyset$, $\lin(\sigma)$ for a plane $\sigma$, the complement of $\lin(\sigma)$, the set
of all lines of the solid, or a non-trivial class with $x\in\{18,21,24,25,26,29,32\}$. Let $r$ be the residue of
$\mathcal L$ (Theorem~B). The trivial sections that remain have residues $0$ ($\emptyset$, $x=0$; complement of
$\lin(\sigma)$, $x=49$) and $1$ ($\lin(\sigma)$, $x=1$; all lines, $x=50$) by Lemma~\ref{lem:trivres}. Combining with
Table~\ref{tab:res}:
\begin{center}
\begin{tabular}{c|cccccccc}
$r$ & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7\\ \hline
$X\subseteq$ & $\{0,32,49\}$ & $\{1,18,50\}$ & $\{24,29\}$ & $\{26,29\}$ & $\{25,32\}$ & $\{18,25\}$ & $\{21,24\}$ &
$\{21,26\}$
\end{tabular}
\end{center}
For $r\ge 2$ we have $|X|\le 2$. Let $r=1$ and suppose that $18,50\in X$, say $x_{T_0}=18$ and $x_{T_1}=50$. The
plane $\pi=T_0\cap T_1$ has all its lines in $\mathcal L$, so $\mathcal L\cap\lin(T_0)$ contains the class
$\lin(\pi)$, and their difference is a class of $T_0$ with parameter $17$, contradicting (R3). Hence $X\subseteq\{1,18\}$
or $X\subseteq\{1,50\}$. For $r=0$ the complement of $\mathcal L$ has residue $1$, so again $|X|\le 2$. (Directly: a
$0$-solid and a $32$-solid would meet in a plane with no line of $\mathcal L$, and adding its lines to the $32$-section
gives a class with parameter $33$, the complement of $17$.)

So in every case the solid parameters take at most two values. Since $7$ is not a square, Theorem~C shows that
$\mathcal L$ is trivial.
\end{proof}

\begin{table}[ht]
\centering
\begin{tabular}{ll}
\toprule
$x$ & residues $m\bmod 8$ allowed by (R2)\\
\midrule
$0,32,48$ & $0,4$\\
$1,49$ & $0,1$\\
$2,18,50$ & $1,5$\\
$21$ & $6,7$\\
$24$ & $2,6$\\
$25$ & $4,5$\\
$26$ & $3,7$\\
$29$ & $2,3$\\
\bottomrule
\end{tabular}
\caption{Plane counts modulo $8$ allowed by the modular equality for the feasible parameters of $\PG(3,7)$. For the
trivial parameters $0,1,2,48,49,50$ the residues that actually occur are the subsets given by
Lemma~\ref{lem:trivres} (for example $\emptyset$ has residue $0$ only).}\label{tab:res}
\end{table}

\begin{remark}[Dependence on {\cite{GM18}}]\label{rem:dependence}
All six computer-assisted exclusions of (R3) are needed. If a class with parameter $x\in\{8,9,10,13,16,17\}$ (or one
of the complements $42,41,40,37,34,33$) existed in $\PG(3,7)$, its residues would be $\{2,6\}$, $\{4,5\}$, $\{3,7\}$,
$\{2,3\}$, $\{0,4\}$ and $\{0,1\}$ respectively, and the corresponding residue class above would contain three
parameters. The exclusion of $17$ is used a second time, in the case $r=1$. An independent verification of these six
exclusions would make Theorem~A independent of~\cite{GM18}.
\end{remark}

\begin{proof}[Proof of Theorem~A for $n\ge 5$ and of Corollary~\ref{cor:grass}]
In the notation of Filmus~\cite{Fi26}, $J_q(a;b)=J_q(a+b,b)$, and $J_q(a;b)$ is \emph{degree-one trivial} if all
Boolean degree one functions on it are trivial. A Cameron--Liebler line class of $\PG(4,7)$ is a Boolean degree one
function on $J_7(5,2)=J_7(3;2)$, and the trivial classes are exactly Filmus's trivial functions. So $J_7(3;2)$ is
degree-one trivial. By~\cite[Prop.~4.1, Lemma~4.2 and Cor.~4.3]{Fi26}, degree-one triviality of $J_q(a;b)$ with
$a,b\ge 2$ passes to $J_q(a';b')$ for all $a'\ge a$, $b'\ge b$, and is preserved by duality $J_q(a;b)\leftrightarrow
J_q(b;a)$. (Filmus also writes $J_q(a;b)$ for $J_q(a+b,a)$ in one section; since we apply the results to both
$J_7(3;2)$ and $J_7(2;3)$, the convention does not matter.) Applied to $J_7(3;2)$ and $J_7(2;3)$ this covers every
$J_7(a';b')$ with $a',b'\ge 2$ and $a'+b'\ge 5$, which is Corollary~\ref{cor:grass}; the case $k=2$ is Theorem~A for
$n\ge 5$. Cameron--Liebler sets of $(k-1)$-spaces of $\PG(n-1,q)$ are the Boolean degree one functions on
$J_q(n,k)$~\cite{BDD19,FI19}.
\end{proof}

A direct argument for lines is also possible: in $\PG(n,7)$ every $4$-space section is a class
(Lemma~\ref{lem:sub}(a)) and hence trivial, so every solid section is trivial, and Drudge's results~\cite[Sec.~6]{Dr98}
(as used in~\cite[Thm.~3]{GMo14}) then give that the class is trivial.

\begin{remark}\label{rem:bd}
The argument never uses the classes of $\PG(3,7)$ with parameters $18,\dots,32$, whose classification is open. For
example, the Bruen--Drudge class with $x=25$~\cite{BD99} has plane counts $21,29,53$, all $\equiv 5\pmod 8$, and its
dual has plane counts $4,28,36$, all $\equiv 4$; both are allowed by Table~\ref{tab:res}, and Theorem~B alone does not
exclude them as solid sections. What excludes them is that, together with the other residue-compatible parameter, they
leave at most two solid parameters.
\end{remark}

\section{Other orders}\label{sec:other}

The argument of Section~\ref{sec:q7} is an instance of the following criterion. For a prime power $q$ let $F_q$ be a
set containing the parameters of all non-trivial Cameron--Liebler line classes of $\PG(3,q)$, and for
$r\in\Z/(q+1)$ let
\[
X_r=\{x\in F_q : r\text{ is allowed for }x\text{ by (R2)}\}\cup T_r,\qquad T_0=\{0,q^2\},\quad T_1=\{1,q^2+1\},\quad
T_r=\emptyset\ (r\ne 0,1).
\]

\begin{proposition}\label{prop:criterion}
Let $q$ be a prime power that is not an odd square. Suppose that $|X_r|\le 2$ for every $r\notin\{0,1\}$, and that
$X_1\setminus\{1\}$ contains at most one element $y\ne q^2+1$, with $y-1\notin F_q\cup\{0,1,2,q^2-1,q^2,q^2+1\}$ if both
$y$ and $q^2+1$ occur. Then every Cameron--Liebler line class of $\PG(n,q)$, $n\ge 4$, is trivial.
\end{proposition}

\begin{proof}
For $n=4$, argue as in Section~\ref{sec:q7}: after (R4), every solid parameter lies in $X_r$, where $r$ is the residue
of $\mathcal L$, because the remaining trivial sections have residues $0$ and $1$ (Lemma~\ref{lem:trivres}). If $r=0$,
replace $\mathcal L$ by its complement, which has residue $1$. For $r=1$, a solid with parameter $y$ and one with parameter $q^2+1$ meet in a plane
all of whose lines are in $\mathcal L$, and removing them from the $y$-section leaves a class with parameter $y-1$,
which is excluded. So the solid parameters take at most two values, and Theorem~C applies since $q$ is not an odd
square. For $n\ge 5$ use~\cite{Fi26} as in Section~\ref{sec:q7}.
\end{proof}

\begin{remark}[$q=3$ and $q=4$]\label{rem:q34}
For $q=3$ the non-trivial parameters of $\PG(3,3)$ are $5$ only~\cite{Dr99}, with residues $\{2,3\}$ modulo $4$; for
$q=4$ they are $7$ and $10$~\cite{GP05,GMo14}, with residues $\{1\}$ and $\{0\}$ modulo $5$. Proposition~\ref{prop:criterion}
applies: for $q=4$ and $r=1$, a $7$-solid and a $17$-solid would give a class with parameter $6$, which does not
exist~\cite[Thm.~1]{GMo14}. So Theorems~B and~C reprove the results of Drudge ($q=3$) and of Gavrilyuk and Mogilnykh
($q=4$). For $q=5$ the parameters $10$, $13$ and $16$ occur in $\PG(3,5)$~\cite{GM18}, and the residue class $r=1$
modulo $6$ contains $1$, $10$ and $13$; here Proposition~\ref{prop:criterion} does not apply directly, and the proof
of~\cite{Ma18,GM18} uses the classification of $\PG(3,5)$.
\end{remark}

For $q\ge 8$ the parameters not excluded by Metsch's bound~\cite{Me14} and the modular equality fall into residue
classes with many elements (Table~\ref{tab:other}). To use Proposition~\ref{prop:criterion} one needs, for each
residue $r$, non-existence results in $\PG(3,q)$ that leave at most two solid parameters; results of the kind used for
$x=17$ above (a class containing or avoiding a plane, a point-star or a smaller class) are the natural tool. For
$q=9$, $q$ is an odd square, and the exceptional case of Theorem~C would require a set of type $(2,5)$ with respect to
lines in $\PG(4,9)$; its solid sections would be sets of type $(2,5)$ in $\PG(3,9)$, which do not exist by the recent
computer-assisted result of Marshall~\cite{Mar26}, which has not yet been refereed. So, granted~\cite{Mar26}, a class
of $\PG(4,9)$ whose solid parameters take at most two values is trivial.

\begin{table}[ht]
\centering
\begin{tabular}{rl}
\toprule
$q$ & $x\le(q^2+1)/2$ non-trivial, not excluded by~\cite{Me14} and (R2)\\
\midrule
$8$ & $9, 10, 11, 13, 16, 18, 19, 20, 22, 25, 27, 28, 29, 31$\\
$9$ & $10, 12, 16, 17, 20, 21, 22, 25, 26, 30, 32, 36, 37, 40, 41$\\
$11$ & $13, 16, 17, 18, 21, 24, 25, 26, 29, 32, 33, 34, 37, 40, 41, 42, 45, 48, 49, 50, 53, 56, 57, 58, 61$\\
\bottomrule
\end{tabular}
\caption{Parameters left by the general non-existence results for $q=8,9,11$. Known non-trivial examples: $x=27$ for
$q=8$~\cite{FMRXZ21}; $x=40,41$ for $q=9$~\cite{FMX15,BD99}; $x=48,61$ for $q=11$~\cite{FMRXZ21,BD99}.}\label{tab:other}
\end{table}

\section{Verification}

The proofs are short and use no computer search; the only computational input is (R3). The supplementary scripts
check the arithmetic: \texttt{identities.py} verifies the leading coefficient in Lemma~\ref{lem:Q} symbolically,
recomputes Table~\ref{tab:res}, the residue classes of Remark~\ref{rem:dependence} and Table~\ref{tab:other};
\texttt{pg4check.py} builds $\PG(4,3)$ and $\PG(4,7)$ ($2801$ points, $140050$ lines), and for each trivial class checks
\eqref{eq:weights}, the integrality of $x_T=c(T)$, Theorem~B (on all planes of $\PG(4,3)$ and on $1500$ random planes
of $\PG(4,7)$), formula \eqref{eq:sTP} on random flags, and $Q_{a,b}(c_P)=0$ at every point when there are two solid
parameters; \texttt{bd\_plane\_counts.py} constructs the Bruen--Drudge class of $\PG(3,7)$ and its dual as unions of
orbits of a cyclic group of order $25$ and recomputes the plane counts of Remark~\ref{rem:bd}; these agree with the data of~\cite{Ba26}.

\subsection*{Acknowledgement}
The literature search, the computations and the first draft were produced with the assistance of Claude (Anthropic);
the author is responsible for the content.

\begin{thebibliography}{99}
\bibitem{Ba26} J.~Bald, Cameron--Liebler line classes in $\PG(3,7)$ with parameter $18$, $21$ or $24$ have trivial
stabiliser, preprint (2026).
\bibitem{BDD19} A.~Blokhuis, M.~De Boeck, J.~D'haeseleer, Cameron--Liebler sets of $k$-spaces in $\PG(n,q)$,
\emph{Des. Codes Cryptogr.} 87 (2019) 1839--1856.
\bibitem{BD99} A.~A.~Bruen, K.~Drudge, The construction of Cameron--Liebler line classes in $\PG(3,q)$, \emph{Finite
Fields Appl.} 5 (1999) 35--45.
\bibitem{CK86} R.~Calderbank, W.~M.~Kantor, The geometry of two-weight codes, \emph{Bull. London Math. Soc.} 18 (1986)
97--122.
\bibitem{CL82} P.~J.~Cameron, R.~A.~Liebler, Tactical decompositions and orbits of projective groups, \emph{Linear
Algebra Appl.} 46 (1982) 91--102.
\bibitem{DM21} J.~De Beule, J.~Mannaert, A modular equality for Cameron--Liebler line classes in projective and affine
spaces of odd dimension, arXiv:2110.09330.
\bibitem{Dr98} K.~Drudge, \emph{Extremal sets in projective and polar spaces}, Ph.D. thesis, University of Western
Ontario, 1998.
\bibitem{Dr99} K.~Drudge, On a conjecture of Cameron and Liebler, \emph{European J. Combin.} 20 (1999) 263--269.
\bibitem{FMRXZ21} T.~Feng, K.~Momihara, M.~Rodgers, Q.~Xiang, H.~Zou, Cameron--Liebler line classes with parameter
$x=\frac{(q+1)^2}{3}$, \emph{Adv. Math.} 385 (2021) 107780.
\bibitem{FMX15} T.~Feng, K.~Momihara, Q.~Xiang, Cameron--Liebler line classes with parameter $x=\frac{q^2-1}{2}$,
\emph{J. Combin. Theory Ser. A} 133 (2015) 307--338.
\bibitem{Fi26} Y.~Filmus, Boolean degree one functions on the Grassmann scheme, arXiv:2606.23465 (2026);
formalisation at \url{https://github.com/YuvalFilmus/grassmann-degree-one}.
\bibitem{FI19} Y.~Filmus, F.~Ihringer, Boolean degree 1 functions on some classical association schemes, \emph{J.
Combin. Theory Ser. A} 162 (2019) 241--270.
\bibitem{GM18} A.~L.~Gavrilyuk, I.~Matkin, Cameron--Liebler line classes in $\PG(3,5)$, \emph{J. Combin. Des.} 26
(2018) 563--580; arXiv:1803.10442.
\bibitem{GMe14} A.~L.~Gavrilyuk, K.~Metsch, A modular equality for Cameron--Liebler line classes, \emph{J. Combin.
Theory Ser. A} 127 (2014) 224--242.
\bibitem{GMo14} A.~L.~Gavrilyuk, I.~Yu.~Mogilnykh, Cameron--Liebler line classes in $\PG(n,4)$, \emph{Des. Codes
Cryptogr.} 73 (2014) 969--982.
\bibitem{GP05} P.~Govaerts, T.~Penttila, Cameron--Liebler line classes in $\PG(3,4)$, \emph{Bull. Belg. Math. Soc.
Simon Stevin} 12 (2005) 793--804.
\bibitem{Ih23} F.~Ihringer, The classification of Boolean degree $1$ functions in high-dimensional finite vector
spaces, arXiv:2312.03975.
\bibitem{Ih24} F.~Ihringer, A survey of Cameron--Liebler sets and low degree Boolean functions in Grassmann graphs,
arXiv:2411.16288.
\bibitem{Mar26} L.~Marshall, No set of type $(2,5)$ with respect to lines in $\PG(3,9)$: computer-assisted proof
with checkers, software and certificates, v1.0.1 (2026), \url{https://github.com/LeeMarshall1113/pg39-type25},
doi:10.5281/zenodo.24451165 (not peer reviewed).
\bibitem{Ma18} I.~Matkin, Cameron--Liebler line classes in $\PG(n,5)$, \emph{Trudy Inst. Mat. i Mekh. UrO RAN} 24(2)
(2018) 158--172.
\bibitem{Me10} K.~Metsch, The non-existence of Cameron--Liebler line classes with parameter $2<x\le q$, \emph{Bull.
London Math. Soc.} 42 (2010) 991--996.
\bibitem{Me14} K.~Metsch, An improved bound on the existence of Cameron--Liebler line classes, \emph{J. Combin. Theory
Ser. A} 121 (2014) 89--93.
\bibitem{Pe91} T.~Penttila, Cameron--Liebler line classes in $\PG(3,q)$, \emph{Geom. Dedicata} 37 (1991) 245--252.
\bibitem{TS72} M.~Tallini Scafati, Calotte di tipo $(m,n)$ in uno spazio di Galois $S_{r,q}$, \emph{Atti Accad. Naz.
Lincei Rend. Cl. Sci. Fis. Mat. Natur.} (8) 53 (1972) 71--81.
\bibitem{TS76} M.~Tallini Scafati, Sui $k$-insiemi di uno spazio di Galois $S_{r,q}$ a due soli caratteri nella
dimensione $d$, \emph{Atti Accad. Peloritana} 60 (1976) 782--788.
\end{thebibliography}

\end{document}
