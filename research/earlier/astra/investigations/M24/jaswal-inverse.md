# Second reading of the inverse diameter bound

22 December 2026. Source is Manvir Jaswal, *Local connectivity of the Mandelbrot set at satellite parameters with unbounded denominators*, [v2](https://doi.org/10.5281/zenodo.25506943), Proposition 18.8 on printed pages 110–111, with the use on page 126 in Lemma 21.2. I used the [local copy](https://zenodo.org/api/records/25506943/files/jaswal-unbounded-denominators.pdf/content) and its text extraction. I derived the diameter estimate and checked the application before reading [M06's audit](../M06/audit-jaswal.md). Our checks agree. I found no defect in this step, assuming the basin, turn and coordinate inputs of §§10, 16, 18. This says nothing by itself about the entire satellite paper or its companion papers.

## 1. Branches and the metric

Write $F=F_*=f^n$, $u_j=F^j(0)$, $m=m'\ge1$, $r=m+1/2$, $W=\Omega_a(r)$ and $K=K_a(m)$. The coordinate $\phi$ maps $W$ conformally onto $D(a,r)$, the core $K$ corresponds to the closed radius-$m$ disk, and $W\subset D_0$. For any component $V$ of $F^{-L}W$, let $V_j=F^{L-j}V$ and $K_j=V_j\cap F^{-j}K$. The polynomial is proper, so its restriction to each preimage component is proper and onto the component of the target set which it meets. Indeed a sequence over a compact subset has a convergent subsequence by polynomial properness, and the limit stays in the original component by relative closedness of components. Open and relatively closed image then gives surjectivity. Consequently $V_j$ are components of $F^{-j}W$, and $F$ takes $K_j$ onto $K_{j-1}$ for $j\ge1$. Each $V_j$ is simply connected, since the inside of a Jordan curve maps under $F^j$ into the polynomial hull of its boundary image, hence into $W$.

At positive $j$ the only possible critical point of $F$ in $V_j$ is 0. An earlier preimage of 0 at time $i\in[1,n-1]$ has all its positive $F$-images in $D_{n-i}$, disjoint from $D_0$ by Lemma 18.1. The critical point 0 is simple because $0,f(0),\dots,f^{n-1}(0)$ occupy distinct immediate components. Thus the proper disk maps have degree one, or degree two with critical point 0. At any degree-two step $u_j\in W$, so the integrality of $j-a$ gives $|j-a|\le m$ and $u_j\in K$. In particular $0\in K_j$ and $u_1\in K_{j-1}$.

Let $\Delta_j$ be the intrinsic hyperbolic diameter of $K_j$ in $V_j$ in curvature $-1$. It begins at $2\log(4m+1)$ and is unchanged at conformal steps. At a degree-two step conjugate by disk coordinates centered at 0 and $u_1$ in the respective domains. The map becomes a rotation times squaring. At radial modulus $s$ the change from the image distance to the preimage distance is
$$
      \log((1+s)^2/(1+s^2))\le\log2 .
$$
Thus the radius $R_j=\max_{z\in K_j} d_{V_j}(0,z)$ satisfies $R_j\le\Delta_{j-1}+\log2$, and $\Delta_j\le2 R_j$. At consecutive branches one also has
$$
          R_j\le R_{j-1}+d_{V_{j-1}}(0,u_1)+\log2.                  \tag{1}
$$

In the published argument a fixed ball of hyperbolic radius $\log4$ in $D_0$ maps by $\phi$ into a bounded disk. The $D_0$ disk model gives its Euclidean radius $3/5$ and $|u_1|=1/3$ in that model, hence internal distance $\log(7/2)$. At indices with $|j-a|\le m-C_B$, where $C_B$ is an absolute integral bound on $|\phi|$ in that ball, $F^j$ maps the ball into $W$ by connectedness, the Abel equation and Lemma 18.3(b). A branch at $j+1$ gives $u_1\in V_j$, so the ball lies in $V_j$. This forces a branch at $j$ and bounds the distance in (1). The interior branches therefore form one initial interval of the allowed interior indices, possibly empty. Outside those indices at most $2C_B$ steps branch, including the case $m<C_B$. The two-sided radius-to-diameter factor is needed only once on the interior block, while (1) adds at most $\log7$ per subsequent branch there. The bounded number of other factors of two are harmless. This proves the claimed $O(m+1)$ uniformly in $L$, including empty blocks and $L=0$.

## 2. An alternative removing all exceptional branches

In fact all the branching indices together form an initial interval of $\{1\le j\le L:|j-a|\le m\}$. This uses the same hypotheses on $\Phi_0:\mathbb H\to D_0$, $g(\zeta)=\zeta-1/\zeta$ and $\phi$ as in the paper. The key observation is
$$
                      \phi(\Phi_0([i,2i]))\subset [0,1].             \tag{2}
$$
Here $[i,2i]$ denotes the vertical segment. To check (2), write $g^j(i)=iy_j$ and $g^j(iy)=iY_j$ for $1\le y\le2$. Since $t\mapsto t+1/t$ is increasing on $[1,\infty)$, $y_j\le Y_j\le y_{j+1}=y_j+1/y_j$. In turn-$j$ coordinates put
$$
 Z_j(Y)=\frac{\Phi_0(iY)-u_j}{e_j}.
$$
The univalent map $\Phi_0$ is defined on the disk about $iy_j$ of radius $y_j$. Relative arguments here have size at most $1/y_j^2=O(1/j)$. Univalent distortion, or its integrated Taylor estimate at the center, gives uniformly
$$
         \frac{Z_j(Y_j)}{Z_j(y_{j+1})}
                =\frac{Y_j-y_j}{y_{j+1}-y_j}(1+O(1/j)).
$$
The denominator $Z_j(y_{j+1})$ is nonzero and $O(1/j)$ by the neighboring-turn estimate in §16, or the hyperbolic-ball estimate in the proof of Proposition 18.2(a). In this chart $A_j$ vanishes at 0 and is univalent on a fixed neighborhood of 0 by Lemma 16.7. Applying the same Taylor estimate to $A_j$ gives the same comparison for the ratio of its values. The denominator in that ratio tends to $\phi(u_1)=1$, and the numerator to $\phi(\Phi_0(iy))$ by Proposition 18.2(a), using $F^j\Phi_0=\Phi_0 g^j$. This proves (2). The passage to the limit is for each fixed permitted component.

On a fixed Euclidean neighborhood of that segment in $\mathbb H$, the functions $\phi\circ\Phi_0$ are uniformly bounded by Proposition 18.2(a). By Cauchy and (2) one fixed open Euclidean tube $U$ around $[i,2i]$, with closure in $\mathbb H$, maps within $1/4$ of $[0,1]$ for all components. Let $C=d_U(i,2i)$. If $j,j+1$ are both allowed indices, the $1/4$-neighborhood of $[j,j+1]$ lies in $D(a,m+1/2)$. Hence
$$
                 F^j(\Phi_0(U))\subset W
$$
by connectedness and inclusion of $u_j$ in $W$. Whenever $j+1$ branches, $u_1\in V_j$, so $\Phi_0(U)\subset V_j$. Thus $j$ branches and $d_{V_j}(0,u_1)\le C$. The claimed initial-interval description follows. Formula (1) throughout this interval gives the explicit bound
$$
               \Delta_L\le4\log(4m+1)+2\log2+4m(C+\log2).
$$
No estimate of $C_B$ or of $2^{2 C_B}$ is required.

## 3. Application to Lemma 21.2

With the paper's $a=j+y_0$, $m=M$ and $L=j+m_0$, the integer rounding leaves $M+1/2\le c_\Omega j\le 2c_\Omega a$, and the image path lies in the same core by injectivity on the enclosing $\Omega_j(c_\Omega j)$. The integer $m_0>|y_0|+M+1$ can be arbitrarily large. The entire pullback component avoids all finite positive postcritical labels. Indeed invariance of the immediate basins excludes phases other than zero, and a label $u_i$ has $\phi(F^L(u_i))=i+L>a+M+1/2$. The parabolic accumulation points belong to the Julia set and also cannot occur in this component. Lemma 18.6 therefore provides the stated holomorphic inverse of $\Psi$, which is univalent by its right-inverse property. The displacement by $-m_0$ preserves hyperbolic distances in the translated domain. The required diameter here is the distance between any two path points measured intrinsically in the domain, with no bound required on the length of the original path. The estimate in §1 or §2 gives just that, uniformly in $m_0$.
