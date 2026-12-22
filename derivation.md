# Orienting Complete Bipartite Graphs to Fight Fire

I found a candidate counterexample to Julien Bensmail and Nick Brettell’s Conjecture 3.11 in [*Orienting edges to fight fire in graphs*, arXiv:1506.07338v1, §3.3, p.13](https://arxiv.org/pdf/1506.07338v1#page=13). With four firefighters per round on $K_{14,14}$, the conjecture predicts 11 burnt vertices. **A single fixed orientation permits a defense with 10 burnt vertices for every ignition.** The construction also gives an unbounded gap in a family of larger instances.

The mathematical argument, the match to the published statement, and novelty each need separate review. The precise target here is the [24 June 2015 preprint](https://arxiv.org/abs/1506.07338). Its authors published the same title in *Australasian Journal of Combinatorics* **71**(1) (2018), 12–42. I could verify that publication and subsequent citations, but could not read the journal PDF to check the final wording or numbering.

## Statement and game

The conjecture asserts that for every choice of positive integers $f,p,q$ such that $\min(p,q)>3f+1$,
$$
\vec\beta(K_{p,q},f)=1+\min(p,q)-f.
$$
Here $K_{p,q}$ has two independent parts of sizes $p,q$, with one edge between each cross pair. The graph is finite, connected and simple. The defenders orient every edge once before the adversary selects a single vertex to burn. Immediately after ignition, and then after every spread, the defenders may permanently protect $f$ available vertices. Fire spreads simultaneously from all burning vertices to their unprotected outneighbors. Burnt vertices stay burnt. The total includes the ignition. An interval with no new burns ends play.

For an orientation $D$, ignition $s$ and legal schedule $P$, write $b(D,s,P)$ for this total. I use
$$
\vec\beta(G,f)=\min_D\max_{s\in V(G)}\min_P b(D,s,P).
$$
See [the game and fixed-orientation definition on p.2](https://arxiv.org/pdf/1506.07338v1#page=2), [standing assumptions and timing on p.3](https://arxiv.org/pdf/1506.07338v1#page=3), and [the play in Observation 3.9 on p.13](https://arxiv.org/pdf/1506.07338v1#page=13). One intervening alternative description on p.2 puts the optimization of the orientation inside the choice of the start. The argument below uses the stronger requirement of the same orientation for every start. The bound would hold even under that alternative description.

The logical negation requires one admissible triple with a different value. To give a strict upper bound, it is enough to exhibit one orientation and, for **each** possible start, a legal strategy whose total falls strictly below the proposed value. There is no need to determine the true optimum.

## A 28-vertex certificate

Let $A_i=2i$ and $B_i=2i+1$ in $\mathbb Z/28\mathbb Z$, with part indices taken modulo 14. Draw the arcs
$$
x\longrightarrow x+j,\qquad j\in\{1,3,5,7,9,11,13\}.
$$
Every opposite-part pair has an odd difference. Exactly one of that difference and its negative modulo 28 lies in the displayed set. Thus this is an orientation of $K_{14,14}$. In part indices, $A_i$ attacks $B_i$ through $B_{i+6}$, and $B_i$ attacks $A_{i+1}$ through $A_{i+7}$.

Adding any residue to every vertex preserves the arcs, including odd translations that swap the parts. Therefore it suffices to defend the ignition $A_0$. For a different ignition $s$, add $s$ to every protected vertex in the same schedule. No edge changes.

All intervals in the table include both endpoints. The threats shown exclude vertices already defended or burnt.

| Round | Threatened before protection | Protect | Newly burnt after protection |
|---|---|---|---|
| 1 | $B_0,\ldots,B_6$ | $B_3,\ldots,B_6$ | $B_0,B_1,B_2$ |
| 2 | $A_1,\ldots,A_9$ | $A_6,\ldots,A_9$ | $A_1,\ldots,A_5$ |
| 3 | $B_7,\ldots,B_{11}$ | $B_8,\ldots,B_{11}$ | $B_7$ |
| 4 | $A_{10},\ldots,A_{13}$ | $A_{10},\ldots,A_{13}$ | none |

Indeed, the outneighbors of $B_0,B_1,B_2$ jointly cover $A_1,\ldots,A_9$. Next, $A_0,\ldots,A_5$ together reach $B_0,\ldots,B_{11}$, of which $B_0,\ldots,B_6$ were settled in round 1. Finally $B_7$ reaches $A_8,\ldots,A_{13},A_0$, and the only remaining available vertices among these are the four protected in round 4. Earlier burning vertices cannot create fresh threats once all their outneighbors are burnt or permanently protected.

Each move uses four distinct eligible vertices. Since $14>3\cdot4+1$, these parameters satisfy the strict hypothesis. The claimed contradiction is
$$
\vec\beta(K_{14,14},4)\le 1+3+5+1=10<11=1+14-4.
$$

## Extension to an infinite family

Let $m,f$ be positive integers satisfying $3f+2\le 2m$ and $3m\le 5f+1$. Set $p=q=2m$ and $d=m-f$. Now use $\mathbb Z/(4m)$ and all odd forward steps from 1 through $2m-1$. The same argument gives an orientation with transitive translations. Its arcs run from $A_i$ to $B_i,\ldots,B_{i+m-1}$ and from $B_i$ to $A_{i+1},\ldots,A_{i+m}$, with subscripts modulo $2m$.

Write $A[a,b]=\{A_i:a\le i\le b\}$, and likewise for $B$. Starting at $A_0$, use the following strategy.

| Round | Protect | Newly burnt |
|---|---|---|
| 1 | $B[d,m-1]$ | $B[0,d-1]$ |
| 2 | $A[2d,m+d-1]$ | $A[1,2d-1]$ |
| 3 | $B[m+2d-1-f,m+2d-2]$ | $B[m,m+2d-2-f]$ |
| 4 | $A[m+d,2m-1]$ | none |

Each protected block has length $f$. We have $d\ge1$ and $2d-1-f=2m-3f-1\ge1$, so the third outbreak is nonempty. Also $3m\le5f+1\le6f$ gives $m\le2f$, whence $m+2d-2\le 2m-2$.

For the first round the threat is $B[0,m-1]$. After the first spread the burning $B$-vertices threaten $A[1,m+d-1]$, as the corresponding intervals overlap or meet without gaps. After the second spread all burning $A$-vertices jointly reach $B[0,m+2d-2]$. Only $B[m,m+2d-2]$ remains exposed. The preceding inequalities ensure no wraparound in these three rounds. After the third spread the only available $A$-vertices are $A[m+d,2m-1]$, exactly $f$ of them. They are all threatened by $B_m$, which has just burnt. Defending them ends propagation because all old threats on the $B$ side have already been met. Thus every stated block is available when played.

The resulting total is
$$
1+d+(2d-1)+(2d-1-f)=5m-6f-1.
$$
The conjectured value $1+2m-f$ exceeds this by $5f-3m+2\ge1$. In particular $m=8k$, $f=5k$, $k\ge2$ gives equal part sizes $16k$ and a gap of at least $k+2$, while the part size exceeds $3f+1$ by $k-1$.

The source already suggests cyclic orientations immediately before Conjecture 3.11, for equal part sizes and $f\ge(p-1)/3$. This construction uses the same broad idea. Its strict improvement occurs on the other side of that threshold. The authors prove the one-firefighter result for $p,q\ge6$ in Theorem 3.10. The proposed family concerns several firefighters.

## A larger relative gap

Take $f=2k$ and $m=3k+1$ for $k\ge2$. The two hypotheses reduce to $6k+2\le6k+2$ and $9k+3\le10k+1$. Each part has size $6k+2$. The schedule burns at most $3k+4$ against a prediction of $4k+3$, so the ratio of this upper bound to the prediction tends to $3/4$. The optimum may be smaller.
