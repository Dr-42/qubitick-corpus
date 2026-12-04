# I.1 Interlude 1 — Force and Particles

```latex Force
\def\ccc#1#2{\cellcolor{#1}#2}
\definecolor{qorange}{RGB}{221,126,48}
\definecolor{qgold}{RGB}{178,136,26}
\definecolor{qgray}{RGB}{108,110,116}
\setlength{\tabcolsep}{1.9mm}
\begin{tabular}{ccccccccc}
\renewcommand{\arraystretch}{1.3}
\ccc{qblue!13}{$G_1$} \ccc{qblue!13}{$G_2$} \ccc{qblue!13}{$G_4$} \ccc{qpurple!13}{$J^+_1$} \ccc{qgreen!12}{$e_W$} \ccc{qred!9}{$g_{s,1}$} \ccc{qred!9}{$\dots$} \ccc{qred!9}{$g_{s,8}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_3$} \ccc{qblue!13}{$Z$} \ccc{qblue!13}{$W^+$} \ccc{qpurple!13}{$J^+_2$} \ccc{qgreen!12}{$e_W$} \ccc{qred!9}{$g_{s,1}$} \ccc{qred!9}{$\dots$} \ccc{qred!9}{$g_{s,8}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_5$} \ccc{qblue!13}{$W^-$} \ccc{qblue!13}{$H$} \ccc{qpurple!13}{$J^+_3$} \ccc{qgreen!12}{$e_W$} \ccc{qred!9}{$g_{s,1}$} \ccc{qred!9}{$\dots$} \ccc{qred!9}{$g_{s,8}$} \textcolor{black!35}{$0$} \\
\ccc{qpurple!13}{$J^-_1$} \ccc{qpurple!13}{$J^-_2$} \ccc{qpurple!13}{$J^-_3$} \ccc{qteal!15}{$D^+$} \ccc{qgreen!12}{$e_J$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$\dots$} \ccc{qred!9}{$g_{s,J}$} \ccc{qgray!14}{$\Lambda_\star$} \\
\ccc{qgreen!12}{$e_W^*$} \ccc{qgreen!12}{$e_W^*$} \ccc{qgreen!12}{$e_W^*$} \ccc{qgreen!12}{$e_J^*$} \ccc{qgold!13}{$F_{\mathrm{EM}}$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \\
\hline
\ccc{qred!5}{$g_{s,1}^*$} \ccc{qred!5}{$g_{s,1}^*$} \ccc{qred!5}{$g_{s,1}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,11}$} \ccc{qred!5}{$\dots$} \ccc{qred!5}{$F_{s,18}$} \textcolor{black!35}{$0$} \\
\hline
\ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\ddots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \\
\ccc{qred!5}{$g_{s,8}^*$} \ccc{qred!5}{$g_{s,8}^*$} \ccc{qred!5}{$g_{s,8}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,81}$} \ccc{qred!5}{$\dots$} \ccc{qred!5}{$F_{s,88}$} \textcolor{black!35}{$0$} \\
\textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \ccc{qgray!14}{$\Lambda_\star$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \ccc{qorange!14}{$F_{D^-}$} \\
\hline
\end{tabular}
```



```latex Particles
\setlength{\tabcolsep}{1.75mm}
\begin{tabular}{cccccccccccccc}
\renewcommand{\arraystretch}{1.3}
\ccc{qblue!13}{$G_1$} \ccc{qblue!13}{$G_2$} \ccc{qblue!13}{$G_4$} \ccc{qpurple!13}{$J_1^+$} \ccc{qgreen!12}{$\nu_e$} \ccc{qred!9}{$u_{\mathrm{R}}$} \ccc{qred!9}{$u_{\mathrm{G}}$} \ccc{qred!9}{$u_{\mathrm{B}}$} \ccc{qred!9}{$d_{\mathrm{R}}$} \ccc{qred!9}{$d_{\mathrm{G}}$} \ccc{qred!9}{$d_{\mathrm{B}}$} \ccc{qred!9}{$u_{\mathrm{L}}$} \ccc{qred!9}{$d_{\mathrm{L}}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_3$} \ccc{qblue!13}{$Z$} \ccc{qblue!13}{$W^+$} \ccc{qpurple!13}{$J_2^+$} \ccc{qgreen!12}{$\nu_\mu$} \ccc{qred!9}{$c_{\mathrm{R}}$} \ccc{qred!9}{$c_{\mathrm{G}}$} \ccc{qred!9}{$c_{\mathrm{B}}$} \ccc{qred!9}{$s_{\mathrm{R}}$} \ccc{qred!9}{$s_{\mathrm{G}}$} \ccc{qred!9}{$s_{\mathrm{B}}$} \ccc{qred!9}{$c_{\mathrm{L}}$} \ccc{qred!9}{$s_{\mathrm{L}}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_5$} \ccc{qblue!13}{$W^-$} \ccc{qblue!13}{$H$} \ccc{qpurple!13}{$J_3^+$} \ccc{qgreen!12}{$\nu_\tau$} \ccc{qred!9}{$t_{\mathrm{R}}$} \ccc{qred!9}{$t_{\mathrm{G}}$} \ccc{qred!9}{$t_{\mathrm{B}}$} \ccc{qred!9}{$b_{\mathrm{R}}$} \ccc{qred!9}{$b_{\mathrm{G}}$} \ccc{qred!9}{$b_{\mathrm{B}}$} \ccc{qred!9}{$t_{\mathrm{L}}$} \ccc{qred!9}{$b_{\mathrm{L}}$} \textcolor{black!35}{$0$} \\
\ccc{qpurple!13}{$J_1^-$} \ccc{qpurple!13}{$J_2^-$} \ccc{qpurple!13}{$J_3^-$} \ccc{qteal!15}{$D^+$} \ccc{qgreen!12}{$e^-,\mu^-,\tau^-$} \ccc{qred!5}{$\bar{u}_{\mathrm{R}}$} \ccc{qred!5}{$\bar{u}_{\mathrm{G}}$} \ccc{qred!5}{$\bar{u}_{\mathrm{B}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{R}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{G}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{B}}$} \ccc{qred!5}{$\bar{u}_{\mathrm{L}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{L}}$} \ccc{qgray!14}{$\Lambda_\star$} \\
\ccc{qgreen!12}{$\bar{\nu}_e$} \ccc{qgreen!12}{$\bar{\nu}_\mu$} \ccc{qgreen!12}{$\bar{\nu}_\tau$} \ccc{qgreen!12}{$e^+,\mu^+,\tau^+$} \ccc{qgold!13}{$\gamma$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \\
\hline
\ccc{qred!5}{$\bar{u}_{\mathrm{R}}^*$} \ccc{qred!5}{$\bar{c}_{\mathrm{R}}^*$} \ccc{qred!5}{$\bar{t}_{\mathrm{R}}^*$} \ccc{qred!5}{$\bar{u}_{\mathrm{R}}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,11}$} \ccc{qred!5}{$\dots$} \ccc{qred!5}{$F_{s,18}$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \\
\hline
\ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\ddots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\vdots$} \\
\ccc{qred!5}{$u_{\mathrm{L}}^*$} \ccc{qred!5}{$c_{\mathrm{L}}^*$} \ccc{qred!5}{$t_{\mathrm{L}}^*$} \ccc{qred!5}{$u_{\mathrm{L}}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,81}$} \ccc{qred!5}{$\dots$} \ccc{qred!5}{$F_{s,88}$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\ddots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\vdots$} \\
\hline
\ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\ddots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\vdots$} \\
\ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\ddots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\vdots$} \\
\ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \ccc{qred!5}{$\vdots$} \ccc{qred!5}{$\ddots$} \ccc{qred!5}{$\vdots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\ddots$} \textcolor{black!35}{$\vdots$} \textcolor{black!35}{$\vdots$} \\
\textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \ccc{qgray!14}{$\Lambda_\star$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \textcolor{black!35}{$\dots$} \textcolor{black!35}{$0$} \ccc{qorange!14}{$F_{D^-}$} \\
\end{tabular}
```



A reading frame, not a theorem: the block form of [D.BO.6.1] expanded into one
picture. Four core registers pack the sixteen entries of a $4\times4$; the photon
owns one slot, the octet eight, the vacuum one — $4+1+8+1 = 14$ blocks,
$16+1+8+1 = 26$ dimensions. Every statement is a cited corpus theorem or the
figure's own, marked **(declared)**.

## The sixteen entries of the core block

$$4_{\text{diag}}\,(G_1,Z,H,\mathrm{D}^+)\;+\;6_{\text{sym}}\,(G_2,G_3,G_4,G_5,W^\pm)\;+\;6_{\text{antisym}}\,(J^\pm_{1,2,3})\;=\;16$$

A Hermitian $4\times4$'s real-parameter count — the same split as
$\operatorname{Str}_{\mathbb{S}}(I_{16}) = 10-6 = 4$.

## The couplings, and the one gateway

| entry | where | what it is |
|---|---|---|
| $F_{\mathrm{EM}}$ | `(5,5)` | $F_{\mathrm{EM}} = +1$, the photon's sign — its *mass read* vanishes: $M_A^2 = 0$ ([T.HD.16.3]), $\ker M_{\mathrm{EW}}$ ([T.AT.11.1]); mass is projection, not eigenvalue |
| $e_W$ | `(1..3,5)` | EM ↔ the three metric rows — **(declared)** |
| $e_J$ | `(4,5)` | EM ↔ the $J^-/\mathrm{D}^+$ row — **(declared)** |
| $g_{s,J}$ | `(4,6..8)` | row 4 ↔ the eight strong slots — **(declared)** |
| $\Lambda_\star$ | `(4,14)` | the $\mathrm{D}^+\mathrm{D}^-$ corner: $v_{D^-}(\mathrm{D}^+) = \Lambda_\star = \Lambda\mathfrak{h}_0^2 = +1$ ([T.BO.9.5], [T.BO.9.4]) — the dimensionless unit coupling, not the cosmological constant $\Lambda = \mathfrak{h}_0^{-2}$ |
| $F_{D^-}$ | `(14,14)` | $F_{D^-} = F_\star = -1$; the tower collapses ([T.BO.9.4], [D.BO.9.2]) |

Visible, where the block form is not: the EM row is zero in all eight strong
columns ($v_{\mathrm{EM}} = 0$ on $\{G,H,\mathrm{D}^+,\mathrm{S}\}$, [D.IT.9.1]), and row 4 is the
*only* gateway — the vacuum enters at $(\Lambda_\star/g_{s,J})^2$, second order, by the layout.

## The 44 physical items

| count | items | corpus count |
|---|---|---|
| 6 | Majorana in the $J^\pm$ slots | $\dim\mathcal{K}^{(J^+)} + \dim\mathcal{K}^{(J^-)} = 3+3$ |
| 1 | the $\mathrm{D}^-$ state | $\dim\mathcal{K}^{(D^-)} = 1$ |
| 12 | leptons | 4 EW legs × 3 generations — $\nu,\ell$ and reversal images; $3\delta_q = \delta_\ell$ ([T.FR.5.3]) |
| 24 | quarks | 8 g-slots × $N_{\mathrm{col}} = 3$ ([T.AT.7.1]) |
| 1 | the vacuum | 1 |

$$6+1+12+24+1=\mathbf{44}=D_6$$

$D_6 = 44$ is the last entry of $\mathcal{G}_{\mathrm{cl}}$ and the gap closing $126$
($82+44 = 126$, [T.AT.1.1]) — particle content and final closure gap, one integer:

$$44-26=\mathbf{18}=3E_{\mathrm{int}}=\mathcal{N}w\mathsf{g}\qquad
144=24\,E_{\mathrm{int}}^{\mathrm{cryst}}=8\times18\qquad([\text{T.HD.9.9}],\ [\text{T.HD.14.6}])$$

## The corner is exactly one — and it puts $\mathrm{D}^-$ on the pole

The $(\mathrm{D}^+,\mathrm{D}^-)$ corner is $v_{D^-}(\mathrm{D}^+) = \Lambda_\star = +1$,
dimensionless, exactly one ([T.BO.9.5]); $\operatorname{diag}(+1,-1)$ squares to the identity
alone, and the corner adds a defect of $c^2$ to *both* diagonal slots — the
$O(\|\mathbf{V}\|^2)$ term of $\mathbf{F}_{\mathrm{full}} = \mathsf{U}\mathbf{F}\mathsf{U}^\dagger$ ([T.BO.9.3]):

$$\Rightarrow\qquad \mathrm{D}^+:+1\to+2,\qquad \boxed{\ \mathrm{D}^-:-1\to0\ }$$

$\mathrm{D}^-$ lands on zero — the pole: the state nothing shifts off the real axis,
and the corner defect is what puts it there.

## Three statements of [T.BO.9.3] this picture explains

> writing the interfaces as a sum breaks unitarity **exactly at second order in
> the coupling** — the order at which a complex mass appears

> at most two distinct eigenvalues, so the thirteen-distinct extraction is
> impossible at the outset

> the rotation is by an anti-Hermitian generator — a Hermitian generator would
> break it and the correction would vanish identically

## Corpus-fixed, and the target

$e_W$, $e_J$, $g_{s,J}$ are **(declared)** — the figure's, with no corpus derivation.
Corpus-fixed: $\Lambda = \mathfrak{h}_0^{-2}$, $F_{D^+} = +1$, $F_{D^-} = -1$,
$F_{\mathrm{EM}} = +1$ ([T.BO.9.3]), and the block sizes. The mass read lives on
24 dimensions with both $\mathrm{D}$-slots projected out —

$$\Pi_{24}=I_{26}-P^{(D^+)}-P^{(D^-)},\qquad \mathfrak{T}(\Pi_{24})=24=6\cdot4,\qquad
\mathbf A(P^{(D^+)})= \mathbf A(P^{(D^-)})=0\qquad([\text{D.BO.7.1}])$$

so row 4 is a *virtual* gateway, not a read slot: the vacuum cannot appear
linearly. And the line that ties the page to the mass — **a target, not a
derivation**, since $g_{s,J}$ is undeclared:

$$\boxed{\ \frac{B}{A\,m_n}=\left(\frac{\Lambda_\star}{g_{s,J}}\right)^{2}\ }$$

the binding fraction reads off the layout as the squared ratio of the vacuum
coupling to the strong coupling: the one relation to test.