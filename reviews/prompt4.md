Review this mathematics manuscript for correctness, not style. Claims: Theorem A (every CL line class of PG(n,7), n >= 4, is trivial); Corollary 1.1; Theorem B (all planes of PG(4,q) have the same number of class lines mod q+1); Theorem C (two solid parameters force two point weights, hence triviality unless q is an odd square).

Answer in under 900 words: a table with columns | # | location | severity (BLOCKER/MAJOR/MINOR/NIT) | what is wrong | why | fix |, then four final lines: "VERDICT:", "TOP FIXES:", "PRIOR ART:", "COMPUTED:". No preamble, no summary of the paper.

Check: the point-weight identities and (3); Lemma 4.1's moments, leading coefficient and the q=7 polynomial; Theorem C's level-set argument and Tallani Scafati; (R2) EXACTLY as printed versus Table 1 at q = 7 (does x^2 + m(m-x) = 0 mod 8 give Table 1's rows? if not, what congruence does, and are Table 1, (R3), Remark 5.1 right under it?); the r=0 and r=1 cases of Section 5; whether (R3)'s list follows from Metsch, (R2) and the six Gavrilyuk-Matkin exclusions. Do not invent errors.

Source (sections 1-5) follows.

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

