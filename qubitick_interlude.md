# I.1 Interlude 1 — Force and Particles

```latex Force
\def\ccc#1#2{\cellcolor{#1}#2}
\definecolor{qorange}{RGB}{221,126,48}
\definecolor{qgold}{RGB}{178,136,26}
\definecolor{qgray}{RGB}{108,110,116}
\setlength{\tabcolsep}{1.55mm}
\begin{tabular}{cccccccccccccc}
\renewcommand{\arraystretch}{1.3}
\ccc{qblue!13}{$G_1$} \ccc{qblue!13}{$G_2$} \ccc{qblue!13}{$G_4$} \ccc{qpurple!13}{$J^+_1$} \ccc{qgreen!12}{$e_W$} \ccc{qred!9}{$g_{s,1}$} \ccc{qred!9}{$g_{s,2}$} \ccc{qred!9}{$g_{s,3}$} \ccc{qred!9}{$g_{s,4}$} \ccc{qred!9}{$g_{s,5}$} \ccc{qred!9}{$g_{s,6}$} \ccc{qred!9}{$g_{s,7}$} \ccc{qred!9}{$g_{s,8}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_3$} \ccc{qblue!13}{$Z$} \ccc{qblue!13}{$W^+$} \ccc{qpurple!13}{$J^+_2$} \ccc{qgreen!12}{$e_W$} \ccc{qred!9}{$g_{s,1}$} \ccc{qred!9}{$g_{s,2}$} \ccc{qred!9}{$g_{s,3}$} \ccc{qred!9}{$g_{s,4}$} \ccc{qred!9}{$g_{s,5}$} \ccc{qred!9}{$g_{s,6}$} \ccc{qred!9}{$g_{s,7}$} \ccc{qred!9}{$g_{s,8}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_5$} \ccc{qblue!13}{$W^-$} \ccc{qblue!13}{$H$} \ccc{qpurple!13}{$J^+_3$} \ccc{qgreen!12}{$e_W$} \ccc{qred!9}{$g_{s,1}$} \ccc{qred!9}{$g_{s,2}$} \ccc{qred!9}{$g_{s,3}$} \ccc{qred!9}{$g_{s,4}$} \ccc{qred!9}{$g_{s,5}$} \ccc{qred!9}{$g_{s,6}$} \ccc{qred!9}{$g_{s,7}$} \ccc{qred!9}{$g_{s,8}$} \textcolor{black!35}{$0$} \\
\ccc{qpurple!13}{$J^-_1$} \ccc{qpurple!13}{$J^-_2$} \ccc{qpurple!13}{$J^-_3$} \ccc{qteal!15}{$D^+$} \ccc{qgreen!12}{$e_J$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$g_{s,J}$} \ccc{qred!9}{$g_{s,J}$} \ccc{qgray!14}{$\Lambda_\star$} \\
\ccc{qgreen!12}{$e_W^*$} \ccc{qgreen!12}{$e_W^*$} \ccc{qgreen!12}{$e_W^*$} \ccc{qgreen!12}{$e_J^*$} \ccc{qgold!13}{$F_{\mathrm{EM}}$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,1}^*$} \ccc{qred!5}{$g_{s,1}^*$} \ccc{qred!5}{$g_{s,1}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,11}$} \ccc{qred!5}{$F_{s,12}$} \ccc{qred!5}{$F_{s,13}$} \ccc{qred!5}{$F_{s,14}$} \ccc{qred!5}{$F_{s,15}$} \ccc{qred!5}{$F_{s,16}$} \ccc{qred!5}{$F_{s,17}$} \ccc{qred!5}{$F_{s,18}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,2}^*$} \ccc{qred!5}{$g_{s,2}^*$} \ccc{qred!5}{$g_{s,2}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,21}$} \ccc{qred!5}{$F_{s,22}$} \ccc{qred!5}{$F_{s,23}$} \ccc{qred!5}{$F_{s,24}$} \ccc{qred!5}{$F_{s,25}$} \ccc{qred!5}{$F_{s,26}$} \ccc{qred!5}{$F_{s,27}$} \ccc{qred!5}{$F_{s,28}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,3}^*$} \ccc{qred!5}{$g_{s,3}^*$} \ccc{qred!5}{$g_{s,3}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,31}$} \ccc{qred!5}{$F_{s,32}$} \ccc{qred!5}{$F_{s,33}$} \ccc{qred!5}{$F_{s,34}$} \ccc{qred!5}{$F_{s,35}$} \ccc{qred!5}{$F_{s,36}$} \ccc{qred!5}{$F_{s,37}$} \ccc{qred!5}{$F_{s,38}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,4}^*$} \ccc{qred!5}{$g_{s,4}^*$} \ccc{qred!5}{$g_{s,4}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,41}$} \ccc{qred!5}{$F_{s,42}$} \ccc{qred!5}{$F_{s,43}$} \ccc{qred!5}{$F_{s,44}$} \ccc{qred!5}{$F_{s,45}$} \ccc{qred!5}{$F_{s,46}$} \ccc{qred!5}{$F_{s,47}$} \ccc{qred!5}{$F_{s,48}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,5}^*$} \ccc{qred!5}{$g_{s,5}^*$} \ccc{qred!5}{$g_{s,5}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,51}$} \ccc{qred!5}{$F_{s,52}$} \ccc{qred!5}{$F_{s,53}$} \ccc{qred!5}{$F_{s,54}$} \ccc{qred!5}{$F_{s,55}$} \ccc{qred!5}{$F_{s,56}$} \ccc{qred!5}{$F_{s,57}$} \ccc{qred!5}{$F_{s,58}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,6}^*$} \ccc{qred!5}{$g_{s,6}^*$} \ccc{qred!5}{$g_{s,6}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,61}$} \ccc{qred!5}{$F_{s,62}$} \ccc{qred!5}{$F_{s,63}$} \ccc{qred!5}{$F_{s,64}$} \ccc{qred!5}{$F_{s,65}$} \ccc{qred!5}{$F_{s,66}$} \ccc{qred!5}{$F_{s,67}$} \ccc{qred!5}{$F_{s,68}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,7}^*$} \ccc{qred!5}{$g_{s,7}^*$} \ccc{qred!5}{$g_{s,7}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,71}$} \ccc{qred!5}{$F_{s,72}$} \ccc{qred!5}{$F_{s,73}$} \ccc{qred!5}{$F_{s,74}$} \ccc{qred!5}{$F_{s,75}$} \ccc{qred!5}{$F_{s,76}$} \ccc{qred!5}{$F_{s,77}$} \ccc{qred!5}{$F_{s,78}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$g_{s,8}^*$} \ccc{qred!5}{$g_{s,8}^*$} \ccc{qred!5}{$g_{s,8}^*$} \ccc{qred!5}{$g_{s,J}^*$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,81}$} \ccc{qred!5}{$F_{s,82}$} \ccc{qred!5}{$F_{s,83}$} \ccc{qred!5}{$F_{s,84}$} \ccc{qred!5}{$F_{s,85}$} \ccc{qred!5}{$F_{s,86}$} \ccc{qred!5}{$F_{s,87}$} \ccc{qred!5}{$F_{s,88}$} \textcolor{black!35}{$0$} \\
\textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \ccc{qgray!14}{$\Lambda_\star$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \ccc{qorange!14}{$F_{D^-}$} \\
\end{tabular}
```

PHYS:
The block form of the full generator, one picture: the four core registers
pack the sixteen entries of the $4\times4$ — diagonal $(G_1, Z, H,
\mathrm{D}^+)$ plus symmetric $(G_2, G_3, G_4, G_5, W^\pm)$ plus
antisymmetric $(J^\pm_{1,2,3})$ — $\operatorname{Str}_{\mathbb{S}}(I_{16}) =
10-6 = 4$ ([T.BT.3.2]). The photon owns one slot: $F_{\mathrm{EM}} = +1$ at
$(5,5)$, whose mass read vanishes ($M_A^2 = 0$, $\ker M_{\mathrm{EW}}$,
[T.HD.16.3], [T.AT.11.1]); the octet owns eight, the vacuum one. The lattice
corner $(4,14) = (14,4)$ carries $\Lambda_\star := \Lambda\mathfrak{h}_0^2
= +1$, the dimensionless unit coupling of the $\mathrm{D}^+\mathrm{D}^-$
corner ($v_{\mathrm{D}^-}(\mathrm{D}^+) = \Lambda_\star$, [T.BO.9.5],
[T.BO.9.4]) — not the cosmological constant $\Lambda = \mathfrak{h}_0^{-2}$.
The tower read stands at $(14,14)$: $F_{\mathrm{D}^-} = F_\star = -1$
([T.BO.9.4], [D.BO.9.2]); the corner adds a defect $c^2$ to both diagonal
slots, so $\mathrm{D}^+$: $+1 \to +2$ and $\mathrm{D}^-$: $-1 \to 0$ — the
pole ([T.BO.9.3]). Row 4 crosses every strong column ($g_{s,J}$ eight times)
and the EM column ($e_J$): the single gateway row; by the layout the vacuum
reaches its row only at second order in $\Lambda_\star / g_{s,J}$.

```latex Particles
\setlength{\tabcolsep}{1.55mm}
\begin{tabular}{cccccccccccccc}
\renewcommand{\arraystretch}{1.3}
\ccc{qblue!13}{$G_1$} \ccc{qblue!13}{$G_2$} \ccc{qblue!13}{$G_4$} \ccc{qpurple!13}{$J^+_1$} \ccc{qgreen!12}{$\nu_e$} \ccc{qred!9}{$u_{\mathrm{R}}$} \ccc{qred!9}{$u_{\mathrm{G}}$} \ccc{qred!9}{$u_{\mathrm{B}}$} \ccc{qred!9}{$d_{\mathrm{R}}$} \ccc{qred!9}{$d_{\mathrm{G}}$} \ccc{qred!9}{$d_{\mathrm{B}}$} \ccc{qred!9}{$u_{\mathrm{L}}$} \ccc{qred!9}{$d_{\mathrm{L}}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_3$} \ccc{qblue!13}{$Z$} \ccc{qblue!13}{$W^+$} \ccc{qpurple!13}{$J^+_2$} \ccc{qgreen!12}{$\nu_\mu$} \ccc{qred!9}{$c_{\mathrm{R}}$} \ccc{qred!9}{$c_{\mathrm{G}}$} \ccc{qred!9}{$c_{\mathrm{B}}$} \ccc{qred!9}{$s_{\mathrm{R}}$} \ccc{qred!9}{$s_{\mathrm{G}}$} \ccc{qred!9}{$s_{\mathrm{B}}$} \ccc{qred!9}{$c_{\mathrm{L}}$} \ccc{qred!9}{$s_{\mathrm{L}}$} \textcolor{black!35}{$0$} \\
\ccc{qblue!13}{$G_5$} \ccc{qblue!13}{$W^-$} \ccc{qblue!13}{$H$} \ccc{qpurple!13}{$J^+_3$} \ccc{qgreen!12}{$\nu_\tau$} \ccc{qred!9}{$t_{\mathrm{R}}$} \ccc{qred!9}{$t_{\mathrm{G}}$} \ccc{qred!9}{$t_{\mathrm{B}}$} \ccc{qred!9}{$b_{\mathrm{R}}$} \ccc{qred!9}{$b_{\mathrm{G}}$} \ccc{qred!9}{$b_{\mathrm{B}}$} \ccc{qred!9}{$t_{\mathrm{L}}$} \ccc{qred!9}{$b_{\mathrm{L}}$} \textcolor{black!35}{$0$} \\
\ccc{qpurple!13}{$J^-_1$} \ccc{qpurple!13}{$J^-_2$} \ccc{qpurple!13}{$J^-_3$} \ccc{qteal!15}{$D^+$} \ccc{qgreen!12}{$e^-,\mu^-,\tau^-$} \ccc{qred!9}{$\bar{u}_{\mathrm{R}}$} \ccc{qred!9}{$\bar{u}_{\mathrm{G}}$} \ccc{qred!9}{$\bar{u}_{\mathrm{B}}$} \ccc{qred!9}{$\bar{d}_{\mathrm{R}}$} \ccc{qred!9}{$\bar{d}_{\mathrm{G}}$} \ccc{qred!9}{$\bar{d}_{\mathrm{B}}$} \ccc{qred!9}{$\bar{u}_{\mathrm{L}}$} \ccc{qred!9}{$\bar{d}_{\mathrm{L}}$} \ccc{qgray!14}{$\Lambda_\star$} \\
\ccc{qgreen!12}{$\bar{\nu}_e$} \ccc{qgreen!12}{$\bar{\nu}_\mu$} \ccc{qgreen!12}{$\bar{\nu}_\tau$} \ccc{qgreen!12}{$e^+,\mu^+,\tau^+$} \ccc{qgold!13}{$\gamma$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$u_{\mathrm{R}}$} \ccc{qred!5}{$c_{\mathrm{R}}$} \ccc{qred!5}{$t_{\mathrm{R}}$} \ccc{qred!5}{$\bar{u}_{\mathrm{R}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,11}$} \ccc{qred!5}{$F_{s,12}$} \ccc{qred!5}{$F_{s,13}$} \ccc{qred!5}{$F_{s,14}$} \ccc{qred!5}{$F_{s,15}$} \ccc{qred!5}{$F_{s,16}$} \ccc{qred!5}{$F_{s,17}$} \ccc{qred!5}{$F_{s,18}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$u_{\mathrm{G}}$} \ccc{qred!5}{$c_{\mathrm{G}}$} \ccc{qred!5}{$t_{\mathrm{G}}$} \ccc{qred!5}{$\bar{u}_{\mathrm{G}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,21}$} \ccc{qred!5}{$F_{s,22}$} \ccc{qred!5}{$F_{s,23}$} \ccc{qred!5}{$F_{s,24}$} \ccc{qred!5}{$F_{s,25}$} \ccc{qred!5}{$F_{s,26}$} \ccc{qred!5}{$F_{s,27}$} \ccc{qred!5}{$F_{s,28}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$u_{\mathrm{B}}$} \ccc{qred!5}{$c_{\mathrm{B}}$} \ccc{qred!5}{$t_{\mathrm{B}}$} \ccc{qred!5}{$\bar{u}_{\mathrm{B}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,31}$} \ccc{qred!5}{$F_{s,32}$} \ccc{qred!5}{$F_{s,33}$} \ccc{qred!5}{$F_{s,34}$} \ccc{qred!5}{$F_{s,35}$} \ccc{qred!5}{$F_{s,36}$} \ccc{qred!5}{$F_{s,37}$} \ccc{qred!5}{$F_{s,38}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$d_{\mathrm{R}}$} \ccc{qred!5}{$s_{\mathrm{R}}$} \ccc{qred!5}{$b_{\mathrm{R}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{R}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,41}$} \ccc{qred!5}{$F_{s,42}$} \ccc{qred!5}{$F_{s,43}$} \ccc{qred!5}{$F_{s,44}$} \ccc{qred!5}{$F_{s,45}$} \ccc{qred!5}{$F_{s,46}$} \ccc{qred!5}{$F_{s,47}$} \ccc{qred!5}{$F_{s,48}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$d_{\mathrm{G}}$} \ccc{qred!5}{$s_{\mathrm{G}}$} \ccc{qred!5}{$b_{\mathrm{G}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{G}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,51}$} \ccc{qred!5}{$F_{s,52}$} \ccc{qred!5}{$F_{s,53}$} \ccc{qred!5}{$F_{s,54}$} \ccc{qred!5}{$F_{s,55}$} \ccc{qred!5}{$F_{s,56}$} \ccc{qred!5}{$F_{s,57}$} \ccc{qred!5}{$F_{s,58}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$d_{\mathrm{B}}$} \ccc{qred!5}{$s_{\mathrm{B}}$} \ccc{qred!5}{$b_{\mathrm{B}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{B}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,61}$} \ccc{qred!5}{$F_{s,62}$} \ccc{qred!5}{$F_{s,63}$} \ccc{qred!5}{$F_{s,64}$} \ccc{qred!5}{$F_{s,65}$} \ccc{qred!5}{$F_{s,66}$} \ccc{qred!5}{$F_{s,67}$} \ccc{qred!5}{$F_{s,68}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$u_{\mathrm{L}}$} \ccc{qred!5}{$c_{\mathrm{L}}$} \ccc{qred!5}{$t_{\mathrm{L}}$} \ccc{qred!5}{$\bar{u}_{\mathrm{L}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,71}$} \ccc{qred!5}{$F_{s,72}$} \ccc{qred!5}{$F_{s,73}$} \ccc{qred!5}{$F_{s,74}$} \ccc{qred!5}{$F_{s,75}$} \ccc{qred!5}{$F_{s,76}$} \ccc{qred!5}{$F_{s,77}$} \ccc{qred!5}{$F_{s,78}$} \textcolor{black!35}{$0$} \\
\ccc{qred!5}{$d_{\mathrm{L}}$} \ccc{qred!5}{$s_{\mathrm{L}}$} \ccc{qred!5}{$b_{\mathrm{L}}$} \ccc{qred!5}{$\bar{d}_{\mathrm{L}}$} \textcolor{black!35}{$0$} \ccc{qred!5}{$F_{s,81}$} \ccc{qred!5}{$F_{s,82}$} \ccc{qred!5}{$F_{s,83}$} \ccc{qred!5}{$F_{s,84}$} \ccc{qred!5}{$F_{s,85}$} \ccc{qred!5}{$F_{s,86}$} \ccc{qred!5}{$F_{s,87}$} \ccc{qred!5}{$F_{s,88}$} \textcolor{black!35}{$0$} \\
\textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \ccc{qgray!14}{$\Lambda_\star$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \textcolor{black!35}{$0$} \ccc{qorange!14}{$F_{D^-}$} \\
\end{tabular}
```

PHYS:
The register holds $44$ physical items: $6$ Majorana in the
$J^\pm$ slots ($\dim\mathcal{K}^{(J^+)} + \dim\mathcal{K}^{(J^-)} = 3+3$),
$12$ leptons — four EW legs ($\nu, \ell$ and their reversal images) across
three generations, $3\delta_q = \delta_\ell$ ([T.FR.5.3]) — $24$ quarks in
the eight colour slots ($8 \times N_{\mathrm{col}} = 3$, [T.AT.7.1]), one
$\mathrm{D}^-$, one vacuum: $6+1+12+24+1 = 44 = D_6$, and the closure gap
closes: $126 = 82+44$ ([T.AT.1.1]). Above the blocks, $44-26 = 18 =
3E_{\mathrm{int}} = \mathcal{N}w\mathfrak{g}$, and $144 = 24\,
E_{\mathrm{int}}^{\mathrm{cryst}} = 8\times18$ ([T.HD.9.9], [T.HD.14.6]).
