# I.1 Interlude 1 — Force and Particles

```tikz The 44-State Register
\definecolor{qorange}{RGB}{221,126,48}
\definecolor{qgold}{RGB}{178,136,26}
\definecolor{qgray}{RGB}{108,110,116}
\tikzset{
  bc/.style={fill=qblue!14, text=qblue!88!black},
  jc/.style={fill=qpurple!13, text=qpurple!90!black},
  lc/.style={fill=qgreen!12, text=qgreen!85!black},
  qc/.style={fill=qred!8, text=qred!88!black},
  qa/.style={fill=qred!5, text=qred!72!black},
  dc/.style={fill=qteal!15, text=qteal!90!black},
  dn/.style={fill=qorange!14, text=qorange!80!black},
  lm/.style={fill=qgray!14, text=qgray!90!black},
  ph/.style={fill=qgold!13, text=qgold!80!black},
  zc/.style={text=black!35}
}
\begin{tikzpicture}[x=1cm, y=1cm]
\matrix[matrix of nodes, nodes={inner sep=1.6pt, outer sep=0pt, font=\scriptsize, minimum height=3.6mm}, column sep=1.7mm, row sep=1.4mm] (M1) {
|[bc]| $G_1$ & |[bc]| $G_2$ & |[bc]| $G_4$ & |[jc]| $J_1^+$ & |[lc]| $\nu_e$ & |[qc]| $u_{\mathrm{R}}$ & |[qc]| $u_{\mathrm{G}}$ & |[qc]| $u_{\mathrm{B}}$ & |[qc]| $d_{\mathrm{R}}$ & |[qc]| $d_{\mathrm{G}}$ & |[qc]| $d_{\mathrm{B}}$ & |[qc]| $u_{\mathrm{L}}$ & |[qc]| $d_{\mathrm{L}}$ & |[zc]| $0$ \\
|[bc]| $G_3$ & |[bc]| $Z$ & |[bc]| $W^+$ & |[jc]| $J_2^+$ & |[lc]| $\nu_\mu$ & |[qc]| $c_{\mathrm{R}}$ & |[qc]| $c_{\mathrm{G}}$ & |[qc]| $c_{\mathrm{B}}$ & |[qc]| $s_{\mathrm{R}}$ & |[qc]| $s_{\mathrm{G}}$ & |[qc]| $s_{\mathrm{B}}$ & |[qc]| $c_{\mathrm{L}}$ & |[qc]| $s_{\mathrm{L}}$ & |[zc]| $0$ \\
|[bc]| $G_5$ & |[bc]| $W^-$ & |[bc]| $H$ & |[jc]| $J_3^+$ & |[lc]| $\nu_\tau$ & |[qc]| $t_{\mathrm{R}}$ & |[qc]| $t_{\mathrm{G}}$ & |[qc]| $t_{\mathrm{B}}$ & |[qc]| $b_{\mathrm{R}}$ & |[qc]| $b_{\mathrm{G}}$ & |[qc]| $b_{\mathrm{B}}$ & |[qc]| $t_{\mathrm{L}}$ & |[qc]| $b_{\mathrm{L}}$ & |[zc]| $0$ \\
|[jc]| $J_1^-$ & |[jc]| $J_2^-$ & |[jc]| $J_3^-$ & |[dc]| $D^+$ & |[lc]| $e^-,\mu^-,\tau^-$ & |[qa]| $\bar{u}_{\mathrm{R}}$ & |[qa]| $\bar{u}_{\mathrm{G}}$ & |[qa]| $\bar{u}_{\mathrm{B}}$ & |[qa]| $\bar{d}_{\mathrm{R}}$ & |[qa]| $\bar{d}_{\mathrm{G}}$ & |[qa]| $\bar{d}_{\mathrm{B}}$ & |[qa]| $\bar{u}_{\mathrm{L}}$ & |[qa]| $\bar{d}_{\mathrm{L}}$ & |[lm]| $\Lambda_\star$ \\
|[lc]| $\bar{\nu}_e$ & |[lc]| $\bar{\nu}_\mu$ & |[lc]| $\bar{\nu}_\tau$ & |[lc]| $e^+,\mu^+,\tau^+$ & |[ph]| $\gamma$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $0$ \\
|[qa]| $\bar{u}_{\mathrm{R}}^*$ & |[qa]| $\bar{c}_{\mathrm{R}}^*$ & |[qa]| $\bar{t}_{\mathrm{R}}^*$ & |[qa]| $\bar{u}_{\mathrm{R}}^*$ & |[zc]| $0$ & |[qa]| $F_{s,11}$ & |[qa]| $\dots$ & |[qa]| $F_{s,18}$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $0$ \\
|[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\ddots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ \\
|[qa]| $u_{\mathrm{L}}^*$ & |[qa]| $c_{\mathrm{L}}^*$ & |[qa]| $t_{\mathrm{L}}^*$ & |[qa]| $u_{\mathrm{L}}^*$ & |[zc]| $0$ & |[qa]| $F_{s,81}$ & |[qa]| $\dots$ & |[qa]| $F_{s,88}$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $0$ \\
|[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\ddots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ \\
|[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\ddots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ \\
|[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\ddots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ \\
|[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\ddots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ \\
|[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\ddots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\ddots$ & |[zc]| $\vdots$ & |[zc]| $\vdots$ \\
|[zc]| $0$ & |[zc]| $0$ & |[zc]| $0$ & |[lm]| $\Lambda_\star$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[dn]| $F_{D^-}$ \\
};
\draw[black!35, line width=0.45pt] (M1-5-1.south west) -- (M1-5-14.south east);
\draw[black!35, line width=0.45pt] (M1-6-1.south west) -- (M1-6-14.south east);
\draw[black!35, line width=0.45pt] (M1-9-1.south west) -- (M1-9-14.south east);
\draw[black!35, line width=0.45pt] (M1-14-1.south west) -- (M1-14-14.south east);
\draw[black!35, line width=0.45pt] (M1-1-5.south east) -- (M1-14-5.south east);
\draw[black!35, line width=0.45pt] (M1-1-6.south east) -- (M1-14-6.south east);
\draw[black!35, line width=0.45pt] (M1-1-14.south east) -- (M1-14-14.south east);
\node[anchor=north west, font=\tiny, inner sep=0pt, align=left] at (M1.south west) {%
  {\color{qblue!80!black}$\blacksquare$} core $\mathfrak{g}_{EW}$%
  \qquad {\color{qpurple!80}$\blacksquare$} $J^\pm$ (rank $3$ each)%
  \qquad {\color{qgreen!75!black}$\blacksquare$} leptons ($12$)%
  \qquad {\color{qred!75!black}$\blacksquare$} quarks ($24$)\\[0.4mm]
  {\color{qteal!85!black}$\blacksquare$} $D^+$ ($F_{D^+} = \Lambda_\star\mathbb{I}$)%
  \qquad {\color{qorange!80!black}$\blacksquare$} $D^-$ ($n \ge 4$ regress)%
  \qquad {\color{qgray!85}$\blacksquare$} $\Lambda_\star = +1$ corner%
  \qquad {\color{qgold!80}$\blacksquare$} $\gamma$ ($F_{\mathrm{EM}} = +1$)};
\end{tikzpicture}
```

```tikz The 26-Cross Block Structure
\begin{tikzpicture}[x=1cm, y=1cm]
\matrix[matrix of nodes, nodes={inner sep=1.6pt, outer sep=0pt, font=\scriptsize, minimum height=3.8mm}, column sep=1.8mm, row sep=1.6mm] (M2) {
|[bc]| $G_1$ & |[bc]| $G_2$ & |[bc]| $G_4$ & |[jc]| $J^+_1$ & |[lc]| $e_W$ & |[qc]| $g_{s,1}$ & |[qc]| $\dots$ & |[qc]| $g_{s,8}$ & |[zc]| $0$ \\
|[bc]| $G_3$ & |[bc]| $Z$ & |[bc]| $W^+$ & |[jc]| $J^+_2$ & |[lc]| $e_W$ & |[qc]| $g_{s,1}$ & |[qc]| $\dots$ & |[qc]| $g_{s,8}$ & |[zc]| $0$ \\
|[bc]| $G_5$ & |[bc]| $W^-$ & |[bc]| $H$ & |[jc]| $J^+_3$ & |[lc]| $e_W$ & |[qc]| $g_{s,1}$ & |[qc]| $\dots$ & |[qc]| $g_{s,8}$ & |[zc]| $0$ \\
|[jc]| $J^-_1$ & |[jc]| $J^-_2$ & |[jc]| $J^-_3$ & |[dc]| $D^+$ & |[lc]| $e_J$ & |[qc]| $g_{s,J}$ & |[qc]| $\dots$ & |[qc]| $g_{s,J}$ & |[lm]| $\Lambda_\star$ \\
|[lc]| $e_W^*$ & |[lc]| $e_W^*$ & |[lc]| $e_W^*$ & |[lc]| $e_J^*$ & |[ph]| $F_{\mathrm{EM}}$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[zc]| $0$ \\
|[qa]| $g_{s,1}^*$ & |[qa]| $g_{s,1}^*$ & |[qa]| $g_{s,1}^*$ & |[qa]| $g_{s,J}^*$ & |[zc]| $0$ & |[qa]| $F_{s,11}$ & |[qa]| $\dots$ & |[qa]| $F_{s,18}$ & |[zc]| $0$ \\
|[qa]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ & |[qa]| $\vdots$ & |[qa]| $\ddots$ & |[qa]| $\vdots$ & |[zc]| $\vdots$ \\
|[qa]| $g_{s,8}^*$ & |[qa]| $g_{s,8}^*$ & |[qa]| $g_{s,8}^*$ & |[qa]| $g_{s,J}^*$ & |[zc]| $0$ & |[qa]| $F_{s,81}$ & |[qa]| $\dots$ & |[qa]| $F_{s,88}$ & |[zc]| $0$ \\
|[zc]| $0$ & |[zc]| $0$ & |[zc]| $0$ & |[lm]| $\Lambda_\star$ & |[zc]| $0$ & |[zc]| $0$ & |[zc]| $\dots$ & |[zc]| $0$ & |[dn]| $F_{D^-}$ \\
};
\draw[black!35, line width=0.5pt] (M2-4-1.south west) -- (M2-4-9.south east);
\draw[black!35, line width=0.5pt] (M2-5-1.south west) -- (M2-5-9.south east);
\draw[black!35, line width=0.5pt] (M2-8-1.south west) -- (M2-8-9.south east);
\draw[black!35, line width=0.5pt] (M2-1-4.south east) -- (M2-9-4.south east);
\draw[black!35, line width=0.5pt] (M2-1-5.south east) -- (M2-9-5.south east);
\draw[black!35, line width=0.5pt] (M2-1-8.south east) -- (M2-9-8.south east);
\node[anchor=north west, font=\tiny, inner sep=0pt, align=left] at (M2.south west) {%
  {\color{qblue!80!black}$\blacksquare$} $\mathbf{F}_{\mathrm{core}}$ ($16\times16$): $\mathfrak{g}_{EW} = \mathfrak{su}(2)\oplus\mathfrak{u}(1)$ [D.BO.3.1]; the $J^\pm$ pairings are the raising/lowering operators for the core charge $q_{\mathrm{core}}$ [D.BO.2.2]\\[0.3mm]
  {\color{qgold!80!black}$\blacksquare$} $F_{\mathrm{EM}}$ ($1\times1$): the photon $A = \sin\theta_W W_3 + \cos\theta_W Y_A$ [T.BO.3.1]\quad
  {\color{qred!75!black}$\blacksquare$} $\mathbf{F}_{S}$ ($8\times8$): the $\mathfrak{su}(3)$ colour algebra [T.BO.1.5]\\[0.3mm]
  {\color{qorange!80!black}$\blacksquare$} $F_{D^-}$ ($1\times1$): the deep-connectivity regress ($n \ge 4$)\quad
  {\color{qgray!85}$\blacksquare$} $\Lambda_\star$: the $D^+D^-$ corner, $v_{D^-}(D^+) = \Lambda_\star = +1$ [T.BO.9.5]};
\end{tikzpicture}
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