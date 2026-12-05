# I.1 Interlude 1 — Force and Particles

```latex Force
\definecolor{qorange}{RGB}{221,126,48}
\definecolor{qgold}{RGB}{178,136,26}
\definecolor{qgray}{RGB}{108,110,116}
\definecolor{qR}{RGB}{206,66,66}
\definecolor{qG}{RGB}{46,150,86}
\definecolor{qB}{RGB}{52,104,196}
\definecolor{qC}{RGB}{0,152,166}
\definecolor{qM}{RGB}{178,64,158}
\definecolor{qY}{RGB}{198,166,24}
\definecolor{qV}{RGB}{122,84,178}
\arraycolsep=2.2pt
\fboxsep=0.8pt
\setlength{\tabcolsep}{1.55mm}
$\left[\begin{array}{cccccccccccccc}
\renewcommand{\arraystretch}{1.3}
\colorbox{qblue!13}{$G_1$} & \colorbox{qblue!13}{$G_2$} & \colorbox{qblue!13}{$G_4$} & \colorbox{qpurple!13}{$J^+_1$} & \colorbox{qgreen!12}{$e_W$} & \colorbox{qR!20}{$\mathfrak{g}_1$} & \colorbox{qG!20}{$\mathfrak{g}_2$} & \colorbox{qB!20}{$\mathfrak{g}_3$} & \colorbox{qC!16}{$\mathfrak{g}_4$} & \colorbox{qM!16}{$\mathfrak{g}_5$} & \colorbox{qY!18}{$\mathfrak{g}_6$} & \colorbox{qV!16}{$\mathfrak{g}_7$} & \colorbox{qgray!16}{$\mathfrak{g}_8$} & \textcolor{black!35}{0} \\
\colorbox{qblue!13}{$G_3$} & \colorbox{qblue!13}{$Z$} & \colorbox{qblue!13}{$W^+$} & \colorbox{qpurple!13}{$J^+_2$} & \colorbox{qgreen!12}{$e_W$} & \colorbox{qR!20}{$\mathfrak{g}_1$} & \colorbox{qG!20}{$\mathfrak{g}_2$} & \colorbox{qB!20}{$\mathfrak{g}_3$} & \colorbox{qC!16}{$\mathfrak{g}_4$} & \colorbox{qM!16}{$\mathfrak{g}_5$} & \colorbox{qY!18}{$\mathfrak{g}_6$} & \colorbox{qV!16}{$\mathfrak{g}_7$} & \colorbox{qgray!16}{$\mathfrak{g}_8$} & \textcolor{black!35}{0} \\
\colorbox{qblue!13}{$G_5$} & \colorbox{qblue!13}{$W^-$} & \colorbox{qblue!13}{$H$} & \colorbox{qpurple!13}{$J^+_3$} & \colorbox{qgreen!12}{$e_W$} & \colorbox{qR!20}{$\mathfrak{g}_1$} & \colorbox{qG!20}{$\mathfrak{g}_2$} & \colorbox{qB!20}{$\mathfrak{g}_3$} & \colorbox{qC!16}{$\mathfrak{g}_4$} & \colorbox{qM!16}{$\mathfrak{g}_5$} & \colorbox{qY!18}{$\mathfrak{g}_6$} & \colorbox{qV!16}{$\mathfrak{g}_7$} & \colorbox{qgray!16}{$\mathfrak{g}_8$} & \textcolor{black!35}{0} \\
\colorbox{qpurple!13}{$J^-_1$} & \colorbox{qpurple!13}{$J^-_2$} & \colorbox{qpurple!13}{$J^-_3$} & \colorbox{qteal!15}{$D^+$} & \colorbox{qgreen!12}{$e_J$} & \colorbox{qR!20}{$\mathfrak{g}_J$} & \colorbox{qG!20}{$\mathfrak{g}_J$} & \colorbox{qB!20}{$\mathfrak{g}_J$} & \colorbox{qC!16}{$\mathfrak{g}_J$} & \colorbox{qM!16}{$\mathfrak{g}_J$} & \colorbox{qY!18}{$\mathfrak{g}_J$} & \colorbox{qV!16}{$\mathfrak{g}_J$} & \colorbox{qgray!16}{$\mathfrak{g}_J$} & \colorbox{qgray!14}{$\varTheta_\star$} \\
\colorbox{qgreen!12}{$e_W^*$} & \colorbox{qgreen!12}{$e_W^*$} & \colorbox{qgreen!12}{$e_W^*$} & \colorbox{qgreen!12}{$e_J^*$} & \colorbox{qgold!13}{$F_{\mathrm{EM}}$} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_1^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_1^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_1^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,11}$} & \colorbox{qred!5}{$F_{s,12}$} & \colorbox{qred!5}{$F_{s,13}$} & \colorbox{qred!5}{$F_{s,14}$} & \colorbox{qred!5}{$F_{s,15}$} & \colorbox{qred!5}{$F_{s,16}$} & \colorbox{qred!5}{$F_{s,17}$} & \colorbox{qred!5}{$F_{s,18}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_2^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_2^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_2^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,21}$} & \colorbox{qred!5}{$F_{s,22}$} & \colorbox{qred!5}{$F_{s,23}$} & \colorbox{qred!5}{$F_{s,24}$} & \colorbox{qred!5}{$F_{s,25}$} & \colorbox{qred!5}{$F_{s,26}$} & \colorbox{qred!5}{$F_{s,27}$} & \colorbox{qred!5}{$F_{s,28}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_3^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_3^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_3^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,31}$} & \colorbox{qred!5}{$F_{s,32}$} & \colorbox{qred!5}{$F_{s,33}$} & \colorbox{qred!5}{$F_{s,34}$} & \colorbox{qred!5}{$F_{s,35}$} & \colorbox{qred!5}{$F_{s,36}$} & \colorbox{qred!5}{$F_{s,37}$} & \colorbox{qred!5}{$F_{s,38}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_4^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_4^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_4^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,41}$} & \colorbox{qred!5}{$F_{s,42}$} & \colorbox{qred!5}{$F_{s,43}$} & \colorbox{qred!5}{$F_{s,44}$} & \colorbox{qred!5}{$F_{s,45}$} & \colorbox{qred!5}{$F_{s,46}$} & \colorbox{qred!5}{$F_{s,47}$} & \colorbox{qred!5}{$F_{s,48}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_5^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_5^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_5^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,51}$} & \colorbox{qred!5}{$F_{s,52}$} & \colorbox{qred!5}{$F_{s,53}$} & \colorbox{qred!5}{$F_{s,54}$} & \colorbox{qred!5}{$F_{s,55}$} & \colorbox{qred!5}{$F_{s,56}$} & \colorbox{qred!5}{$F_{s,57}$} & \colorbox{qred!5}{$F_{s,58}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_6^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_6^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_6^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,61}$} & \colorbox{qred!5}{$F_{s,62}$} & \colorbox{qred!5}{$F_{s,63}$} & \colorbox{qred!5}{$F_{s,64}$} & \colorbox{qred!5}{$F_{s,65}$} & \colorbox{qred!5}{$F_{s,66}$} & \colorbox{qred!5}{$F_{s,67}$} & \colorbox{qred!5}{$F_{s,68}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_7^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_7^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_7^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,71}$} & \colorbox{qred!5}{$F_{s,72}$} & \colorbox{qred!5}{$F_{s,73}$} & \colorbox{qred!5}{$F_{s,74}$} & \colorbox{qred!5}{$F_{s,75}$} & \colorbox{qred!5}{$F_{s,76}$} & \colorbox{qred!5}{$F_{s,77}$} & \colorbox{qred!5}{$F_{s,78}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$\mathfrak{g}_8^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_8^{*}$} & \colorbox{qC!16}{$\mathfrak{g}_8^{*}$} & \colorbox{qgray!14}{$\mathfrak{g}_J^{*}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,81}$} & \colorbox{qred!5}{$F_{s,82}$} & \colorbox{qred!5}{$F_{s,83}$} & \colorbox{qred!5}{$F_{s,84}$} & \colorbox{qred!5}{$F_{s,85}$} & \colorbox{qred!5}{$F_{s,86}$} & \colorbox{qred!5}{$F_{s,87}$} & \colorbox{qred!5}{$F_{s,88}$} & \textcolor{black!35}{0} \\
\textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \colorbox{qgray!14}{$\varTheta_\star$} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \colorbox{qorange!14}{$F_{D^-}$} \\
\end{array}\right]$
```

\enlargethispage{\baselineskip}

PHYS:
The block form of the full generator, one picture: the four core registers pack the sixteen entries of the $4\times4$ — diagonal $(G_1, Z, H, \mathrm{D}^+)$ plus symmetric $(G_2, G_3, G_4, G_5, W^\pm)$ plus antisymmetric $(J^\pm_{1,2,3})$ — $\operatorname{Str}_{\mathbb{S}}(I_{16}) = 10-6 = 4$ ([T.BT.3.2]). The photon owns one slot: $F_{\mathrm{EM}} = +1$ at $(5,5)$, whose mass read vanishes ($M_A^2 = 0$, [T.HD.16.3], [T.AT.11.1]); the octet owns eight, the vacuum one. The gluon slots are the octet's colour directions: $\mathbf{g}_1..\mathbf{g}_8$, the first three the rgb charge sources, the next three their complements, the last two the diagonal pair. The lattice corner $(4,14) = (14,4)$ carries the ambient field $\varTheta_\star(x) = \Omega(x)^2 \varTheta_\star^{(0)}$ with vacuum value $\varTheta_\star^{(0)} := \varTheta\mathfrak{h}^2$, the dimensionless $\mathrm{D}^+\mathrm{D}^-$ coupling ($v_{\mathrm{D}^-}(\mathrm{D}^+) = \varTheta_\star(x)$, [T.BO.9.5], [T.BO.9.4]) — positive, no universal value: a matter-free locus reads $\varTheta_\star^{(0)}$, and the presence of energy changes the read through $\Omega(x)$. The $\mathrm{D}^+$ aspect is not dynamical ($\mathrm{D}^+ \notin \mathfrak{D}_{\mathrm{yn}}$, [T.BO.0.9]) so the force involution never pins it to $\pm 1$; the magnitude of the vacuum value is calibration data, not a derived unit. $\mathrm{D}^+$ sits on the metric at $(4,4)$, its reads beginning at the electron strip and running inward, inside the universe; the vacuum read is the $\mathrm{J}^+$ prestate, before the metric. The tower read stands at $(14,14)$: $F_{\mathrm{D}^-} = F_\star = -1$ ([T.BO.9.4], [D.BO.9.2]). The corner contributes the $O(\|\mathbf{V}\|^2)$ defect of $\mathbf{F}_{\mathrm{full}} = \mathsf{U}\mathbf{F}\mathsf{U}^\dagger$ — at the unit value $\varTheta_\star = 1$ that defect is $c^2$ on both diagonal slots, so $\mathrm{D}^+$: $+1 \to +2$ and $\mathrm{D}^-$: $-1 \to 0$, the pole; at a generic ambient value the defect carries the off-diagonal term $c(\varTheta_\star - 1)$ as well ([T.BO.9.3]). Row 4 crosses every strong column ($\mathfrak{g}_J$ eight times) and the EM column ($e_J$): the single gateway row; by the layout the vacuum reaches its row only at second order in $\varTheta_\star / \mathbf{g}_J$.

```latex Particles
\setlength{\tabcolsep}{1.55mm}
$\left[\begin{array}{cccccccccccccc}
\renewcommand{\arraystretch}{1.3}
\colorbox{qblue!13}{$G_1$} & \colorbox{qblue!13}{$G_2$} & \colorbox{qblue!13}{$G_4$} & \colorbox{qpurple!13}{$J^+_1$} & \colorbox{qgreen!12}{$\nu_e$} & \colorbox{qR!20}{$u_{\mathrm{R}}$} & \colorbox{qG!20}{$u_{\mathrm{G}}$} & \colorbox{qB!20}{$u_{\mathrm{B}}$} & \colorbox{qC!16}{$d_{\mathrm{R}}$} & \colorbox{qM!16}{$d_{\mathrm{G}}$} & \colorbox{qY!18}{$d_{\mathrm{B}}$} & \colorbox{qV!16}{$u_{\mathrm{L}}$} & \colorbox{qgray!16}{$d_{\mathrm{L}}$} & \textcolor{black!35}{0} \\
\colorbox{qblue!13}{$G_3$} & \colorbox{qblue!13}{$Z$} & \colorbox{qblue!13}{$W^+$} & \colorbox{qpurple!13}{$J^+_2$} & \colorbox{qgreen!12}{$\nu_\mu$} & \colorbox{qR!20}{$c_{\mathrm{R}}$} & \colorbox{qG!20}{$c_{\mathrm{G}}$} & \colorbox{qB!20}{$c_{\mathrm{B}}$} & \colorbox{qC!16}{$s_{\mathrm{R}}$} & \colorbox{qM!16}{$s_{\mathrm{G}}$} & \colorbox{qY!18}{$s_{\mathrm{B}}$} & \colorbox{qV!16}{$c_{\mathrm{L}}$} & \colorbox{qgray!16}{$s_{\mathrm{L}}$} & \textcolor{black!35}{0} \\
\colorbox{qblue!13}{$G_5$} & \colorbox{qblue!13}{$W^-$} & \colorbox{qblue!13}{$H$} & \colorbox{qpurple!13}{$J^+_3$} & \colorbox{qgreen!12}{$\nu_\tau$} & \colorbox{qR!20}{$t_{\mathrm{R}}$} & \colorbox{qG!20}{$t_{\mathrm{G}}$} & \colorbox{qB!20}{$t_{\mathrm{B}}$} & \colorbox{qC!16}{$b_{\mathrm{R}}$} & \colorbox{qM!16}{$b_{\mathrm{G}}$} & \colorbox{qY!18}{$b_{\mathrm{B}}$} & \colorbox{qV!16}{$t_{\mathrm{L}}$} & \colorbox{qgray!16}{$b_{\mathrm{L}}$} & \textcolor{black!35}{0} \\
\colorbox{qpurple!13}{$J^-_1$} & \colorbox{qpurple!13}{$J^-_2$} & \colorbox{qpurple!13}{$J^-_3$} & \colorbox{qteal!15}{$D^+$} & \colorbox{qgreen!12}{$e^-,\mu^-,\tau^-$} & \colorbox{qR!20}{$\bar{u}_{\mathrm{R}}$} & \colorbox{qG!20}{$\bar{u}_{\mathrm{G}}$} & \colorbox{qB!20}{$\bar{u}_{\mathrm{B}}$} & \colorbox{qC!16}{$\bar{d}_{\mathrm{R}}$} & \colorbox{qM!16}{$\bar{d}_{\mathrm{G}}$} & \colorbox{qY!18}{$\bar{d}_{\mathrm{B}}$} & \colorbox{qV!16}{$\bar{u}_{\mathrm{L}}$} & \colorbox{qgray!16}{$\bar{d}_{\mathrm{L}}$} & \colorbox{qgray!14}{$\varTheta_\star$} \\
\colorbox{qgreen!12}{$\bar{\nu}_e$} & \colorbox{qgreen!12}{$\bar{\nu}_\mu$} & \colorbox{qgreen!12}{$\bar{\nu}_\tau$} & \colorbox{qgreen!12}{$e^+,\mu^+,\tau^+$} & \colorbox{qgold!13}{$\gamma$} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$u_{\mathrm{R}}$} & \colorbox{qC!16}{$c_{\mathrm{R}}$} & \colorbox{qC!16}{$t_{\mathrm{R}}$} & \colorbox{qgray!14}{$\bar{u}_{\mathrm{R}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,11}$} & \colorbox{qred!5}{$F_{s,12}$} & \colorbox{qred!5}{$F_{s,13}$} & \colorbox{qred!5}{$F_{s,14}$} & \colorbox{qred!5}{$F_{s,15}$} & \colorbox{qred!5}{$F_{s,16}$} & \colorbox{qred!5}{$F_{s,17}$} & \colorbox{qred!5}{$F_{s,18}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$u_{\mathrm{G}}$} & \colorbox{qC!16}{$c_{\mathrm{G}}$} & \colorbox{qC!16}{$t_{\mathrm{G}}$} & \colorbox{qgray!14}{$\bar{u}_{\mathrm{G}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,21}$} & \colorbox{qred!5}{$F_{s,22}$} & \colorbox{qred!5}{$F_{s,23}$} & \colorbox{qred!5}{$F_{s,24}$} & \colorbox{qred!5}{$F_{s,25}$} & \colorbox{qred!5}{$F_{s,26}$} & \colorbox{qred!5}{$F_{s,27}$} & \colorbox{qred!5}{$F_{s,28}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$u_{\mathrm{B}}$} & \colorbox{qC!16}{$c_{\mathrm{B}}$} & \colorbox{qC!16}{$t_{\mathrm{B}}$} & \colorbox{qgray!14}{$\bar{u}_{\mathrm{B}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,31}$} & \colorbox{qred!5}{$F_{s,32}$} & \colorbox{qred!5}{$F_{s,33}$} & \colorbox{qred!5}{$F_{s,34}$} & \colorbox{qred!5}{$F_{s,35}$} & \colorbox{qred!5}{$F_{s,36}$} & \colorbox{qred!5}{$F_{s,37}$} & \colorbox{qred!5}{$F_{s,38}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$d_{\mathrm{R}}$} & \colorbox{qC!16}{$s_{\mathrm{R}}$} & \colorbox{qC!16}{$b_{\mathrm{R}}$} & \colorbox{qgray!14}{$\bar{d}_{\mathrm{R}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,41}$} & \colorbox{qred!5}{$F_{s,42}$} & \colorbox{qred!5}{$F_{s,43}$} & \colorbox{qred!5}{$F_{s,44}$} & \colorbox{qred!5}{$F_{s,45}$} & \colorbox{qred!5}{$F_{s,46}$} & \colorbox{qred!5}{$F_{s,47}$} & \colorbox{qred!5}{$F_{s,48}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$d_{\mathrm{G}}$} & \colorbox{qC!16}{$s_{\mathrm{G}}$} & \colorbox{qC!16}{$b_{\mathrm{G}}$} & \colorbox{qgray!14}{$\bar{d}_{\mathrm{G}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,51}$} & \colorbox{qred!5}{$F_{s,52}$} & \colorbox{qred!5}{$F_{s,53}$} & \colorbox{qred!5}{$F_{s,54}$} & \colorbox{qred!5}{$F_{s,55}$} & \colorbox{qred!5}{$F_{s,56}$} & \colorbox{qred!5}{$F_{s,57}$} & \colorbox{qred!5}{$F_{s,58}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$d_{\mathrm{B}}$} & \colorbox{qC!16}{$s_{\mathrm{B}}$} & \colorbox{qC!16}{$b_{\mathrm{B}}$} & \colorbox{qgray!14}{$\bar{d}_{\mathrm{B}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,61}$} & \colorbox{qred!5}{$F_{s,62}$} & \colorbox{qred!5}{$F_{s,63}$} & \colorbox{qred!5}{$F_{s,64}$} & \colorbox{qred!5}{$F_{s,65}$} & \colorbox{qred!5}{$F_{s,66}$} & \colorbox{qred!5}{$F_{s,67}$} & \colorbox{qred!5}{$F_{s,68}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$u_{\mathrm{L}}$} & \colorbox{qC!16}{$c_{\mathrm{L}}$} & \colorbox{qC!16}{$t_{\mathrm{L}}$} & \colorbox{qgray!14}{$\bar{u}_{\mathrm{L}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,71}$} & \colorbox{qred!5}{$F_{s,72}$} & \colorbox{qred!5}{$F_{s,73}$} & \colorbox{qred!5}{$F_{s,74}$} & \colorbox{qred!5}{$F_{s,75}$} & \colorbox{qred!5}{$F_{s,76}$} & \colorbox{qred!5}{$F_{s,77}$} & \colorbox{qred!5}{$F_{s,78}$} & \textcolor{black!35}{0} \\
\colorbox{qC!16}{$d_{\mathrm{L}}$} & \colorbox{qC!16}{$s_{\mathrm{L}}$} & \colorbox{qC!16}{$b_{\mathrm{L}}$} & \colorbox{qgray!14}{$\bar{d}_{\mathrm{L}}$} & \textcolor{black!35}{0} & \colorbox{qred!5}{$F_{s,81}$} & \colorbox{qred!5}{$F_{s,82}$} & \colorbox{qred!5}{$F_{s,83}$} & \colorbox{qred!5}{$F_{s,84}$} & \colorbox{qred!5}{$F_{s,85}$} & \colorbox{qred!5}{$F_{s,86}$} & \colorbox{qred!5}{$F_{s,87}$} & \colorbox{qred!5}{$F_{s,88}$} & \textcolor{black!35}{0} \\
\textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \colorbox{qgray!14}{$\varTheta_\star$} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \textcolor{black!35}{0} & \colorbox{qorange!14}{$F_{D^-}$} \\
\end{array}\right]$
```

PHYS:
The register holds $44$ physical items: $6$ Majorana in the $J^\pm$ slots ($\dim\mathcal{K}^{(J^+)} + \dim\mathcal{K}^{(J^-)} = 3+3$), $12$ leptons — four EW legs ($\nu, \ell$ and their reversal images) across three generations, $3\delta_q = \delta_\ell$ ([T.FR.5.3]) — $24$ quarks in the eight colour slots ($N_{\mathrm{col}} = 3$ generations each, [T.AT.7.1]), one $\mathrm{D}^-$, one vacuum — $6+1+12+24+1 = 44 = D_6$ — and the closure gap closes: $126 = 82+44$ ([T.AT.1.1]); $44-26 = 18 = 3E_{\mathrm{int}} = \mathcal{N}w\mathsf{g}$ and $144 = 24E_{\mathrm{int}}^{\mathrm{cryst}} = 8\times18$ ([T.HD.9.9], [T.HD.14.6]). The quark legs carry colour: the $\mathrm{R}/\mathrm{G}/\mathrm{B}$ slots are the three rgb charges and the conjugate register below carries the complements.

```latex The Matter Register
\definecolor{qorange}{RGB}{221,126,48}
\definecolor{qgold}{RGB}{178,136,26}
\definecolor{qgray}{RGB}{108,110,116}
\definecolor{qR}{RGB}{206,66,66}
\definecolor{qG}{RGB}{46,150,86}
\definecolor{qB}{RGB}{52,104,196}
\definecolor{qC}{RGB}{0,152,166}
\definecolor{qM}{RGB}{178,64,158}
\definecolor{qY}{RGB}{198,166,24}
\definecolor{qV}{RGB}{122,84,178}
\arraycolsep=2.2pt
\fboxsep=0.8pt

\renewcommand{\arraystretch}{1.16}
\begin{tabular}{@{}lcccccl@{}}
\hline
\textbf{leg} & $T_3$ & $Q$ & \textbf{hand} & \textbf{kind} & \textbf{colour} \\
\hline
\multicolumn{7}{l}{\emph{lepton doublet legs}} \\
$\nu_{e\mathrm{L}}$ & $-\tfrac12$ & $0$ & L & particle & - \\
$\ell_{e\mathrm{L}}$ & $+\tfrac12$ & $+1$ & L & particle & - \\
$\bar{\nu}_{e\mathrm{R}}$ & $+\tfrac12$ & $0$ & R & antiparticle & - \\
$\bar{\ell}_{e\mathrm{R}}$ & $-\tfrac12$ & $-1$ & R & antiparticle & - \\
$\nu_{\mu\mathrm{L}}$ & $-\tfrac12$ & $0$ & L & particle & - \\
$\ell_{\mu\mathrm{L}}$ & $+\tfrac12$ & $+1$ & L & particle & - \\
$\bar{\nu}_{\mu\mathrm{R}}$ & $+\tfrac12$ & $0$ & R & antiparticle & - \\
$\bar{\ell}_{\mu\mathrm{R}}$ & $-\tfrac12$ & $-1$ & R & antiparticle & - \\
$\nu_{\tau\mathrm{L}}$ & $-\tfrac12$ & $0$ & L & particle & - \\
$\ell_{\tau\mathrm{L}}$ & $+\tfrac12$ & $+1$ & L & particle & - \\
$\bar{\nu}_{\tau\mathrm{R}}$ & $+\tfrac12$ & $0$ & R & antiparticle & - \\
$\bar{\ell}_{\tau\mathrm{R}}$ & $-\tfrac12$ & $-1$ & R & antiparticle & - \\
\hline
\multicolumn{7}{l}{\emph{quark colour legs}} \\
$u^{(r)}$ & $-$ & $-$ & - & particle & $(r)$ \\
$u^{(g)}$ & $-$ & $-$ & - & particle & $(g)$ \\
$u^{(b)}$ & $-$ & $-$ & - & particle & $(b)$ \\
$d^{(r)}$ & $-$ & $-$ & - & particle & $(r)$ \\
$d^{(g)}$ & $-$ & $-$ & - & particle & $(g)$ \\
$d^{(b)}$ & $-$ & $-$ & - & particle & $(b)$ \\
$u_{\mathrm{L}}$ & $-$ & $-$ & L & particle & - \\
$d_{\mathrm{L}}$ & $-$ & $-$ & L & particle & - \\
$c^{(r)}$ & $-$ & $-$ & - & particle & $(r)$ \\
$c^{(g)}$ & $-$ & $-$ & - & particle & $(g)$ \\
$c^{(b)}$ & $-$ & $-$ & - & particle & $(b)$ \\
$s^{(r)}$ & $-$ & $-$ & - & particle & $(r)$ \\
$s^{(g)}$ & $-$ & $-$ & - & particle & $(g)$ \\
$s^{(b)}$ & $-$ & $-$ & - & particle & $(b)$ \\
$c_{\mathrm{L}}$ & $-$ & $-$ & L & particle & - \\
$s_{\mathrm{L}}$ & $-$ & $-$ & L & particle & - \\
$t^{(r)}$ & $-$ & $-$ & - & particle & $(r)$ \\
$t^{(g)}$ & $-$ & $-$ & - & particle & $(g)$ \\
$t^{(b)}$ & $-$ & $-$ & - & particle & $(b)$ \\
$b^{(r)}$ & $-$ & $-$ & - & particle & $(r)$ \\
$b^{(g)}$ & $-$ & $-$ & - & particle & $(g)$ \\
$b^{(b)}$ & $-$ & $-$ & - & particle & $(b)$ \\
$t_{\mathrm{L}}$ & $-$ & $-$ & L & particle & - \\
$b_{\mathrm{L}}$ & $-$ & $-$ & L & particle & - \\
\hline
\multicolumn{7}{l}{\emph{non-fermion items}} \\
$J^+_1$ & $-$ & $-$ & - & sector & - \\
$J^-_1$ & $-$ & $-$ & - & sector & - \\
$J^+_2$ & $-$ & $-$ & - & sector & - \\
$J^-_2$ & $-$ & $-$ & - & sector & - \\
$J^+_3$ & $-$ & $-$ & - & sector & - \\
$J^-_3$ & $-$ & $-$ & - & sector & - \\
$\mathrm{D}^-$ & $-$ & $-$ & - & sector & - \\
$\varTheta_\star$ & $-$ & $-$ & - & vacuum & - \\
\hline
\end{tabular}
```

PHYS:
Each fermion leg owns one row — no sharing. The doublet legs carry $(T_3, Q)$ assigned by the register: $Q = W_3 + Y_c$ with $Y_c = \tfrac12\sigma_0$ forces $(T_3, Q) = (-\tfrac12, 0)$ for $\nu_L$, $(+\tfrac12, +1)$ for $\ell_L$ ([T.BO.3.3], [D.FR.7.3]), and reversal flips both: $(+\tfrac12, 0)$ for $\bar\nu_R$, $(-\tfrac12, -1)$ for $\bar\ell_R$ ($\omega$ exchanges hands and charges, [T.FR.6.1], [T.BO.2.3]; the neutral right-hand leg exists exactly once, as the antiparticle, [T.HD.9.6]). The quark colour legs carry colour and handedness only — the corpus assigns no per-leg $T_3$ or $Q$ to a colour leg ($\{ \pm\tfrac13, \pm\tfrac23 \} \cap \mathrm{im}\,Q_k = \emptyset$, [T.FR.7.2]); the composites inherit them: $\Sigma_n$: $(-\tfrac12, 0)$, $\Sigma_p$: $(+\tfrac12, +1)$, the meson double reads the isovector $T_3 = Q_2$ at $Y = 0$ ([D.FR.7.3], [T.FR.7.6]). Charge itself is the endpoint rule $q_{\mathrm{EM}}(c) = \tfrac12(\sigma_s - \sigma_t) \in \{-1, 0, +1\}$ ([D.QB.1.4]). $J^\pm$, $\mathrm{D}^-$ and $\varTheta_\star$ are not legs — no doublet attributes; $44 = 12 + 24 + 8 = D_6$ items close the census.
