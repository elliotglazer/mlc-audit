# Independent arithmetic and adversarial check of P and S

Audit scope is P 1.1, 1.4, 3.1 and S 1.1–1.2 in the [pinned versions](sources.md). This is a fresh check of the analytic route in [width](width.md) and [recovery](recovery.md) against [the original checker](../../audit/check_jaswal.py). The checker is useful for exact arithmetic. Its tower routine accepts some **false input majorants**. I give the verified majorants below, followed by tests distinguishing the two tasks. The false inputs are artificial variants, with no change to the pinned program.

## Computing the width coefficient

Take $d=2^8=256$ on an island in the original $8p$ pullback, $m=1000d=256000$, $\kappa\in[1,21/20]$ and $\eta=1/200$. Let $b_s=1/a_s$ as in [width](width.md). The factor controlling the cutoff recursion is
$$
 b_1=1400dm,\quad b_{s+1}=b_s(1+2db_s),\qquad
 M_s=\prod_{j<s}(1+2db_j)=b_s/b_1.
$$
One has $7dM_s a_s=1/(200m)$, $2dma_1=1/700$, $6\kappa\le 63/10<7$, and $4\kappa d/m\le21/5000<1/200$. The last bound requires the count of $2de$ sheets **per arrival index** and the division by $e$ in P 3.10. The buffer union bound is $4\kappa/10\le21/50<1$. For the total end deficit use $2/\sinh1+6(2+4/\pi)<2+6(2+4/3)=22<32$. The smoothing and selected classes at both ends account for an additional $7+12$ per period, giving $51$ in S p. 7. Using $64$ instead only weakens the bound.

Put $\Delta=2db_m$ and $n=\sum_{i=0}^m\Delta^i$. The condition on $w$ is $w\ge10B$ where $B=n(\Delta+1)\ge2$. It implies both $1/w\le1/20$ and $18/w\le9/10$. Hence the base metric has normalized cost at most $\kappa+18/w\le39/20<2$, and the flag metric at most
$$
 \frac{11}{10}\left((21/20)^2+\frac{6(21/20)}{10}\right)+\frac1{20}
 =\frac{7823}{4000}<2.
$$
A class of supporting mass three has projected excess above the cutoff of two at least
$$
 \frac3{(11/10)(21/20)^2}-2 = \frac{766}{1617}>0 .
$$
The count of killed light classes costs at most $9n^2(\Delta+1)p$, since one start sees at most $n$ distinct nested subsets of its visited disks, and each has at most $3n(\Delta+1)$ essential classes. The support may be counted before deleting any of these classes. Only one representative segment per leaf is used for each unit test. The flag argument uses $2\kappa/q\le\kappa/16$ with $q\ge32$, times at most $3p$ unoriented original rectangles. All coefficients are worst at $\kappa=21/20$. Thus
$$
 \frac1{4\kappa}-4\eta-\frac{3\kappa}{16}\ge\frac{713}{33600},
 \qquad
 \frac1{4\kappa}-2\eta-\frac{3\kappa}{16}\ge\frac{1049}{33600}>\frac1{100}.
$$
The first coefficient is for P, with both tail and light-word losses. The second is for S, whose light classes have an explicit additive cost. Reusing four losses with the S additive estimate would also leave a positive margin.

With $d_*=(d!)^{(d!)^8}$, $\Delta_*=2d_*b_m$, $n_*=\sum_{i=0}^m\Delta_*^i$, $\theta_*=100n_*(\Delta_*+d_*+1)$, $C_{\rm gr}=n_*^m\theta_*^{2m}$ and $C_{\rm rej}=2d\sum_{s=1}^mM_s$, one obtains
$$
 \frac{pw}{100}\le C_{\rm tot}p+(1+C_{\rm rej})W_{\rm out},
 \qquad
 C_{\rm tot}=17+64C_{\rm rej}+20C_{\rm gr}+9n^2(\Delta+1).
$$
The $17$ absorbs the $16p$ half deficit and the loss of less than one under trimming. The vertical loss $W_{\rm out}/2$ was increased to $W_{\rm out}$. Since $1+C_{\rm rej}\le C_{\rm tot}$ and $W_{\rm out}\ge0$, division gives $W_{\rm out}\ge pw/(100C_{\rm tot})-p$. If $w<10B$, $100C_{\rm tot}\ge900nB>10B$ makes the proposed lower bound negative. This handles both domains of the argument with the same absolute $c_0$.

For the symbolic count put $x_s=1+2db_s$. Then $x_1=46\,976\,204\,800\,001<2^{46}$ and $x_{s+1}=x_s^2-x_s+1\le x_s^2$. Consequently
$$
 \log_2(\Delta+1)<46\cdot 2^{255999},\qquad
 \log_2 d_*<(2048)\,2^{8\cdot2048}=2^{16395}
$$
using $256!<256^{256}=2^{2048}$. As $\Delta_*+1\le d_*(\Delta+1)$, its binary logarithm is less than $A=2^{256005}$ because $46<64$ and $2^{16395}<2^{255999}$. For $v\ge0$, $\sum_{i=0}^m v^i\le(1+v)^m$ by the binomial theorem. Using $\Delta_*+d_*+1\le2(\Delta_*+1)$, the logarithms of $n,n_*,\theta_*$ are bounded by $(m+1)A+8<2^{18}A$. The last $8$ absorbs $\log_2 200$. Hence $\log_2 C_{\rm gr}<3\cdot2^{36}A$. Also $C_{\rm rej}\le2dm b_m/b_1=b_m/700$. Both $b_m$ and $n^2(\Delta+1)$ are at most $C_{\rm gr}$ by $m\ge2$, $n_*\ge n$ and $\theta_*\ge\Delta+1$. Therefore
$$
 100 C_{\rm tot}\le 11000 C_{\rm gr},\qquad
 \log_2(100 C_{\rm tot})<14+3\cdot2^{36}A<2^{256043}<2^{262144}.
$$
Thus $1/(100C_{\rm tot})>2^{-2^{262144}}$. Replacing the coefficient by
$$
 \boxed{c_0=2^{-2^{262144}}}
$$
weakens the lower bound in the correct direction. The implication $W_{\rm out}\ge(c_0/2)pw$ only holds after imposing $w\ge2/c_0$.

## Certifying all 22 tower entries

Put $T_0=10^8$, $T_{i+1}=2^{T_i}$, and $l=\log_2$. The relevant inputs are positive. The true starting value is $1/c_0=2^{2^{262144}}<T_2$. For $u\ge T_1$ one has $7+10^7 l(u)<u$. At $T_1$ this follows from $7+10^{15}<2^{51}<2^{10^8}$. The difference $u-7-10^7l(u)$ increases thereafter since $10^7/(u\log 2)<1$. This gives $100 T_i^{10^7}<T_{i+1}$ for $i\ge1$.

The program encodes a count of logs and a product bound. For each row below, after the specified number of binary logarithms on the left, the expression in the middle is an upper bound. A fixed coefficient below $2^{100}$ can be absorbed into one extra factor of the largest preceding tower bound, which exceeds $T_1$. The sum of exponents plus one is less than $10^7$ in every row. A product therefore costs one tower step and each logarithm another step when inverted. The final column bounds the original quantity **before** taking logarithms.

| Quantity tested | Upper bound after the logs shown | Index |
| --- | --- | --- |
| $1/c_0$ | $2^{2^{262144}}$ | 2 |
| $1/\nu$ | $32/c_0$ | 3 |
| $l(\Theta_1)$ | $36/\nu$ | 5 |
| $1/s$ | $16\Theta_1/\nu$ | 6 |
| $l(\Theta_2)$ | $68/s$ | 8 |
| $l(1/b)$ | $65/s$ | 8 |
| $l(D_*)$ | $50/s$ | 8 |
| $1/t_*$ | $128\Theta_2/s$ | 9 |
| $1/m_0$ | $32\Theta_2/s$ | 9 |
| $1/\epsilon$ | $1000/t_*^2$ | 10 |
| $R_*$ | $100^{10}(D_* /(b\epsilon m_0))^{10}$ | 11 |
| $\Lambda$ | $R_*^{100}$ | 12 |
| $l(1/t_1)$ | $2\Lambda^{100}$ | 14 |
| $l(\Theta_3)$ | $204/t_1$ | 16 |
| $1/t_2$ | $100\Theta_3/t_1$ | 17 |
| $l(\Theta_4)$ | $204/t_2$ | 19 |
| $l(Q)$ | $2(\Lambda\Theta_4/t_2)^{100}$ | 21 |
| $l(l(Z))$ | $3Q^{100}$ | 24 |
| $l(S)$ | $2Z^{100}$ | 26 |
| $l(\Gamma_*)$ | $2S^{10}$ | 28 |
| $l(k)$ | $3\Gamma_*^{20}$ | 30 |
| $l(C_{\rm raw})$ | $20k\Lambda$ | 32 |

Here is the derivation of each bound involving more than direct substitution in S (S3.1), (S4.1), (S4.4), (S5.1), (S7.2), (S8.1) and the display on p. 24. The elementary inequalities $\log(8/5)\ge3/8$ by integrating $1/x$, $3<\pi<4$, $l(e)<2$, $l(3)<2$ give $2(1+\pi/\log(8/5))<32$. We have $0<s<\nu<1$. For $v>0$, $l(3^{\lceil v\rceil+1})\le2v+4$, yielding $36/\nu,68/s,204/t_1,204/t_2$ for the four Harnack factors. The last two use one less power of three, so the bounds have room. Also
$$
 l(1/b)=1+(8\pi/s)l(e)<1+64/s\le65/s,
 \qquad l(D_*)=1+(4\pi s+2\pi/s)l(e)<1+32s+16/s\le49/s .
$$
For each simple exponential $e^v$ use $l(e^v)<2v$. For $Z=e^{e^{Q^{100}}}$ use $l(l(Z))=l(l(e))+Q^{100}l(e)<1+2Q^{100}$. For $k=\lceil e^{\Gamma_*^{20}}\rceil$, $l(k)\le1+\Gamma_*^{20}l(e)<3\Gamma_*^{20}$. Finally
$$
 l(1+8\Lambda e^{4k})\le 4+l(\Lambda)+4k\,l(e)<4+l(\Lambda)+8k<20k\Lambda .
$$
In fact $k>\Lambda>1$ and $l(\Lambda)\le\Lambda$ give the sharper $20k$ of S p. 24 as well. Thus the last index is indeed 32.

The analytic conversion is also needed. Schwarz on $B\circ\omega/(4\Lambda)$ gives $|\omega'(0)|\le8\Lambda r$. For curvature $-1$, radius $2k$ gives $\tanh k$. Directly $\tanh k/(1-\tanh k)^2=(e^{4k}-1)/4$. The growth bound is therefore $2\Lambda(e^{4k}-1)r<C_{\rm raw}r$ with $C_{\rm raw}=1+8\Lambda e^{4k}$. The checked choices are
$$
 \boxed{ C=T_{32},\qquad \lambda=\sqrt{1-\frac1{64C^2}} } .
$$
For each $j$, the tail $S_j$ of the squared diameters inside the $j$th copy satisfies $S_j\le64C^2 d_j^2$. Removing its first term multiplies this upper bound for the tail by at most $1-1/(64C^2)$ relative to $S_j$. The square root is required for decay of diameters.

## Attempts to break the estimate

* If the compulsory flags gave only 16 instead of 32, the S coefficient would be $1/(4\kappa)-2\eta-3\kappa/8=-2783/16800$ at the endpoint. Thus the argument needs the extra doubling, including the proof that the subdivided path is shortest. In a complete triangle, a two-step vertex-injective walk is a concrete failure of an alternative proof using ordinary simple paths. The incidence-tree argument in [width](width.md) gives the five doublings independently of that wording.
* A common cutoff $a$ at every step would cost $(1+2d/a)a=a+2d$ already at the second disk. Sending $a$ to zero cannot fix this. The decreasing first-arrival indices, including after revisits, are what give $M_s a_s=a_1$. The external total degree would similarly spoil the bound if put in place of the local $d$ or the overlap multiplicity $2de$.
* A degree-one annular inclusion can be the identity. No numerical choice of $s$ forces a strict decrease on every partial pullback. S3.3 only needs the strict deficit on the last degree-two pullback. Also, if the distortion were paid at every one of $8p$ steps, a fixed positive $\epsilon$ would be insufficient. Support in a domain that cannot be revisited for $p-1$ intervening steps gives the composite power eight used in [recovery](recovery.md).
* A limiting closed chart could lose disjointness of closures. The proof uses only open disjointness in forming the first admissible pair, then restores the strict tests by nesting both closed domains strictly inside the recovered source. The bars on P pp. 43–44 and S p. 18 were checked in the typeset pages. The buffer in P 8.5 is $b/2$, not $2b$.
* Equal grid records for **different** output labels do not justify interchanging defect functions. The uniform estimate at the second parameter uses only the small upper bound $Z/\Gamma_*$ relative to the selected return center. Equal defects are used in the supremum only at fixed label with a common larger restriction. Record sets are not required to be open. The open balls obtained from the ratio estimate give the connected cover.


## Reproduction and scope of the machine checks

The inspected program SHA-256 is `2edb0114d489f4af7793c741182fb33b294d8a8458cdb18d6a8599204361ba88`. With CPython 3.9.6, from the pinned repository root, `python3 -B audit/check_jaswal.py` produced 568 bytes of stdout, SHA-256 `16316913438771e6e99fb45b989e7cc3f39e3ec6c3db50292d0e45c8f44ee957`, matching the arithmetic rows of [the original transcript](../../checks/arithmetic.txt) without its optional manuscript hash lines. The P and S rows reported the two rational margins above and binary log bound $2^{256043}<2^{262144}$, with the 22 tower entries in the order in the table. Manuscript bytes were checked separately in [sources](sources.md). These checks use Python integers and rational arithmetic, the standard library and the local filesystem. The analytic bounds above do not depend on a floating point library, evaluation of a large tower, or the period-three illustration.

To test sensitivity I changed one literal at a time **in memory only**. This reproducer uses the pinned source as its only file input.

```sh
python3 -B - <<'PY'
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
from pathlib import Path
script=Path('audit/check_jaswal.py').read_text()
print('checker',sha256(script.encode()).hexdigest())
for a,b,fn in [
 ('F(21, 20)','F(6, 5)','widths'),
 ('m = 1000 * d','m = 800 * d','widths'),
 ('1 << 256005','1 << 256004','widths'),
 ('5,6,8,8,8','5,6,7,8,8','towers'),
 ('"Q": 100','"Q": 10000000','towers'),
 ('"Q": 100','"Q": 1','towers'),
 ('0, 32, {"1/c0"','0, 1, {"1/c0"','towers'),
 ('"1/s": 1','"1/s": 0','towers')]:
    assert a in script
    src=script.replace(a,b,1)
    ns={'__name__':'test'}
    exec(compile(src,'memory','exec'),ns)
    try:
        with redirect_stdout(StringIO()):
            ns[fn]()
    except ArithmeticError as exc:
        print(a,'->',b,'rejected',exc)
    else:
        print(a,'->',b,'passed')
PY
```

Observed output, first line the program hash, follows.

```text
checker 2edb0114d489f4af7793c741182fb33b294d8a8458cdb18d6a8599204361ba88
F(21, 20) -> F(6, 5) rejected two discards
m = 1000 * d -> m = 800 * d rejected two discards
1 << 256005 -> 1 << 256004 rejected valence
5,6,8,8,8 -> 5,6,7,8,8 rejected tower ledger
"Q": 100 -> "Q": 10000000 rejected Z
"Q": 100 -> "Q": 1 passed
0, 32, {"1/c0" -> 0, 1, {"1/c0" passed
"1/s": 1 -> "1/s": 0 passed
```

The failures under $\kappa=6/5$, $m=800d$, a tightened degree exponent, a wrong level and a power above the configured size cap correspond to checks the program actually performs. The last three changes pass even though each would be a false analytic estimate. In order, $l(l(Z))$ grows proportionally to $Q^{100}$, $1/\nu$ exceeds $1/c_0$, and $l(\Theta_2)$ is far greater than 68. Zeroing a power does not even remove its key from the maximum over predecessor levels. The routine checks size caps and the resulting list of levels. It does not parse S, verify the coefficient formulas, or derive inequalities from them. This is a scope limitation of the arithmetic check, not evidence of an incorrect bound in S. The table and derivation above address those missing implications for the accepted inputs. A future checker could require exact formula-to-majorant correspondence before propagating the levels.

The same program's finite period-three illustration tests signs and intervals for $z_3=0$ and $z_6+z_3=0$. Those equations alone would include extraneous parameters. At the real tuned left endpoint the return orbit has the pattern of $0,-2,2,2$, forcing $z_6=-z_3$ by the two-sheeted symmetry, and the open branch conditions are $z_3>0$, $z_4<0$, $z_5>0$. The signs follow by continuation from the real center for the latter two, and for $z_3$ by uniqueness of the real period-three center and the leading sign of $z_3$ to its left. With $u=-c$, $h=u^2-u$, $z=h^2-u$, the identity of [audit §3](../../audit/jaswal-audit.md) is $z(2u-z^2)(h+\sqrt{u-z})=2$. The allowable range is $7/4<u\le2$ and $0<z<\sqrt{u-\sqrt u}<0.77$ since $z_4<0$ and $z_5>0$. The left side is increasing separately in both positive variables there. Its logarithmic derivative in $z$ is greater than $100/77-154/290-100/392>0$ using $\sqrt{u-z}>0.98$ and $h+\sqrt{u-z}>2$, and $z$ itself increases with $u$. Thus there is at most one admissible branch root. The parameter and derivative intervals in the program give $105.06676094<1/r<105.06676096$ and $3.72459836<(a-t)/r<3.72459838$. This comparison at a single component is separate from the universal upper estimate and from the later larger-period examples.


## Supplementary majorant check

After the original mutation experiment, the project added [checks/majorants.py](../../checks/majorants.py) alongside the unchanged primary checker. I inspected and ran SHA-256 `1e91f8ccc155527b66d83aea2defa5ac9157a1f8954c6f6375d68a83e7ee7479` with CPython 3.9.6 at the repository root on 22 December 2026. The input remains [audit/check_jaswal.py](../../audit/check_jaswal.py), SHA-256 `2edb0114d489f4af7793c741182fb33b294d8a8458cdb18d6a8599204361ba88`.

```text
$ python3 -B checks/majorants.py
Base and 21 product comparisons verified. Last index 32
Rejected coefficient 1/nu
Rejected exponents Z
Rejected domain Theta2
Rejected logs Z
Rejected exponents R*
Rejected coefficient 1/t*
This verifies the encoded dominations, not the translation from S.
```

The supplementary test checks the base and each of the 21 subsequent product bounds against a second list of sums of monomials. The coefficient need only dominate the sum of coefficients and the exponent at each variable need only dominate each of its exponents separately, **because every input to these upper monomials is at least one**. In particular the Harnack comparisons retain the rounding term, the log of the outer radius uses the bound on the positive term linear in $s$, and the last comparison uses the three terms $4+\Lambda+8k$. The declared product bound $20k\Lambda$ covers all three. I compared both lists with the derivations above. The first three negative checks reject precisely the three false upper estimates previously accepted when tested against the old checker alone. The other checks detect logarithm depth, a lost power and an underestimated factor of 128. This supplements the old check without changing the earlier result. It still requires the mathematical transcription, the source-to-formula estimates and the proof that the version read by the test is the intended program.
