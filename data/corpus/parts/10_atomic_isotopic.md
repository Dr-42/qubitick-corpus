D.AT.0.1 [G_\varepsilon,M,m_\ell,m_r,m_r^{(A,Z)}]
Type: G_\varepsilon : \tau_+ \to \tau_+ \wedge M : \tau_+ \times \tau \to \mathbb{R}_{>0} \wedge m_\ell, m_r, m_r^{(A,Z)}, m_r^{(A)} \in \mathbb{R}_{>0}
Sema: G_\varepsilon(A) := \frac{(3A)!}{A!\, 6^A} \wedge \Delta m_{\mathrm{EM}} := \frac{6 c \varepsilon_{\mathrm{EM}}\ln 2}{\mathfrak{h}_0} \wedge M(A, Z) := \frac{6A\ln 2}{\mathfrak{h}_0} + Z\Delta m_{\mathrm{EM}} \wedge m_\ell := \frac{2\ln 2}{\mathfrak{h}_0} \wedge m_r := \frac{m_p m_\ell}{m_p + m_\ell} \wedge m_r^{(A,Z)} := \frac{M(A, Z)\, m_\ell}{M(A, Z) + m_\ell} \wedge m_r^{(A)} := m_r^{(A, 0)}

T.AT.0.1 [G_\varepsilon,M,m_r]
Stmt: \Bigl( \bigl(G_\varepsilon(A)\bigr)_{A=1}^{4} = (1, 10, 280, 15400) \wedge \forall A \in \tau_+, \forall Z \in \{0,\dots,A\} : \varepsilon(\Sigma_A) = (-1)^A \wedge \Theta_{\mathrm{int}}(\Sigma_A) \in 4\mathbb{Z} \wedge M(A, Z+1) - M(A, Z) = \Delta m_{\mathrm{EM}} > 0 \wedge r_s(\Sigma_A) = 3A\mathfrak{h}_0 \Bigr) \wedge \Bigl( m_r = \frac{6\ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}})} = \frac{m_p}{4 + 3c\varepsilon_{\mathrm{EM}}} \in \Bigl(0, \tfrac{1}{4} m_p\Bigr] \wedge \frac{m_\ell}{m_p} = \frac{1}{3(1 + c\varepsilon_{\mathrm{EM}})} \wedge \frac{m_r}{m_p + m_\ell} = \frac{3(1 + c\varepsilon_{\mathrm{EM}})}{(4 + 3c\varepsilon_{\mathrm{EM}})^2} \wedge m_r^{(A)} = \frac{6A\ln 2}{\mathfrak{h}_0(3A + 1)} \Bigr)
Proof:
\[\begin{aligned}
\frac{(3A)!}{A!\, 6^A}\Big|_{A=1}^{4} = \Bigl(\frac{6}{6}, \frac{720}{72}, \frac{362880}{1296}, \frac{479001600}{31104}\Bigr) &= (1, 10, 280, 15400) && [\text{D.AT.0.1}, \text{T.BO.1.4}, \text{CM}] \\
\forall a \in \{1,\dots,A\} : \varepsilon_B = -1 \wedge \Theta_{\mathrm{int}}(B) \in 4\mathbb{Z} &\implies \varepsilon(\Sigma_A) = (-1)^A \wedge \Theta_{\mathrm{int}}(\Sigma_A) \in 4\mathbb{Z} && [\text{T.HD.0.1}, \text{T.HD.13.2}] \\
m_p = \frac{6\ln 2}{\mathfrak{h}_0}(1 + c\varepsilon_{\mathrm{EM}}) \wedge m_\ell = \frac{2\ln 2}{\mathfrak{h}_0} &\implies m_r = \frac{6\ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}})} = \frac{m_p}{4 + 3c\varepsilon_{\mathrm{EM}}} && [\text{D.AT.0.1}, \text{T.HD.5.2}, \text{AL}] \\
m_p + m_\ell = \frac{2\ln 2}{\mathfrak{h}_0}(4 + 3c\varepsilon_{\mathrm{EM}}) &\implies \frac{m_r}{m_p + m_\ell} = \frac{3(1 + c\varepsilon_{\mathrm{EM}})}{(4 + 3c\varepsilon_{\mathrm{EM}})^2} \wedge m_r^{(A)} = \frac{6A\ln 2}{\mathfrak{h}_0(3A + 1)} && [\text{D.AT.0.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]
D.AT.1.1 [E_n,\Delta E_{n\to m},a_{\mathrm{B}},\mathrm{cap},\mathrm{Cum}]
Type: E_n : \tau_+ \to \mathbb{R}_{<0} \wedge \Delta E_{n\to m}, a_{\mathrm{B}} \in \mathbb{R}_{>0} \wedge \mathrm{cap}, \mathrm{Cum} : \tau_+ \to \tau_+
Sema: E_n(Z; \mu) := -\frac{Z^2 \varepsilon_{\mathrm{EM}}^2 \mu}{2 n^2} \wedge E_n := E_n(1; m_r) \wedge \Delta E_{n\to m} := E_n - E_m \wedge a_{\mathrm{B}} := \frac{1}{\varepsilon_{\mathrm{EM}} m_r} \wedge \mathrm{cap}(n) := 2 n^2 \wedge \mathrm{Cum}(n) := \sum_{j=1}^{n} \mathrm{cap}(j)

T.AT.1.1 [E_n,\Delta E_{n\to m},a_{\mathrm{B}},\mathrm{cap},\mathrm{Cum}]
Stmt: \Bigl( E_1 = -\frac{3 e^4 \ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{16\pi^2\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}})} \wedge \frac{E_n}{E_1} = \frac{1}{n^2} \wedge \forall n > m \ge 1 : \Delta E_{n\to m} = \frac{\varepsilon_{\mathrm{EM}}^2 m_r}{2}\Bigl(\frac{1}{m^2} - \frac{1}{n^2}\Bigr) > 0 \wedge \frac{\Delta E_{3\to 2}}{\Delta E_{2\to 1}} = \frac{5}{27} \Bigr) \wedge \Bigl( \frac{a_{\mathrm{B}}}{\mathfrak{h}_0} = \frac{4\pi(4 + 3c\varepsilon_{\mathrm{EM}})}{6 e^2 \ln 2\,(1 + c\varepsilon_{\mathrm{EM}})} \wedge \frac{a_{\mathrm{B}}}{\Delta x_{\mathrm{B}}^{(\ell)}} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3\varepsilon_{\mathrm{EM}}(1 + c\varepsilon_{\mathrm{EM}})} \wedge [a_{\mathrm{B}}] = -\tfrac{1}{2} \Bigr) \wedge \Bigl( \sum_{\ell=0}^{n-1}(2\ell + 1) = n^2 \wedge \dim\wedge^2(\mathbb{C}^1) = 0 \wedge \mathrm{Cum}(n) = \frac{n(n + 1)(2n + 1)}{3} \wedge \bigl(\mathrm{Cum}(n)\bigr)_{n=1}^{6} = (2, 10, 28, 60, 110, 182) \Bigr) \wedge \Bigl( Q\bigl(\mathrm{atom}(A, Z)\bigr) = Z - Z = 0 \wedge \varepsilon\bigl(\mathrm{atom}(A, Z)\bigr) = (-1)^{A + Z} \Bigr)
Proof:
\[\begin{aligned}
\varepsilon_{\mathrm{EM}} = \frac{e^2}{4\pi} \wedge E_1 = -\frac{\varepsilon_{\mathrm{EM}}^2 m_r}{2} &\implies E_1 = -\frac{3 e^4 \ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{16\pi^2\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}})} \wedge \frac{\Delta E_{3\to 2}}{\Delta E_{2\to 1}} = \frac{5/36}{3/4} = \frac{5}{27} && [\text{D.AT.1.1}, \text{T.AT.0.1}, \text{AL}] \\
\Delta x_{\mathrm{B}}^{(\ell)} = \frac{\mathfrak{h}_0}{2\ln 2} \wedge a_{\mathrm{B}} = \frac{1}{\varepsilon_{\mathrm{EM}} m_r} &\implies \frac{a_{\mathrm{B}}}{\Delta x_{\mathrm{B}}^{(\ell)}} = \frac{2\ln 2}{\mathfrak{h}_0\varepsilon_{\mathrm{EM}} m_r} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3\varepsilon_{\mathrm{EM}}(1 + c\varepsilon_{\mathrm{EM}})} && [\text{D.HD.2.1}, \text{T.AT.0.1}, \text{AL}] \\
\sum_{\ell=0}^{n-1}(2\ell + 1) = n^2 \wedge \sum_{j=1}^{n} 2 j^2 &= \frac{n(n + 1)(2n + 1)}{3} \implies \bigl(\mathrm{Cum}(n)\bigr)_{n=1}^{6} = (2, 10, 28, 60, 110, 182) && [\text{D.AT.1.1}, \text{CM}] \\
\varepsilon(\Sigma_A) = (-1)^A \wedge \varepsilon_\ell = -1 &\implies \varepsilon\bigl(\mathrm{atom}(A, Z)\bigr) = (-1)^A (-1)^Z = (-1)^{A + Z} && [\text{T.HD.13.1}, \text{T.AT.0.1}] \quad \blacksquare
\end{aligned}\]
D.AT.2.1 [\kappa_{\mathrm{B}},\mathfrak{M}_n,\Delta_n]
Type: \kappa_{\mathrm{B}}, \mathfrak{M}_n, \Delta_n \in \mathbb{R}
Sema: \kappa_{\mathrm{B}} := \varepsilon_{\mathrm{EM}}^2 m_r \wedge \mathfrak{M}_n(A, Z) := M(A, Z) + m_\ell + E_n\bigl(Z; m_r^{(A,Z)}\bigr) \wedge \Delta_n := E_{n+1} - E_n

T.AT.2.1 [E_1,\Delta x_{n\ell},\Delta p_n,\Delta_n]
Stmt: \Bigl( \frac{|E_1|}{m_p + m_\ell} = \frac{3\varepsilon_{\mathrm{EM}}^2(1 + c\varepsilon_{\mathrm{EM}})}{2(4 + 3c\varepsilon_{\mathrm{EM}})^2} \le \frac{3}{32}\varepsilon_{\mathrm{EM}}^2 \wedge \frac{|E_1(1; m_r^{(A)})|}{M(A, 0) + m_\ell} = \frac{3A}{(3A + 1)^2}\frac{\varepsilon_{\mathrm{EM}}^2}{2} \Bigr) \wedge \Bigl( (\Delta x_{n\ell})^2 := \frac{a_{\mathrm{B}}^2 n^2\bigl(5n^2 + 1 - 3\ell(\ell + 1)\bigr)}{6} \wedge (\Delta p_n)^2 := 2 m_r |E_n| \implies \forall \ell \in \{0,\dots,n-1\} : 1 \le \frac{(n + 1)(2n + 1)}{6} \le (\Delta x_{n\ell}\Delta p_n)^2 = \frac{5n^2 + 1 - 3\ell(\ell + 1)}{6} \le \frac{5n^2 + 1}{6} \Bigr) \wedge \Bigl( \tau_n \ge 3 \implies \Bigl(\Bigl[\frac{1}{2\tau_n}, |E_n|\Bigr] \neq \emptyset \iff \tau_n \ge \frac{n^2}{\kappa_{\mathrm{B}}}\Bigr) \wedge \Bigl(|E_n| \ge \frac{1}{6} \iff \kappa_{\mathrm{B}} \ge \frac{n^2}{3}\Bigr) \wedge \Delta_n = \frac{\kappa_{\mathrm{B}}(2n + 1)}{2 n^2(n + 1)^2} \wedge \Bigl(\Delta_n \ge \frac{1}{6} \iff \kappa_{\mathrm{B}} \ge \frac{n^2(n + 1)^2}{3(2n + 1)}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
f(x) := \frac{3(1 + x)}{2(4 + 3x)^2} \implies f'(x) = \frac{-3(2 + 3x)}{2(4 + 3x)^3} < 0\ (x \ge 0) &\implies \frac{|E_1|}{m_p + m_\ell} \le f(0)\,\varepsilon_{\mathrm{EM}}^2 = \frac{3}{32}\varepsilon_{\mathrm{EM}}^2 && [\text{T.AT.0.1}, \text{AN}] \\
2 m_r |E_n| = \frac{\varepsilon_{\mathrm{EM}}^2 m_r^2}{n^2} = \frac{1}{a_{\mathrm{B}}^2 n^2} &\implies (\Delta x_{n\ell}\Delta p_n)^2 = \frac{5n^2 + 1 - 3\ell(\ell + 1)}{6} && [\text{D.AT.1.1}, \text{AL}] \\
0 \le \ell \le n - 1 \implies 0 \le \ell(\ell + 1) \le n(n - 1) &\implies 2n^2 + 3n + 1 \le 5n^2 + 1 - 3\ell(\ell + 1) \le 5n^2 + 1 && [\text{AL}] \\
\frac{1}{2\tau_n} \le \frac{\kappa_{\mathrm{B}}}{2n^2} \iff \tau_n \ge \frac{n^2}{\kappa_{\mathrm{B}}} &\wedge \frac{\kappa_{\mathrm{B}}(2n + 1)}{2n^2(n + 1)^2} \ge \frac{1}{6} \iff \kappa_{\mathrm{B}} \ge \frac{n^2(n + 1)^2}{3(2n + 1)} && [\text{D.AT.2.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]
D.AT.3.1 [\mathfrak{m}_{[2]},\mathcal{E}_A,\mathcal{F}_A,\eta_A,G_A,b_A,\xi]
Type: \mathfrak{m}_{[2]}, b_A^{\mathrm{ens}}, b_A^{\mathrm{col}}, b_A, \xi \in \mathbb{R}_{\ge 0} \wedge \mathcal{E}_A, \mathcal{F}_A, \eta_A, G_A \in \tau
Sema: \mathfrak{m}_{[2]} := \frac{2\ln 2}{\mathfrak{h}_0} \wedge \mathcal{E}_A := \binom{A}{2} \wedge \mathcal{F}_A := \binom{A}{3} \wedge \eta_A := A - \mathcal{E}_A + \mathcal{F}_A \wedge G_A := \mathcal{E}_A + 3\mathcal{F}_A \wedge b_A^{\mathrm{ens}} := A\mathcal{B}_{\mathrm{ens}}^{(3)} - \mathcal{B}_{\mathrm{ens}}^{(3A)} \wedge b_A^{\mathrm{col}} := \varepsilon_{\mathrm{col}} G_A \mathfrak{m}_{[2]} \wedge b_A := b_A^{\mathrm{ens}} + b_A^{\mathrm{col}} \wedge \xi := \frac{m_\ell^{\mathrm{pole}}}{m_\ell} \wedge f_A(\xi) := \frac{\xi(3A + 1)}{3A + \xi}

T.AT.3.1 [\mathfrak{m}_{[2]},G_A,b_A,\xi]
Stmt: \Bigl( \frac{M(A, 0)}{\mathfrak{m}_{[2]}} = 3A \wedge 2\Delta x_{\mathrm{B}}^{\mathrm{N}} = \frac{\mathfrak{h}_0}{3\ln 2} < \mathfrak{h}_0 \wedge \bigl(\mathcal{E}_A, \mathcal{F}_A, \eta_A, G_A\bigr)_{A=2}^{4} = \bigl((1,0,1,1), (3,1,1,6), (6,4,2,18)\bigr) \Bigr) \wedge \Bigl( \forall A \in \{2,3,4\}, \forall u \in [0, 1) : b_A^{\mathrm{ens}} = 6A\Bigl(\frac{1}{D_3(u)} - \frac{1}{D_{3A}(u)}\Bigr)\frac{\ln 2}{\mathfrak{h}_0} \ge 0 \wedge \bigl(b_A^{\mathrm{ens}} = 0 \iff u = 0\bigr) \wedge \frac{b_3^{\mathrm{col}}}{b_2^{\mathrm{col}}} = 6 \wedge \frac{b_4^{\mathrm{col}}}{b_2^{\mathrm{col}}} = 18 \wedge \frac{b_A^{\mathrm{col}}}{\mathcal{E}_A} = \varepsilon_{\mathrm{col}}(A - 1)\mathfrak{m}_{[2]} \Bigr) \wedge \Bigl( \Bigl(\frac{m_{\mathrm{pole}}}{m_{\mathrm{hid}}}\Bigr)^2 = \rho_{\mathrm{B}}\frac{\lambda}{E_{\mathrm{int}}^2} \wedge \xi^2 = \frac{\rho_{\mathrm{B}}\lambda_\ell}{4} \wedge m_r^{(A,\times)} := \frac{M(A, 0)\,(\xi m_\ell)}{M(A, 0) + \xi m_\ell} = m_r^{(A)}\, f_A(\xi) \wedge f_A(1) = 1 \wedge \forall \xi > 0 : f_A'(\xi) = \frac{3A(3A + 1)}{(3A + \xi)^2} > 0 \Bigr)
Proof:
\[\begin{aligned}
\ln 2 > \tfrac{1}{2} > \tfrac{1}{3} \implies 2\Delta x_{\mathrm{B}}^{\mathrm{N}} = \frac{\mathfrak{h}_0}{3\ln 2} < \mathfrak{h}_0 &\wedge \frac{G_A}{\mathcal{E}_A} = 1 + \frac{3\binom{A}{3}}{\binom{A}{2}} = 1 + (A - 2) = A - 1 && [\text{D.AT.3.1}, \text{T.BT.1.1}, \text{CM}] \\
A\Bigl(\frac{6}{D_3} - 6\Bigr) - \Bigl(\frac{6A}{D_{3A}} - 6A\Bigr) = 6A\Bigl(\frac{1}{D_3} - \frac{1}{D_{3A}}\Bigr) &\wedge \bigl(u \in (0, 1) \implies D_{3A}(u) > D_3(u) > 0\bigr) && [\text{D.AT.3.1}, \text{T.HD.15.1}, \text{AL}] \\
\frac{\hat{\mu}'^2\lambda}{(E_{\mathrm{int}}\ln 2/\mathfrak{h}_0)^2} = \rho_{\mathrm{B}}\frac{\lambda}{E_{\mathrm{int}}^2} &\wedge M(A, 0) = 3A m_\ell \implies \frac{3A\xi m_\ell}{3A + \xi} = \frac{3A m_\ell}{3A + 1}\cdot\frac{\xi(3A + 1)}{3A + \xi} && [\text{D.AT.3.1}, \text{T.HD.7.3}, \text{AL}] \quad \blacksquare
\end{aligned}\]
D.AT.4.1 [\mathfrak{d}_n,\eta]
Type: \mathfrak{d}_n, \eta \in \mathbb{R}_{\ge 0}
Sema: \mathfrak{d}_n := \frac{1}{6} - \frac{1}{2\tau_n} \wedge \eta := c\varepsilon_{\mathrm{EM}}

T.AT.4.1 [\mathfrak{d}_n,\kappa_{\mathrm{B}},m_\ell]
Stmt: \Bigl( \log_2 C_{\mathfrak q} = \log_2 16 = 4 \wedge \tau_n \ge 3 \implies \mathfrak{d}_n \ge 0 \wedge \mathfrak{d}_{n_i} - \mathfrak{d}_{n_f} = \frac{1}{2\tau_{n_f}} - \frac{1}{2\tau_{n_i}} \wedge \frac{|E_1|}{m_\ell} = \frac{3\varepsilon_{\mathrm{EM}}^2(1 + c\varepsilon_{\mathrm{EM}})}{2(4 + 3c\varepsilon_{\mathrm{EM}})} \Bigr) \wedge \Bigl( \forall n_i > n_f \ge 1 : \mathfrak{M}_{n_i}(1, 1) = \mathfrak{M}_{n_f}(1, 1) + \Delta E_{n_i\to n_f} \wedge \frac{\Delta E_{n_i\to n_f}}{n_f^{-2} - n_i^{-2}} = \frac{\kappa_{\mathrm{B}}}{2} \wedge \kappa_{\mathrm{B}} = 2\Delta E_{n_i\to n_f}\frac{n_i^2 n_f^2}{n_i^2 - n_f^2} \Bigr) \wedge \Bigl( m_\ell = \frac{3A + 1}{3A}\, m_r^{(A)} \wedge \frac{m_\ell}{m_r} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3(1 + c\varepsilon_{\mathrm{EM}})} \wedge \Bigl( \kappa_{\mathrm{B}} = \varepsilon_{\mathrm{EM}}^2 m_r \iff 6 c\ln 2\,\varepsilon_{\mathrm{EM}}^3 + 6\ln 2\,\varepsilon_{\mathrm{EM}}^2 - 3 c \kappa_{\mathrm{B}}\mathfrak{h}_0\,\varepsilon_{\mathrm{EM}} - 4\kappa_{\mathrm{B}}\mathfrak{h}_0 = 0 \Bigr) \wedge \Bigl( c = 0 \implies \varepsilon_{\mathrm{EM}}^2 = \frac{\kappa_{\mathrm{B}}\mathfrak{h}_0(3A + 1)}{6A\ln 2} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{|E_1|}{m_\ell} = \frac{\varepsilon_{\mathrm{EM}}^2 m_r}{2 m_\ell} = \frac{\varepsilon_{\mathrm{EM}}^2}{2}\cdot\frac{3(1 + c\varepsilon_{\mathrm{EM}})}{4 + 3c\varepsilon_{\mathrm{EM}}} &\wedge \mathfrak{M}_{n_i}(1,1) - \mathfrak{M}_{n_f}(1,1) = E_{n_i} - E_{n_f} = \Delta E_{n_i\to n_f} && [\text{D.AT.2.1}, \text{T.AT.0.1}, \text{AL}] \\
\Delta E_{n_i\to n_f} = \frac{\kappa_{\mathrm{B}}}{2}\frac{n_i^2 - n_f^2}{n_i^2 n_f^2} &\implies \kappa_{\mathrm{B}} = 2\Delta E_{n_i\to n_f}\frac{n_i^2 n_f^2}{n_i^2 - n_f^2} && [\text{D.AT.1.1}, \text{D.AT.2.1}, \text{AL}] \\
\frac{m_\ell}{m_r} = \frac{2\ln 2/\mathfrak{h}_0}{6\ln 2(1 + c\varepsilon_{\mathrm{EM}})/(\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}}))} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3(1 + c\varepsilon_{\mathrm{EM}})} &\wedge \varepsilon_{\mathrm{EM}}^2\frac{6\ln 2(1 + c\varepsilon_{\mathrm{EM}})}{\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}})} = \kappa_{\mathrm{B}} \iff 6c\ln 2\,\varepsilon_{\mathrm{EM}}^3 + 6\ln 2\,\varepsilon_{\mathrm{EM}}^2 - 3c\kappa_{\mathrm{B}}\mathfrak{h}_0\,\varepsilon_{\mathrm{EM}} - 4\kappa_{\mathrm{B}}\mathfrak{h}_0 = 0 && [\text{T.AT.0.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.4.2 [\eta,M,m_r^{(A,Z)}]
Stmt: \Bigl( \frac{M(A, Z)}{m_n} = A + Z\eta \wedge \frac{M(A, Z) + Z m_\ell}{m_n} = A + Z\eta + \frac{Z}{3} \wedge \frac{m_r^{(A,Z)}}{m_n} = \frac{A + Z\eta}{3A + 3Z\eta + 1} \wedge \frac{\mathfrak{M}_n(A, Z)}{m_n} = A + Z\eta + \frac{1}{3} - \frac{Z^2 \varepsilon_{\mathrm{EM}}^2}{2n^2}\cdot\frac{A + Z\eta}{3A + 3Z\eta + 1} \Bigr) \wedge \Bigl( \forall m_{\mathrm{nuc}}, m_p', m_n' \in \mathbb{R}_{>0} : \bigl( \eta_{\mathrm{meas}} := \frac{m_p'}{m_n'} - 1 \wedge B := Z m_p' + (A - Z) m_n' - m_{\mathrm{nuc}} \implies m_{\mathrm{nuc}} - (A + Z\eta) m_n' = Z m_n'(\eta_{\mathrm{meas}} - \eta) - B \bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{\Delta m_{\mathrm{EM}}}{m_n} = \frac{6 c\varepsilon_{\mathrm{EM}}\ln 2/\mathfrak{h}_0}{6\ln 2/\mathfrak{h}_0} = \eta \wedge \frac{m_\ell}{m_n} = \frac{1}{3} &\implies \frac{M(A,Z)}{m_n} = A + Z\eta \wedge \frac{M(A,Z) + Z m_\ell}{m_n} = A + Z\eta + \frac{Z}{3} && [\text{D.AT.0.1}, \text{D.AT.4.1}, \text{AL}] \\
\frac{(A + Z\eta)\cdot\frac{1}{3}}{(A + Z\eta) + \frac{1}{3}} = \frac{A + Z\eta}{3A + 3Z\eta + 1} &\implies \frac{\mathfrak{M}_n(A, Z)}{m_n} = A + Z\eta + \frac{1}{3} - \frac{Z^2\varepsilon_{\mathrm{EM}}^2}{2n^2}\cdot\frac{A + Z\eta}{3A + 3Z\eta + 1} && [\text{D.AT.2.1}, \text{AL}] \\
m_{\mathrm{nuc}} = Z(1 + \eta_{\mathrm{meas}})m_n' + (A - Z)m_n' - B &= (A + Z\eta_{\mathrm{meas}})m_n' - B \implies m_{\mathrm{nuc}} - (A + Z\eta)m_n' = Z m_n'(\eta_{\mathrm{meas}} - \eta) - B && [\text{AL}] \quad \blacksquare
\end{aligned}\]

D.AT.4.1 [\mathfrak{d}_n,\eta]
Type: \mathfrak{d}_n, \eta \in \mathbb{R}_{\ge 0}
Sema: \mathfrak{d}_n := \frac{1}{6} - \frac{1}{2\tau_n} \wedge \eta := c\varepsilon_{\mathrm{EM}}

T.AT.4.1 [\mathfrak{d}_n,\kappa_{\mathrm{B}},m_\ell]
Stmt: \Bigl( \log_2 C_{\mathfrak q} = \log_2 16 = 4 \wedge \tau_n \ge 3 \implies \mathfrak{d}_n \ge 0 \wedge \mathfrak{d}_{n_i} - \mathfrak{d}_{n_f} = \frac{1}{2\tau_{n_f}} - \frac{1}{2\tau_{n_i}} \wedge \frac{|E_1|}{m_\ell} = \frac{3\varepsilon_{\mathrm{EM}}^2(1 + c\varepsilon_{\mathrm{EM}})}{2(4 + 3c\varepsilon_{\mathrm{EM}})} \Bigr) \wedge \Bigl( \forall n_i > n_f \ge 1 : \mathfrak{M}_{n_i}(1, 1) = \mathfrak{M}_{n_f}(1, 1) + \Delta E_{n_i\to n_f} \wedge \frac{\Delta E_{n_i\to n_f}}{n_f^{-2} - n_i^{-2}} = \frac{\kappa_{\mathrm{B}}}{2} \wedge \kappa_{\mathrm{B}} = 2\Delta E_{n_i\to n_f}\frac{n_i^2 n_f^2}{n_i^2 - n_f^2} \Bigr) \wedge \Bigl( m_\ell = \frac{3A + 1}{3A}\, m_r^{(A)} \wedge \frac{m_\ell}{m_r} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3(1 + c\varepsilon_{\mathrm{EM}})} \wedge \Bigl( \kappa_{\mathrm{B}} = \varepsilon_{\mathrm{EM}}^2 m_r \iff 6 c\ln 2\,\varepsilon_{\mathrm{EM}}^3 + 6\ln 2\,\varepsilon_{\mathrm{EM}}^2 - 3 c \kappa_{\mathrm{B}}\mathfrak{h}_0\,\varepsilon_{\mathrm{EM}} - 4\kappa_{\mathrm{B}}\mathfrak{h}_0 = 0 \Bigr) \wedge \Bigl( c = 0 \implies \varepsilon_{\mathrm{EM}}^2 = \frac{\kappa_{\mathrm{B}}\mathfrak{h}_0(3A + 1)}{6A\ln 2} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{|E_1|}{m_\ell} = \frac{\varepsilon_{\mathrm{EM}}^2 m_r}{2 m_\ell} = \frac{\varepsilon_{\mathrm{EM}}^2}{2}\cdot\frac{3(1 + c\varepsilon_{\mathrm{EM}})}{4 + 3c\varepsilon_{\mathrm{EM}}} &\wedge \mathfrak{M}_{n_i}(1,1) - \mathfrak{M}_{n_f}(1,1) = E_{n_i} - E_{n_f} = \Delta E_{n_i\to n_f} && [\text{D.AT.2.1}, \text{T.AT.0.1}, \text{AL}] \\
\Delta E_{n_i\to n_f} = \frac{\kappa_{\mathrm{B}}}{2}\frac{n_i^2 - n_f^2}{n_i^2 n_f^2} &\implies \kappa_{\mathrm{B}} = 2\Delta E_{n_i\to n_f}\frac{n_i^2 n_f^2}{n_i^2 - n_f^2} && [\text{D.AT.1.1}, \text{D.AT.2.1}, \text{AL}] \\
\frac{m_\ell}{m_r} = \frac{2\ln 2/\mathfrak{h}_0}{6\ln 2(1 + c\varepsilon_{\mathrm{EM}})/(\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}}))} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3(1 + c\varepsilon_{\mathrm{EM}})} &\wedge \varepsilon_{\mathrm{EM}}^2\frac{6\ln 2(1 + c\varepsilon_{\mathrm{EM}})}{\mathfrak{h}_0(4 + 3c\varepsilon_{\mathrm{EM}})} = \kappa_{\mathrm{B}} \iff 6c\ln 2\,\varepsilon_{\mathrm{EM}}^3 + 6\ln 2\,\varepsilon_{\mathrm{EM}}^2 - 3c\kappa_{\mathrm{B}}\mathfrak{h}_0\,\varepsilon_{\mathrm{EM}} - 4\kappa_{\mathrm{B}}\mathfrak{h}_0 = 0 && [\text{T.AT.0.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.4.2 [\eta,M,m_r^{(A,Z)}]
Stmt: \Bigl( \frac{M(A, Z)}{m_n} = A + Z\eta \wedge \frac{M(A, Z) + Z m_\ell}{m_n} = A + Z\eta + \frac{Z}{3} \wedge \frac{m_r^{(A,Z)}}{m_n} = \frac{A + Z\eta}{3A + 3Z\eta + 1} \wedge \frac{\mathfrak{M}_n(A, Z)}{m_n} = A + Z\eta + \frac{1}{3} - \frac{Z^2 \varepsilon_{\mathrm{EM}}^2}{2n^2}\cdot\frac{A + Z\eta}{3A + 3Z\eta + 1} \Bigr) \wedge \Bigl( \forall m_{\mathrm{nuc}}, m_p', m_n' \in \mathbb{R}_{>0} : \bigl( \eta_{\mathrm{meas}} := \frac{m_p'}{m_n'} - 1 \wedge B := Z m_p' + (A - Z) m_n' - m_{\mathrm{nuc}} \implies m_{\mathrm{nuc}} - (A + Z\eta) m_n' = Z m_n'(\eta_{\mathrm{meas}} - \eta) - B \bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{\Delta m_{\mathrm{EM}}}{m_n} = \frac{6 c\varepsilon_{\mathrm{EM}}\ln 2/\mathfrak{h}_0}{6\ln 2/\mathfrak{h}_0} = \eta \wedge \frac{m_\ell}{m_n} = \frac{1}{3} &\implies \frac{M(A,Z)}{m_n} = A + Z\eta \wedge \frac{M(A,Z) + Z m_\ell}{m_n} = A + Z\eta + \frac{Z}{3} && [\text{D.AT.0.1}, \text{D.AT.4.1}, \text{AL}] \\
\frac{(A + Z\eta)\cdot\frac{1}{3}}{(A + Z\eta) + \frac{1}{3}} = \frac{A + Z\eta}{3A + 3Z\eta + 1} &\implies \frac{\mathfrak{M}_n(A, Z)}{m_n} = A + Z\eta + \frac{1}{3} - \frac{Z^2\varepsilon_{\mathrm{EM}}^2}{2n^2}\cdot\frac{A + Z\eta}{3A + 3Z\eta + 1} && [\text{D.AT.2.1}, \text{AL}] \\
m_{\mathrm{nuc}} = Z(1 + \eta_{\mathrm{meas}})m_n' + (A - Z)m_n' - B &= (A + Z\eta_{\mathrm{meas}})m_n' - B \implies m_{\mathrm{nuc}} - (A + Z\eta)m_n' = Z m_n'(\eta_{\mathrm{meas}} - \eta) - B && [\text{AL}] \quad \blacksquare
\end{aligned}\]

D.AT.6.1 [2T,\mathcal{W},b,\Sigma]
Type: 2T \subset \mathrm{SU}(2) \wedge \mathcal{W} \in M_{16}(\mathbb{Q}) \wedge b : \mathcal{D}_1(\mathbb{C}^4) \to [0, 1] \wedge \Sigma \in \mathfrak{H}(\mathbb{C}^4)
Sema: 2T := \Bigl\{ \pm I_2, \pm i\sigma_1, \pm i\sigma_2, \pm i\sigma_3, \frac{\pm I_2 \pm i\sigma_1 \pm i\sigma_2 \pm i\sigma_3}{2} \Bigr\} \wedge \mathcal{W}_{ab}{}^{cd} := \frac{(\Pi_{\mathcal{R}})_{ab}(\Pi_{\mathcal{R}})^{cd}}{3} + (\Pi_{\mathcal{V}})_{ab}(\Pi_{\mathcal{V}})^{cd} \wedge b(\rho) := \mathfrak{T}(\Pi_{\mathcal{R}}\rho) \wedge \Sigma := \sum_{i=1}^{3} \sigma_i \otimes \sigma_i

T.AT.6.1 [2T,\mathcal{W},b]
Stmt: \Bigl( |2T| = 24 \wedge 2T / \{\pm I_2\} \cong A_4 \wedge \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : \mathrm{tw}(\rho) = \frac{1}{24}\sum_{U \in 2T} (U \otimes U)\rho(U \otimes U)^\dagger \Bigr) \wedge \Bigl( \mathcal{W}^2 = \mathcal{W} \wedge \operatorname{rk}\mathcal{W} = 2 \wedge \operatorname{im}\mathcal{W} = \operatorname{span}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} \Bigr) \wedge \Bigl( \operatorname{End}_{\mathrm{SU}(2)}(\mathbb{C}^4) = \{ X \in M_4(\mathbb{C}) : \forall i \in \{1,2,3\}, [X, W_i] = 0 \} = \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} \wedge \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : \mathfrak{T}(\Pi_{\mathcal{V}}\rho) = 1 - b(\rho) \Bigr) \wedge \Bigl( \bigl(\mathfrak{T}(\Pi_{\mathcal{V}}\rho) \le \varepsilon_q \vee \mathfrak{T}(\Pi_{\mathcal{V}}\rho) \ge 1 - \varepsilon_q\bigr) \iff \bigl(b(\rho) \ge 1 - \varepsilon_q \vee b(\rho) \le \varepsilon_q\bigr) \Bigr)
Proof:
\[\begin{aligned}
\vee^2(\mathbb{C}^2)\ \text{irred. under } A_4\ (\dim 3) \wedge \wedge^2(\mathbb{C}^2)\ \text{triv. } (\dim 1) &\implies \operatorname{End}_{2T}(\mathbb{C}^4) = \operatorname{End}_{\mathrm{SU}(2)}(\mathbb{C}^4) = \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} && [\text{D.AT.6.1}, \text{T.HD.14.1}, \text{GT}, \text{SC}] \\
\mathrm{tw}(\rho) = \text{orth. proj. onto } \operatorname{End}_{\mathrm{SU}(2)}(\mathbb{C}^4) &\implies \mathrm{tw}(\rho) = \frac{1}{24}\sum_{U \in 2T} (U\otimes U)\rho(U\otimes U)^\dagger && [\text{SC}, \text{LA}] \\
\Pi_{\mathcal{R}}^2 = \Pi_{\mathcal{R}} \wedge \Pi_{\mathcal{V}}^2 = \Pi_{\mathcal{V}} \wedge \Pi_{\mathcal{R}}\Pi_{\mathcal{V}} = 0 \wedge \mathfrak{T}(\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}) = (3, 1) &\implies \mathcal{W}^2 = \mathcal{W} \wedge \operatorname{rk}\mathcal{W} = 2 && [\text{D.AT.6.1}, \text{LA}] \\
\Pi_{\mathcal{R}} + \Pi_{\mathcal{V}} = I_4 \wedge \mathfrak{T}\rho = 1 &\implies \mathfrak{T}(\Pi_{\mathcal{V}}\rho) = 1 - b(\rho) && [\text{D.AT.6.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.6.2 [F,\Sigma,b]
Stmt: \Bigl( F = \tfrac{1}{2}(E_0 + \Sigma) \wedge \Pi_{\mathcal{R}} = \tfrac{3}{4} E_0 + \tfrac{1}{4}\Sigma \wedge \Pi_{\mathcal{V}} = \tfrac{1}{4} E_0 - \tfrac{1}{4}\Sigma \Bigr) \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : b(\rho) = \tfrac{3}{4} + \tfrac{1}{4}\mathfrak{T}(\Sigma\rho) \wedge \mathfrak{T}(\Sigma\rho) = 4 b(\rho) - 3 \in [-3, 1] \Bigr) \wedge \Bigl( E_0, \Sigma \in \mathcal{E}_{++} \wedge W_i \in \mathcal{E}_{+-} \wedge \det(I_3 + \varkappa q) = 1 + \varkappa\operatorname{tr}(q) + O(\varkappa^2) \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{2}\Bigl(I_4 + \sum_{i=1}^{3}\sigma_i \otimes \sigma_i\Bigr) = F &\implies \Pi_{\mathcal{R}} = \tfrac{1}{2}(E_0 + F) = \tfrac{3}{4}E_0 + \tfrac{1}{4}\Sigma \wedge \Pi_{\mathcal{V}} = \tfrac{1}{4}E_0 - \tfrac{1}{4}\Sigma && [\text{D.AT.6.1}, \text{LA}] \\
\mathfrak{T}(E_0\rho) = \mathfrak{T}\rho = 1 &\implies b(\rho) = \tfrac{3}{4} + \tfrac{1}{4}\mathfrak{T}(\Sigma\rho) \implies \mathfrak{T}(\Sigma\rho) = 4b(\rho) - 3 \in [-3, 1] && [\text{D.AT.6.1}, \text{AL}] \\
\eta^0\eta^0 = \eta^i\eta^j = +1 \wedge \eta^0\eta^i = -1 &\implies E_0, \Sigma \in \mathcal{E}_{++} \wedge W_i \in \mathcal{E}_{+-} \wedge \det(I_3 + \varkappa q) = 1 + \varkappa\operatorname{tr}(q) + O(\varkappa^2) && [\text{T.AT.5.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]
D.AT.7.1 [\mathcal{T}_{\mathcal{J}}^2,f_{\mathrm{adm}}]
Type: \mathcal{T}_{\mathcal{J}}^2(c) : \mathbf{Set} \wedge f_{\mathrm{adm}} : \tau \times [0, 1] \to [0, 1]
Sema: \mathcal{T}_{\mathcal{J}}^2(c) := \mathcal{T}_{\mathcal{J}}(c) \otimes \mathcal{T}_{\mathcal{J}}(c^{\mathrm{CP}}) \wedge f_{\mathrm{adm}}(n, p) := \sum_{k=0}^{\min(3, n)} \binom{n}{k} p^k (1 - p)^{n - k}

T.AT.7.1 [C_{\mathfrak q},N_{\mathrm{col}},\Pi_k]
Stmt: \Bigl( \bigl(\forall n \in \tau : D_\tau(n) = 2^{n+1} \le C_{\mathfrak q} = 16 \iff n \le 3\bigr) \wedge N_{\mathrm{col}} = \lfloor\log_2 C_{\mathfrak q}\rfloor - 1 = 3 \Bigr) \wedge \Bigl( \forall k \in \tau_+ : j\bigl(\mathrm{Sym}^k(\mathbb{C}^2)\bigr) = \frac{k}{2} > 0 \wedge \forall k \ge 3 : \dim\wedge^k(\mathbb{C}^2) = 0 \wedge \forall n \le 3 : \operatorname{rk}\bigl(\mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)}\bigr) = 0 \Bigr) \wedge \Bigl( g_{\mu\nu} = \eta_{\mu\nu} + \frac{\mathfrak{h}_0 E_{\mathrm{int}}}{2r}\mathbb{1}_4 \wedge \Omega > 0 \implies \mathcal{N}_i \mathcal{N}^i = 0 \implies \varkappa\beta w_i = 0 \Bigr)
Proof:
\[\begin{aligned}
2^{n+1} \le 16 \iff n + 1 \le 4 \iff n \le 3 &\wedge \lfloor\log_2 16\rfloor - 1 = 4 - 1 = 3 && [\text{T.BT.0.4}, \text{T.BT.1.2}, \text{T.BT.3.2}] \\
\operatorname{Tr}\bigl(\Pi_k\,\mathrm{diag}(z, z^{-1})^{\otimes k}\bigr) = \sum_{r=0}^{k} z^{k - 2r} \implies j = \frac{k}{2} > 0 &\wedge \binom{2}{k} = 0\ (k \ge 3) \wedge \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0\ (n \le 3) && [\text{T.BO.4.1}, \text{T.HD.13.2}, \text{CM}] \\
g_{00} = -\Bigl(1 - \frac{\mathfrak{h}_0 E_{\mathrm{int}}}{2r}\Bigr) = -\mathcal{N}^2 \wedge g_{0i} = 0 &\implies \mathcal{N}_i = 0 \implies \Omega^2 \varkappa\beta w_i = 0 \implies \varkappa\beta w_i = 0 && [\text{T.HD.4.1}, \text{T.HD.14.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.7.2 [\mathcal{T}_{\mathcal{J}}^2,f_{\mathrm{adm}}]
Stmt: \Bigl( (\hat{J}_+ \otimes \hat{J}_+)^2 = (\hat{J}_- \otimes \hat{J}_-)^2 = 0 \wedge \mathcal{T}_{\mathcal{J}}^2(c) \cong (\mathcal{J} \otimes \mathcal{J}) \otimes \mathcal{H}_{\mathrm{mes}}(c) \wedge \dim \mathcal{T}_{\mathcal{J}}^2(c) = 16(|k(c)| + 1)^2 \Bigr) \wedge \Bigl( \forall n \in \tau, \forall p \in [0, 1] : 1 - f_{\mathrm{adm}}(n, p) = \sum_{k=4}^{n} \binom{n}{k} p^k (1 - p)^{n - k} \wedge \Bigl(n \ge 4 \implies \frac{\partial}{\partial p}\bigl(1 - f_{\mathrm{adm}}(n, p)\bigr) = 4\binom{n}{4} p^3 (1 - p)^{n - 4} > 0\ \text{on } (0, 1)\Bigr) \Bigr) \wedge \Bigl( O(8) = 496 \wedge 1 - f_{\mathrm{adm}}\bigl(8, \tfrac{1}{2}\bigr) = \frac{163}{256} \wedge O(8)\bigl(1 - f_{\mathrm{adm}}(8, \tfrac{1}{2})\bigr) = \frac{5053}{16} \Bigr)
Proof:
\[\begin{aligned}
\hat{J}_\pm^2 = 0 \implies (\hat{J}_\pm \otimes \hat{J}_\pm)^2 = \hat{J}_\pm^2 \otimes \hat{J}_\pm^2 = 0 &\wedge |k(c^{\mathrm{CP}})| = |k(c)| \implies \dim\mathcal{T}_{\mathcal{J}}^2(c) = 4\cdot 4(|k(c)| + 1)^2 && [\text{D.AT.7.1}, \text{T.HD.11.2}, \text{T.HD.12.1}] \\
\sum_{k=0}^{n} \binom{n}{k} p^k (1 - p)^{n - k} = (p + 1 - p)^n = 1 &\implies 1 - f_{\mathrm{adm}}(n, p) = \sum_{k=4}^{n} \binom{n}{k} p^k (1 - p)^{n - k} && [\text{D.AT.7.1}, \text{CM}] \\
\frac{d}{dp}\sum_{k=4}^{n} \binom{n}{k} p^k (1 - p)^{n - k} = n\binom{n-1}{3} p^3 (1 - p)^{n - 4} &= 4\binom{n}{4} p^3 (1 - p)^{n - 4} && [\text{AL}, \text{AN}] \\
O(8) = 2^9 - 16 = 496 \wedge \sum_{k=4}^{8} \binom{8}{k} = 70 + 56 + 28 + 8 + 1 = 163 &\implies 496\cdot\frac{163}{256} = \frac{5053}{16} && [\text{T.BT.1.1}, \text{CM}] \quad \blacksquare
\end{aligned}\]

D.AT.8.1 [\sigma_{\mathrm{shell}},S_{\mathrm{hor}},C_n,\mathfrak{Q}_B]
Type: \sigma_{\mathrm{shell}} : (1, k_{\mathrm{crit}}) \to \mathbb{R}_{>0} \wedge S_{\mathrm{hor}} : \tau_{\ge 2} \to \mathbb{R}_{>0} \wedge C_n \in \tau_+ \wedge \mathfrak{Q}_B : \mathbf{Set}
Sema: \sigma_{\mathrm{shell}}(k) := -\mathcal{N}_{k,E}^2 \wedge S_{\mathrm{hor}}(E_{\mathrm{int}}) := \frac{4\pi r_s^2 \ln 2}{\mathfrak{h}_0^2} \wedge C_n := \frac{1}{n + 1}\binom{2n}{n} \wedge \mathfrak{Q}_B := \Bigl(\bigcup_{n=1}^{B} \{\pm 1\}^n\Bigr) \Big/\! \sim_{\mathrm{end}} \wedge \bigl(\sigma \sim_{\mathrm{end}} \sigma' \iff |\sigma| = |\sigma'| \wedge \sigma_1 = \sigma'_1 \wedge \sigma_{|\sigma|} = \sigma'_{|\sigma'|}\bigr)

T.AT.8.1 [f_{v_i},\mathfrak{Q}_B,\sigma_{\mathrm{shell}},S_{\mathrm{hor}}]
Stmt: \Bigl( \forall n \in \tau_{\ge 2}, \forall \sigma \in \{\pm 1\}^n : \sum_{i=1}^{n-1} f_{v_i} = \frac{\sigma_n - \sigma_1}{2} = -q_{\mathrm{EM}}(\sigma) \wedge \bigl|\{\sigma \in \{\pm 1\}^n : q_{\mathrm{EM}}(\sigma) = 0\}\bigr| = 2^{n-1} \wedge \bigl|\{\sigma \in \{\pm 1\}^n : q_{\mathrm{EM}}(\sigma) = 0 \wedge \exists i : f_{v_i} \neq 0\}\bigr| = 2^{n-1} - 2 \Bigr) \wedge \Bigl( \forall B \in \tau_{\ge 2} : \Bigl|\bigcup_{n=1}^{B} \{\pm 1\}^n\Bigr| = 2^{B+1} - 2 \wedge |\mathfrak{Q}_B| = 4B - 2 \Bigr) \wedge \Bigl( \forall E_{\mathrm{int}} \in \tau_{\ge 2} : \Delta x_{\mathrm{B}} < \mathfrak{h}_0 \le r_s \wedge k_{\mathrm{crit}} > 1 \wedge \frac{r_s - \Delta x_{\mathrm{B}}}{\Delta x_{\mathrm{B}}} = k_{\mathrm{crit}} - 1 = \frac{G_E}{4\pi} - 1 \wedge \forall k \in (1, k_{\mathrm{crit}}) : \sigma_{\mathrm{shell}}(k) = \frac{k_{\mathrm{crit}}}{k} - 1 \in (0, k_{\mathrm{crit}} - 1) \wedge S_{\mathrm{hor}}(E_{\mathrm{int}}) = \pi E_{\mathrm{int}}^2 \ln 2 = \frac{G_E}{2} = \frac{4\pi r_s^2}{4 G_N} \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{n-1} \frac{\sigma_{i+1} - \sigma_i}{2} = \frac{\sigma_n - \sigma_1}{2} = -q_{\mathrm{EM}}(\sigma) &\wedge \bigl(\forall i : f_{v_i} = 0 \iff \sigma_1 = \dots = \sigma_n\bigr) \implies \bigl|\{q_{\mathrm{EM}} = 0 \wedge \exists i : f_{v_i} \neq 0\}\bigr| = 2^{n-1} - 2 && [\text{D.QB.1.4}, \text{CM}] \\
\sum_{n=1}^{B} 2^n = 2^{B+1} - 2 &\wedge |\mathfrak{Q}_B| = 2 + \sum_{n=2}^{B} 4 = 4B - 2 && [\text{D.AT.8.1}, \text{CM}] \\
E_{\mathrm{int}} \ge 2 \implies E_{\mathrm{int}}^2 \ln 2 \ge \ln 16 > 2 &\implies \Delta x_{\mathrm{B}} = \frac{\mathfrak{h}_0}{E_{\mathrm{int}}\ln 2} < \mathfrak{h}_0 \le \frac{\mathfrak{h}_0 E_{\mathrm{int}}}{2} = r_s \wedge k_{\mathrm{crit}} = \frac{E_{\mathrm{int}}^2\ln 2}{2} = \frac{G_E}{4\pi} > 1 && [\text{D.HD.2.1}, \text{T.HD.15.2}, \text{AN}] \\
\sigma_{\mathrm{shell}}(k) = -\Bigl(1 - \frac{k_{\mathrm{crit}}}{k}\Bigr) = \frac{k_{\mathrm{crit}}}{k} - 1 &\wedge S_{\mathrm{hor}} = \frac{4\pi(\mathfrak{h}_0E_{\mathrm{int}}/2)^2\ln 2}{\mathfrak{h}_0^2} = \pi E_{\mathrm{int}}^2 \ln 2 = \frac{G_E}{2} = \frac{4\pi r_s^2}{4 G_N} && [\text{D.AT.8.1}, \text{T.BO.0.10}, \text{T.HD.14.1}] \quad \blacksquare
\end{aligned}\]

T.AT.8.2 [\Lambda_c,\mathrm{Rot},\mathrm{Aut}]
Stmt: \Bigl( \forall L \in \tau_+, \forall \kappa_1, \dots, \kappa_L \in \mathbb{R}_{\ge 0} : \Bigl(\sum_{e=1}^{L} \sqrt{\kappa_e}\Bigr)^2 \le L \sum_{e=1}^{L} \kappa_e \wedge \Bigl(\text{equality} \iff \forall e, e' : \kappa_e = \kappa_{e'}\Bigr) \wedge \Bigl(\kappa_e = 1 \wedge \Delta x^0 = 1 \implies (w\cdot\Delta x)(e) = \frac{\mathfrak{h}_0^2/\Omega^2 + 1 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta}\Bigr) \Bigr) \wedge \Bigl( \forall S \in \mathcal{P}_5 : |\mathrm{Rot}(\Gamma_S)| = 2 E(S) \wedge |\mathrm{Aut}(\Gamma_S)| = 4 E(S) \wedge \bigl|\mathrm{Stab}_{\mathrm{Rot}}(\vec{e})\bigr| = 1 \wedge \bigl|\mathrm{Stab}_{\mathrm{Aut}}(\vec{e})\bigr| = 2 \wedge \bigl(h \in \mathrm{Stab}_{\mathrm{Aut}}(\vec{e}) \setminus \{\mathrm{id}\} \implies \det h = -1 \wedge \operatorname{tr} h = +1 \wedge \dim(\mathbb{R}^3)^{\langle h \rangle} = 2\bigr) \Bigr)
Proof:
\[\begin{aligned}
\Bigl(\sum_{e=1}^{L} 1\cdot\sqrt{\kappa_e}\Bigr)^2 \le \Bigl(\sum_{e=1}^{L} 1^2\Bigr)\Bigl(\sum_{e=1}^{L} \kappa_e\Bigr) = L\sum_{e=1}^{L}\kappa_e &\wedge \Bigl(\kappa_e = 1 \wedge \Delta x^0 = 1 \implies (w\cdot\Delta x)(e) = \frac{\mathfrak{h}_0^2/\Omega^2 + 1 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta}\Bigr) && [\text{T.AT.5.2}, \text{AN}] \\
\bigl(|\mathrm{Rot}(\Gamma_S)|\bigr)_{\mathcal{P}_5} = (12, 24, 24, 60, 60) = \bigl(2E(S)\bigr)_{\mathcal{P}_5} &\wedge \bigl|\mathrm{Stab}_{\mathrm{Rot}}(\vec{e})\bigr| = 1 \implies |\mathrm{Rot}\cdot\vec{e}| = 2E(S) \wedge \bigl|\mathrm{Stab}_{\mathrm{Aut}}(\vec{e})\bigr| = 2 && [\text{GT}, \text{CM}] \\
h^2 = I_3 \wedge h \notin \mathrm{Rot} \implies \operatorname{spec}(h) = \{+1, +1, -1\} &\implies \det h = -1 \wedge \operatorname{tr} h = +1 \wedge \dim(\mathbb{R}^3)^{\langle h \rangle} = \frac{3 + 1}{2} = 2 && [\text{GT}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.AT.8.3 [Q_J,\delta K,C_n]
Stmt: \Bigl( \frac{d}{dp}\bigl(p(1 - p)\bigr) = (1 - p)^2 - p^2 = 1 - 2p \wedge \bigl(\varepsilon_q = \tfrac{1}{8} \iff p = \tfrac{1}{2} \iff x_+ = x_- \iff Q_J = Q_J^T\bigr) \wedge \operatorname{spec}\bigl(Q_J\big|_{x_+ = x_-}\bigr) = \{0, -2x_+\} \Bigr) \wedge \Bigl( \exists (E_{\mathrm{int}}, r, n_v) : E_{\mathrm{int}} > E_{\mathrm{crit}}(r) \wedge n_v \le 3 \Bigr) \wedge \Bigl( \exists (E_{\mathrm{int}}, r, n_v) : E_{\mathrm{int}} \le E_{\mathrm{crit}}(r) \wedge n_v \ge 4 \Bigr) \wedge \Bigl( \forall \gamma > 0 : \neg\exists \mathcal{L} \in \mathrm{End}(M_4(\mathbb{C})) : \forall \rho \in \mathcal{D}_1^+(\mathbb{C}^4) : \delta K(\rho) = \mathcal{L}(\rho) \Bigr) \wedge \Bigl( \forall n \in \tau_+ : m_{n, j} := \binom{n}{(n - 2j)/2} - \binom{n}{(n - 2j)/2 - 1} \implies \dim\operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \sum_{j} m_{n, j}^2 = C_n \wedge (C_n)_{n=1}^{8} = (1, 2, 5, 14, 42, 132, 429, 1430) \Bigr)
Proof:
\[\begin{aligned}
(1 - p)^2 - p^2 = 1 - 2p = \frac{d}{dp}\bigl(p - p^2\bigr) &\wedge \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix}^T = \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} \iff x_+ = x_- \iff \varepsilon_q = \frac{1}{8} && [\text{T.HD.12.1}, \text{AL}] \\
(E_{\mathrm{int}}, r, n_v) = (6, \mathfrak{h}_0, 2) \implies 6 > 2 = E_{\mathrm{crit}}(\mathfrak{h}_0) \wedge 2 \le 3 &\wedge (E_{\mathrm{int}}, r, n_v) = (2, 100\mathfrak{h}_0, 8) \implies 2 \le 200 = E_{\mathrm{crit}}(100\mathfrak{h}_0) \wedge 8 \ge 4 && [\text{D.HD.15.1}, \text{T.AT.7.1}] \\
\rho_1 := \mathrm{diag}(1,0,0,0) \wedge \rho_2 := \rho_\circ \wedge \bar{\rho} := \tfrac{1}{2}(\rho_1 + \rho_2) &\implies \ln Z_\gamma(\bar{\rho}) > -\tfrac{7}{16}\gamma > -\tfrac{5}{8}\gamma = \tfrac{1}{2}\bigl(\ln Z_\gamma(\rho_1) + \ln Z_\gamma(\rho_2)\bigr) && [\text{T.HD.14.1}, \text{AN}] \\
(\mathbb{C}^2)^{\otimes n} \cong \bigoplus_{j} V_j^{\oplus m_{n,j}} &\implies \dim\operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \sum_{j} m_{n,j}^2 = \frac{1}{n + 1}\binom{2n}{n} = C_n && [\text{D.AT.8.1}, \text{GT}, \text{SC}, \text{CM}] \quad \blacksquare
\end{aligned}\]
D.AT.9.1 [N_k,R_k,W_d,w_c]
Type: N_k : \tau \to \tau \wedge R_k : \mathbb{C} \rightharpoonup \mathbb{C} \wedge W_d, w_c \in \mathbb{R}_{>0}
Sema: N_k(2m) := \frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m} \wedge R_k(w) := \sum_{m=0}^{\infty} N_k(2m)(w^2 x_+ x_-)^m \wedge W_d := \frac{1}{d^2 x_+ x_-} \wedge w_c := \frac{1}{\sqrt{x_+ x_-}}

T.AT.9.1 [W_k,\mathcal{B}_{\mathrm{ens}}^{(n)},\mathsf{g}]
Stmt: \Bigl( W_2(+1) = 4 \wedge W_3(+1) = 15 \wedge W_3(0) = 20 \wedge \frac{W_3(0)}{W_3(\pm 1)} = \frac{4}{3} \wedge \forall n \in \tau_+ : G_E(\Delta x_{\mathrm{B}})^2 = \frac{2\pi\mathfrak{h}_0^2}{\ln 2} \wedge \Bigl(\frac{\Delta x_{\mathrm{B}}(2n)}{\Delta x_{\mathrm{B}}(2)}\Bigr)^2 = \frac{1}{n^2} \Bigr) \wedge \Bigl( \forall u \in (0, 1), \forall n \in \tau_+ : \bigl|\mathcal{B}_{\mathrm{ens}}^{(n+1)}\bigr| > \bigl|\mathcal{B}_{\mathrm{ens}}^{(n)}\bigr| \Bigr) \wedge \Bigl( \forall G_1 > 0, \forall n \in \tau_{\ge 2} : G_n := n^2 G_1 \wedge \mathsf{g}(G) = \frac{1}{1 + G} \implies \frac{\mathsf{g}(G_n)}{\mathsf{g}(G_1)} = \frac{1}{n^2} + \frac{n^2 - 1}{n^2(1 + n^2 G_1)} > \frac{1}{n^2} \Bigr)
Proof:
\[\begin{aligned}
W_k(Q) = \binom{2k}{Q + k} \wedge G_E(\Delta x_{\mathrm{B}})^2 = (2\pi E_{\mathrm{int}}^2\ln 2)\frac{\mathfrak{h}_0^2}{E_{\mathrm{int}}^2(\ln 2)^2} = \frac{2\pi\mathfrak{h}_0^2}{\ln 2} &\wedge \Bigl(\frac{\mathfrak{h}_0/(2n\ln 2)}{\mathfrak{h}_0/(2\ln 2)}\Bigr)^2 = \frac{1}{n^2} && [\text{D.HD.2.1}, \text{D.HD.9.1}, \text{T.HD.11.3}] \\
u \in (0, 1) \implies \frac{D_n(u)}{D_{n+1}(u)} - \frac{D_{n-1}(u)}{D_n(u)} = \frac{u^{n-1}(1 - u)^2}{(1 - u^n)(1 - u^{n+1})} > 0 &\implies (n + 1)\frac{D_n(u)}{D_{n+1}(u)} > n\frac{D_{n-1}(u)}{D_n(u)} \implies \bigl|\mathcal{B}_{\mathrm{ens}}^{(n+1)}\bigr| > \bigl|\mathcal{B}_{\mathrm{ens}}^{(n)}\bigr| && [\text{T.HD.15.1}, \text{AL}] \\
\frac{1 + G_1}{1 + n^2 G_1} - \frac{1}{n^2} = \frac{n^2(1 + G_1) - (1 + n^2 G_1)}{n^2(1 + n^2 G_1)} &= \frac{n^2 - 1}{n^2(1 + n^2 G_1)} > 0 && [\text{T.HD.14.2}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.9.2 [N_k,R_k,W_d,w_c]
Stmt: \Bigl( \forall k \in \tau_+, \forall m \in \tau : N_k(2m) \in \tau \wedge N_1(2m) = 1 \wedge \bigl(m \ge 1 \implies N_2(2m) = 2^{2m-1}\bigr) \Bigr) \wedge \Bigl( R_k(w) = \frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}\frac{1}{1 - (2j - k)^2 w^2 x_+ x_-} \wedge \mathrm{rad}(R_k) = \frac{1}{k\sqrt{x_+ x_-}} \ge \frac{2}{k} \Bigr) \wedge \Bigl( \forall \varepsilon_q \in (0, \tfrac{1}{4}) : \frac{1}{4} - x_+ x_- = \frac{(8\varepsilon_q - 1)^2}{4} \ge 0 \implies w_c \ge 2 \wedge \bigl(w_c = 2 \iff \varepsilon_q = \tfrac{1}{8}\bigr) \Bigr) \wedge \Bigl( \forall d \in \tau_+ : \frac{W_d}{W_1} = \frac{1}{d^2} = \Bigl(\frac{\Delta x_{\mathrm{B}}(2d)}{\Delta x_{\mathrm{B}}(2)}\Bigr)^2 \wedge \Bigl(E_{\mathrm{int}} = 2k \implies W_k = \frac{4}{E_{\mathrm{int}}^2 x_+ x_-}\Bigr) \wedge \Bigl(\varepsilon_q = \tfrac{1}{8} \implies w_d := \sqrt{W_d} = \frac{2}{d} \wedge W_d = \frac{4}{d^2}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m} = \bigl[t^{2m}\bigr](2m)!\,\cosh^k(t) \in \tau &\wedge N_1(2m) = 1 \wedge N_2(2m) = \frac{2^{2m} + 2^{2m}}{4} = 2^{2m-1}\ (m \ge 1) && [\text{D.AT.9.1}, \text{CM}] \\
\sum_{m=0}^{\infty} \bigl((2j - k)^2 w^2 x_+ x_-\bigr)^m = \frac{1}{1 - (2j - k)^2 w^2 x_+ x_-} &\wedge \max_{0 \le j \le k} |2j - k| = k \implies \mathrm{rad}(R_k) = \frac{1}{k\sqrt{x_+ x_-}} \ge \frac{2}{k} && [\text{D.AT.9.1}, \text{T.HD.11.1}, \text{AN}] \\
\frac{1}{4} - 4\varepsilon_q(1 - 4\varepsilon_q) = \frac{(8\varepsilon_q - 1)^2}{4} \ge 0 &\implies x_+ x_- \le \frac{1}{4} \implies w_c = \frac{1}{\sqrt{x_+ x_-}} \ge 2 && [\text{D.AT.9.1}, \text{AL}] \\
\frac{W_d}{W_1} = \frac{1/(d^2 x_+ x_-)}{1/(x_+ x_-)} = \frac{1}{d^2} &\wedge \Bigl(\varepsilon_q = \tfrac{1}{8} \implies x_+ x_- = \tfrac{1}{4} \implies W_d = \frac{4}{d^2} \wedge w_d = \frac{2}{d}\Bigr) && [\text{D.AT.9.1}, \text{T.AT.9.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

D.AT.9.1 [N_k,R_k,W_d,w_c]
Type: N_k : \tau \to \tau \wedge R_k : \mathbb{C} \rightharpoonup \mathbb{C} \wedge W_d, w_c \in \mathbb{R}_{>0}
Sema: N_k(2m) := \frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m} \wedge R_k(w) := \sum_{m=0}^{\infty} N_k(2m)(w^2 x_+ x_-)^m \wedge W_d := \frac{1}{d^2 x_+ x_-} \wedge w_c := \frac{1}{\sqrt{x_+ x_-}}

T.AT.9.1 [W_k,\mathcal{B}_{\mathrm{ens}}^{(n)},\mathsf{g}]
Stmt: \Bigl( W_2(+1) = 4 \wedge W_3(+1) = 15 \wedge W_3(0) = 20 \wedge \frac{W_3(0)}{W_3(\pm 1)} = \frac{4}{3} \wedge \forall n \in \tau_+ : G_E(\Delta x_{\mathrm{B}})^2 = \frac{2\pi\mathfrak{h}_0^2}{\ln 2} \wedge \Bigl(\frac{\Delta x_{\mathrm{B}}(2n)}{\Delta x_{\mathrm{B}}(2)}\Bigr)^2 = \frac{1}{n^2} \Bigr) \wedge \Bigl( \forall u \in (0, 1), \forall n \in \tau_+ : \bigl|\mathcal{B}_{\mathrm{ens}}^{(n+1)}\bigr| > \bigl|\mathcal{B}_{\mathrm{ens}}^{(n)}\bigr| \Bigr) \wedge \Bigl( \forall G_1 > 0, \forall n \in \tau_{\ge 2} : G_n := n^2 G_1 \wedge \mathsf{g}(G) = \frac{1}{1 + G} \implies \frac{\mathsf{g}(G_n)}{\mathsf{g}(G_1)} = \frac{1}{n^2} + \frac{n^2 - 1}{n^2(1 + n^2 G_1)} > \frac{1}{n^2} \Bigr)
Proof:
\[\begin{aligned}
W_k(Q) = \binom{2k}{Q + k} \wedge G_E(\Delta x_{\mathrm{B}})^2 = (2\pi E_{\mathrm{int}}^2\ln 2)\frac{\mathfrak{h}_0^2}{E_{\mathrm{int}}^2(\ln 2)^2} = \frac{2\pi\mathfrak{h}_0^2}{\ln 2} &\wedge \Bigl(\frac{\mathfrak{h}_0/(2n\ln 2)}{\mathfrak{h}_0/(2\ln 2)}\Bigr)^2 = \frac{1}{n^2} && [\text{D.HD.2.1}, \text{D.HD.9.1}, \text{T.HD.11.3}] \\
u \in (0, 1) \implies \frac{D_n(u)}{D_{n+1}(u)} - \frac{D_{n-1}(u)}{D_n(u)} = \frac{u^{n-1}(1 - u)^2}{(1 - u^n)(1 - u^{n+1})} > 0 &\implies (n + 1)\frac{D_n(u)}{D_{n+1}(u)} > n\frac{D_{n-1}(u)}{D_n(u)} \implies \bigl|\mathcal{B}_{\mathrm{ens}}^{(n+1)}\bigr| > \bigl|\mathcal{B}_{\mathrm{ens}}^{(n)}\bigr| && [\text{T.HD.15.1}, \text{AL}] \\
\frac{1 + G_1}{1 + n^2 G_1} - \frac{1}{n^2} = \frac{n^2(1 + G_1) - (1 + n^2 G_1)}{n^2(1 + n^2 G_1)} &= \frac{n^2 - 1}{n^2(1 + n^2 G_1)} > 0 && [\text{T.HD.14.2}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.9.2 [N_k,R_k,W_d,w_c]
Stmt: \Bigl( \forall k \in \tau_+, \forall m \in \tau : N_k(2m) \in \tau \wedge N_1(2m) = 1 \wedge \bigl(m \ge 1 \implies N_2(2m) = 2^{2m-1}\bigr) \Bigr) \wedge \Bigl( R_k(w) = \frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}\frac{1}{1 - (2j - k)^2 w^2 x_+ x_-} \wedge \mathrm{rad}(R_k) = \frac{1}{k\sqrt{x_+ x_-}} \ge \frac{2}{k} \Bigr) \wedge \Bigl( \forall \varepsilon_q \in (0, \tfrac{1}{4}) : \frac{1}{4} - x_+ x_- = \frac{(8\varepsilon_q - 1)^2}{4} \ge 0 \implies w_c \ge 2 \wedge \bigl(w_c = 2 \iff \varepsilon_q = \tfrac{1}{8}\bigr) \Bigr) \wedge \Bigl( \forall d \in \tau_+ : \frac{W_d}{W_1} = \frac{1}{d^2} = \Bigl(\frac{\Delta x_{\mathrm{B}}(2d)}{\Delta x_{\mathrm{B}}(2)}\Bigr)^2 \wedge \Bigl(E_{\mathrm{int}} = 2k \implies W_k = \frac{4}{E_{\mathrm{int}}^2 x_+ x_-}\Bigr) \wedge \Bigl(\varepsilon_q = \tfrac{1}{8} \implies w_d := \sqrt{W_d} = \frac{2}{d} \wedge W_d = \frac{4}{d^2}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m} = \bigl[t^{2m}\bigr](2m)!\,\cosh^k(t) \in \tau &\wedge N_1(2m) = 1 \wedge N_2(2m) = \frac{2^{2m} + 2^{2m}}{4} = 2^{2m-1}\ (m \ge 1) && [\text{D.AT.9.1}, \text{CM}] \\
\sum_{m=0}^{\infty} \bigl((2j - k)^2 w^2 x_+ x_-\bigr)^m = \frac{1}{1 - (2j - k)^2 w^2 x_+ x_-} &\wedge \max_{0 \le j \le k} |2j - k| = k \implies \mathrm{rad}(R_k) = \frac{1}{k\sqrt{x_+ x_-}} \ge \frac{2}{k} && [\text{D.AT.9.1}, \text{T.HD.11.1}, \text{AN}] \\
\frac{1}{4} - 4\varepsilon_q(1 - 4\varepsilon_q) = \frac{(8\varepsilon_q - 1)^2}{4} \ge 0 &\implies x_+ x_- \le \frac{1}{4} \implies w_c = \frac{1}{\sqrt{x_+ x_-}} \ge 2 && [\text{D.AT.9.1}, \text{AL}] \\
\frac{W_d}{W_1} = \frac{1/(d^2 x_+ x_-)}{1/(x_+ x_-)} = \frac{1}{d^2} &\wedge \Bigl(\varepsilon_q = \tfrac{1}{8} \implies x_+ x_- = \tfrac{1}{4} \implies W_d = \frac{4}{d^2} \wedge w_d = \frac{2}{d}\Bigr) && [\text{D.AT.9.1}, \text{T.AT.9.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.11.1 [\mathcal{K}_n,N_{\mathrm{EW}},M_{\mathrm{EW}}]
Stmt: \Bigl( \dim\mathcal{K}_3 = 25 \wedge \mathcal{K}_3 \subsetneq \mathcal{K}_{n\ge 4} \wedge \dim\mathcal{K}^{(D^-)} \le 1 \implies \forall n \ge 4 : \dim\mathcal{K}_n = 26 \wedge \bigl(D^- \in \mathcal{A}(n) \iff n \ge 4 \iff 2^{n+1} > C_{\mathfrak q}\bigr) \Bigr) \wedge \Bigl( \dim\mathcal{K}^{(\mathrm{EM})} + \dim F_W = 1 + 3 = 4 = \dim\mathfrak{u}(2) \wedge \sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} \wedge \forall i : W_i\Pi_{\mathcal{V}} = 0 \Bigr) \wedge \Bigl( N_{\mathrm{EW}} := \begin{pmatrix} g & 0 & 0 & 0 \\ 0 & g & 0 & 0 \\ 0 & 0 & g & g' \end{pmatrix} \wedge M_{\mathrm{EW}} := \tfrac{1}{4} N_{\mathrm{EW}}^T N_{\mathrm{EW}} \implies \operatorname{spec}(M_{\mathrm{EW}}) = \Bigl\{\frac{g^2}{4}, \frac{g^2}{4}, 0, \frac{g^2 + g'^2}{4}\Bigr\} \wedge \ker M_{\mathrm{EW}} = \mathrm{span}\{(0, 0, g', -g)\} \wedge A_0 - B_0 = \frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} \Bigr)
Proof:
\[\begin{aligned}
1 \le \dim\mathcal{K}^{(D^-)} \le 1 \implies \dim\mathcal{K}^{(D^-)} = 1 &\implies \forall n \ge 4 : \dim\mathcal{K}_n = 25 + 1 = 26 && [\text{T.QB.1.5}, \text{T.AT.7.1}, \text{AL}] \\
\sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} \wedge W_i\Pi_{\mathcal{V}} = 0 &\wedge N_{\mathrm{EW}}(0, 0, g', -g)^T = 0 \implies \ker M_{\mathrm{EW}} = \ker N_{\mathrm{EW}} = \mathrm{span}\{(0, 0, g', -g)\} && [\text{T.HD.4.2}, \text{LA}] \\
\frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} = \frac{3g^2}{8} - \frac{gg'}{4} + \frac{g'^2}{16} &= \frac{6g^2 + g'^2}{16} - \frac{gg'}{4} = A_0 - B_0 && [\text{D.HD.4.2}, \text{T.HD.4.2}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.11.2 [R_k,B_{\min},R_\theta]
Stmt: \Bigl( \forall k \in \tau_+ : R_k(z) = c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} \frac{a_{k,d}}{1 - d^2 z} \wedge c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} a_{k,d} = 1 \wedge a_{k,k} = 2^{1 - k} \Bigr) \wedge \Bigl( \forall m \in \tau_+ : \bigl(\text{literal cover } R \text{ contains a directed } 2m\text{-cycle} \implies |V(R)| \ge B_{\min}(m)\bigr) \wedge \bigl(|V(R)| = B_{\min}(m) \wedge m \in 2\mathbb{Z} + 1 \implies \exists v \in V(R) : k_v \ge 4\bigr) \Bigr) \wedge \Bigl( R_\theta := \{(0,1),(1,2),(2,3),(3,0),(1,4),(4,3)\} \implies \forall e \in R_\theta : \operatorname{cov}(e) = 1 \wedge |V(R_\theta)| = 5 = B_{\min}(2) \wedge v(R_\theta) = 4^3 = 64 \wedge \max_{v} k_v(R_\theta) = 3 \Bigr)
Proof:
\[\begin{aligned}
\binom{k}{j} = \binom{k}{k - j} \implies \frac{1}{2^k}\sum_{j=0}^{k} \frac{\binom{k}{j}}{1 - (2j - k)^2 z} &= c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} \frac{2^{1 - k}\binom{k}{(k + d)/2}}{1 - d^2 z} \wedge c_k + \sum_d a_{k,d} = \frac{2^k}{2^k} = 1 && [\text{D.AT.11.1}, \text{T.AT.9.2}, \text{CM}] \\
\text{alternation on } 2m\text{-cycle} \implies m\ \text{centres} + m\ \text{hubs},\ \text{each off-cycle centre covers} \le 2\ \text{hub extras} &\implies |V(R)| \ge 2m + \lceil m/2\rceil = B_{\min}(m) && [\text{D.AT.11.1}, \text{T.FR.3.2}, \text{CM}] \\
m \in 2\mathbb{Z} + 1 \implies 2\lceil m/2\rceil = m + 1 > m &\implies \exists\ \text{hub with} \ge 2\ \text{extras} \implies k_v \ge 2 + 2 = 4 && [\text{CM}] \\
R_\theta\ \text{has centres } \{0, 2, 4\}\ \text{and hubs } \{1, 3\}\ \text{of degree } 3 &\implies \operatorname{cov} \equiv 1 \wedge v(R_\theta) = 4^3 = 64 && [\text{T.FR.3.1}, \text{CM}] \quad \blacksquare
\end{aligned}\]

T.AT.11.3 [\widehat{M},\aleph,\langle\aleph\rangle^{(n)}]
Stmt: \Bigl( \forall (q, S)\text{-sector}, \forall w_i > 0 : \langle\widehat{M}\rangle_{q, S} := \frac{\sum_i w_i \widehat{M}(q)}{\sum_i w_i} = -q\hat{\kappa} \implies \delta := \langle\widehat{M}\rangle_{q, S} - \widehat{M}_{\mathrm{tree}}(q) = 0 \Bigr) \wedge \Bigl( w(R, -\sigma) = (-1)^{|R|} w(R, \sigma) \wedge q(c, -\sigma) = -q(c, \sigma) \implies Z_{\mathrm{ncO}}^{\mathrm{amp}}(0, S) = 0 \Bigr) \wedge \Bigl( \forall (R, \sigma) : (-1)^{\aleph(R, \sigma)} = \prod_{\substack{e \in R \\ \operatorname{cov}(e) \in 2\mathbb{Z} + 1}} \sigma_e \wedge \bigl(c\ \text{single open chain} \implies (-1)^{\aleph(c, \sigma)} = (-1)^{|q_{\mathrm{EM}}(c)|}\bigr) \wedge \bigl(c\ \text{single closed chain} \implies (-1)^{\aleph(c, \sigma)} = +1\bigr) \Bigr) \wedge \Bigl( \forall L \ge 3, \forall q : \mathbb{E}_{\sigma | q}[\aleph] = \frac{L - 1}{2} \wedge \langle\aleph\rangle^{(2)}\bigl(\tfrac{1}{2}\bigr)\big|_{|q|=1} = \frac{7}{6} \wedge \langle\aleph\rangle^{(3)}\bigl(\tfrac{1}{2}\bigr)\big|_{|q|=1} = \frac{10}{7} \Bigr)
Proof:
\[\begin{aligned}
\frac{\sum_i w_i (-q\hat{\kappa})}{\sum_i w_i} = -q\hat{\kappa} &\wedge \bigl(|R| \in 2\mathbb{Z} + 1 \implies \operatorname{contrib}_R(0, -\sigma) = -\operatorname{contrib}_R(0, \sigma) \implies Z_{\mathrm{ncO}}^{\mathrm{amp}}(0, S) = 0\bigr) && [\text{D.FR.4.2}, \text{T.AT.10.2}, \text{AL}] \\
(-1)^{\aleph} = \prod_{v \in \mathcal{C}} (-1)^{|f_v|} = \prod_{v \in \mathcal{C}} \sigma_{e_\leftarrow(v)}\sigma_{e_\rightarrow(v)} &= \prod_{e \in R} \sigma_e^{\operatorname{cov}(e)} = \prod_{\operatorname{cov}(e) \text{ odd}} \sigma_e && [\text{T.FR.3.1}, \text{AL}] \\
\text{open chain } L \ge 2 : \operatorname{cov}(e_1) = \operatorname{cov}(e_L) = 1,\ \operatorname{cov}(e_{\mathrm{int}}) = 2 &\implies (-1)^{\aleph} = \sigma_{e_1}\sigma_{e_L} = (-1)^{|q_{\mathrm{EM}}|} && [\text{D.QB.1.4}, \text{AL}] \\
L \ge 3 \implies \forall i \in \{1,\dots,L-1\} : \mathbb{P}(\sigma_{i+1} \neq \sigma_i \mid q) = \tfrac{1}{2} &\implies \mathbb{E}_{\sigma|q}[\aleph] = \frac{L - 1}{2} \implies \langle\aleph\rangle^{(2)}\bigl(\tfrac{1}{2}\bigr) = \frac{7/8}{3/4} = \frac{7}{6} \wedge \langle\aleph\rangle^{(3)}\bigl(\tfrac{1}{2}\bigr) = \frac{5/4}{7/8} = \frac{10}{7} && [\text{D.AT.11.1}, \text{PR}] \quad \blacksquare
\end{aligned}\]

D.AT.12.1 [\sigma^{\mu\nu},P_\pm,\mathsf{S}_i^\pm,\mathcal{D},\mathfrak{F}_{ab},\Sigma_{(ij)},\mathfrak{D}_{\mathrm{floor}}]
Type: \sigma^{\mu\nu}, P_\pm, \mathsf{S}_i^\pm \in \mathfrak{H}(\mathcal{H}_{\mathrm{ext}}) \wedge \mathcal{D} \in \mathrm{End}(\mathcal{H}_{\mathrm{ext}} \otimes \mathbb{C}^2) \wedge \mathfrak{F}_{ab}, \mathfrak{B}_c, \mathfrak{E}_a \in M_2(\mathbb{C}) \wedge \Sigma_{(ij)} \in \mathfrak{H}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) \wedge \mathfrak{D}_{\mathrm{floor}} \in \mathfrak{H}(\mathbb{C}^4 \otimes \mathcal{H}_{\mathrm{ext}} \otimes \mathbb{C}^2)
Sema: \sigma^{\mu\nu} := \tfrac{i}{2}[\gamma_\mu, \gamma_\nu] \wedge (*\sigma)^{\mu\nu} := \tfrac{1}{2}\varepsilon_{\mu\nu\rho\sigma}\sigma^{\rho\sigma} \wedge P_\pm := \tfrac{1}{2}(I_4 \mp \gamma_{\mathcal{F}_0}) \wedge \mathsf{S}_i^\pm := \tfrac{1}{2}\bigl(\sigma^{i4} \pm (*\sigma)^{i4}\bigr) \wedge \mathcal{D} := \sum_{a=1}^{4} \gamma_a \otimes T_a \wedge \mathfrak{F}_{ab} := [T_a, T_b] \wedge \mathfrak{B}_c := \tfrac{1}{2}\varepsilon_{cab}\mathfrak{F}_{ab} \wedge \mathfrak{E}_a := \mathfrak{F}_{a4} \wedge \Sigma_{(ij)} := \sum_{a=1}^{3} \sigma_a^{(i)}\sigma_a^{(j)} \wedge S_a := \tfrac{1}{2}\sum_{i=1}^{n}\sigma_a^{(i)} \wedge \mathfrak{D}_{\mathrm{floor}} := \sum_{\{v,w\}\in E(K_4)}\bigl(E_{vw}\otimes\gamma_{a(e)}(\mathcal{F}_e)\otimes T_e + E_{wv}\otimes\gamma_{a(e)}(\mathcal{F}_e)\otimes T_e^\dagger\bigr)

T.AT.12.1 [\sigma^{\mu\nu},\mathsf{S}_i^\pm]
Stmt: \Bigl( \forall a, b \in \{1,2,3\} : \sigma^{ab} = -2\varepsilon_{abc} W_c^{\mathrm{ext}} \wedge \sigma^{a4} = \sigma_a \otimes \hat{\kappa} = -\tfrac{1}{2}\varepsilon_{abc}\sigma^{bc}\gamma_{\mathcal{F}_0} \wedge \forall F_{\mu\nu} = -F_{\nu\mu} : \sigma^{\mu\nu} F_{\mu\nu} = -4\bigl(\tfrac{1}{2}\varepsilon_{cab} F_{ab}\bigr) W_c^{\mathrm{ext}} + 2 F_{a4}(\sigma_a \otimes \hat{\kappa}) \wedge \mathfrak{T}\bigl(\sigma^{\mu\nu} F_{\mu\nu}\gamma_{\mathcal{F}_0}\bigr) = 0 \Bigr) \wedge \Bigl( \sigma^{\mu\nu}\gamma_{\mathcal{F}_0} = -(*\sigma)^{\mu\nu} \wedge (\sigma^{\mu\nu} F_{\mu\nu})\widehat{M}(c) = q_{\mathrm{EM}}(c)\,\sigma^{\mu\nu}(*F)_{\mu\nu} \Bigr) \wedge \Bigl( \mathsf{S}_i^\pm = \mp(\sigma_i \otimes I_2) P_\pm \wedge [\mathsf{S}_i^\pm, \mathsf{S}_j^\pm] = \mp 2i\varepsilon_{ijk}\mathsf{S}_k^\pm \wedge [\mathsf{S}_i^+, \mathsf{S}_j^-] = 0 \wedge \sum_{i=1}^{3}(\mathsf{S}_i^\pm)^2 = 3 P_\pm \Bigr) \wedge \Bigl( P_\pm W_c^{\mathrm{ext}} P_\pm = W_c^{\mathrm{ext}} P_\pm \wedge P_\pm (\sigma_a \otimes \hat{\kappa}) P_\pm = \mp(\sigma_a \otimes I_2) P_\pm \wedge \hat{\omega}\bigl(P_+ W_c^{\mathrm{ext}} P_+\bigr)\hat{\omega} = +P_- W_c^{\mathrm{ext}} P_- \wedge \hat{\omega}\bigl(P_+ (\sigma_a \otimes \hat{\kappa}) P_+\bigr)\hat{\omega} = -P_- (\sigma_a \otimes \hat{\kappa}) P_- \Bigr)
Proof:
\[\begin{aligned}
\gamma_a\gamma_b = i\varepsilon_{abc}(\sigma_c\otimes I_2) \wedge \gamma_a\gamma_4 = -i(\sigma_a\otimes\sigma_3) &\implies \sigma^{ab} = -2\varepsilon_{abc} W_c^{\mathrm{ext}} \wedge \sigma^{a4} = \sigma_a\otimes\hat{\kappa} = -\tfrac{1}{2}\varepsilon_{abc}\sigma^{bc}\gamma_{\mathcal{F}_0} && [\text{D.AT.10.1}, \text{D.AT.12.1}, \text{LA}] \\
\sigma^{\mu\nu}\gamma_{\mathcal{F}_0} = -(*\sigma)^{\mu\nu} \wedge \widehat{M} = -q_{\mathrm{EM}}\gamma_{\mathcal{F}_0} &\implies (\sigma^{\mu\nu} F_{\mu\nu})\widehat{M} = q_{\mathrm{EM}}\,\sigma^{\mu\nu}(*F)_{\mu\nu} \wedge \mathfrak{T}(\sigma^{\mu\nu} F_{\mu\nu}\gamma_{\mathcal{F}_0}) = 0 && [\text{T.AT.10.2}, \text{LA}] \\
\tfrac{1}{2}\bigl(\sigma_i\otimes\sigma_3 \mp \sigma_i\otimes I_2\bigr) = \mp(\sigma_i\otimes I_2) P_\pm &\implies [\mathsf{S}_i^\pm, \mathsf{S}_j^\pm] = \mp 2i\varepsilon_{ijk}\mathsf{S}_k^\pm \wedge \sum_{i=1}^{3}(\mathsf{S}_i^\pm)^2 = 3 P_\pm && [\text{D.AT.12.1}, \text{LA}] \\
\hat{\omega}\gamma_{\mathcal{F}_0}\hat{\omega} = -\gamma_{\mathcal{F}_0} \implies \hat{\omega} P_+ \hat{\omega} = P_- &\implies \hat{\omega}(P_+ W_c^{\mathrm{ext}} P_+)\hat{\omega} = +P_- W_c^{\mathrm{ext}} P_- \wedge \hat{\omega}(P_+ (\sigma_a\otimes\hat{\kappa}) P_+)\hat{\omega} = -P_- (\sigma_a\otimes\hat{\kappa}) P_- && [\text{D.AT.10.1}, \text{D.AT.12.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.AT.12.2 [\mathcal{D},\mathfrak{F}_{ab},U(\phi,\hat{n})]
Stmt: \Bigl( \forall T_1, \dots, T_4 \in M_2(\mathbb{C}) : \mathcal{D}^2 = I_4 \otimes \Bigl(\sum_{a=1}^{4} T_a^2\Bigr) - \frac{i}{2}\sigma^{\mu\nu}\otimes\mathfrak{F}_{\mu\nu} = I_4\otimes\Bigl(\sum_{a=1}^{4} T_a^2\Bigr) + 2i W_c^{\mathrm{ext}}\otimes\mathfrak{B}_c - i(\sigma_a\otimes\hat{\kappa})\otimes\mathfrak{E}_a \wedge [\mathcal{D}^2, \gamma_{\mathcal{F}_0}\otimes I_2] = 0 \Bigr) \wedge \Bigl( \forall \Theta_1, \Theta_2 \in \mathbb{Z} : \widehat{D}_{\mathrm{drag}}(\Theta) = U\Bigl(\frac{\pi\Theta}{2}, \hat{z}\Bigr) \implies \bigl[\widehat{D}_{\mathrm{drag}}(\Theta_1), \widehat{D}_{\mathrm{drag}}(\Theta_2)\bigr] = 0 \Bigr) \wedge \Bigl( \forall \phi_a, \phi_b \in \mathbb{R}, \forall \hat{n}_a, \hat{n}_b \in S^2 : \bigl[U(\phi_a, \hat{n}_a), U(\phi_b, \hat{n}_b)\bigr] = -2i\sin\phi_a\sin\phi_b\,\bigl((\hat{n}_a\times\hat{n}_b)\cdot\vec{\sigma}\bigr) \Bigr)
Proof:
\[\begin{aligned}
\gamma_a^2 = I_4 \wedge \bigl(a \neq b \implies \gamma_a\gamma_b = -i\sigma^{ab} = -\gamma_b\gamma_a\bigr) &\implies \mathcal{D}^2 = I_4\otimes\sum_{a=1}^{4} T_a^2 + \sum_{a < b}(-i\sigma^{ab})\otimes[T_a, T_b] = I_4\otimes\sum_{a=1}^{4} T_a^2 - \frac{i}{2}\sigma^{\mu\nu}\otimes\mathfrak{F}_{\mu\nu} && [\text{D.AT.12.1}, \text{LA}] \\
-\frac{i}{2}\bigl(-4\mathfrak{B}_c W_c^{\mathrm{ext}} + 2\mathfrak{E}_a(\sigma_a\otimes\hat{\kappa})\bigr) &= 2i W_c^{\mathrm{ext}}\otimes\mathfrak{B}_c - i(\sigma_a\otimes\hat{\kappa})\otimes\mathfrak{E}_a && [\text{T.AT.12.1}, \text{AL}] \\
\bigl[\cos\phi_a I_2 + i\sin\phi_a(\hat{n}_a\cdot\vec{\sigma}),\, \cos\phi_b I_2 + i\sin\phi_b(\hat{n}_b\cdot\vec{\sigma})\bigr] &= -\sin\phi_a\sin\phi_b\bigl(2i(\hat{n}_a\times\hat{n}_b)\cdot\vec{\sigma}\bigr) = -2i\sin\phi_a\sin\phi_b\,\bigl((\hat{n}_a\times\hat{n}_b)\cdot\vec{\sigma}\bigr) && [\text{T.AT.10.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.AT.12.3 [\Sigma_{(ij)},\Pi_k,\mathfrak{D}_{\mathrm{floor}}]
Stmt: \Bigl( \forall n \in \tau_{\ge 2} : \operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \mathrm{span}_{\mathbb{C}}\{\hat{P}_\sigma : \sigma \in S_n\} \wedge \Pi_n = \Pi_{j = n/2} \wedge \forall 1 \le i < j \le n : [\Sigma_{(ij)}, S_a] = 0 \wedge (\Pi_{\mathcal{R}}^{(ij)})^2 = \Pi_{\mathcal{R}}^{(ij)} \wedge \mathfrak{T}\bigl(\Pi_{\mathcal{R}}^{(ij)}\bigr) = 3\cdot 2^{n-2} \wedge \sum_{1 \le i < j \le n} \Sigma_{(ij)} = 2 S_{\mathrm{tot}}^2 - \frac{3n}{2} I_{2^n} \Bigr) \wedge \Bigl( V := I_2 \otimes \begin{pmatrix} 1 & 1 \\ -i & i \end{pmatrix} \wedge \Phi(M) := V M V^{-1} \implies (V\otimes I_2)\mathcal{D}(\mathcal{F}, T)(V^{-1}\otimes I_2) = \mathcal{D}(\Phi\mathcal{F}, T) \Bigr) \wedge \Bigl( \forall T_e \in \mathrm{U}(2) : \mathfrak{D}_{\mathrm{floor}}^\dagger = \mathfrak{D}_{\mathrm{floor}} \wedge \bigl(\text{seed-only lift} \implies \Gamma := I_4\otimes\gamma_{\mathcal{F}_0}\otimes I_2 \wedge \{\mathfrak{D}_{\mathrm{floor}}, \Gamma\} = 0 \wedge \Gamma^2 = I_{32}\bigr) \wedge \mathfrak{D}_{\mathrm{floor}}^2 = 3 I_{32} + \sum_{v \neq z} E_{vz}\otimes\sum_{w \notin \{v, z\}} \gamma_{a(vw)}\gamma_{a(wz)}\otimes T_{vw} T_{wz} \Bigr)
Proof:
\[\begin{aligned}
\dim\mathrm{span}\{\hat{P}_\sigma : \sigma \in S_n\} = C_n = \dim\operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) &\implies \operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \mathrm{span}\{\hat{P}_\sigma\} \wedge \Pi_n = \Pi_{j=n/2} && [\text{T.HD.13.2}, \text{T.AT.8.3}, \text{SC}] \\
S_{\mathrm{tot}}^2 = \frac{1}{4}\sum_{a=1}^{3}\Bigl(n I_{2^n} + 2\sum_{i < j} \sigma_a^{(i)}\sigma_a^{(j)}\Bigr) = \frac{3n}{4} I_{2^n} + \frac{1}{2}\sum_{i < j}\Sigma_{(ij)} &\implies \sum_{i < j}\Sigma_{(ij)} = 2 S_{\mathrm{tot}}^2 - \frac{3n}{2} I_{2^n} && [\text{D.AT.12.1}, \text{LA}] \\
\forall \{v, w\} \in E(K_4) : \gamma_{a(e)}^2 = I_4 \wedge T_e T_e^\dagger = I_2 \wedge \deg_{K_4}(v) = 3 &\implies \mathfrak{D}_{\mathrm{floor}}^2 = 3 I_{32} + \sum_{v \neq z} E_{vz}\otimes\sum_{w \notin \{v, z\}}\gamma_{a(vw)}\gamma_{a(wz)}\otimes T_{vw} T_{wz} && [\text{D.AT.12.1}, \text{T.AT.10.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]
D.IT.0.1 [S_{\mathrm{inv}},g,g_\varepsilon,g_\delta,\delta_{\mathrm{sh}},E_{\mathrm{int}}^{\mathrm{disj}},E_{\mathrm{int}}^{\mathrm{tree}}]
Type: S_{\mathrm{inv}} : [0, 1] \to \mathbb{R}_{\ge 0} \wedge g, g_\varepsilon, g_\delta, E_{\mathrm{int}}^{\mathrm{disj}}, E_{\mathrm{int}}^{\mathrm{tree}} : \tau \to \tau \wedge \delta_{\mathrm{sh}} : \tau_{\ge 2} \to \mathbb{Q}
Sema: S_{\mathrm{inv}}(p) := S_{\mathrm{raw}}\Bigl(p\frac{\Pi_{\mathcal{R}}}{3} + (1 - p)\Pi_{\mathcal{V}}\Bigr) \wedge g(N) := \sum_{\substack{a, b \in \tau \\ 2a + 3b = N}} \frac{N!}{a!\, 2^a\, b!\, 6^b} \wedge g_\varepsilon(N) := \begin{cases} G_\varepsilon(N/3) & 3 \mid N \\ 0 & 3 \nmid N \end{cases} \wedge g_\delta(N) := g(N) - g_\varepsilon(N) \wedge \delta_{\mathrm{sh}}(N) := \frac{g_\delta(N)}{g(N)} \wedge E_{\mathrm{int}}^{\mathrm{disj}}(k) := 6(k + 1) \wedge E_{\mathrm{int}}^{\mathrm{tree}}(k) := 8k + 6

T.IT.0.1 [S_{\mathrm{inv}},N_4,N_2,\ln 1280]
Stmt: \Bigl( \forall L \in \tau_{\ge 2} : \bigl|\{\sigma \in \{\pm 1\}^L : \forall v \in \mathrm{int}, f_v = 0\}\bigr| = 2 \wedge k_{\mathrm{crit}}(2) = 2\ln 2 = \ln 4 > 1 \Bigr) \wedge \Bigl( \forall p \in (0, 1) : S_{\mathrm{inv}}(p) = p\ln 3 - p\ln p - (1 - p)\ln(1 - p) \le \ln 4 \wedge \bigl(S_{\mathrm{inv}}(p) = \ln 4 \iff p = \tfrac{3}{4}\bigr) \Bigr) \wedge \Bigl( \forall m \in \tau_+ : \frac{N_4(2m)}{N_2(2m)} = 4^{m - 1} + 1 \wedge N_4(4) = 40 \neq 4 = N_2(2)^2 \Bigr) \wedge \Bigl( \forall t \in \mathbb{Q}_{\ge 0} : \frac{\ln 1280}{\ln 960 + t\ln 2} \notin \mathbb{Q} \Bigr)
Proof:
\[\begin{aligned}
\forall v \in \mathrm{int} : f_v = 0 \iff \sigma_1 = \dots = \sigma_L &\wedge 4 > e \implies k_{\mathrm{crit}}(2) = 2\ln 2 = \ln 4 > 1 && [\text{T.AT.8.1}, \text{T.HD.15.2}, \text{AN}] \\
S_{\mathrm{inv}}'(p) = \ln\frac{3(1 - p)}{p} \wedge S_{\mathrm{inv}}''(p) = -\frac{1}{p(1 - p)} < 0 &\implies \arg\max_{p \in [0, 1]} S_{\mathrm{inv}}(p) = \Bigl\{\frac{3}{4}\Bigr\} \wedge S_{\mathrm{inv}}\Bigl(\frac{3}{4}\Bigr) = \ln 4 && [\text{D.IT.0.1}, \text{AN}] \\
N_4(2m) = \frac{2\cdot 4^{2m} + 8\cdot 2^{2m}}{16} = 2^{2m - 1}(4^{m - 1} + 1) &\wedge N_2(2m) = 2^{2m - 1} \implies \frac{N_4(2m)}{N_2(2m)} = 4^{m - 1} + 1 && [\text{D.AT.9.1}, \text{T.AT.9.2}, \text{AL}] \\
\frac{\ln 1280}{\ln 960 + (r/s)\ln 2} = \frac{p}{q} \implies 2^{8sq - (6s + r)p} 3^{-sp} 5^{s(q - p)} = 1 &\implies p = 0 \wedge q = 0 \implies \bot && [\text{T.HD.8.4}, \text{NT}] \quad \blacksquare
\end{aligned}\]

T.IT.0.2 [g,g_\varepsilon,g_\delta,\delta_{\mathrm{sh}}]
Stmt: \Bigl( g(0) = 1 \wedge g(1) = 0 \wedge g(2) = 1 \wedge \forall N \ge 3 : g(N) = (N - 1) g(N - 2) + \binom{N - 1}{2} g(N - 3) \Bigr) \wedge \Bigl( \bigl(g(N)\bigr)_{N=2}^{9} = (1, 1, 3, 10, 25, 105, 385, 1540) \wedge g(12) = 164395 \wedge \bigl(\forall N \ge 2 : g_\varepsilon(N) > 0 \iff 3 \mid N\bigr) \Bigr) \wedge \Bigl( g_\delta(3) = 0 \wedge g_\delta(4) = 3 \wedge g_\delta(5) = 10 \wedge \bigl(\delta_{\mathrm{sh}}(3(k + 1))\bigr)_{k=0}^{3} = \Bigl(0, \frac{3}{5}, \frac{9}{11}, \frac{387}{427}\Bigr) \Bigr) \wedge \Bigl( \forall k \in \tau, \forall Q \in \{-3(k+1),\dots,3(k+1)\} : \bigl(W_3^{*(k+1)}\bigr)(Q) = \binom{6(k + 1)}{Q + 3(k + 1)} = W_{3(k+1)}(Q) \Bigr)
Proof:
\[\begin{aligned}
\text{element } N \text{ in } 2\text{-block } (N-1)\text{ ways} \vee 3\text{-block } \binom{N-1}{2}\text{ ways} &\implies g(N) = (N - 1)g(N - 2) + \binom{N - 1}{2} g(N - 3) && [\text{D.IT.0.1}, \text{CM}] \\
\bigl(G_\varepsilon(m)\bigr)_{m=1}^{4} = (1, 10, 280, 15400) &\implies \Bigl(\frac{0}{1}, \frac{15}{25}, \frac{1260}{1540}, \frac{148995}{164395}\Bigr) = \Bigl(0, \frac{3}{5}, \frac{9}{11}, \frac{387}{427}\Bigr) && [\text{D.IT.0.1}, \text{T.AT.0.1}, \text{AL}] \\
\bigl((2 + z + z^{-1})^3\bigr)^{k + 1} = (2 + z + z^{-1})^{3(k + 1)} = \frac{(z + 1)^{6(k + 1)}}{z^{3(k + 1)}} &\implies \bigl(W_3^{*(k+1)}\bigr)(Q) = \binom{6(k + 1)}{Q + 3(k + 1)} = W_{3(k+1)}(Q) && [\text{T.HD.11.3}, \text{CM}] \quad \blacksquare
\end{aligned}\]

T.IT.0.3 [W_5,W_6,\mathcal{K}_\Sigma]
Stmt: \Bigl( W_5(0) = 252 \wedge \sum_{Q=-5}^{5} W_5(Q) = 4^5 = 1024 \wedge W_6(0) = 924 \wedge \sum_{Q=-6}^{6} W_6(Q) = 4^6 = 4096 \Bigr) \wedge \Bigl( \forall N \in \tau_+, \forall Q \in \{-N,\dots,N\} : W_{N+1}(Q) = W_N(Q - 1) + 2 W_N(Q) + W_N(Q + 1) > W_N(Q) \Bigr) \wedge \Bigl( \dim\mathcal{K}_\Sigma = 9 + \chi_{\mathrm{EM}} + 8\chi_{\mathrm{strong}} \in \{9, 10, 17, 18\} \wedge \bigl(\text{sealed EM-active } \Sigma \implies \dim\mathcal{K}_\Sigma = 18\bigr) \wedge D_\tau(2) = 8 \wedge D_\tau(3) = 16 = C_{\mathfrak q} < 32 = D_\tau(4) \Bigr)
Proof:
\[\begin{aligned}
W_5(0) = \binom{10}{5} = 252 \wedge W_6(0) = \binom{12}{6} = 924 &\wedge \sum_{Q=-N}^{N} W_N(Q) = 4^N && [\text{T.HD.11.3}, \text{CM}] \\
(2 + z + z^{-1})^{N+1} = (z^{-1} + 2 + z)(2 + z + z^{-1})^N &\implies W_{N+1}(Q) = W_N(Q-1) + 2W_N(Q) + W_N(Q+1) \ge 2W_N(Q) > W_N(Q) && [\text{D.HD.11.2}, \text{AL}] \\
\dim(G \oplus W \oplus H) = 5 + 3 + 1 = 9 \wedge \dim\mathcal{K}^{(\mathrm{EM})} = 1 \wedge \dim\mathcal{K}^{(\mathrm{strong})} = 8 &\implies \dim\mathcal{K}_\Sigma = 9 + \chi_{\mathrm{EM}} + 8\chi_{\mathrm{strong}} \le 18 && [\text{T.QB.1.5}, \text{T.AT.7.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

D.IT.1.1 [W_9^{\mathrm{nuc}},\lambda_{\mathrm{K}},Q_\beta,E_\ell^{\max},\Delta M_{\mathrm{tree}}]
Type: W_9^{\mathrm{nuc}} : \{0, 1, 2, 3\} \to \tau_+ \wedge \lambda_{\mathrm{K}} : \mathbb{R}^3 \to \mathbb{R} \wedge Q_\beta, E_\ell^{\max}, \Delta M_{\mathrm{tree}} \in \mathbb{R}
Sema: W_9^{\mathrm{nuc}}(Q) := \binom{3}{Q}\, W_3(+1)^Q W_3(0)^{3 - Q} \wedge \lambda_{\mathrm{K}}(x, y, z) := x^2 + y^2 + z^2 - 2xy - 2xz - 2yz \wedge Q_\beta := m_T - m_{\mathrm{He}} - m_\ell - m_\nu \wedge E_\ell^{\max} := \frac{m_T^2 + m_\ell^2 - (m_{\mathrm{He}} + m_\nu)^2}{2 m_T} \wedge \Delta M_{\mathrm{tree}}(k) := \bigl(E_{\mathrm{int}}^{\mathrm{tree}}(k) - E_{\mathrm{int}}^{\mathrm{disj}}(k)\bigr)\frac{\ln 2}{\mathfrak{h}_0}

T.IT.1.1 [W_9,W_9^{\mathrm{nuc}},W_{12},\lambda_{\mathrm{K}},Q_\beta]
Stmt: \Bigl( W_9(+1) = \binom{18}{10} = 43758 \wedge W_9(+2) = \binom{18}{11} = 31824 \wedge \frac{W_9(+1)}{W_9(+2)} = \frac{11}{8} \wedge W_9(0) = 48620 \wedge \sum_{Q=-9}^{9} W_9(Q) = 4^9 = 262144 \Bigr) \wedge \Bigl( \bigl(W_9^{\mathrm{nuc}}(Q)\bigr)_{Q=0}^{3} = (8000, 18000, 13500, 3375) \wedge \frac{W_9^{\mathrm{nuc}}(+1)}{W_9(+1)} = \frac{1000}{2431} < \frac{1}{2} \wedge \frac{W_9^{\mathrm{nuc}}(+2)}{W_9(+2)} = \frac{375}{884} < \frac{1}{2} \Bigr) \wedge \Bigl( \Bigl(\frac{g_\delta(3(k+1))}{g_\varepsilon(3(k+1))}\Bigr)_{k=0}^{3} = \Bigl(0, \frac{3}{2}, \frac{9}{2}, \frac{387}{40}\Bigr) \wedge W_{12}(0) = \binom{24}{12} = 2704156 \wedge \sum_{Q=-12}^{12} W_{12}(Q) = 4^{12} = 16777216 \wedge \frac{g_\varepsilon(12)}{g(12)} = \frac{40}{427} \Bigr) \wedge \Bigl( \forall m_T, m_\ell > 0 : E_d := \frac{2 m_T^2 - m_\ell^2}{2 m_T} \implies E_d - m_T = -\frac{m_\ell^2}{2 m_T} < 0 \wedge \lambda_{\mathrm{K}}(m_T^2, m_T^2, m_\ell^2) = m_\ell^2(m_\ell^2 - 4 m_T^2) \wedge \bigl(m_\ell \ge 2 m_T \implies E_d \le -m_T < 0\bigr) \Bigr) \wedge \Bigl( m_T = m_{\mathrm{He}} \wedge m_\ell \ge \frac{2\ln 2}{\mathfrak{h}_0} \wedge m_\nu \ge 0 \implies Q_\beta \le -\frac{2\ln 2}{\mathfrak{h}_0} < 0 \wedge \Bigl(m_T = \frac{18\ln 2}{\mathfrak{h}_0} \implies \frac{7}{4} m_T^2 = 567\Bigl(\frac{\ln 2}{\mathfrak{h}_0}\Bigr)^2 \wedge \frac{3}{8} m_T = \frac{27\ln 2}{4\mathfrak{h}_0}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\binom{18}{10} = 43758 = 11\cdot 3978 \wedge \binom{18}{11} = 31824 = 8\cdot 3978 &\implies \frac{W_9(+1)}{W_9(+2)} = \frac{11}{8} \wedge \sum_{Q=-9}^{9} W_9(Q) = 4^9 = 262144 && [\text{T.HD.11.3}, \text{CM}] \\
W_3(0) = 20 \wedge W_3(+1) = 15 \implies \bigl(W_9^{\mathrm{nuc}}(Q)\bigr)_{Q=0}^{3} = (8000, 18000, 13500, 3375) &\implies \frac{18000}{43758} = \frac{1000}{2431} < \frac{1}{2} \wedge \frac{13500}{31824} = \frac{375}{884} < \frac{1}{2} && [\text{D.IT.1.1}, \text{T.AT.9.1}, \text{AL}] \\
\Bigl(\frac{0}{1}, \frac{15}{10}, \frac{1260}{280}, \frac{148995}{15400}\Bigr) = \Bigl(0, \frac{3}{2}, \frac{9}{2}, \frac{387}{40}\Bigr) &\wedge \frac{15400}{164395} = \frac{40}{427} \wedge W_{12}(0) = \binom{24}{12} = 2704156 && [\text{T.IT.0.2}, \text{T.HD.11.3}, \text{CM}] \\
E_d = m_T - \frac{m_\ell^2}{2 m_T} \implies E_d - m_T = -\frac{m_\ell^2}{2 m_T} < 0 &\wedge \lambda_{\mathrm{K}}(m_T^2, m_T^2, m_\ell^2) = m_\ell^4 - 4 m_T^2 m_\ell^2 = m_\ell^2(m_\ell^2 - 4 m_T^2) && [\text{D.IT.1.1}, \text{T.HD.5.1}, \text{AL}] \\
m_T = m_{\mathrm{He}} \implies Q_\beta = -(m_\ell + m_\nu) \le -\frac{2\ln 2}{\mathfrak{h}_0} < 0 &\wedge \frac{7}{4}\cdot 18^2 = 567 \wedge \frac{3}{8}\cdot 18 = \frac{27}{4} && [\text{D.IT.1.1}, \text{T.HD.4.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.IT.1.2 [E_{\mathrm{int}}^{\mathrm{disj}},E_{\mathrm{int}}^{\mathrm{tree}},\Delta M_{\mathrm{tree}}]
Stmt: \Bigl( \forall \sigma_{q_1}, \sigma_{p_2} \in \{\pm 1\} : q(e_{12}) + q(\bar{e}_{12}) = \frac{\sigma_{q_1} - \sigma_{p_2}}{2} + \frac{\sigma_{p_2} - \sigma_{q_1}}{2} = 0 \wedge d_{12} = 0 \implies \varepsilon(e_{12}, \bar{e}_{12}) = (-1)^{d_{12}} = +1 \Bigr) \wedge \Bigl( \forall k \in \tau : E_{\mathrm{int}}^{\mathrm{disj}}(k) - 6(k + 1) = 0 \wedge E_{\mathrm{int}}^{\mathrm{tree}}(k) - E_{\mathrm{int}}^{\mathrm{disj}}(k) = 2k \wedge \Delta M_{\mathrm{tree}}(k) = \frac{2k\ln 2}{\mathfrak{h}_0} \wedge \bigl(k \ge 1 \implies \Delta M_{\mathrm{tree}}(k) > 0\bigr) \Bigr) \wedge \Bigl( \forall \varepsilon_q \in (0, \tfrac{1}{4}) : \mathcal{B}_{\mathrm{ens}}^{(2)} = -\frac{16\varepsilon_q\ln 2}{(1 + 4\varepsilon_q)\mathfrak{h}_0} < 0 \wedge D_\tau(4) = 32 > 16 = C_{\mathfrak q} \wedge O(4) = 16 \Bigr)
Proof:
\[\begin{aligned}
\frac{\sigma_{q_1} - \sigma_{p_2}}{2} + \frac{\sigma_{p_2} - \sigma_{q_1}}{2} = 0 &\wedge (-1)^0 = +1 && [\text{D.QB.1.4}, \text{T.HD.13.2}, \text{AL}] \\
(8k + 6) - 6(k + 1) = 2k &\implies \Delta M_{\mathrm{tree}}(k) = \frac{2k\ln 2}{\mathfrak{h}_0} > 0\ (k \ge 1) && [\text{D.IT.0.1}, \text{D.IT.1.1}, \text{AL}] \\
u = 4\varepsilon_q \in (0, 1) \implies \mathcal{B}_{\mathrm{ens}}^{(2)} = -\frac{4u\ln 2}{(1 + u)\mathfrak{h}_0} = -\frac{16\varepsilon_q\ln 2}{(1 + 4\varepsilon_q)\mathfrak{h}_0} < 0 &\wedge 2^{4 + 1} = 32 > 16 \implies O(4) = 16 && [\text{T.HD.15.1}, \text{T.AT.7.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

D.IT.2.1 [T_3,E_{\mathrm{int}}^{\mathrm{glue}}]
Type: T_3 : \{-3,\dots,3\} \to \tau_+ \wedge E_{\mathrm{int}}^{\mathrm{glue}} : \tau^3 \to \mathbb{Z}
Sema: T_3(Q) := \bigl|\{(q_1, q_2, q_3) \in \{-1, 0, +1\}^3 : q_1 + q_2 + q_3 = Q\}\bigr| \wedge E_{\mathrm{int}}^{\mathrm{glue}}(E_1, E_2, E_G) := E_1 + E_2 - E_G

T.IT.2.1 [g,T_3,E_{\mathrm{int}}^{\mathrm{glue}},Z^{\mathrm{amp}}]
Stmt: \Bigl( \bigl\{(a, b) \in \tau^2 : 2a + 3b = 4\bigr\} = \{(2, 0)\} \wedge g(4) = g_\delta(4) = 3 \wedge g_\varepsilon(4) = 0 \Bigr) \wedge \Bigl( \bigl\{(a, b) \in \tau^2 : 2a + 3b = 5\bigr\} = \{(1, 1)\} \wedge g(5) = g_\delta(5) = 10 \wedge g_\varepsilon(5) = 0 \Bigr) \wedge \Bigl( \bigl\{(a, b) \in \tau^2 : 2a + 3b = 6\bigr\} = \{(3, 0), (0, 2)\} \wedge g_\delta(6) = 15 \wedge g_\varepsilon(6) = 10 \wedge g(6) = 25 \Bigr) \wedge \Bigl( \bigl(T_3(Q)\bigr)_{Q=-3}^{3} = (1, 3, 6, 7, 6, 3, 1) \wedge \sum_{Q=-3}^{3} T_3(Q) = 27 \wedge T_3(+1) = 3 + 3 = 6 \Bigr) \wedge \Bigl( E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, 0) = 12 \wedge E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, 2) = 10 \wedge \frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} \Bigr)
Proof:
\[\begin{aligned}
2a + 3b = 4 \implies (a, b) = (2, 0) \implies g(4) = \frac{4!}{2!\, 2^2} = 3 &\wedge 2a + 3b = 5 \implies (a, b) = (1, 1) \implies g(5) = \frac{5!}{1!\, 2\cdot 1!\, 6} = 10 && [\text{D.IT.0.1}, \text{CM}] \\
2a + 3b = 6 \implies (a, b) \in \{(3, 0), (0, 2)\} &\implies g_\delta(6) = \frac{6!}{3!\, 2^3} = 15 \wedge g_\varepsilon(6) = \frac{6!}{2!\, 6^2} = 10 && [\text{D.IT.0.1}, \text{CM}] \\
(z^{-1} + 1 + z)^3 = z^{-3} + 3 z^{-2} + 6 z^{-1} + 7 + 6 z + 3 z^2 + z^3 &\implies T_3(+1) = \bigl|\{(+1,0,0)_{\mathrm{perm}}\}\bigr| + \bigl|\{(+1,+1,-1)_{\mathrm{perm}}\}\bigr| = 3 + 3 = 6 && [\text{D.IT.2.1}, \text{CM}] \\
\gcd(5336, 1196) = 92 \wedge \gcd(4796, 802) = 2 &\implies \frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} && [\text{NT}] \quad \blacksquare
\end{aligned}\]

T.IT.2.2 [Q_{\mathrm{corr}},\Delta x_{\mathrm{B}},\varepsilon,\ln 1280]
Stmt: \Bigl( m_n = m_p = \frac{6\ln 2}{\mathfrak{h}_0} \wedge m_\ell \ge \frac{2\ln 2}{\mathfrak{h}_0} \wedge m_\nu \ge 0 \wedge \Delta m_{\mathrm{EM}} > 0 \implies Q_{\mathrm{corr}} := -(\Delta m_{\mathrm{EM}} + m_\ell + m_\nu) < -(m_\ell + m_\nu) \le -\frac{2\ln 2}{\mathfrak{h}_0} < 0 \Bigr) \wedge \Bigl( \forall E_{\mathrm{int}} \in \tau_+ : \Delta x_{\mathrm{B}}(E_{\mathrm{int}})\cdot r_s(E_{\mathrm{int}}) = \frac{\mathfrak{h}_0^2}{2\ln 2} \Bigr) \wedge \Bigl( \forall A \in \tau_+ : \bigl(\varepsilon(\Sigma_A) = (-1)^A = +1 \iff A \in 2\mathbb{Z}\bigr) \wedge \bigl(\varepsilon(\Sigma_2) = +1 \wedge 3\cdot 2 = 6 \not\equiv 0 \pmod{4}\bigr) \wedge g_\varepsilon(12) = 15400 < 148995 = g_\delta(12) \Bigr) \wedge \Bigl( \forall a, b, c \in \mathbb{Z} : \bigl(2^a 3^b 5^c = 1 \iff a = b = c = 0\bigr) \wedge \frac{1280}{960} = \frac{4}{3} \in \mathbb{Q} \wedge \frac{\ln 1280}{\ln 960} \notin \mathbb{Q} \Bigr)
Proof:
\[\begin{aligned}
\Delta m_{\mathrm{EM}} > 0 \wedge m_\ell \ge \frac{2\ln 2}{\mathfrak{h}_0} \wedge m_\nu \ge 0 &\implies -(\Delta m_{\mathrm{EM}} + m_\ell + m_\nu) < -(m_\ell + m_\nu) \le -\frac{2\ln 2}{\mathfrak{h}_0} < 0 && [\text{T.HD.5.2}, \text{T.IT.1.1}, \text{AL}] \\
\Delta x_{\mathrm{B}}(E_{\mathrm{int}})\cdot r_s(E_{\mathrm{int}}) = \frac{\mathfrak{h}_0}{E_{\mathrm{int}}\ln 2}\cdot\frac{\mathfrak{h}_0 E_{\mathrm{int}}}{2} &= \frac{\mathfrak{h}_0^2}{2\ln 2} && [\text{D.HD.2.1}, \text{AL}] \\
\varepsilon(\Sigma_A) = (-1)^A \wedge 6 \bmod 4 = 2 &\wedge g_\varepsilon(12) = 15400 < 148995 = g_\delta(12) && [\text{T.AT.0.1}, \text{T.IT.0.2}, \text{NT}] \\
1280 = 2^8\cdot 5 \wedge 960 = 2^6\cdot 3\cdot 5 &\implies \frac{1280}{960} = \frac{4}{3} \wedge \frac{\ln 1280}{\ln 960} \notin \mathbb{Q} && [\text{T.IT.0.1}, \text{NT}] \quad \blacksquare
\end{aligned}\]
D.IT.3.1 [M_H,v_\mu,C_{\mu\nu},M_\times,S_\times,T_\times,M_{\mathrm{ion}}]
Type: M_H, M_\times, M_{\mathrm{ion}} \in M_2(\mathbb{C}) \wedge v_\mu, C_{\mu\nu} \in \mathbb{C} \wedge S_\times, T_\times \in M_4(\mathbb{C})
Sema: M_H := \begin{pmatrix} m_L & w \\ \bar{w} & m_S \end{pmatrix}\ (w = a + bi = m_{\mathrm{off}} e^{i\Delta\theta}) \wedge v_\mu(M) := \mathfrak{T}(M\sigma_\mu) \wedge C_{\mu\nu}(M) := \mathfrak{T}\bigl((M \otimes M)(\sigma_\mu \otimes \sigma_\nu)\bigr) \wedge M_\times := \begin{pmatrix} m_L & \rho_{\mathrm{B}} \\ \varepsilon_q & m_S \end{pmatrix} \wedge S_\times := \tfrac{1}{2}\bigl(M_\times^{\otimes 2} + (M_\times^{\otimes 2})^T\bigr) \wedge T_\times := \tfrac{1}{2}\bigl(M_\times^{\otimes 2} - (M_\times^{\otimes 2})^T\bigr) \wedge M_{\mathrm{ion}}(N, n_e) := \begin{pmatrix} 8N\varepsilon_0 n_e & \rho_0 N \\ \varepsilon_0 n_e & m_0 n_e \end{pmatrix}

T.IT.3.1 [\nu_\Gamma,W_i^{\mathrm{ext}},M_H,C_{\mu\nu}]
Stmt: \Bigl( \forall (R, \sigma) : |G(e)| = 1 \wedge |\mathcal{J}(C)| = 1 \implies |w(R, \sigma)|^2 = 1 \wedge \nu_\Gamma(R) := \sum_{\sigma \in \{\pm 1\}^{|R|}} |w(R, \sigma)|^2 = 2^{|R|} \Bigr) \wedge \Bigl( P_{L/R} := \tfrac{1}{2}(I_2 \mp \sigma_3) \implies \forall i \in \{1,2,3\} : \bigl[W_i^{\mathrm{ext}}, I_2 \otimes P_{L/R}\bigr] = 0 \Bigr) \wedge \Bigl( M_H = M_H^\dagger \wedge \bigl(v_\mu(M_H)\bigr)_{\mu=0}^{3} = (m_L + m_S, 2a, -2b, m_L - m_S) \in \mathbb{R}^4 \wedge M_H = \tfrac{1}{2}\sum_{\mu=0}^{3} v_\mu(M_H)\sigma_\mu \wedge \det(\lambda I_2 - M_H) = \lambda^2 - (m_L + m_S)\lambda + (m_L m_S - |w|^2) \Bigr) \wedge \Bigl( \forall \mu, \nu \in \{0..3\} : C_{\mu\nu}(M_H) = v_\mu(M_H) v_\nu(M_H) \wedge C_{11}(M_H) + C_{22}(M_H) = 4|w|^2 \wedge C_{03}(M_H) = m_L^2 - m_S^2 \wedge C_{12}(M_H) = -2 m_{\mathrm{off}}^2 \sin(2\Delta\theta) \Bigr)
Proof:
\[\begin{aligned}
\bigl|(-1)^{\aleph(\sigma, C)}\bigr|^2 = 1 &\implies \nu_\Gamma(R) = \sum_{\sigma \in \{\pm 1\}^{|R|}} 1 = 2^{|R|} && [\text{D.FR.4.2}, \text{AL}] \\
\bigl[\tfrac{1}{2}\sigma_i \otimes I_2,\, I_2 \otimes P_{L/R}\bigr] &= \tfrac{1}{2}[\sigma_i, I_2] \otimes P_{L/R} = 0 && [\text{D.AT.10.1}, \text{LA}] \\
\mathfrak{T}(M_H \sigma_1) = w + \bar{w} = 2a \wedge \mathfrak{T}(M_H \sigma_2) = i(w - \bar{w}) = -2b &\implies M_H = \tfrac{1}{2}\sum_{\mu=0}^{3} v_\mu(M_H)\sigma_\mu && [\text{D.IT.3.1}, \text{LA}] \\
\mathfrak{T}\bigl((M_H \sigma_\mu) \otimes (M_H \sigma_\nu)\bigr) = \mathfrak{T}(M_H \sigma_\mu)\mathfrak{T}(M_H \sigma_\nu) = v_\mu v_\nu &\implies C_{11} + C_{22} = 4(a^2 + b^2) = 4|w|^2 \wedge C_{12} = -4ab = -2 m_{\mathrm{off}}^2\sin(2\Delta\theta) && [\text{D.IT.3.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.IT.3.2 [M_\times,S_\times,T_\times,F]
Stmt: \Bigl( [m_L] = [m_S] = +\tfrac{1}{2} \wedge [\rho_{\mathrm{B}}] = [\varepsilon_q] = 0 \implies [m_L m_S] = +1 \neq 0 = [\rho_{\mathrm{B}}\varepsilon_q] \wedge \Bigl[\frac{\rho_{\mathrm{B}}\varepsilon_q}{m_L m_S}\Bigr] = -1 \Bigr) \wedge \Bigl( \iota(\rho_{\mathrm{B}}) := \varepsilon_q \wedge \iota(\varepsilon_q) := \rho_{\mathrm{B}} \implies \iota(M_\times) = M_\times^T \wedge \iota(S_\times) = +S_\times \wedge \iota(T_\times) = -T_\times \wedge \bigl(v_\mu(M_\times)\bigr)_{\mu=0}^{3} = \bigl(m_L + m_S,\, \rho_{\mathrm{B}} + \varepsilon_q,\, i(\rho_{\mathrm{B}} - \varepsilon_q),\, m_L - m_S\bigr) \wedge C_{11}(M_\times) + C_{22}(M_\times) = 4\rho_{\mathrm{B}}\varepsilon_q \Bigr) \wedge \Bigl( J_2^T = +J_2 \wedge K_1^T = +K_1 \wedge K_3^T = +K_3 \wedge W_2^T = -W_2 \wedge \bigl\{\sigma^{\mu\nu} : (\sigma^{\mu\nu})^T = -\sigma^{\mu\nu}\bigr\} = \{\sigma^{13}, \sigma^{24}\} \wedge F\sigma^{12} F = -(I_2 \otimes \sigma_3) \notin \mathrm{span}\{\sigma^{\mu\nu}\} \Bigr)
Proof:
\[\begin{aligned}
[m_L m_S] = \tfrac{1}{2} + \tfrac{1}{2} = +1 \neq 0 = [\rho_{\mathrm{B}}\varepsilon_q] &\implies \Bigl[\frac{\rho_{\mathrm{B}}\varepsilon_q}{m_L m_S}\Bigr] = 0 - 1 = -1 && [\text{T.BO.0.10}, \text{T.HD.7.3}, \text{AL}] \\
\iota(M_\times) = M_\times^T \implies \iota(M_\times^{\otimes 2}) = (M_\times^{\otimes 2})^T &\implies \iota(S_\times) = +S_\times \wedge \iota(T_\times) = -T_\times && [\text{D.IT.3.1}, \text{LA}] \\
v_1(M_\times)^2 + v_2(M_\times)^2 = (\rho_{\mathrm{B}} + \varepsilon_q)^2 - (\rho_{\mathrm{B}} - \varepsilon_q)^2 &= 4\rho_{\mathrm{B}}\varepsilon_q && [\text{D.IT.3.1}, \text{T.IT.3.1}, \text{AL}] \\
\sigma_0^T = \sigma_0 \wedge \sigma_1^T = \sigma_1 \wedge \sigma_2^T = -\sigma_2 \wedge \sigma_3^T = \sigma_3 &\implies J_2^T = J_2 \wedge K_1^T = K_1 \wedge K_3^T = K_3 \wedge W_2^T = -W_2 \wedge F(-\sigma_3\otimes I_2)F = -(I_2\otimes\sigma_3) && [\text{T.AT.5.1}, \text{T.AT.12.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.IT.3.3 [E_{\mathrm{int}}^{\mathrm{disj}},M_{\mathrm{ion}},S_\times,T_\times]
Stmt: \Bigl( \forall k \in \tau : N := 3(k + 1) \implies E_{\mathrm{int}}^{\mathrm{disj}}(k) = 6(k + 1) = 2N \Bigr) \wedge \Bigl( M_{\mathrm{ion}}(N, 0)^2 = 0 \wedge \det\bigl(\lambda I_4 - M_{\mathrm{ion}}(N, 0)^{\otimes 2}\bigr) = \lambda^4 \wedge \operatorname{tr}\bigl(M_{\mathrm{ion}}(N, 1)\bigr) = 8N\varepsilon_0 + m_0 \wedge \det\bigl(M_{\mathrm{ion}}(N, 1)\bigr) = N\varepsilon_0(8m_0 - \rho_0) \wedge \operatorname{tr}\bigl(M_{\mathrm{ion}}^{\otimes 2}\bigr) = (\operatorname{tr} M_{\mathrm{ion}})^2 \wedge \det\bigl(M_{\mathrm{ion}}^{\otimes 2}\bigr) = (\det M_{\mathrm{ion}})^4 \Bigr) \wedge \Bigl( \bigl(\varepsilon_0\cdot 2 < \tfrac{1}{4} \iff \varepsilon_0 < \tfrac{1}{8}\bigr) \wedge \Sigma_\times := \rho_{\mathrm{B}} + \varepsilon_q \wedge \Delta_\times := \rho_{\mathrm{B}} - \varepsilon_q \implies (S_\times)_{1, 4} = \frac{\Sigma_\times^2 + \Delta_\times^2}{4} \wedge (T_\times)_{1, 4} = \frac{\Sigma_\times \Delta_\times}{2} \wedge \frac{\partial^2 (S_\times)_{1, 4}}{\partial\Delta_\times^2} = \frac{1}{2} \wedge \frac{\partial^2 (T_\times)_{1, 4}}{\partial\Delta_\times^2} = 0 \Bigr)
Proof:
\[\begin{aligned}
M_{\mathrm{ion}}(N, 0) = \begin{pmatrix} 0 & \rho_0 N \\ 0 & 0 \end{pmatrix} \implies M_{\mathrm{ion}}(N, 0)^2 = 0 &\implies \bigl(M_{\mathrm{ion}}(N, 0)^{\otimes 2}\bigr)^2 = 0 \implies \det\bigl(\lambda I_4 - M_{\mathrm{ion}}(N, 0)^{\otimes 2}\bigr) = \lambda^4 && [\text{D.IT.3.1}, \text{LA}] \\
(8N\varepsilon_0)m_0 - (\rho_0 N)\varepsilon_0 = N\varepsilon_0(8m_0 - \rho_0) &\wedge \forall A \in M_2(\mathbb{C}) : \operatorname{tr}(A^{\otimes 2}) = (\operatorname{tr} A)^2 \wedge \det(A^{\otimes 2}) = (\det A)^4 && [\text{D.IT.3.1}, \text{LA}] \\
\rho_{\mathrm{B}} = \tfrac{1}{2}(\Sigma_\times + \Delta_\times) \wedge \varepsilon_q = \tfrac{1}{2}(\Sigma_\times - \Delta_\times) &\implies \tfrac{1}{2}(\rho_{\mathrm{B}}^2 + \varepsilon_q^2) = \tfrac{1}{4}(\Sigma_\times^2 + \Delta_\times^2) \wedge \tfrac{1}{2}(\rho_{\mathrm{B}}^2 - \varepsilon_q^2) = \tfrac{1}{2}\Sigma_\times\Delta_\times && [\text{D.IT.3.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]
D.IT.4.1 [\mathcal{K},R_W,A_i,B_i,R_{\mathrm{ref}},\mathcal{S},\mathcal{T},N_{\min}]
Type: \mathcal{K} : \tau_{\ge 3} \to \mathbb{Q}_{>0} \wedge R_W : \tau_+ \to \mathbb{Q}_{>0} \wedge A_i, B_i, R_{\mathrm{ref}} \in M_4(\mathbb{C}) \wedge \mathcal{S}, \mathcal{T} \in \mathbb{C} \wedge N_{\min} : \tau_+ \times \mathbb{Q}_{>0} \to \tau_+
Sema: \mathcal{K}(N) := \frac{\sum_{k=0}^{N-1} \lambda_k^2}{\bigl(\sum_{k=0}^{N-1} \lambda_k\bigr)^2}\Big|_{\lambda_k = 1 + \sqrt{2}\cos(\theta + 2\pi k/N)} \wedge R_W(n) := \frac{W_n(0)}{W_n(1)} \wedge A_i := \tfrac{1}{2}(J_i + i K_i) \wedge B_i := A_i^\dagger = \tfrac{1}{2}(J_i - i K_i) \wedge R_{\mathrm{ref}} := e^{i\pi\Sigma/8} \wedge \mathcal{S}(M) := \tfrac{1}{2}\mathfrak{T}(M^2) \wedge \mathcal{T}(M) := -\det M \wedge N_{\min}(E_{\mathrm{int}}, \xi) := \Bigl\lceil\frac{2 E_{\mathrm{int}}}{\xi}\Bigr\rceil

T.IT.4.1 [\mathcal{K},R_W,A_i,B_i,R_{\mathrm{ref}}]
Stmt: \Bigl( \forall N \ge 3 : \mathcal{K}(N) = \frac{2}{N} \wedge \forall n \in \tau_+ : R_W(n) = \frac{n + 1}{n} \wedge \Bigl(\frac{R_W(k)}{\mathcal{K}(k)} = \frac{k + 1}{2} = 2 \iff k = 3\Bigr) \Bigr) \wedge \Bigl( \gamma_\ell = 2\gamma_q^3 - 3\gamma_q \wedge z_\ell = 2 z_q^3 \wedge \forall k \in \mathbb{Z} : \frac{2}{9\cdot 3^k} \neq \frac{1}{8} \Bigr) \wedge \Bigl( \operatorname{Lie}\langle J_i, K_i \rangle = \mathfrak{su}(4) \wedge E_0 \notin \operatorname{Lie}\langle J_i, K_i \rangle \wedge \forall i, j : A_i A_j = B_i B_j = 0 \wedge \sum_{i=1}^{3} A_i B_i = \Pi_{\mathcal{R}} \wedge \sum_{i=1}^{3} B_i A_i = 3\Pi_{\mathcal{V}} \wedge \sum_{i=1}^{3} [A_i, B_i] = \Sigma \wedge \forall i : J_i\Pi_{\mathcal{R}} = \Pi_{\mathcal{V}} J_i \wedge K_i\Pi_{\mathcal{R}} = \Pi_{\mathcal{V}} K_i \Bigr) \wedge \Bigl( \operatorname{Ad}(R_{\mathrm{ref}})(J_i, K_i, W_i) = (-K_i, J_i, W_i) \wedge \operatorname{Ad}(R_{\mathrm{ref}})^4 = \mathrm{id} \wedge R_{\mathrm{ref}}^4 = i E_0 \Bigr) \wedge \Bigl( \forall M \in M_2(\mathbb{C}), X := M \otimes M : X_{J_i} = X_{K_i} = 0 \wedge X_{E_0} = \tfrac{1}{2}(\mathcal{S} - \mathcal{T}) \wedge X_\Sigma = \tfrac{1}{6}(\mathcal{S} + \mathcal{T}) \Bigr)
Proof:
\[\begin{aligned}
\sum_{k=0}^{N-1} \lambda_k = N \wedge \sum_{k=0}^{N-1} \lambda_k^2 = 2N &\implies \mathcal{K}(N) = \frac{2}{N} \wedge R_W(n) = \frac{\binom{2n}{n}}{\binom{2n}{n+1}} = \frac{n + 1}{n} && [\text{D.IT.4.1}, \text{T.HD.11.3}, \text{AL}] \\
3\delta_\ell = 9\delta_q \implies \sqrt{2}\cos(3\delta_\ell) = \sqrt{2} T_3\Bigl(\frac{\gamma_q}{\sqrt{2}}\Bigr) = 2\gamma_q^3 - 3\gamma_q &\wedge \Bigl(16 = 9\cdot 3^k \implies 3 \mid 16 \implies \bot\Bigr) && [\text{T.HD.8.2}, \text{NT}] \\
[J_i, K_j] = i(\delta_{ij}\Sigma - E^{ij}) \wedge [J_i, J_j] = i\epsilon_{ijk} W_k &\implies \dim\operatorname{Lie}\langle J_i, K_i\rangle = 15 \wedge \sum_{i=1}^{3} A_i B_i = \Pi_{\mathcal{R}} \wedge \sum_{i=1}^{3} B_i A_i = 3\Pi_{\mathcal{V}} && [\text{D.IT.4.1}, \text{T.QB.0.4}, \text{LA}] \\
\Sigma = \Pi_{\mathcal{R}} - 3\Pi_{\mathcal{V}} \implies R_{\mathrm{ref}} = e^{i\pi/8}\Pi_{\mathcal{R}} + e^{-3i\pi/8}\Pi_{\mathcal{V}} &\implies R_{\mathrm{ref}}^4 = i(\Pi_{\mathcal{R}} + \Pi_{\mathcal{V}}) = i E_0 \wedge \operatorname{Ad}(R_{\mathrm{ref}})(A_i, B_i) = (i A_i, -i B_i) && [\text{D.IT.4.1}, \text{LA}] \\
c_{\mu\nu} = m_\mu m_\nu = c_{\nu\mu} \implies X_{J_i} = X_{K_i} = 0 &\wedge \mathcal{S} = m_0^2 + \vec{m}^2 \wedge \mathcal{T} = -m_0^2 + \vec{m}^2 \implies X_{E_0} = \tfrac{1}{2}(\mathcal{S} - \mathcal{T}) \wedge X_\Sigma = \tfrac{1}{6}(\mathcal{S} + \mathcal{T}) && [\text{D.IT.4.1}, \text{T.IT.3.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.IT.4.2 [\Delta,\Delta\tau_{\mathrm{rt}},d\tau_\pm]
Stmt: \Bigl( \Delta(\gamma) := \operatorname{disc}_x(2x^3 - 3x - \gamma) = 108(2 - \gamma^2) \wedge \bigl(\Delta(\gamma) > 0 \iff \gamma^2 < 2\bigr) \wedge 2x^3 - 3x - 1 = (x + 1)(2x^2 - 2x - 1) \Bigr) \wedge \Bigl( d\tau_\pm := \frac{\sqrt{g_{xx}}\,dx}{\mathcal{N} \mp s} \implies d\tau_+ - d\tau_- = \frac{2\sqrt{g_{xx}}\,dx\,s}{\mathcal{N}^2 - s^2} \wedge \tfrac{1}{2}(d\tau_+ + d\tau_-)\mathcal{N} = \frac{\sqrt{g_{xx}}\,dx\,\mathcal{N}^2}{\mathcal{N}^2 - s^2} \Bigr) \wedge \Bigl( \forall k \in \tau_+, \forall m \in \tau : \sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m + 1} = 0 \wedge \bigl(\Delta\tau_{\mathrm{rt}} = 2\delta h \implies d := \tfrac{1}{2}\Delta\tau_{\mathrm{rt}} = \delta h \in \tau\bigr) \Bigr) \wedge \Bigl( \bigl|\{\pi \in S(\{e_1, r_1, e_2, r_2\}) : e_1 \prec r_1 \wedge e_2 \prec r_2 \wedge r_1 \prec e_2\}\bigr| = 1 \Bigr)
Proof:
\[\begin{aligned}
2^4\Bigl(-4\Bigl(-\frac{3}{2}\Bigr)^3 - 27\Bigl(-\frac{\gamma}{2}\Bigr)^2\Bigr) = 16 \cdot \frac{27}{4}(2 - \gamma^2) = 108(2 - \gamma^2) &\wedge (x + 1)(2x^2 - 2x - 1) = 2x^3 - 3x - 1 && [\text{AL}] \\
\frac{1}{\mathcal{N} - s} - \frac{1}{\mathcal{N} + s} = \frac{2s}{\mathcal{N}^2 - s^2} &\wedge \frac{1}{\mathcal{N} - s} + \frac{1}{\mathcal{N} + s} = \frac{2\mathcal{N}}{\mathcal{N}^2 - s^2} && [\text{AL}] \\
j \mapsto k - j \implies \binom{k}{k - j}(k - 2j)^{2m + 1} = -\binom{k}{j}(2j - k)^{2m + 1} &\implies \sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m + 1} = 0 && [\text{CM}] \\
e_1 \prec r_1 \wedge r_1 \prec e_2 \wedge e_2 \prec r_2 &\implies e_1 \prec r_1 \prec e_2 \prec r_2\ \text{unique total order} && [\text{CM}] \quad \blacksquare
\end{aligned}\]

T.IT.4.3 [N_{\min},g,W_{3m}]
Stmt: \Bigl( \forall E_{\mathrm{int}} \in \tau_+, \forall \xi \in \mathbb{Q}_{>0}, \forall N \in \tau_+ : N\xi \ge 2 E_{\mathrm{int}} \iff N \ge N_{\min}(E_{\mathrm{int}}, \xi) \Bigr) \wedge \Bigl( g(15) = 27152125 \wedge g_\varepsilon(15) = 1401400 \wedge \delta_{\mathrm{sh}}(15) = \frac{147}{155} \wedge g(18) = 6443061625 \wedge g_\varepsilon(18) = 190590400 \wedge \delta_{\mathrm{sh}}(18) = \frac{14697}{15145} \Bigr) \wedge \Bigl( \forall m \in \tau_+ : \sum_{Q=0}^{m} \binom{m}{Q} 15^Q 20^{m - Q} = 35^m \wedge \Bigl(\bigl(\forall Q \in \{0, 1\} : W_{3m}(Q) = \binom{m}{Q} 15^Q 20^{m - Q}\bigr) \iff m = 1\Bigr) \Bigr)
Proof:
\[\begin{aligned}
N \in \tau_+ \wedge N \ge \frac{2 E_{\mathrm{int}}}{\xi} &\iff N \ge \Bigl\lceil\frac{2 E_{\mathrm{int}}}{\xi}\Bigr\rceil = N_{\min}(E_{\mathrm{int}}, \xi) && [\text{D.IT.4.1}, \text{NT}] \\
g_\varepsilon(15) = \frac{15!}{5!\, 6^5} = 1401400 \wedge g(15) = 1401400 + 21021000 + 4729725 = 27152125 &\implies \delta_{\mathrm{sh}}(15) = \frac{25750725}{27152125} = \frac{147}{155} && [\text{D.IT.0.1}, \text{CM}] \\
g_\varepsilon(18) = \frac{18!}{6!\, 6^6} = 190590400 \wedge g(18) = 190590400 + 4288284000 + 1929727800 + 34459425 = 6443061625 &\implies \delta_{\mathrm{sh}}(18) = \frac{6252471225}{6443061625} = \frac{14697}{15145} && [\text{D.IT.0.1}, \text{CM}] \\
\sum_{Q=0}^{m} \binom{m}{Q} 15^Q 20^{m - Q} = (15 + 20)^m = 35^m &\wedge W_3(0) = 20 \wedge W_3(1) = 15 \wedge \bigl(m \ge 2 \implies W_{3m}(0) = \binom{6m}{3m} > 20^m\bigr) && [\text{T.HD.11.3}, \text{CM}] \quad \blacksquare
\end{aligned}\]
D.IT.5.1 [E_{\mathrm{int}}^{\mathrm{tree}},D_m,P_{\min},S_\Xi,\mathcal{R}_{\mathrm{lock}}]
Type: E_{\mathrm{int}}^{\mathrm{tree}} : \tau^2 \to \tau \wedge D_m \in \mathbb{Q}[z]/(\Phi_n(z)) \wedge P_{\min} \in \mathbb{Q}[z] \wedge S_\Xi : \tau_+ \to \tau_+ \wedge \mathcal{R}_{\mathrm{lock}} : \tau_+ \to \mathbb{Q}_{\ge 0}
Sema: E_{\mathrm{int}}^{\mathrm{tree}}(a, b) := (2a + 6b) + 2(a + b - 1)\ (a + b \ge 1) \wedge \zeta := [z] \in \mathbb{Q}[z]/(\Phi_n(z)) \wedge D_m(d) := \sum_{j=0}^{n-1} d_j \zeta^{jm} \wedge P_{\min}(z) := \prod_{\substack{0 \le m < n \\ D_m(d) \neq 0}} (z - \zeta^{-m}) \wedge S_\Xi(n) := \sum_{k=1}^{n} (k + 1) 2^k \wedge \mathcal{R}_{\mathrm{lock}}(d) := \frac{O(2d)}{d}

T.IT.5.1 [E_{\mathrm{int}}^{\mathrm{tree}},\Sigma,W_i,N^2]
Stmt: \Bigl( \forall a, b \in \tau : a + b \ge 1 \wedge N := 2a + 3b \implies E_{\mathrm{int}}^{\mathrm{disj}}(a, b) := 2a + 6b = 2N - 2a \wedge E_{\mathrm{int}}^{\mathrm{tree}}(a, b) - E_{\mathrm{int}}^{\mathrm{disj}}(a, b) = 2(a + b - 1) \Bigr) \wedge \Bigl( \forall i \in \{1, 2, 3\} : [\Sigma, W_i] = 0 \wedge \det\gamma\,(\mathcal{N}^2 - \Omega^2) = \Omega^8 \varkappa^2 \beta^2 \bigl(w^T \operatorname{adj}(I_3 + \varkappa q) w\bigr) \wedge \forall n \in \tau_+ : \sum_{m=0}^{n} \binom{2n}{2m} = 2^{2n - 1} \Bigr) \wedge \Bigl( \forall c = (e_1, \dots, e_k) : G(e) := \sigma_e \exp\bigl(i\alpha_e \widehat{ds}^2(e)\bigr) \implies \prod_{e \in c} G(e) = \Bigl(\prod_{e \in c} \sigma_e\Bigr)(-1)^{\Theta_{\mathcal{P}}(c)} \Bigr) \wedge \Bigl( \max\Bigl\{\sum_{A \in S} \dim A : S \subsetneq \{G, W, H, D^+\}\Bigr\} = 9 < 10 = \dim(S\text{-even}) \Bigr)
Proof:
\[\begin{aligned}
2a + 6b = 2(2a + 3b) - 2a = 2N - 2a &\wedge E_{\mathrm{int}}^{\mathrm{tree}}(a, b) - E_{\mathrm{int}}^{\mathrm{disj}}(a, b) = 2(a + b - 1) && [\text{D.IT.5.1}, \text{AL}] \\
\gamma = \Omega^2 M \wedge \mathcal{N}_i = \Omega^2 \varkappa\beta w_i \implies \mathcal{N}^2 - \Omega^2 = \gamma^{ij}\mathcal{N}_i\mathcal{N}_j &= \Omega^2 \varkappa^2\beta^2 w^T M^{-1} w \implies \det\gamma\,(\mathcal{N}^2 - \Omega^2) = \Omega^8\varkappa^2\beta^2 w^T\operatorname{adj}(M) w && [\text{T.HD.4.1}, \text{LA}] \\
\sum_{m=0}^{n} \binom{2n}{2m} = \frac{(1 + 1)^{2n} + (1 - 1)^{2n}}{2} = 2^{2n - 1} &\wedge \forall i \in \{1,2,3\} : [\Sigma, W_i] = 0 && [\text{T.QB.0.4}, \text{CM}] \\
\alpha_e \in \{0, \pi\} \implies \exp\bigl(i\alpha_e \widehat{ds}^2(e)\bigr) = (-1)^{\widehat{ds}^2(e)[\alpha_e = \pi]} &\implies \prod_{e \in c} G(e) = \Bigl(\prod_{e \in c} \sigma_e\Bigr)(-1)^{\Theta_{\mathcal{P}}(c)} && [\text{D.QB.0.2}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.IT.5.2 [D_m,P_{\min},S_\Xi]
Stmt: \Bigl( \forall n \in \tau_+ : \bigl|\{\pi \in S(\{e_1, r_1, \dots, e_n, r_n\}) : \forall j, e_j \prec r_j \wedge \forall j < n, r_j \prec e_{j+1}\}\bigr| = 1 \Bigr) \wedge \Bigl( \forall n \in \tau_+, \forall d \in \mathbb{Q}^n : \sum_{m=0}^{n-1} \zeta^{mk} = n[n \mid k] \wedge d_j = \frac{1}{n}\sum_{m=0}^{n-1} D_m(d)\zeta^{-jm} \wedge \sum_{j=0}^{n-1} d_j^2 = \frac{1}{n}\sum_{m=0}^{n-1} D_m(d)\overline{D_m(d)} \wedge \forall P \in \mathbb{Q}[z] : D_m\bigl(P(\sigma) d\bigr) = P(\zeta^{-m}) D_m(d) \wedge \bigl(P(\sigma) d = 0 \iff \forall m, P(\zeta^{-m}) D_m(d) = 0\bigr) \wedge P_{\min} \in \mathbb{Q}[z] \Bigr) \wedge \Bigl( \forall n \in \tau_+ : S_\Xi(n) = n 2^{n + 1} \wedge \frac{S_\Xi(n)}{n} = 2^{n + 1} = D_\tau(n) \Bigr)
Proof:
\[\begin{aligned}
e_1 \prec r_1 \prec e_2 \prec \dots \prec e_n \prec r_n\ \text{is a linear chain} &\implies \text{unique total order} && [\text{CM}] \\
\frac{1}{n}\sum_{m=0}^{n-1} D_m(d)\zeta^{-jm} = \frac{1}{n}\sum_{r=0}^{n-1} d_r \sum_{m=0}^{n-1} \zeta^{m(r - j)} = d_j &\wedge D_m(\sigma d) = \sum_{j=0}^{n-1} d_{j+1}\zeta^{jm} = \zeta^{-m} D_m(d) && [\text{D.IT.5.1}, \text{AL}] \\
D_{n - m}(d) = \overline{D_m(d)} \implies P_{\min}(z)\ \text{is Galois-invariant} &\implies P_{\min} \in \mathbb{Q}[z] && [\text{D.IT.5.1}, \text{AL}] \\
(k + 1) 2^k = k 2^{k + 1} - (k - 1) 2^k &\implies S_\Xi(n) = \sum_{k=1}^{n} \bigl(k 2^{k+1} - (k-1) 2^k\bigr) = n 2^{n + 1} && [\text{D.IT.5.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.IT.5.3 [n(v),\mathcal{R}_{\mathrm{lock}},g(8)]
Stmt: \Bigl( \forall \Gamma = (V, E_{\mathcal{R}}) : \sum_{v \in V} n(v) = 2|E_{\mathcal{R}}| \wedge \Bigl(\forall v \in V : n(v) \in \{0, 2, 3\} \implies \bigl|\{v \in V : n(v) = 3\}\bigr| \in 2\mathbb{Z}\Bigr) \wedge \Bigl(\sum_{v \in V} n(v) = 2C + h \implies \bigl|\{v \in V : n(v) \in 2\mathbb{Z} + 1\}\bigr| \equiv h \pmod{2}\Bigr) \Bigr) \wedge \Bigl( \forall a, b, N \in \tau : 2a + 3b = N \implies b \equiv N \pmod{2} \wedge \bigl(2a + 3b = 8 \iff (a, b) \in \{(4, 0), (1, 2)\}\bigr) \wedge g(8) = 105 + 280 = 385 \Bigr) \wedge \Bigl( \forall d \in \tau_+ : \mathcal{R}_{\mathrm{lock}}(d) = \frac{\max(0, 2^{2d + 1} - 16)}{d} \wedge \bigl(\mathcal{R}_{\mathrm{lock}}(d)\bigr)_{d=1}^{5} = \Bigl(0, 8, \frac{112}{3}, 124, \frac{2032}{5}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{v \in V} n(v) = 2|E_{\mathcal{R}}| = 3k + 2m \implies 3k \in 2\mathbb{Z} \implies k \in 2\mathbb{Z} &\wedge \sum_{v \in V} n(v) = 2C + h \implies \bigl|\{v : n(v)\ \text{odd}\}\bigr| \equiv h \pmod{2} && [\text{NT}] \\
2a + 3b = N \implies 3b \equiv N \pmod{2} \implies b \equiv N \pmod{2} &\wedge 2a + 3b = 8 \implies b \in \{0, 2\} \implies g(8) = \frac{8!}{4!\, 2^4} + \frac{8!}{1!\, 2\cdot 2!\, 6^2} = 105 + 280 = 385 && [\text{D.IT.0.1}, \text{NT}, \text{CM}] \\
\frac{V\cdot O(2d)}{V\cdot d} = \frac{O(2d)}{d} = \frac{\max(0, 2^{2d + 1} - 16)}{d} &\implies \bigl(\mathcal{R}_{\mathrm{lock}}(d)\bigr)_{d=1}^{5} = \Bigl(0, 8, \frac{112}{3}, 124, \frac{2032}{5}\Bigr) && [\text{D.IT.5.1}, \text{T.AT.7.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

D.IT.6.1 [M_{\mathrm{nuc}},T_p,\Delta M_\beta,r_{\mathrm{dil}}]
Type: M_{\mathrm{nuc}} : \tau \times \mathbb{C} \to \mathfrak{H}(\mathbb{C}^2) \wedge T_p \in M_4(\mathbb{Z}) \wedge \Delta M_\beta \in \mathfrak{H}(\mathbb{C}^2) \wedge r_{\mathrm{dil}} : \mathbb{R}_{>0} \to \mathbb{R}_{>0}
Sema: M_{\mathrm{nuc}}(N, Z) := \begin{pmatrix} N & \bar{Z} \\ Z & 1 \end{pmatrix} \wedge n_{\mathrm{vec}} := \bigl(1, A, Z(Z - 1), (N - Z)^2\bigr) \wedge T_p[i][j] := m_p\, n_{\mathrm{vec}, i}\, n_{\mathrm{vec}, j} \wedge \Delta M_\beta := M_{\mathrm{nuc}}(2, 1) - M_{\mathrm{nuc}}(1, 2) \wedge r_{\mathrm{dil}}(B) := \frac{B + \ln 20}{B + \ln 15 + 3 N w \mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2}

T.IT.6.1 [M_{\mathrm{nuc}},T_p]
Stmt: \Bigl( \forall N \in \tau, \forall Z \in \mathbb{C}, \forall \phi \in \mathbb{R} : \mathfrak{T}\bigl(M_{\mathrm{nuc}}(N, Z)\bigr) = N + 1 \wedge \det M_{\mathrm{nuc}}(N, Z) = N - |Z|^2 \wedge \operatorname{disc} M_{\mathrm{nuc}}(N, Z) = (N - 1)^2 + 4|Z|^2 \wedge \det M_{\mathrm{nuc}}(N, Z e^{i\phi}) = \det M_{\mathrm{nuc}}(N, Z) \Bigr) \wedge \Bigl( \forall (N, Z) \in \tau_+^2 : \det M_{\mathrm{nuc}}(N, Z) = 0 \iff N = Z^2 \Bigr) \wedge \Bigl( \forall p : T_p^T = T_p \wedge \operatorname{rk}(T_p) \le 1 \wedge \det(T_p) = 0 \wedge \bigl|\{(i, j) : 1 \le i \le j \le 4\}\bigr| = 10 \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}\begin{pmatrix} N & \bar{Z} \\ Z & 1 \end{pmatrix} = N + 1 \wedge \det\begin{pmatrix} N & \bar{Z} \\ Z & 1 \end{pmatrix} = N - |Z|^2 &\wedge (N + 1)^2 - 4(N - |Z|^2) = (N - 1)^2 + 4|Z|^2 && [\text{D.IT.6.1}, \text{AL}] \\
|Z e^{i\phi}|^2 = |Z|^2 &\wedge \bigl(T_p = m_p\, n_{\mathrm{vec}} n_{\mathrm{vec}}^T \implies T_p^T = T_p \wedge \operatorname{rk}(T_p) \le 1 \wedge \det(T_p) = 0\bigr) && [\text{D.IT.6.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.IT.6.2 [M_{\mathrm{nuc}},\Delta M_\beta,r_{\mathrm{dil}}]
Stmt: \Bigl( M_{\mathrm{nuc}}(1, 0) = \sigma_0 \wedge M_{\mathrm{nuc}}(0, 1) = \tfrac{1}{2}\sigma_0 + \sigma_1 - \tfrac{1}{2}\sigma_3 \wedge \frac{\|(\tfrac{1}{2}\sigma_0, \sigma_1, -\tfrac{1}{2}\sigma_3)\|_F^2}{\|M_{\mathrm{nuc}}(0, 1)\|_F^2} = \Bigl(\frac{1}{6}, \frac{2}{3}, \frac{1}{6}\Bigr) \Bigr) \wedge \Bigl( \Delta M_\beta = A_\beta + B_\beta \wedge A_\beta := \tfrac{1}{2}(\sigma_0 + \sigma_3) \wedge B_\beta := -\sigma_1 \implies \frac{\|A_\beta\|_F^2}{\|\Delta M_\beta\|_F^2} = \frac{1}{3} \wedge \frac{\|B_\beta\|_F^2}{\|\Delta M_\beta\|_F^2} = \frac{2}{3} \wedge \mathfrak{T}(\Delta M_\beta) = 1 \Bigr) \wedge \Bigl( \forall M \in \mathfrak{H}(\mathbb{C}^2), \forall \lambda \in \mathbb{R} : \mathfrak{T}(M + \lambda\sigma_0) - \mathfrak{T}(M) = 2\lambda \wedge \bigl\|(M + \lambda\sigma_0)_0\bigr\|_F^2 = \|M_0\|_F^2 \Bigr) \wedge \Bigl( \ln\tfrac{4}{3} > 3 N w \mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 \implies \forall B > 0 : r_{\mathrm{dil}}'(B) < 0 \wedge \lim_{B \to \infty} r_{\mathrm{dil}}(B) = 1 \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{2}\sigma_0 + \sigma_1 - \tfrac{1}{2}\sigma_3 = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix} = M_{\mathrm{nuc}}(0, 1) &\wedge \bigl\|\tfrac{1}{2}\sigma_0\bigr\|_F^2 = \tfrac{1}{2},\ \|\sigma_1\|_F^2 = 2,\ \bigl\|-\tfrac{1}{2}\sigma_3\bigr\|_F^2 = \tfrac{1}{2} \implies \Bigl(\frac{1}{6}, \frac{2}{3}, \frac{1}{6}\Bigr) && [\text{D.IT.6.1}, \text{LA}] \\
\Delta M_\beta = \begin{pmatrix} 1 & -1 \\ -1 & 0 \end{pmatrix} = \tfrac{1}{2}(\sigma_0 + \sigma_3) - \sigma_1 &\implies \|A_\beta\|_F^2 = 1 \wedge \|B_\beta\|_F^2 = 2 \implies \Bigl(\frac{1}{3}, \frac{2}{3}\Bigr) \wedge \mathfrak{T}(\Delta M_\beta) = 1 && [\text{D.IT.6.1}, \text{LA}] \\
\mathfrak{T}(\sigma_0) = 2 \wedge (M + \lambda\sigma_0)_0 = M_0 &\wedge r_{\mathrm{dil}}'(B) = \frac{\ln 15 + 3 N w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 - \ln 20}{(B + \ln 15 + 3 N w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2)^2} < 0 && [\text{D.IT.6.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

D.AT.5.1 [\rho_{\mathcal{V}},\rho_{\mathcal{R}},E_\mu,B^\mu,u^\mu(s),M_{ij},\psi]
Type: \rho_{\mathcal{V}}, \rho_{\mathcal{R}} \in \mathcal{D}_1(\mathbb{C}^4) \wedge E_\mu, B^\mu, I_1, I_2, \Phi_i, c_\omega \in \mathbb{R} \wedge u^\mu : (-1, 1) \to \mathbb{R}^4 \wedge M_{ij} \in M_3(\mathbb{R}) \wedge \psi : \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}
Sema: \rho_{\mathcal{V}} := \Pi_{\mathcal{V}} \wedge \rho_{\mathcal{R}} := \tfrac{1}{3}\Pi_{\mathcal{R}} \wedge E_\mu := F_{\mu\nu} u^\nu \wedge B^\mu := \tfrac{1}{2}\epsilon^{\mu\nu\rho\sigma} u_\nu F_{\rho\sigma} \wedge I_1 := F_{\mu\nu} F^{\mu\nu} \wedge I_2 := F_{\mu\nu}({}^*F)^{\mu\nu} \wedge u^\mu(s) := \Bigl(\frac{1 + s^2}{1 - s^2}, \frac{2s}{1 - s^2}, 0, 0\Bigr) \wedge M_{ij} := \delta_{ij} + \varkappa q_{ij} \wedge c_\omega := \varkappa\beta\|\omega\|_M \wedge \psi(E) := \frac{E}{\sqrt{1 + c_\omega^2 E^2}} \wedge \Phi_i := \omega^j F_{ij}

T.AT.5.1 [\rho_{\mathcal{V}},\rho_{\mathcal{R}},\mathcal{E}_{++},\mathcal{E}_{+-},\mathfrak{u}]
Stmt: \Bigl( \mathfrak{T}(\rho_{\mathcal{V}} - \rho_\circ)^2 = \tfrac{3}{4} \wedge \mathfrak{T}(\rho_{\mathcal{R}} - \rho_\circ)^2 = \tfrac{1}{12} \wedge S(\rho_{\mathcal{V}} \| \rho_\circ) = \ln 4 = 2\ln 2 \wedge S(\rho_{\mathcal{R}} \| \rho_\circ) = \ln\tfrac{4}{3} \wedge [m_{\mathrm{hid}}\mathfrak{h}_0] = 0 \Bigr) \wedge \Bigl( \dim(\mathcal{E}_{++}, \mathcal{E}_{+-}, \mathcal{E}_{-+}, \mathcal{E}_{--}) = (7, 3, 3, 3) \wedge \{g_{00}, g_{ij}\} \subset \mathcal{E}_{++} \wedge \{g_{0i}\} \subset \mathcal{E}_{+-} \wedge \dim\mathcal{E}_{++} + \dim\mathcal{E}_{+-} = 10 \Bigr) \wedge \Bigl( \mathfrak{u} = 2\cos\frac{\pi}{10} > 1 \implies \frac{50}{1 - \mathfrak{u}} < 0 < \frac{100}{2 - \mathfrak{u}} = \frac{50}{1 - \mathsf{c}} = \frac{\mathcal{R}_2}{\mathcal{R}_5} \Bigr)
Proof:
\[\begin{aligned}
\operatorname{spec}(\rho_{\mathcal{V}}) = (1, 0, 0, 0) \wedge \operatorname{spec}(\rho_{\mathcal{R}}) = (\tfrac{1}{3}, \tfrac{1}{3}, \tfrac{1}{3}, 0) &\implies \mathfrak{T}(\rho_{\mathcal{V}} - \rho_\circ)^2 = \tfrac{3}{4} \wedge \mathfrak{T}(\rho_{\mathcal{R}} - \rho_\circ)^2 = \tfrac{1}{12} && [\text{D.AT.5.1}, \text{LA}] \\
S(\rho \| \rho_\circ) = \mathfrak{T}(\rho\ln\rho) + \ln 4 &\implies S(\rho_{\mathcal{V}} \| \rho_\circ) = \ln 4 = 2\ln 2 \wedge S(\rho_{\mathcal{R}} \| \rho_\circ) = \ln\tfrac{4}{3} && [\text{D.AT.5.1}, \text{AN}] \\
\eta = (-, +, +, +) \wedge g_{\mu\nu} = g_{\nu\mu} &\implies \eta^0\eta^0 = \eta^i\eta^j = +1 \wedge \eta^0\eta^i = -1 \implies (7, 3) \in (\mathcal{E}_{++}, \mathcal{E}_{+-}) && [\text{T.QB.0.4}, \text{LA}] \\
\frac{\pi}{10} < \frac{\pi}{3} \implies \cos\frac{\pi}{10} > \frac{1}{2} \implies \mathfrak{u} > 1 &\implies \frac{50}{1 - \mathfrak{u}} < 0 < \frac{100}{2 - \mathfrak{u}} = \frac{50}{1 - \mathsf{c}} = \frac{\mathcal{R}_2}{\mathcal{R}_5} && [\text{T.HD.8.4}, \text{T.HD.11.3}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.AT.5.2 [E_\mu,B^\mu,u^\mu(s),w]
Stmt: \Bigl( E_\mu u^\mu = B^\mu u_\mu = 0 \wedge I_1 = 2(B^2 - E^2) \wedge I_2 = -4 E\cdot B \wedge \forall s \in (-1, 1) : \eta_{\mu\nu} u^\mu(s) u^\nu(s) = -1 \Bigr) \wedge \Bigl( n^\mu = (\mathcal{N}^{-1}, -\mathcal{N}^i \mathcal{N}^{-1}) \implies E_i = \frac{1}{\mathcal{N}}(F_{i0} - \mathcal{N}^j F_{ij}) \wedge E_i(\mathcal{N}) - E_i(-\mathcal{N}) = -\frac{2}{\mathcal{N}}\mathcal{N}^j F_{ij} \Bigr) \wedge \Bigl( \Delta x^0(e) \neq 0 \wedge \widehat{ds}^2(e) = \kappa_e \in \mathbb{Z}_{\ge 1} \wedge \Omega > 0 \implies \bigl(q = 0 \wedge w = 0 \implies |\Delta x|^2 = (\Delta x^0)^2 + \frac{\kappa_e \mathfrak{h}_0^2}{\Omega^2} > (\Delta x^0)^2 > 0\bigr) \wedge \frac{\partial\widehat{ds}^2(e)}{\partial w_i} = \frac{2\varkappa\beta\Omega^2}{\mathfrak{h}_0^2}\Delta x^0\Delta x^i \wedge (w\cdot\Delta x)(e) = \frac{\mathfrak{h}_0^2\kappa_e/\Omega^2 + (\Delta x^0)^2 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta\Delta x^0} \Bigr)
Proof:
\[\begin{aligned}
F_{\mu\nu} = -F_{\nu\mu} \implies F_{\mu\nu} u^\mu u^\nu = 0 &\wedge -\Bigl(\frac{1 + s^2}{1 - s^2}\Bigr)^2 + \Bigl(\frac{2s}{1 - s^2}\Bigr)^2 = \frac{-(1 - s^2)^2}{(1 - s^2)^2} = -1 && [\text{D.AT.5.1}, \text{AL}] \\
E_i = F_{i0} n^0 + F_{ij} n^j = \frac{1}{\mathcal{N}}(F_{i0} - \mathcal{N}^j F_{ij}) &\implies E_i(\mathcal{N}) - E_i(-\mathcal{N}) = -\frac{2}{\mathcal{N}}\mathcal{N}^j F_{ij} && [\text{T.HD.4.1}, \text{AL}] \\
\kappa_e \mathfrak{h}_0^2 = \Omega^2\bigl(-(\Delta x^0)^2 + 2\varkappa\beta (w\cdot\Delta x)\Delta x^0 + M_{ij}\Delta x^i\Delta x^j\bigr) &\implies (w\cdot\Delta x)(e) = \frac{\mathfrak{h}_0^2\kappa_e/\Omega^2 + (\Delta x^0)^2 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta\Delta x^0} && [\text{D.AT.5.1}, \text{T.HD.4.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.5.3 [\psi,E_i^{\mathrm{mix}}]
Stmt: \Bigl( w_i(R) = \omega_i E_{\mathrm{int}}(R) \implies \mathcal{N}^2 = \Omega^2(1 + c_\omega^2 E_{\mathrm{int}}^2) \wedge \mathcal{N}^i = \varkappa\beta E_{\mathrm{int}} M^{ij}\omega_j \wedge \langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}} = -\frac{\varkappa\beta}{\Omega}\langle\psi(E_{\mathrm{int}})\rangle_{\mathcal{E}}\,\Phi_i \Bigr) \wedge \Bigl( \forall E \ge 0 : \psi'(E) = (1 + c_\omega^2 E^2)^{-3/2} > 0 \wedge \psi(E) < \frac{1}{c_\omega} \wedge c_\omega\psi(2n) = \frac{2n c_\omega}{\sqrt{1 + 4c_\omega^2 n^2}} \Bigr) \wedge \Bigl( \forall n \in \tau_+, \forall \varepsilon_q \in [0, \tfrac{1}{4}) : \bigl|\langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}}\bigr| \le \bigl|\langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}}\bigr|_{\varepsilon_q = 0} < \frac{|\Phi_i|}{\Omega\|\omega\|_M} \wedge \bigl(n = 1 \implies \langle\psi\rangle_{\mathcal{E}} = \psi(2)\bigr) \Bigr)
Proof:
\[\begin{aligned}
\gamma_{ij} = \Omega^2 M_{ij} \wedge \mathcal{N}_i = \Omega^2\varkappa\beta\omega_i E &\implies \mathcal{N}^i = \varkappa\beta E M^{ij}\omega_j \wedge \mathcal{N}^2 = \Omega^2 + \gamma^{ij}\mathcal{N}_i\mathcal{N}_j = \Omega^2(1 + c_\omega^2 E^2) && [\text{D.AT.5.1}, \text{T.HD.4.1}, \text{AL}] \\
-\frac{\mathcal{N}^j F_{ij}}{\mathcal{N}} = -\frac{\varkappa\beta}{\Omega}\frac{E}{\sqrt{1 + c_\omega^2 E^2}}\omega^j F_{ij} &\implies \langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}} = -\frac{\varkappa\beta}{\Omega}\langle\psi\rangle_{\mathcal{E}}\Phi_i && [\text{D.AT.5.1}, \text{T.AT.5.2}, \text{AL}] \\
\psi'(E) = (1 + c_\omega^2 E^2)^{-3/2} > 0 \wedge \psi(E) < \frac{1}{c_\omega} &\wedge \forall j \in \{1,\dots,n\} : \psi(2j) \le \psi(2n) \implies \langle\psi\rangle_{\mathcal{E}} \le \psi(2n) < \frac{1}{c_\omega} && [\text{T.HD.15.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

D.AT.10.1 [\mathrm{Hol}_w,\Theta_{\mathrm{drag}},\widehat{D}_{\mathrm{drag}},W_i^{\mathrm{ext}},\mathcal{F}_0,\widehat{M}]
Type: \mathrm{Hol}_w, \Theta_{\mathrm{drag}} \in \mathbb{R} \wedge \widehat{D}_{\mathrm{drag}} \in \mathrm{U}(\mathcal{H}_\omega) \wedge W_i^{\mathrm{ext}}, \gamma_a, \gamma_{\mathcal{F}_0}, \widehat{M} \in \mathfrak{H}(\mathcal{H}_{\mathrm{ext}})
Sema: \mathrm{Hol}_w(c) := \sum_{e \in c} (w \cdot \Delta x)(e) \wedge \Theta_{\mathrm{drag}}(c) := \frac{2\varkappa\beta\Omega^2}{\mathfrak{h}_0^2}\sum_{e \in c}\Delta x^0(e)(w \cdot \Delta x)(e) \wedge \widehat{D}_{\mathrm{drag}} := \mathrm{diag}\bigl(i^{+\Theta_{\mathrm{drag}}}, i^{-\Theta_{\mathrm{drag}}}\bigr) \wedge W_i^{\mathrm{ext}} := \tfrac{1}{2}\sigma_i \otimes I_2 \wedge (\hat{\omega}, \hat{\chi}, \hat{\kappa}) := (I_2 \otimes \sigma_1, -I_2 \otimes \sigma_2, I_2 \otimes \sigma_3) \wedge \mathcal{F}_0 := (\sigma_1 \otimes \sigma_2, \sigma_2 \otimes \sigma_2, \sigma_3 \otimes \sigma_2, I_2 \otimes \sigma_1) \wedge \gamma_{\mathcal{F}_0} := \gamma_1\gamma_2\gamma_3\gamma_4 \wedge \widehat{M}(c) := \Bigl(\sum_{v \in \mathrm{int}(c)} f_v\Bigr)\gamma_{\mathcal{F}_0}

T.AT.10.1 [\mathrm{Hol}_w,\Theta_{\mathrm{drag}},\widehat{D}_{\mathrm{drag}}]
Stmt: \Bigl( \bigl(\forall e \in c : w(e) = w_0 \wedge \sum_{e \in c}\Delta x(e) = 0 \implies \mathrm{Hol}_w(c) = 0\bigr) \wedge \bigl(\forall e \in c : g_e \in \mathrm{SO}(3) \wedge w(e) = g_e w_0 \wedge \Delta x(e) = g_e \Delta x_0 \implies \mathrm{Hol}_w(c) = L\,(w_0\cdot\Delta x_0)\bigr) \wedge \mathrm{Hol}_w(\omega(c)) = -\mathrm{Hol}_w(c) \Bigr) \wedge \Bigl( \Theta_\pm := \Theta_{\mathrm{flat}} \pm \Theta_{\mathrm{drag}} \in 2\mathbb{Z} \implies k_+ - k_- = \Theta_{\mathrm{drag}} \wedge \bigl(\varepsilon_+ \neq \varepsilon_- \iff \Theta_{\mathrm{drag}} \in 2\mathbb{Z} + 1\bigr) \wedge \widehat{D}_{\mathrm{drag}} = \exp\Bigl(i\frac{\pi}{2}\Theta_{\mathrm{drag}}\,\hat{\kappa}\Bigr) \wedge \hat{\chi}\widehat{D}_{\mathrm{drag}}\hat{\chi} = \hat{\omega}\widehat{D}_{\mathrm{drag}}\hat{\omega} = \widehat{D}_{\mathrm{drag}}^{-1} \Bigr) \wedge \Bigl( k_{\min}(L) := \begin{cases} L & L \in 2\mathbb{Z}+1 \\ L/2 & L \in 2\mathbb{Z} \end{cases} \implies \bigl((-1)^{k_{\min}(L)} = -1 \iff L \notin 4\mathbb{Z}\bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{e \in c} (g_e w_0)\cdot(g_e \Delta x_0) = \sum_{e \in c} w_0\cdot\Delta x_0 = L\,(w_0\cdot\Delta x_0) &\wedge \Delta x(\omega(e)) = -\Delta x(e) \implies \mathrm{Hol}_w(\omega(c)) = -\mathrm{Hol}_w(c) && [\text{D.AT.10.1}, \text{LA}] \\
\Theta_+ - \Theta_- = 2\Theta_{\mathrm{drag}} \implies k_+ - k_- = \Theta_{\mathrm{drag}} &\implies \frac{\varepsilon_+}{\varepsilon_-} = (-1)^{k_+ - k_-} = (-1)^{\Theta_{\mathrm{drag}}} && [\text{D.AT.10.1}, \text{T.HD.11.2}, \text{AL}] \\
\exp\Bigl(i\frac{\pi}{2}\Theta_{\mathrm{drag}}\sigma_3\Bigr) = \mathrm{diag}\bigl(i^{+\Theta_{\mathrm{drag}}}, i^{-\Theta_{\mathrm{drag}}}\bigr) &\wedge \hat{\chi}\hat{\kappa}\hat{\chi} = \hat{\omega}\hat{\kappa}\hat{\omega} = -\hat{\kappa} \implies \hat{\chi}\widehat{D}_{\mathrm{drag}}\hat{\chi} = \hat{\omega}\widehat{D}_{\mathrm{drag}}\hat{\omega} = \widehat{D}_{\mathrm{drag}}^{-1} && [\text{D.AT.10.1}, \text{LA}] \\
k_{\min}(L) \in 2\mathbb{Z} &\iff L \in 2\mathbb{Z} \wedge \tfrac{L}{2} \in 2\mathbb{Z} \iff L \in 4\mathbb{Z} && [\text{NT}] \quad \blacksquare
\end{aligned}\]

T.AT.10.2 [\mathcal{F}_0,\gamma_{\mathcal{F}_0},\widehat{M}]
Stmt: \Bigl( \{M \in M_4(\mathbb{C}) : \forall i \in \{1,2,3\}, [M, W_i^{\mathrm{ext}}] = 0\} = I_2 \otimes M_2(\mathbb{C}) \wedge \{A \in M_2(\mathbb{C}) : \forall i \in \{1,2,3\}, \{A, \sigma_i\} = 0\} = \{0\} \Bigr) \wedge \Bigl( \gamma_{\mathcal{F}_0} = I_2 \otimes \sigma_3 = \hat{\kappa} \wedge \forall a \in \{1..4\} : \{\gamma_a, \gamma_{\mathcal{F}_0}\} = 0 \wedge \forall \mathcal{D} := \sum_{a=1}^{4} \gamma_a \otimes T_a : \{\mathcal{D}, \gamma_{\mathcal{F}_0} \otimes I_2\} = 0 \Bigr) \wedge \Bigl( \forall \phi \in \mathbb{R}, \forall \hat{n} \in S^2, \forall L \in \tau_+ : U(\phi, \hat{n})^L = \cos(L\phi)I_2 + i\sin(L\phi)(\hat{n}\cdot\vec{\sigma}) \Bigr) \wedge \Bigl( \forall G = (V, E), \forall \sigma \in \{\pm 1\}^E : \sum_{v \in V} f_v = 0 \Bigr) \wedge \Bigl( \forall c\ \text{open} : \widehat{M}(c) = -q_{\mathrm{EM}}(c)\hat{\kappa} \wedge [\widehat{M}, W_i^{\mathrm{ext}}] = 0 \wedge \{\widehat{M}, \hat{\chi}\} = \{\widehat{M}, \hat{\omega}\} = 0 \wedge \operatorname{spec}(\widehat{M}) = \{-q, -q, +q, +q\} \Bigr)
Proof:
\[\begin{aligned}
A = a_0 I_2 + \vec{a}\cdot\vec{\sigma} \wedge \forall i : \{A, \sigma_i\} = 2 a_0 \sigma_i + 2 a_i I_2 = 0 &\implies a_0 = a_1 = a_2 = a_3 = 0 && [\text{LA}] \\
\gamma_1\gamma_2\gamma_3\gamma_4 = (\sigma_1\sigma_2\sigma_3)\otimes(\sigma_2^3\sigma_1) = (i I_2)\otimes(-i\sigma_3) = I_2\otimes\sigma_3 = \hat{\kappa} &\wedge \forall a \neq b : \{\gamma_a, \gamma_b\} = 0 \implies \forall a : \{\gamma_a, \gamma_{\mathcal{F}_0}\} = 0 && [\text{D.AT.10.1}, \text{LA}] \\
\sum_{v \in V} f_v = \frac{1}{2}\sum_{v \in V}\Bigl(\sum_{e \in \delta^+(v)} \sigma_e - \sum_{e \in \delta^-(v)} \sigma_e\Bigr) &= \frac{1}{2}\sum_{e \in E}(\sigma_e - \sigma_e) = 0 && [\text{D.QB.1.4}, \text{CM}] \\
\sum_{v \in \mathrm{int}(c)} f_v = -q_{\mathrm{EM}}(c) \implies \widehat{M}(c) = -q_{\mathrm{EM}}(c)\hat{\kappa} &\wedge \{\hat{\kappa}, \hat{\chi}\} = \{\hat{\kappa}, \hat{\omega}\} = 0 \wedge \operatorname{spec}(\hat{\kappa}) = \{-1, -1, +1, +1\} && [\text{D.AT.10.1}, \text{T.AT.8.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]

D.AT.11.1 [a_{k,d},c_k,B_{\min},\langle\aleph\rangle^{(n)}]
Type: a_{k,d}, c_k \in \mathbb{Q}_{\ge 0} \wedge B_{\min} : \tau_+ \to \tau_+ \wedge g_q : 2\tau_+ \to \mathbb{Q}_{\ge 0} \wedge \langle\aleph\rangle^{(n)} : [0, 1) \to \mathbb{R}_{\ge 0}
Sema: a_{k,d} := 2^{1 - k}\binom{k}{(k + d)/2} \wedge c_k := \begin{cases} 2^{-k}\binom{k}{k/2} & k \in 2\mathbb{Z} \\ 0 & k \in 2\mathbb{Z} + 1 \end{cases} \wedge B_{\min}(m) := 2m + \lceil m/2 \rceil \wedge g_q(2) := |q| \wedge \forall j \ge 2 : g_q(2j) := \frac{2j - 1}{2} \wedge \langle\aleph\rangle^{(n)}(u) := \frac{\sum_{j=1}^{n} \binom{n}{j}(1 - u)^j u^{n - j} g_q(2j)}{1 - u^n}

T.AT.11.1 [\mathcal{K}_n,N_{\mathrm{EW}},M_{\mathrm{EW}}]
Stmt: \Bigl( \dim\mathcal{K}_3 = 25 \wedge \mathcal{K}_3 \subsetneq \mathcal{K}_{n\ge 4} \wedge \dim\mathcal{K}^{(D^-)} \le 1 \implies \forall n \ge 4 : \dim\mathcal{K}_n = 26 \wedge \bigl(D^- \in \mathcal{A}(n) \iff n \ge 4 \iff 2^{n+1} > C_{\mathfrak q}\bigr) \Bigr) \wedge \Bigl( \dim\mathcal{K}^{(\mathrm{EM})} + \dim F_W = 1 + 3 = 4 = \dim\mathfrak{u}(2) \wedge \sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} \wedge \forall i : W_i\Pi_{\mathcal{V}} = 0 \Bigr) \wedge \Bigl( N_{\mathrm{EW}} := \begin{pmatrix} g & 0 & 0 & 0 \\ 0 & g & 0 & 0 \\ 0 & 0 & g & g' \end{pmatrix} \wedge M_{\mathrm{EW}} := \tfrac{1}{4} N_{\mathrm{EW}}^T N_{\mathrm{EW}} \implies \operatorname{spec}(M_{\mathrm{EW}}) = \Bigl\{\frac{g^2}{4}, \frac{g^2}{4}, 0, \frac{g^2 + g'^2}{4}\Bigr\} \wedge \ker M_{\mathrm{EW}} = \mathrm{span}\{(0, 0, g', -g)\} \wedge A_0 - B_0 = \frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} \Bigr)
Proof:
\[\begin{aligned}
1 \le \dim\mathcal{K}^{(D^-)} \le 1 \implies \dim\mathcal{K}^{(D^-)} = 1 &\implies \forall n \ge 4 : \dim\mathcal{K}_n = 25 + 1 = 26 && [\text{T.QB.1.5}, \text{T.AT.7.1}, \text{AL}] \\
\sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} \wedge W_i\Pi_{\mathcal{V}} = 0 &\wedge N_{\mathrm{EW}}(0, 0, g', -g)^T = 0 \implies \ker M_{\mathrm{EW}} = \ker N_{\mathrm{EW}} = \mathrm{span}\{(0, 0, g', -g)\} && [\text{T.HD.4.2}, \text{LA}] \\
\frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} = \frac{3g^2}{8} - \frac{gg'}{4} + \frac{g'^2}{16} &= \frac{6g^2 + g'^2}{16} - \frac{gg'}{4} = A_0 - B_0 && [\text{D.HD.4.2}, \text{T.HD.4.2}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.AT.11.2 [R_k,B_{\min},R_\theta]
Stmt: \Bigl( \forall k \in \tau_+ : R_k(z) = c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} \frac{a_{k,d}}{1 - d^2 z} \wedge c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} a_{k,d} = 1 \wedge a_{k,k} = 2^{1 - k} \Bigr) \wedge \Bigl( \forall m \in \tau_+ : \bigl(\text{literal cover } R \text{ contains a directed } 2m\text{-cycle} \implies |V(R)| \ge B_{\min}(m)\bigr) \wedge \bigl(|V(R)| = B_{\min}(m) \wedge m \in 2\mathbb{Z} + 1 \implies \exists v \in V(R) : k_v \ge 4\bigr) \Bigr) \wedge \Bigl( R_\theta := \{(0,1),(1,2),(2,3),(3,0),(1,4),(4,3)\} \implies \forall e \in R_\theta : \operatorname{cov}(e) = 1 \wedge |V(R_\theta)| = 5 = B_{\min}(2) \wedge v(R_\theta) = 4^3 = 64 \wedge \max_{v} k_v(R_\theta) = 3 \Bigr)
Proof:
\[\begin{aligned}
\binom{k}{j} = \binom{k}{k - j} \implies \frac{1}{2^k}\sum_{j=0}^{k} \frac{\binom{k}{j}}{1 - (2j - k)^2 z} &= c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} \frac{2^{1 - k}\binom{k}{(k + d)/2}}{1 - d^2 z} \wedge c_k + \sum_d a_{k,d} = \frac{2^k}{2^k} = 1 && [\text{D.AT.11.1}, \text{T.AT.9.2}, \text{CM}] \\
\text{alternation on } 2m\text{-cycle} \implies m\ \text{centres} + m\ \text{hubs},\ \text{each off-cycle centre covers} \le 2\ \text{hub extras} &\implies |V(R)| \ge 2m + \lceil m/2\rceil = B_{\min}(m) && [\text{D.AT.11.1}, \text{T.FR.3.2}, \text{CM}] \\
m \in 2\mathbb{Z} + 1 \implies 2\lceil m/2\rceil = m + 1 > m &\implies \exists\ \text{hub with} \ge 2\ \text{extras} \implies k_v \ge 2 + 2 = 4 && [\text{CM}] \\
R_\theta\ \text{has centres } \{0, 2, 4\}\ \text{and hubs } \{1, 3\}\ \text{of degree } 3 &\implies \operatorname{cov} \equiv 1 \wedge v(R_\theta) = 4^3 = 64 && [\text{T.FR.3.1}, \text{CM}] \quad \blacksquare
\end{aligned}\]

T.AT.11.3 [\widehat{M},\aleph,\langle\aleph\rangle^{(n)}]
Stmt: \Bigl( \forall (q, S)\text{-sector}, \forall w_i > 0 : \langle\widehat{M}\rangle_{q, S} := \frac{\sum_i w_i \widehat{M}(q)}{\sum_i w_i} = -q\hat{\kappa} \implies \delta := \langle\widehat{M}\rangle_{q, S} - \widehat{M}_{\mathrm{tree}}(q) = 0 \Bigr) \wedge \Bigl( w(R, -\sigma) = (-1)^{|R|} w(R, \sigma) \wedge q(c, -\sigma) = -q(c, \sigma) \implies Z_{\mathrm{ncO}}^{\mathrm{amp}}(0, S) = 0 \Bigr) \wedge \Bigl( \forall (R, \sigma) : (-1)^{\aleph(R, \sigma)} = \prod_{\substack{e \in R \\ \operatorname{cov}(e) \in 2\mathbb{Z} + 1}} \sigma_e \wedge \bigl(c\ \text{single open chain} \implies (-1)^{\aleph(c, \sigma)} = (-1)^{|q_{\mathrm{EM}}(c)|}\bigr) \wedge \bigl(c\ \text{single closed chain} \implies (-1)^{\aleph(c, \sigma)} = +1\bigr) \Bigr) \wedge \Bigl( \forall L \ge 3, \forall q : \mathbb{E}_{\sigma | q}[\aleph] = \frac{L - 1}{2} \wedge \langle\aleph\rangle^{(2)}\bigl(\tfrac{1}{2}\bigr)\big|_{|q|=1} = \frac{7}{6} \wedge \langle\aleph\rangle^{(3)}\bigl(\tfrac{1}{2}\bigr)\big|_{|q|=1} = \frac{10}{7} \Bigr)
Proof:
\[\begin{aligned}
\frac{\sum_i w_i (-q\hat{\kappa})}{\sum_i w_i} = -q\hat{\kappa} &\wedge \bigl(|R| \in 2\mathbb{Z} + 1 \implies \operatorname{contrib}_R(0, -\sigma) = -\operatorname{contrib}_R(0, \sigma) \implies Z_{\mathrm{ncO}}^{\mathrm{amp}}(0, S) = 0\bigr) && [\text{D.FR.4.2}, \text{T.AT.10.2}, \text{AL}] \\
(-1)^{\aleph} = \prod_{v \in \mathcal{C}} (-1)^{|f_v|} = \prod_{v \in \mathcal{C}} \sigma_{e_\leftarrow(v)}\sigma_{e_\rightarrow(v)} &= \prod_{e \in R} \sigma_e^{\operatorname{cov}(e)} = \prod_{\operatorname{cov}(e) \text{ odd}} \sigma_e && [\text{T.FR.3.1}, \text{AL}] \\
\text{open chain } L \ge 2 : \operatorname{cov}(e_1) = \operatorname{cov}(e_L) = 1,\ \operatorname{cov}(e_{\mathrm{int}}) = 2 &\implies (-1)^{\aleph} = \sigma_{e_1}\sigma_{e_L} = (-1)^{|q_{\mathrm{EM}}|} && [\text{D.QB.1.4}, \text{AL}] \\
L \ge 3 \implies \forall i \in \{1,\dots,L-1\} : \mathbb{P}(\sigma_{i+1} \neq \sigma_i \mid q) = \tfrac{1}{2} &\implies \mathbb{E}_{\sigma|q}[\aleph] = \frac{L - 1}{2} \implies \langle\aleph\rangle^{(2)}\bigl(\tfrac{1}{2}\bigr) = \frac{7/8}{3/4} = \frac{7}{6} \wedge \langle\aleph\rangle^{(3)}\bigl(\tfrac{1}{2}\bigr) = \frac{5/4}{7/8} = \frac{10}{7} && [\text{D.AT.11.1}, \text{PR}] \quad \blacksquare
\end{aligned}\]
