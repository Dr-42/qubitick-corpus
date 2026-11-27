D.FR.3.1 [S_w,M_w,\iota_\Phi,\mathrm{Cov}]
Type: \mathrm{Cov} \subseteq \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \wedge S_w : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \mathbb{Q}_{\ge 0} \wedge M_w : \mathfrak{G}_{<\omega} \to \mathbb{R}_{\ge 0} \wedge \iota_\Phi : \Phi_0 \to \Phi_0
Sema: \bigl( R \in \mathrm{Cov}(\Gamma) :\iff \forall e \in R : \operatorname{cov}_R(e) = 1 \bigr) \wedge S_w(R) := \sum_{v \in V_\Gamma} w(\tau_R(v))\, \partial_R^{\rightarrow}(v) \wedge M_w(\Gamma) := \frac{\sum_{R \in \mathrm{Cov}(\Gamma)} 16^{|\mathcal{C}_R|} S_w(R)}{\sum_{R \in \mathrm{Cov}(\Gamma)} 16^{|\mathcal{C}_R|}} \ln 2 \wedge \iota_\Phi(\alpha) := \pi - \alpha

T.FR.3.1 [\mathrm{Ad}_{\mathbb{S}},\mathfrak{su}(3)]
Stmt: \Bigl( \Sigma^2 = 3 E_0 - 2\Sigma \wedge \bigl\{ (\lambda_J, \lambda_K, \lambda_W, \lambda_\Sigma, \lambda_E) \in \{\pm 1\}^5 : \mathrm{Inv}(\text{T.QB.0.4–0.7}, \Sigma^2 = 3E_0 - 2\Sigma) \bigr\} = \{ (1,1,1,1,1), (-1,-1,1,1,1) \} \cong \mathbb{Z}_2 \Bigr) \wedge \Bigl( H_1 := E_{11} - E_{22} \wedge H_2 := E_{22} - E_{33} \implies [H_1, H_2] = 0 \wedge \Delta(\mathfrak{su}(3)) = \pm\{ (2,-1), (1,1), (-1,2) \} \wedge \det\bigl(\operatorname{tr}(\operatorname{ad}_{B_a}\operatorname{ad}_{B_b})\bigr)_{a,b=1}^{8} \neq 0 \Bigr)
Proof:
\[\begin{aligned}
\Sigma^2 = \Bigl(\sum_{i=1}^{3} \sigma_i \otimes \sigma_i\Bigr)^2 &= 3 E_0 - 2\Sigma \wedge (\lambda_\Sigma \Sigma)^2 = 3 E_0 - 2\lambda_\Sigma \Sigma \implies \lambda_\Sigma = 1 && [\text{D.QB.0.2}, \text{LA}] \\
\lambda_\Sigma \lambda_J = \lambda_K \wedge \lambda_J \lambda_K = \lambda_E = \lambda_\Sigma \wedge \lambda_W = \lambda_J^2 = \lambda_W^2 &\implies \lambda \in \{ (1,1,1,1,1), (-1,-1,1,1,1) \} = \{ \mathrm{id}, \mathrm{Ad}_{\mathbb{S}} \} && [\text{T.QB.0.5–0.7}, \text{T.BO.3.1}] \\
[H_1, E_{12}] = 2 E_{12} \wedge [H_2, E_{12}] = -E_{12} &\implies \Delta(\mathfrak{su}(3)) = \pm\{ (2,-1), (1,1), (-1,2) \} \wedge \det K \neq 0 && [\text{T.BO.1.1}, \text{T.BO.1.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.FR.3.2 [\lambda_2/\lambda_1,v(R^{\mathrm{T}})]
Stmt: \Bigl( \forall e \neq e' \in E_{\mathrm{dir}}(\Gamma) : \mathbb{E}_{\mu_p}[x_e x_{e'}] - \mathbb{E}_{\mu_p}[x_e]\mathbb{E}_{\mu_p}[x_{e'}] = 0 \Bigr) \wedge \Bigl( \lambda_{1,2} := \frac{3 \pm \sqrt{21}}{2} \implies \frac{\lambda_2}{\lambda_1} = \frac{\sqrt{21} - 5}{2} < 0 \Bigr) \wedge \Bigl( \forall R \subseteq E_{\mathrm{dir}}(\Gamma) : v_\Gamma(R^{\mathrm{T}}) = v_\Gamma(R) \wedge \Bigl( \forall f : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \mathbb{R} : (\forall R : f(R^{\mathrm{T}}) = -f(R)) \implies \sum_R v_\Gamma(R) f(R) = 0 \Bigr) \Bigr)
Proof:
\[\begin{aligned}
\mu_p = \bigotimes_{e \in E_{\mathrm{dir}}(\Gamma)} \mathrm{Ber}(p) &\implies \forall e \neq e' : \mathbb{E}_{\mu_p}[x_e x_{e'}] = p^2 = \mathbb{E}_{\mu_p}[x_e]\mathbb{E}_{\mu_p}[x_{e'}] && [\text{PR}] \\
\frac{3 - \sqrt{21}}{3 + \sqrt{21}} &= \frac{(3 - \sqrt{21})^2}{9 - 21} = \frac{30 - 6\sqrt{21}}{-12} = \frac{\sqrt{21} - 5}{2} < 0 && [\text{T.FR.2.3}, \text{AL}] \\
\tau_{R^{\mathrm{T}}}(v) = (\partial_R^{\rightarrow}(v), \partial_R^{\leftarrow}(v)) \implies |\mathcal{C}_{R^{\mathrm{T}}}| = |\mathcal{C}_R| &\wedge \operatorname{cov}_{R^{\mathrm{T}}}(e^{\mathrm{T}}) = \operatorname{cov}_R(e) \implies v_\Gamma(R^{\mathrm{T}}) = v_\Gamma(R) && [\text{D.BT.0.8}, \text{T.FR.2.2}] \\
\sum_R v_\Gamma(R) f(R) &= \tfrac{1}{2}\sum_R \bigl( v_\Gamma(R) f(R) + v_\Gamma(R^{\mathrm{T}}) f(R^{\mathrm{T}}) \bigr) = 0 && [\text{CM}] \quad \blacksquare
\end{aligned}\]

T.FR.3.3 [M_w,c_w]
Stmt: \Bigl( \forall R \in \mathrm{Cov}(\Gamma) : S_{\mathbf{1}}(R) = |R| \wedge S_{\mathbf{1}_{(1,1)}}(R) = |\mathcal{C}_R| = \tfrac{1}{2}|R| \Bigr) \wedge \Bigl( c_w := \max_{(a,b) : a + b \le \max_v n(v)} w(a,b)\,b \implies M_w(\Gamma) \le c_w\, |V_\Gamma| \ln 2 \Bigr) \wedge \Bigl( \forall \alpha, \alpha' \in \Phi_0^{E_{\mathrm{int}}(\Sigma)} : m_{\mathrm{hid}}(\Sigma; \alpha) = m_{\mathrm{hid}}(\Sigma; \alpha') \Bigr)
Proof:
\[\begin{aligned}
\forall R \in \mathrm{Cov}(\Gamma) &: \sum_{v \in V_\Gamma} \partial_R^{\rightarrow}(v) = |R| \wedge \sum_{v \in \mathcal{C}_R} 1 = |\mathcal{C}_R| = \tfrac{1}{2}|R| && [\text{D.FR.3.1}, \text{T.FR.2.2}] \\
\forall R \in \mathrm{Cov}(\Gamma) &: S_w(R) \le |V_\Gamma|\, c_w \implies M_w(\Gamma) \le c_w\, |V_\Gamma| \ln 2 && [\text{D.FR.3.1}, \text{AN}] \\
m_{\mathrm{hid}}(\Sigma) = \frac{|E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma|\ln 2}{\mathfrak{h}} &\implies \forall \alpha, \alpha' \in \Phi_0^{E_{\mathrm{int}}(\Sigma)} : m_{\mathrm{hid}}(\Sigma; \alpha) = m_{\mathrm{hid}}(\Sigma; \alpha') && [\text{T.FR.0.2}] \quad \blacksquare
\end{aligned}\]

T.FR.3.4 [\Pi_{\mathcal{R}},\Pi_{\mathcal{V}},\iota_\Phi]
Stmt: \Bigl( \forall i \in \{1,2,3\} : W_i \Pi_{\mathcal{R}} = W_i = \Pi_{\mathcal{R}} W_i \Pi_{\mathcal{R}} \neq 0 \wedge W_i \Pi_{\mathcal{V}} = 0 = \Pi_{\mathcal{V}} W_i \Bigr) \wedge \Bigl( \sum_{i=1}^{3} W_i^2 = E_0 + \mathbb{S} = 2\Pi_{\mathcal{R}} \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im} \Pi_{\mathcal{V}} \Bigr) \wedge \Bigl( \iota_\Phi^2 = \mathrm{id}_{\Phi_0} \wedge \neg\exists M \in \mathrm{GL}_4(\mathbb{C}) : M \Pi_{\mathcal{R}} M^{-1} = \Pi_{\mathcal{V}} \Bigr)
Proof:
\[\begin{aligned}
\forall i : W_i \Pi_{\mathcal{V}} = 0 \wedge \Pi_{\mathcal{R}} + \Pi_{\mathcal{V}} = E_0 &\implies W_i = W_i(\Pi_{\mathcal{R}} + \Pi_{\mathcal{V}}) = W_i \Pi_{\mathcal{R}} = \Pi_{\mathcal{R}} W_i \Pi_{\mathcal{R}} && [\text{T.QB.0.4}, \text{T.QB.0.10}] \\
\Sigma = 2\mathbb{S} - E_0 &\implies \sum_{i=1}^{3} W_i^2 = \tfrac{3}{2} E_0 + \tfrac{1}{2}(2\mathbb{S} - E_0) = E_0 + \mathbb{S} = 2\Pi_{\mathcal{R}} && [\text{T.QB.0.4}] \\
\mathfrak{T}(M \Pi_{\mathcal{R}} M^{-1}) = \mathfrak{T}(\Pi_{\mathcal{R}}) = 3 \neq 1 = \mathfrak{T}(\Pi_{\mathcal{V}}) &\implies \neg\exists M \in \mathrm{GL}_4(\mathbb{C}) : M \Pi_{\mathcal{R}} M^{-1} = \Pi_{\mathcal{V}} && [\text{T.QB.0.4}, \text{LA}] \quad \blacksquare
\end{aligned}\]
D.FR.4.1 [W_\Gamma,\bar{\rho}_\Gamma,\Delta_\Gamma^{-1},V_{\mathrm{eff}}]
Type: p, q, y : (0, \tfrac{1}{4}) \to \mathbb{R}_{>0} \wedge W_\Gamma, N_\Gamma, \hat{p}_\Gamma, G_\Gamma : (0, 1) \to \mathbb{R} \wedge \bar{\rho}_\Gamma \in \mathcal{D}_1^+(\mathbb{C}^4) \wedge \Delta_\Gamma^{-1} \in \mathrm{End}(\mathfrak{H}(\mathbb{C}^4)) \wedge \operatorname{Str}_{\mathbb{S}} : \mathrm{End}(\mathfrak{H}(\mathbb{C}^4)) \to \mathbb{C} \wedge V_{\mathrm{eff}} : (0, \tfrac{1}{4}) \setminus \{\varepsilon_\Gamma^*\} \to \mathbb{R}
Sema: p(\varepsilon_q) := 1 - 4\varepsilon_q \wedge q(\varepsilon_q) := 4\varepsilon_q \wedge y(\varepsilon_q) := 16\Bigl(\frac{p}{q}\Bigr)^2 \wedge W_\Gamma(p) := \sum_{k} c_k^{\mathrm{cov}}(\Gamma)\, 16^k p^{2k} q^{2E_\Gamma - 2k} \wedge N_\Gamma(p) := \sum_k 2k\, c_k^{\mathrm{cov}}(\Gamma)\, 16^k p^{2k} q^{2E_\Gamma - 2k} \wedge \hat{p}_\Gamma := \frac{N_\Gamma(p)}{2E_\Gamma W_\Gamma(p)} \wedge \bar{\rho}_\Gamma := \hat{p}_\Gamma \frac{\Pi_{\mathcal{R}}}{3} + (1 - \hat{p}_\Gamma)\Pi_{\mathcal{V}} \wedge G_\Gamma(p) := B_\Gamma(p) - p^{2E_\Gamma} \wedge \operatorname{Str}_{\mathbb{S}}(X) := \mathfrak{T}(\mathrm{Ad}_{\mathbb{S}} \circ X) \wedge V_{1,\Gamma} := \tfrac{9}{2}\ln\frac{3}{\hat{p}_\Gamma} - \tfrac{1}{2}\ln(1 - \hat{p}_\Gamma) - \tfrac{3}{2}\ln(pq) - 6\ln|G_\Gamma(p)| \wedge V_{0,\Gamma} := -\ln W_\Gamma(p) \wedge P(\Gamma | \varepsilon_q) := \frac{W_\Gamma(p)}{\sum_{\Gamma' \in \mathbb{F}} W_{\Gamma'}(p)} \wedge V_{\mathrm{eff}}(\varepsilon_q) := \sum_{\Gamma \in \mathbb{F}} P(\Gamma | \varepsilon_q)\bigl(V_{0,\Gamma} + V_{1,\Gamma}\bigr)

D.FR.4.2 [\mathcal{G}_B,Z_B^{\mathrm{A}},Z_B^{\mathrm{N}},m_B^2,\hat{U},Q_J]
Type: \mathcal{G}_B : \mathbf{Set} \wedge \mathcal{W}_\Gamma^{\mathrm{A}}, \mathcal{W}_\Gamma^{\mathrm{N}} : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \mathbb{Z}[t,u] \wedge Z_B^{\mathrm{A}}, Z_B^{\mathrm{N}} : \{-1,0,+1\} \times \tau \to \mathbb{Z}[t,u] \wedge m_B^2 : \{-1,0,+1\} \times \tau \to \mathbb{Q}(t,u) \wedge Q_J \in M_2(\mathbb{Z}[x_+, x_-]) \wedge \hat{U} \in \mathrm{End}(\mathbb{Z}[x_\pm, y_d, z_d][\mathfrak{S}_B])
Sema: \mathcal{G}_B := \{ [\Gamma] : \Gamma \in \mathfrak{G}_{<\omega}^{\mathrm{conn}} \wedge |V_\Gamma| \le B \} \wedge L(R) := |\{ v \in V_\Gamma : k_v(R) \ge 4 \}| \wedge \mathcal{W}_\Gamma^{\mathrm{A}}(R) := v_\Gamma(R)^2 t^{|R|} u^{L(R)} \wedge \mathcal{W}_\Gamma^{\mathrm{N}}(R) := 2^{|R|} t^{|R|} u^{L(R)} \wedge \Delta S(\Gamma, R) := \tfrac{3}{2}\bigl(2E_\Gamma - |R|\bigr) \wedge Z_B^{\mathrm{N}}(q, S) := \sum_{\Gamma \in \mathcal{G}_B} \sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} m_q 2^{|R| - 2} t^{|R|} u^{L(R)} N_S(\Gamma, R) \wedge m_B^2(q, S) := \frac{1}{Z_B^{\mathrm{N}}(q, S)} \sum_{\Gamma, R} m_q 2^{|R| - 2} t^{|R|} u^{L(R)} N_S(\Gamma, R) \Delta S(\Gamma, R) \wedge Q_J := \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} \wedge \Phi_{\Gamma_0}(t) := \sum_{R \in \mathrm{Cov}(\Gamma_0)} v_{\Gamma_0}(R)^2 t^{|R|}

T.FR.4.1 [\operatorname{Str}_{\mathbb{S}},V_{\mathrm{eff}},\chi_\Gamma]
Stmt: \bigl( \dim\mathcal{E}_{++} + \dim\mathcal{E}_{+-} = 7 + 3 = 10 \wedge \dim\mathcal{E}_{-+} + \dim\mathcal{E}_{--} = 3 + 3 = 6 \bigr) \wedge \operatorname{Str}_{\mathbb{S}}(I_{16}) = 10 - 6 = 4 \wedge \Bigl( \forall \varepsilon_q \in (0, \tfrac{1}{4}) \setminus \{\varepsilon_\Gamma^*\} : \operatorname{Spec}(\Delta_\Gamma^{-1}) = \bigl\{ \tfrac{3}{\hat{p}_\Gamma}\ (\times 9),\, \tfrac{1}{1-\hat{p}_\Gamma}\ (\times 1),\, p G_\Gamma^2\ (\times 3),\, q G_\Gamma^2\ (\times 3) \bigr\} \wedge V_{1,\Gamma} = \tfrac{1}{2}\operatorname{Str}_{\mathbb{S}}\ln \Delta_\Gamma^{-1} \Bigr) \wedge \Bigl( \lim_{\varepsilon_q \to 0^+} V_{\mathrm{eff}}(\varepsilon_q) = \lim_{\varepsilon_q \to \frac{1}{4}^-} V_{\mathrm{eff}}(\varepsilon_q) = \lim_{\varepsilon_q \to \varepsilon_\Gamma^*} V_{\mathrm{eff}}(\varepsilon_q) = +\infty \Bigr) \wedge \Bigl( \chi_\Gamma(y) := \frac{d\langle K \rangle_\Gamma^{\mathrm{cov}}}{dy} = \frac{2\operatorname{Var}_y(|\mathcal{C}|)}{y} \Bigr)
Proof:
\[\begin{aligned}
\dim\mathcal{E}_{++} + \dim\mathcal{E}_{+-} = 7 + 3 = 10 \wedge \dim\mathcal{E}_{-+} + \dim\mathcal{E}_{--} = 3 + 3 = 6 &\implies \operatorname{Str}_{\mathbb{S}}(I_{16}) = 10 - 6 = 4 && [\text{T.QB.0.2}, \text{D.FR.4.1}] \\
\tfrac{1}{2}\Bigl(9\ln\frac{3}{\hat{p}_\Gamma} + \ln\frac{1}{1-\hat{p}_\Gamma} - 3\ln(p G_\Gamma^2) - 3\ln(q G_\Gamma^2)\Bigr) &= \tfrac{9}{2}\ln\frac{3}{\hat{p}_\Gamma} - \tfrac{1}{2}\ln(1-\hat{p}_\Gamma) - \tfrac{3}{2}\ln(pq) - 6\ln|G_\Gamma| = V_{1,\Gamma} && [\text{D.FR.4.1}, \text{AN}] \\
G_\Gamma(p_\Gamma^*) = 0 \wedge W_\Gamma(1) = 0 \wedge \lim_{\varepsilon_q \to \frac{1}{4}^-} \hat{p}_\Gamma = 0 &\implies \lim_{\varepsilon_q \to 0^+} V_{\mathrm{eff}} = \lim_{\varepsilon_q \to \frac{1}{4}^-} V_{\mathrm{eff}} = \lim_{\varepsilon_q \to \varepsilon_\Gamma^*} V_{\mathrm{eff}} = +\infty && [\text{D.FR.4.1}, \text{T.FR.2.3}, \text{AN}] \\
\langle K \rangle_\Gamma^{\mathrm{cov}} = 2y\frac{\mathcal{Z}_\Gamma'(y)}{\mathcal{Z}_\Gamma(y)} &\implies \frac{d\langle K \rangle_\Gamma^{\mathrm{cov}}}{dy} = \frac{2\operatorname{Var}_y(|\mathcal{C}|)}{y} && [\text{D.FR.4.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.FR.4.2 [Z_B^{\mathrm{N}},m_B^2]
Stmt: \Bigl( m_q := \bigl|\{ (\sigma_1, \sigma_2) \in \{\pm 1\}^2 : \tfrac{1}{2}(\sigma_1 - \sigma_2) = q \}\bigr| = 2\delta_{q,0} + \delta_{|q|,1} \implies \sum_{\sigma : q(c,\sigma) = q} |w(R, \sigma)|^2 = m_q 2^{|R|-2} \Bigr) \wedge \Bigl( Z_B^{\bullet}(q, S) = Z_B^{\bullet}(-q, S) \Bigr) \wedge \Bigl( \bigl|\Pi_{\mathcal{V}} - \rho_\circ\bigr|^2 = \tfrac{3}{4} \wedge \bigl|\tfrac{1}{3}\Pi_{\mathcal{R}} - \rho_\circ\bigr|^2 = \tfrac{1}{12} \Bigr) \wedge \Bigl( \forall q, q' \in \{-1,0,+1\} : m_B^2(q, S) = m_B^2(q', S) \wedge 0 < m_B^2(q, S) \le \tfrac{3}{2} B(B - 1) \Bigr)
Proof:
\[\begin{aligned}
|w(R, \sigma)| = 1 \wedge \bigl|\{\sigma \in \{\pm 1\}^R : q(c, \sigma) = q\}\bigr| = m_q 2^{|R|-2} &\implies \sum_{\sigma : q(c,\sigma) = q} |w(R, \sigma)|^2 = m_q 2^{|R|-2} && [\text{T.BO.2.3}, \text{T.BO.4.1}, \text{CM}] \\
(\sigma \mapsto -\sigma) \implies (q \mapsto -q \wedge |w| \mapsto |w|) &\implies Z_B^{\bullet}(q, S) = Z_B^{\bullet}(-q, S) && [\text{D.FR.4.2}, \text{T.BO.2.5}] \\
\operatorname{spec}(\Pi_{\mathcal{V}} - \tfrac{1}{4} I_4) = (-\tfrac{1}{4}, -\tfrac{1}{4}, -\tfrac{1}{4}, \tfrac{3}{4}) &\implies |\Pi_{\mathcal{V}} - \rho_\circ|^2 = \tfrac{3}{16} + \tfrac{9}{16} = \tfrac{3}{4} && [\text{T.QB.0.4}, \text{LA}] \\
\operatorname{spec}(\tfrac{1}{3}\Pi_{\mathcal{R}} - \tfrac{1}{4} I_4) = (\tfrac{1}{12}, \tfrac{1}{12}, \tfrac{1}{12}, -\tfrac{1}{4}) &\implies |\tfrac{1}{3}\Pi_{\mathcal{R}} - \rho_\circ|^2 = \tfrac{3}{144} + \tfrac{1}{16} = \tfrac{1}{12} && [\text{T.QB.0.4}, \text{LA}] \\
\Delta S(\Gamma, R) = \tfrac{3}{2}(2E_\Gamma - |R|) \le \tfrac{3}{2} B(B - 1) &\implies m_B^2(q, S) = m_B^2(q', S) \le \tfrac{3}{2} B(B - 1) && [\text{D.FR.4.2}, \text{T.QB.2.6}] \quad \blacksquare
\end{aligned}\]

T.FR.4.3 [Q_J,\hat{U},\Phi_{\Gamma_0}]
Stmt: \Bigl( \forall x_+^{a_+} x_-^{a_-} \prod_d y_d^{m_d} z_d^{n_d} \in \operatorname{supp}\langle s' | \hat{U}^n | s \rangle : a_+ - a_- = |R'| - |R| \wedge \sum_d (m_d - n_d) = |V'| - |V| \wedge \sum_d d(m_d - n_d) = E' - E \Bigr) \wedge \Bigl( (x_-, x_+) Q_J = (0, 0) \wedge \operatorname{rk} Q_J = 1 \wedge p = \frac{x_+}{x_+ + x_-} \Bigr) \wedge \Bigl( \sum_{n=0}^{\infty} \langle \varnothing | \hat{U}_{\mathrm{pair}}^n | \varnothing \rangle w^n = \frac{1}{1 - w^2 x_+ x_-} \Bigr) \wedge \Bigl( q^{2E_{\Gamma_0}} \Phi_{\Gamma_0}\Bigl(\frac{p}{q}\Bigr) = W_{\Gamma_0}(p) \Bigr) \wedge \Bigl( Z_\gamma\bigl(\tfrac{1}{3}\Pi_{\mathcal{R}}\bigr) = e^{-\gamma/3} \wedge Z_\gamma(\Pi_{\mathcal{V}}) = e^{-\gamma} \Bigr)
Proof:
\[\begin{aligned}
\Delta(V, E, |R|)\bigl(J^\pm, N^+(d), N^-(d, r)\bigr) = \bigl((0,0,\pm 1), (1,d,0), (-1,-d,-r)\bigr) &\implies (a_+ - a_-, \sum (m_d - n_d), \sum d(m_d - n_d)) = (\Delta|R|, \Delta V, \Delta E) && [\text{D.FR.4.2}, \text{A.3}] \\
(x_-, x_+)\begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} = (0, 0) \wedge \det Q_J = 0 &\implies \ker Q_J^{\mathrm{T}} = \operatorname{span}\{(x_-, x_+)\} \implies p = \frac{x_+}{x_+ + x_-} && [\text{D.FR.4.2}, \text{LA}] \\
\langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m} | \varnothing \rangle = (x_+ x_-)^m \wedge \langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m+1} | \varnothing \rangle = 0 &\implies \sum_{n=0}^{\infty} \langle \varnothing | \hat{U}_{\mathrm{pair}}^n | \varnothing \rangle w^n = \frac{1}{1 - w^2 x_+ x_-} && [\text{AL}] \\
q^{2E_{\Gamma_0}} \sum_k c_k^{\mathrm{cov}} 16^k \Bigl(\frac{p}{q}\Bigr)^{2k} &= \sum_k c_k^{\mathrm{cov}} 16^k p^{2k} q^{2E_{\Gamma_0} - 2k} = W_{\Gamma_0}(p) && [\text{D.FR.4.1}, \text{D.FR.4.2}] \\
\operatorname{spec}(\tfrac{1}{3}\Pi_{\mathcal{R}}) = (\tfrac{1}{3}, \tfrac{1}{3}, \tfrac{1}{3}, 0) \wedge \operatorname{spec}(\Pi_{\mathcal{V}}) = (0,0,0,1) &\implies Z_\gamma(\tfrac{1}{3}\Pi_{\mathcal{R}}) = e^{-\gamma/3} \wedge Z_\gamma(\Pi_{\mathcal{V}}) = e^{-\gamma} && [\text{D.QB.2.1}, \text{T.QB.0.4}] \quad \blacksquare
\end{aligned}\]
D.FR.5.1 [U_{C_3},H(a,z),r_j(\delta),Q_r,\mathcal{H}_c,\mathcal{H}_c^{(q)}]
Type: u \in \mathrm{SU}(2) \wedge U_{C_3} \in \mathrm{U}(4) \wedge P \in S_3 \wedge H(a, z) \in \mathfrak{H}(\mathbb{C}^3) \wedge r_j, Q_r : \mathbb{R} \to \mathbb{R} \wedge \mathcal{H}_c, \mathcal{H}_c^{(q)} : \mathbf{Set}
Sema: u := \tfrac{1}{2}\bigl(I_2 - i(\sigma_1 + \sigma_2 + \sigma_3)\bigr) \wedge U_{C_3} := u \otimes u \wedge P := P_{(123)} \wedge H(a, z) := a I_3 + z P + z^* P^{\mathrm{T}} \wedge \forall j \in \{0,1,2\} : r_j(\delta) := 1 + \sqrt{2}\cos\Bigl(\delta + \frac{2\pi j}{3}\Bigr) \wedge Q_r(\delta) := \frac{\sum_{j=0}^{2} r_j(\delta)^2}{\bigl(\sum_{j=0}^{2} r_j(\delta)\bigr)^2} \wedge \mathcal{H}_c := F_{J^\pm} \otimes \mathcal{H}_{T(1)} \wedge \mathcal{H}_c^{(q)} := \mathcal{H}_c \otimes \mathcal{H}_{\mathfrak{s}}^{(3)}

T.FR.5.1 [\Sigma,H(a,z),Q_r]
Stmt: \Bigl( \sum_{i=1}^{3} [J_i, K_i] = 2i\Sigma \in \mathcal{E}_{++} \wedge \operatorname{tr} T(1) = 3 \wedge \dim \mathcal{H}_c = 9 \Bigr) \wedge \Bigl( U_{C_3}^3 = I_4 \wedge \forall X \in \{W, J, K\}, \forall i \in \{1,2,3\} : U_{C_3} X_i U_{C_3}^\dagger = X_{(i \bmod 3) + 1} \Bigr) \wedge \Bigl( \{ H \in \mathfrak{H}(\mathbb{C}^3) : [H, P] = 0 \} = \{ H(a, z) : a \in \mathbb{R}, z \in \mathbb{C} \} \wedge \det(x I_3 - H(a, z)) = (x - a)^3 - 3|z|^2(x - a) - 2\operatorname{Re}(z^3) \Bigr) \wedge \Bigl( \lambda_j = A + B\cos\Bigl(\delta + \frac{2\pi j}{3}\Bigr) \wedge \sum_{j=0}^{2} \lambda_j = 3 \wedge \sum_{j=0}^{2} (\lambda_j - A)^2 = 3 \implies A = 1 \wedge B = \sqrt{2} \wedge \forall j : 2(r_j(\delta) - 1)^3 - 3(r_j(\delta) - 1) - \sqrt{2}\cos(3\delta) = 0 \wedge Q_r(\delta) = \frac{2}{3} \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{3} [J_i, K_i] = i\sum_{i=1}^{3}(\Sigma - E^{ii}) = i(3\Sigma - \Sigma) &= 2i\Sigma \in \mathcal{E}_{++} && [\text{T.QB.0.3}, \text{T.QB.0.7}] \\
\det(x I_4 - T(1)) = x^4 - 3x^3 - 3x^2 &\implies \operatorname{tr} T(1) = 3 \implies \dim \mathcal{H}_c = 3 \cdot 3 = 9 && [\text{T.QB.1.4}, \text{T.FR.2.3}, \text{D.FR.5.1}] \\
U_{C_3}^3 = u^3 \otimes u^3 = I_4 &\wedge \forall X \in \{W, J, K\} : U_{C_3} X_i U_{C_3}^\dagger = X_{(i \bmod 3) + 1} && [\text{D.FR.5.1}, \text{T.QB.0.1}, \text{LA}] \\
[H, P] = 0 \wedge H^\dagger = H &\iff \exists a \in \mathbb{R}, z \in \mathbb{C} : H = H(a, z) \implies \det(x I_3 - H(a,z)) = (x - a)^3 - 3|z|^2(x - a) - 2\operatorname{Re}(z^3) && [\text{D.FR.5.1}, \text{LA}] \\
\sum_{j=0}^{2} \cos\Bigl(\delta + \frac{2\pi j}{3}\Bigr) = 0 \wedge \sum_{j=0}^{2} \cos^2\Bigl(\delta + \frac{2\pi j}{3}\Bigr) = \frac{3}{2} &\implies 3A = 3 \wedge \frac{3}{2} B^2 = 3 \implies A = 1 \wedge B = \sqrt{2} && [\text{AN}] \\
\sum_{j=0}^{2} r_j(\delta) = 3 \wedge \sum_{j=0}^{2} r_j(\delta)^2 = 3 + 2\cdot\frac{3}{2} = 6 &\implies Q_r(\delta) = \frac{6}{9} = \frac{2}{3} \wedge 2(r_j - 1)^3 - 3(r_j - 1) - \sqrt{2}\cos(3\delta) = 0 && [\text{D.FR.5.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.FR.5.2 [S_3,A_3,\varepsilon,C]
Stmt: \Bigl( \bigl(\dim_{\mathbb{R}} \operatorname{comm}_{\mathfrak{H}(\mathbb{C}^3)}(G)\bigr)_{G \in \{\{e\}, \mathbb{Z}_2, C_3, S_3\}} = (9, 5, 3, 2) \wedge \operatorname{spec}(a I_3 + b J_3) = \{a + 3b, a, a\} \Bigr) \wedge \Bigl( \operatorname{disc}\bigl(\det(x I_3 - H(a, z))\bigr) = 108(\operatorname{Im} z^3)^2 = 0 \iff \arg z \in \tfrac{\pi}{3}\mathbb{Z} \Bigr) \wedge \Bigl( \operatorname{Stab}_{S_3}(\varepsilon) = A_3 = C_3 = S_3 \cap \mathrm{SU}(3) \Bigr) \wedge \Bigl( \forall H \in \mathfrak{H}(\mathbb{C}^3) : \sum_{l=1}^{3}(H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = \mathfrak{T}(H)\varepsilon_{ijk} \wedge (H \otimes I_3 - I_3 \otimes H^{\mathrm{T}})\operatorname{vec}(I_3) = 0 \Bigr) \wedge \Bigl( C_3^{\otimes} := \tfrac{1}{2}\Bigl(\sum_{i,j} \rho_3(E_{ij})\rho_3(E_{ji}) - \tfrac{1}{3}\rho_3(I_3)^2\Bigr) \implies C_3^{\otimes}(C_3^{\otimes} - 3I_{27})(C_3^{\otimes} - 6I_{27}) = 0 \wedge (\dim \ker C_3^{\otimes}, \dim \ker(C_3^{\otimes} - 3I_{27}), \dim \ker(C_3^{\otimes} - 6I_{27})) = (1, 16, 10) \Bigr)
Proof:
\[\begin{aligned}
\dim\{H \in \mathfrak{H}(\mathbb{C}^3) : [H, P_\pi] = 0\ (\forall \pi \in G)\} &= (9, 5, 3, 2) \wedge \operatorname{charpoly}(a I_3 + b J_3) = (x - a - 3b)(x - a)^2 && [\text{T.BO.1.1}, \text{LA}] \\
\operatorname{disc} = -4(-3|z|^2)^3 - 27(-2\operatorname{Re} z^3)^2 &= 108\bigl(|z|^6 - (\operatorname{Re} z^3)^2\bigr) = 108(\operatorname{Im} z^3)^2 = 0 \iff \arg z \in \tfrac{\pi}{3}\mathbb{Z} && [\text{T.FR.5.1}, \text{AL}] \\
\varepsilon_{ijk} (P_\pi)^i{}_a (P_\pi)^j{}_b (P_\pi)^k{}_c = \det(P_\pi)\varepsilon_{abc} = \operatorname{sgn}(\pi)\varepsilon_{abc} &\implies \operatorname{Stab}_{S_3}(\varepsilon) = \{ \pi \in S_3 : \operatorname{sgn}(\pi) = 1 \} = A_3 = S_3 \cap \mathrm{SU}(3) && [\text{T.BO.1.4}, \text{GT}] \\
\sum_l (H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = \mathfrak{T}(H)\varepsilon_{ijk} &\wedge \operatorname{vec}(H I_3 - I_3 H) = 0 && [\text{T.BO.1.4}, \text{LA}] \\
\operatorname{tr}(C_3^{\otimes}) = 108 \wedge \operatorname{tr}((C_3^{\otimes})^2) = 504 \wedge C_3^{\otimes}(C_3^{\otimes} - 3)(C_3^{\otimes} - 6) = 0 &\implies (m_0, m_3, m_6) = (1, 16, 10) && [\text{GT}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.FR.5.3 [\delta_\ell,\delta_q,\delta_\nu]
Stmt: \Bigl( \sum_{i=1}^{3} [J_i \otimes I_3, K_i \otimes I_3] = 2i\Sigma \otimes I_3 \wedge \sum_{a=1}^{8} T_a^2 = \tfrac{4}{3} I_3 \wedge \dim \mathcal{H}_c^{(q)} = 27 \Bigr) \wedge \Bigl( \delta_\ell := \frac{2}{\dim \mathcal{H}_c} = \frac{2}{9} \wedge \delta_q := \frac{2}{\dim \mathcal{H}_c^{(q)}} = \frac{2}{27} \wedge \delta_\nu := \frac{2}{\dim \mathcal{K}_1} = \frac{1}{8} \implies 16\delta_\nu = 9\delta_\ell = 27\delta_q = 2 \wedge 3\delta_q = \delta_\ell \wedge \delta_q < \delta_\nu < \delta_\ell \wedge 216(\delta_q, \delta_\nu, \delta_\ell) = (16, 27, 48) \Bigr) \wedge \Bigl( \forall \delta \in \{ \delta_\ell, \delta_q, \delta_\nu \} : Q_r(\delta) = \frac{2}{3} \wedge r_1(\delta)^2 < r_2(\delta)^2 < r_0(\delta)^2 \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{3} [J_i \otimes I_3, K_i \otimes I_3] = \Bigl(\sum_{i=1}^{3}[J_i, K_i]\Bigr) \otimes I_3 &= 2i\Sigma \otimes I_3 \wedge \sum_{a=1}^{8} T_a^2 = \tfrac{1}{2}(3 I_3 - \tfrac{1}{3} I_3) = \tfrac{4}{3} I_3 && [\text{T.FR.5.1}, \text{T.BO.1.2}, \text{LA}] \\
\dim \mathcal{H}_c^{(q)} = 9 \cdot 3 = 27 \wedge \dim \mathcal{K}_1 = 16 &\implies \delta_\ell = \frac{2}{9} \wedge \delta_q = \frac{2}{27} \wedge \delta_\nu = \frac{2}{16} = \frac{1}{8} && [\text{T.QB.1.5}, \text{D.FR.5.1}, \text{T.FR.5.1}] \\
16\cdot\frac{1}{8} = 9\cdot\frac{2}{9} = 27\cdot\frac{2}{27} = 2 \wedge 3\cdot\frac{2}{27} = \frac{2}{9} &\wedge 216\Bigl(\frac{2}{27}, \frac{1}{8}, \frac{2}{9}\Bigr) = (16, 27, 48) && [\text{T.BT.1.1}] \\
\forall \delta \in \Bigl(0, \frac{\pi}{12}\Bigr) : r_1(\delta) > 0 \wedge r_1(\delta) < r_2(\delta) < r_0(\delta) &\implies Q_r(\delta) = \frac{2}{3} \wedge r_1(\delta)^2 < r_2(\delta)^2 < r_0(\delta)^2 && [\text{T.FR.5.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]
D.FR.6.1 [\mathcal{H}_\omega,\hat{\chi},\hat{\kappa},\mathcal{H}_{\mathrm{ext}},\mathbf{F}_{\mathrm{ext}}]
Type: \mathcal{H}_\omega(c), \mathcal{H}_{\mathrm{ext}}(c) : \mathbf{Set} \wedge \hat{\omega}, \hat{\chi}, \hat{\kappa}, P_L, P_R \in \mathfrak{H}(\mathcal{H}_\omega(c)) \wedge h(\mathbf{c}) \in \mathfrak{H}(\mathcal{H}_{\mathsf{v}}) \wedge \mathbf{F}_{\mathrm{ext}} \in \mathfrak{H}(\mathcal{H}_{\mathrm{ext}}(c))
Sema: \mathcal{H}_\omega(c) := \operatorname{span}_{\mathbb{C}}\{ |c\rangle, |\omega(c)\rangle \} \wedge \hat{\omega}|c\rangle := |\omega(c)\rangle \wedge \hat{\omega}|\omega(c)\rangle := |c\rangle \wedge \hat{\chi} := i\bigl(|c\rangle\langle\omega(c)| - |\omega(c)\rangle\langle c|\bigr) \wedge \hat{\kappa} := |c\rangle\langle c| - |\omega(c)\rangle\langle\omega(c)| \wedge P_L := \tfrac{1}{2}(I_2 + \hat{\chi}) \wedge P_R := \tfrac{1}{2}(I_2 - \hat{\chi}) \wedge |L\rangle := \tfrac{1}{\sqrt{2}}(|c\rangle - i|\omega(c)\rangle) \wedge |R\rangle := \tfrac{1}{\sqrt{2}}(|c\rangle + i|\omega(c)\rangle) \wedge \mathcal{H}_{\mathrm{ext}}(c) := \mathcal{H}_{\mathsf{v}} \otimes \mathcal{H}_\omega(c) \wedge P_{L/R}^{\mathrm{ext}} := I_2 \otimes P_{L/R} \wedge S_\chi := \begin{pmatrix} 1 & 1 \\ -i & i \end{pmatrix} \wedge U_\chi := I_2 \otimes S_\chi \wedge h(\mathbf{c}) := \tfrac{1}{2}\sum_{a=0}^{3} c_a \sigma_a \wedge \mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c}) := h(\mathbf{c}) \otimes I_2 \wedge \hat{Q}_{\mathrm{EM}} := q_{\mathrm{core}}(c)\,\hat{\kappa} \wedge \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) := h(\mathbf{c}) \otimes I_2 + q\, I_2 \otimes \hat{\kappa}

T.FR.6.1 [\hat{\omega},\hat{\chi},\hat{\kappa},H^1]
Stmt: \bigl( \hat{\omega}^2 = \hat{\chi}^2 = \hat{\kappa}^2 = I_2 \wedge \{\hat{\omega}, \hat{\chi}\} = \{\hat{\chi}, \hat{\kappa}\} = \{\hat{\kappa}, \hat{\omega}\} = 0 \wedge \hat{\omega}\hat{\chi} = -i\hat{\kappa} \wedge \hat{\chi}\hat{\kappa} = -i\hat{\omega} \wedge \hat{\kappa}\hat{\omega} = -i\hat{\chi} \bigr) \wedge \bigl( P_L^2 = P_L \wedge P_R^2 = P_R \wedge P_L P_R = 0 \wedge P_L + P_R = I_2 \wedge \mathfrak{T}(P_L) = \mathfrak{T}(P_R) = 1 \wedge \hat{\omega} P_L \hat{\omega} = P_R \wedge \hat{\kappa}|L\rangle = |R\rangle \bigr) \wedge \Bigl( \{ M \in \mathfrak{H}(\mathcal{H}_\omega) : \hat{\omega} M \hat{\omega} = -M \wedge M^2 = I_2 \} = \Bigl\{ \begin{pmatrix} a & iy \\ -iy & -a \end{pmatrix} : a^2 + y^2 = 1 \Bigr\} \Bigr) \wedge \Bigl( \forall h \in \mathrm{Hom}(\mathbb{Z}, \mathbb{Z}_2), \forall n \in \mathbb{Z} : h(-n) = h(n) \Bigr)
Proof:
\[\begin{aligned}
\hat{\omega} = \sigma_1 \wedge \hat{\chi} = -\sigma_2 \wedge \hat{\kappa} = \sigma_3 &\implies \hat{\omega}^2 = \hat{\chi}^2 = \hat{\kappa}^2 = I_2 \wedge \hat{\omega}\hat{\chi} = -i\hat{\kappa} \wedge \hat{\chi}\hat{\kappa} = -i\hat{\omega} \wedge \hat{\kappa}\hat{\omega} = -i\hat{\chi} && [\text{D.FR.6.1}, \text{LA}] \\
\hat{\omega} P_L \hat{\omega} = \tfrac{1}{2}(I_2 - \hat{\chi}) = P_R &\wedge \hat{\kappa}(|c\rangle - i|\omega(c)\rangle) = |c\rangle + i|\omega(c)\rangle \implies \hat{\kappa}|L\rangle = |R\rangle && [\text{D.FR.6.1}, \text{LA}] \\
M = \begin{pmatrix} a & x + iy \\ x - iy & b \end{pmatrix} \wedge \hat{\omega} M \hat{\omega} = -M \wedge M^2 = I_2 &\iff b = -a \wedge x = 0 \wedge a^2 + y^2 = 1 && [\text{D.FR.6.1}, \text{LA}] \\
\forall h \in \mathrm{Hom}(\mathbb{Z}, \mathbb{Z}_2) : h(-n) = -h(n) = h(n) \pmod{2} && [\text{GT}] \quad \blacksquare
\end{aligned}\]

T.FR.6.2 [\mathbf{F}_{\mathrm{ext}},F_{LR}]
Stmt: \Bigl( \forall i \in \{1,2,3\} : \bigl[\tfrac{1}{2}\sigma_i \otimes I_2, P_{L/R}^{\mathrm{ext}}\bigr] = 0 \wedge \sum_{i=1}^{3}\bigl(\tfrac{1}{2}\sigma_i \otimes I_2\bigr)^2 = \tfrac{3}{4} I_4 \neq 2\Pi_{\mathcal{R}} \wedge \{ M \in \mathrm{End}(\mathbb{C}^4) : \forall i : [M, \sigma_i \otimes I_2] = 0 \} = I_2 \otimes \mathrm{End}(\mathcal{H}_\omega) \Bigr) \wedge \Bigl( \tfrac{1}{2} U_\chi^\dagger \mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c}) U_\chi = h(\mathbf{c}) \otimes I_2 \wedge P_L^{\mathrm{ext}} \mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c}) P_R^{\mathrm{ext}} = 0 \Bigr) \wedge \Bigl( \bigl[h(\mathbf{c}) \otimes I_2, q I_2 \otimes \hat{\kappa}\bigr] = 0 \wedge \tfrac{1}{2} U_\chi^\dagger \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) U_\chi = h(\mathbf{c}) \otimes I_2 + q I_2 \otimes \sigma_1 \implies F_{LR} = F_{RL} = q I_2 \Bigr) \wedge \Bigl( \operatorname{spec}\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) = \Bigl\{ \tfrac{1}{2}(c_0 + s|\mathbf{c}|) + t q : s, t \in \{\pm 1\} \Bigr\} \wedge \Delta E_\chi = 2|q| \in \{0, 2\} \Bigr)
Proof:
\[\begin{aligned}
(\tfrac{1}{2}\sigma_i \otimes I_2)(I_2 \otimes P_{L/R}) = \tfrac{1}{2}\sigma_i \otimes P_{L/R} = (I_2 \otimes P_{L/R})(\tfrac{1}{2}\sigma_i \otimes I_2) &\wedge \sum_{i=1}^{3}\bigl(\tfrac{1}{2}\sigma_i \otimes I_2\bigr)^2 = \tfrac{3}{4} I_4 \neq 2\Pi_{\mathcal{R}} && [\text{D.FR.6.1}, \text{T.FR.3.4}, \text{SC}] \\
\tfrac{1}{2} S_\chi^\dagger I_2 S_\chi = I_2 \wedge \tfrac{1}{2} S_\chi^\dagger \hat{\kappa} S_\chi = \sigma_1 &\implies \tfrac{1}{2} U_\chi^\dagger \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) U_\chi = h(\mathbf{c}) \otimes I_2 + q I_2 \otimes \sigma_1 && [\text{D.FR.6.1}, \text{LA}] \\
&\implies F_{LL} = F_{RR} = h(\mathbf{c}) \wedge F_{LR} = F_{RL} = q I_2 && [\text{D.FR.6.1}, \text{LA}] \\
\bigl[h(\mathbf{c}) \otimes I_2, q I_2 \otimes \hat{\kappa}\bigr] = 0 \wedge \operatorname{spec}(h(\mathbf{c})) = \{\tfrac{1}{2}(c_0 \pm |\mathbf{c}|)\} \wedge \operatorname{spec}(q\hat{\kappa}) = \{\pm q\} &\implies \operatorname{spec}\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) = \{\tfrac{1}{2}(c_0 + s|\mathbf{c}|) + t q\} \wedge \Delta E_\chi = 2|q| && [\text{D.FR.6.1}, \text{T.BO.2.3}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.FR.6.3 [\mathbb{Z}_2^4,\mathrm{CPT}|_{\mathcal{H}_\omega}]
Stmt: \bigl( \langle \omega, C_{\mathrm{op}}, P_{\mathrm{op}}, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2^4 \bigr) \wedge \Bigl( \forall C \in \mathfrak{C}(\mathcal{R}) : w(C_{\mathrm{op}} C) = (-1)^{|E_C|} w(C) \wedge w(\Theta_{\mathfrak{L}} C) = w(C)^* \wedge w(P_{\mathrm{op}} C) = e^{i\pi\Theta(C)} w(C)^* \Bigr) \wedge \Bigl( \lambda_C := (-1)^{|E_C|} e^{i\pi\Theta(C)} \implies \mathrm{CPT}\big|_{\mathcal{H}_\omega(c)} = \lambda_c I_2 \wedge [\lambda_c I_2, \hat{\chi}] = 0 \wedge \mathfrak{T}(\lambda_c I_2) = 2\lambda_c \neq 0 = \mathfrak{T}(\pm\hat{\kappa}) \Bigr) \wedge \Bigl( \forall \mathbf{a} \in \{0,1\}^{E_{\mathrm{dir}}} : v_{\mathbf{a}}(R) = (-1)^{\sum_{e \in R} a_e} v_{\mathbf{0}}(R) \Bigr) \wedge \Bigl( \forall i,j \in \{1,2,3\} : \mathrm{Ad}_{\mathbb{S}}([J_i, K_j]) = [J_i, K_j] \Bigr)
Proof:
\[\begin{aligned}
[X, Y] = 0 \wedge X^2 = \mathrm{id}\ (\forall X, Y \in \{\omega, C_{\mathrm{op}}, P_{\mathrm{op}}, \Theta_{\mathfrak{L}}\}) &\implies \langle \omega, C_{\mathrm{op}}, P_{\mathrm{op}}, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2^4 && [\text{D.BO.2.4}, \text{T.QB.1.6}, \text{GT}] \\
w(P_{\mathrm{op}} C) = \mathcal{J}(C)\Bigl(\prod_{e \in E_C} \sigma_e e^{i(\pi - \alpha_e)\widehat{ds}^{\,2}(e)}\Bigr)(-1)^{\aleph} &= e^{i\pi\Theta(C)} w(C)^* && [\text{D.BO.2.4}, \text{T.BO.2.5}] \\
\lambda_{\omega(c)} = (-1)^{|E_{\omega(c)}|} e^{i\pi\Theta(\omega(c))} = \lambda_c &\implies \mathrm{CPT}\big|_{\mathcal{H}_\omega(c)} = \lambda_c I_2 \wedge \mathfrak{T}(\lambda_c I_2) = 2\lambda_c \neq 0 = \mathfrak{T}(\pm\hat{\kappa}) && [\text{T.BO.0.12}, \text{T.BO.2.5}, \text{D.FR.6.1}] \\
\sum_{\sigma} \prod_{e \in R} \sigma_e (-1)^{a_e} (-1)^{\aleph(\sigma)} &= (-1)^{\sum_{e \in R} a_e} v_{\mathbf{0}}(R) && [\text{D.FR.2.1}] \\
\mathrm{Ad}_{\mathbb{S}}([J_i, K_j]) &= [-J_i, -K_j] = [J_i, K_j] && [\text{T.QB.0.3}, \text{T.QB.0.4}] \quad \blacksquare
\end{aligned}\]

T.FR.6.4 [\mathrm{Ad}_{\mathbb{S}},J^+J^-]
Stmt: \Bigl( \operatorname{tr}(\mathrm{Ad}_{\mathbb{S}}) = 10 - 6 = 4 \wedge \bigl|\{ \mathcal{Y} \subseteq \{G, W, H, D^+, J^+, J^-\} : \mathcal{Y} \cap \{G, W, H, D^+\} \neq \emptyset \wedge \mathcal{Y} \cap \{J^+, J^-\} \neq \emptyset \}\bigr| = 45 \Bigr) \wedge \Bigl( \forall w = (s_1, \dots, s_L) \in \{J^+, J^-\}^L : \bigl( \forall r \le L : n_r := \sum_{j=1}^{r} \mathbf{1}_{J^+}(s_j) - \mathbf{1}_{J^-}(s_j) \in \{0, 1\} \bigr) \iff \bigl( \forall j \le L : (j \in 2\mathbb{Z} + 1 \implies s_j = J^+) \wedge (j \in 2\mathbb{Z} \implies s_j = J^-) \bigr) \Bigr) \wedge \Bigl( \forall n \in \tau_+ : \sum_{m_0 + m_1 = n} \frac{(2n)!}{(2m_0)!\,(2m_1)!} = 2^{2n - 1} \Bigr)
Proof:
\[\begin{aligned}
(2^4 - 1)(2^2 - 1) &= 15 \cdot 3 = 45 \wedge \operatorname{tr}(\mathrm{Ad}_{\mathbb{S}}) = 10 - 6 = 4 && [\text{T.FR.4.1}, \text{CM}] \\
n_0 = 0 \wedge (n_{r-1} = 0 \implies s_r = J^+) \wedge (n_{r-1} = 1 \implies s_r = J^-) &\iff w \in \operatorname{Pref}\bigl((J^+ J^-)^\omega\bigr) && [\text{D.QB.1.2}, \text{A.3}] \\
\sum_{m=0}^{n} \binom{2n}{2m} &= \tfrac{1}{2}\bigl((1 + 1)^{2n} + (1 - 1)^{2n}\bigr) = 2^{2n - 1} && [\text{CM}] \quad \blacksquare
\end{aligned}\]

T.FR.6.5 [J_\eta,\mathcal{W},U_{ij}]
Stmt: \Bigl( J_\eta := \operatorname{diag}(-1, 1, 1, 1) \implies \bar{g}(a_{00}, q, -w) = J_\eta^{\mathrm{T}} \bar{g}(a_{00}, q, w) J_\eta \wedge \operatorname{sig}\bar{g}(a_{00}, q, -w) = (-,+,+,+) \Bigr) \wedge \Bigl( \mathcal{W} := W_1 + W_2 + W_3 \implies \mathcal{W}^3 = 3\mathcal{W} \wedge U_{C_3} = E_0 - \tfrac{1}{2}\mathcal{W}^2 - \tfrac{i}{2}\mathcal{W} \Bigr) \wedge \Bigl( \forall i \neq j \in \{1,2,3\}, k := 6 - i - j : U_{ij} := E_0 - (W_i + W_j)^2 \implies U_{ij}^2 = E_0 \wedge \forall X \in \{W, J, K\} : U_{ij} X_i U_{ij}^\dagger = X_j \wedge U_{ij} X_k U_{ij}^\dagger = -X_k \Bigr)
Proof:
\[\begin{aligned}
(J_\eta^{\mathrm{T}} \bar{g} J_\eta)_{00} = \bar{g}_{00} \wedge (J_\eta^{\mathrm{T}} \bar{g} J_\eta)_{ij} = \bar{g}_{ij} &\wedge (J_\eta^{\mathrm{T}} \bar{g} J_\eta)_{0i} = -\bar{g}_{0i} = \bar{g}_{0i}(a_{00}, q, -w) && [\text{D.QB.1.1}, \text{T.BO.0.1}] \\
\mathcal{W} = \sqrt{3}(\hat{n}\cdot W) \wedge \operatorname{spec}(\hat{n}\cdot W) = \{1, 0, -1\} &\implies \mathcal{W}^3 = 3\mathcal{W} \wedge \exp\Bigl(-\frac{2\pi i}{3}\hat{n}\cdot W\Bigr) = E_0 - \tfrac{1}{2}\mathcal{W}^2 - \tfrac{i}{2}\mathcal{W} = U_{C_3} && [\text{D.FR.5.1}, \text{T.QB.0.5}, \text{LA}] \\
X_{ij} := \frac{W_i + W_j}{\sqrt{2}} \wedge X_{ij}^3 = X_{ij} &\implies \exp(-i\pi X_{ij}) = E_0 - 2 X_{ij}^2 = E_0 - (W_i + W_j)^2 = U_{ij} \wedge U_{ij}^2 = E_0 && [\text{T.QB.0.5}, \text{LA}] \\
\forall X \in \{W, J, K\} : [W_a, X_b] = i\varepsilon_{abc} X_c &\implies U_{ij} X_i U_{ij}^\dagger = X_j \wedge U_{ij} X_k U_{ij}^\dagger = -X_k && [\text{T.QB.0.5}, \text{T.QB.0.7}, \text{GT}] \quad \blacksquare
\end{aligned}\]
```[cite: 10]
T.FR.2.5 [N_{E1},N_{E2}]
Stmt: \Bigl( \forall R \subseteq E_{\mathrm{dir}}(\Gamma) : N_{E2}(R) \le N_{E1}(R) \Bigr) \wedge \Bigl( \mathcal{C}_R = \emptyset \implies N_{E2}(R) = N_{E1}(R) \Bigr) \wedge \Bigl( N_{E1}\bigl(E_{\mathrm{dir}}(P_L)\bigr) = \begin{cases} 4 & L \in 2\mathbb{Z} \\ 0 & L \in 2\mathbb{Z} + 1 \end{cases} \Bigr) \wedge \Bigl( \sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} 2^{|R|} = 3^{|E_{\mathrm{dir}}(\Gamma)|} \Bigr)
Proof:
\[\begin{aligned}
M \mapsto \bigl\{ \{e_\leftarrow(v), e_\rightarrow(v)\} : v \in \mathcal{C}_R \bigr\} \sqcup D_{R_{\mathrm{hh}}} &\implies N_{E2}(R) \le N_{E1}(R) \wedge (\mathcal{C}_R = \emptyset \implies R_{\mathrm{hh}} = R \implies N_{E2}(R) = N_{E1}(R)) && [\text{D.FR.2.2}, \text{CM}] \\
E_{\mathrm{dir}}(P_L) = E_+ \sqcup E_- \wedge |E_+| = |E_-| = L &\implies \bigl( L \in 2\mathbb{Z} \implies N_{E1}(E_{\mathrm{dir}}(P_L)) = 2 \cdot 2 = 4 \bigr) \wedge \bigl( L \in 2\mathbb{Z} + 1 \implies N_{E1}(E_{\mathrm{dir}}(P_L)) = 0 \bigr) && [\text{D.FR.2.2}, \text{CM}] \\
\sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} 2^{|R|} &= \sum_{k=0}^{|E_{\mathrm{dir}}|} \binom{|E_{\mathrm{dir}}|}{k} 2^k = (1 + 2)^{|E_{\mathrm{dir}}|} = 3^{|E_{\mathrm{dir}}(\Gamma)|} && [\text{CM}] \quad \blacksquare
\end{aligned}\]

D.FR.4.1 [\mathbb{F},W_\Gamma,\bar{\rho}_\Gamma,\Delta_\Gamma^{-1},V_{\mathrm{eff}}]
Type: \mathbb{F} : \mathbf{Set} \wedge p, q, y : (0, \tfrac{1}{4}) \to \mathbb{R}_{>0} \wedge W_\Gamma, N_\Gamma, \hat{p}_\Gamma, G_\Gamma : (0, 1) \to \mathbb{R} \wedge \bar{\rho}_\Gamma \in \mathcal{D}_1^+(\mathbb{C}^4) \wedge \Delta_\Gamma^{-1} \in \mathrm{End}(\mathfrak{H}(\mathbb{C}^4)) \wedge \operatorname{Str}_{\mathbb{S}} : \mathrm{End}(\mathfrak{H}(\mathbb{C}^4)) \to \mathbb{C} \wedge V_{\mathrm{eff}} : (0, \tfrac{1}{4}) \setminus \{\varepsilon_\Gamma^*\} \to \mathbb{R}
Sema: \mathbb{F} := \{ K_4, Q_3, O_6 \} \wedge p(\varepsilon_q) := 1 - 4\varepsilon_q \wedge q(\varepsilon_q) := 4\varepsilon_q \wedge y(\varepsilon_q) := 16\Bigl(\frac{p}{q}\Bigr)^2 \wedge W_\Gamma(p) := \sum_{k} c_k^{\mathrm{cov}}(\Gamma)\, 16^k p^{2k} q^{2E_\Gamma - 2k} \wedge N_\Gamma(p) := \sum_k 2k\, c_k^{\mathrm{cov}}(\Gamma)\, 16^k p^{2k} q^{2E_\Gamma - 2k} \wedge \hat{p}_\Gamma := \frac{N_\Gamma(p)}{2E_\Gamma W_\Gamma(p)} \wedge \bar{\rho}_\Gamma := \hat{p}_\Gamma \frac{\Pi_{\mathcal{R}}}{3} + (1 - \hat{p}_\Gamma)\Pi_{\mathcal{V}} \wedge G_\Gamma(p) := B_\Gamma(p) - p^{2E_\Gamma} \wedge \operatorname{Str}_{\mathbb{S}}(X) := \mathfrak{T}(\mathrm{Ad}_{\mathbb{S}} \circ X) \wedge V_{1,\Gamma} := \tfrac{9}{2}\ln\frac{3}{\hat{p}_\Gamma} - \tfrac{1}{2}\ln(1 - \hat{p}_\Gamma) - \tfrac{3}{2}\ln(pq) - 6\ln|G_\Gamma(p)| \wedge V_{0,\Gamma} := -\ln W_\Gamma(p) \wedge P(\Gamma | \varepsilon_q) := \frac{W_\Gamma(p)}{\sum_{\Gamma' \in \mathbb{F}} W_{\Gamma'}(p)} \wedge V_{\mathrm{eff}}(\varepsilon_q) := \sum_{\Gamma \in \mathbb{F}} P(\Gamma | \varepsilon_q)\bigl(V_{0,\Gamma} + V_{1,\Gamma}\bigr)

T.FR.6.6 [T_{ab}(\mathbf{F}_{\mathrm{ext}})]
Stmt: \Bigl( \forall M \in \mathfrak{H}(\mathbb{C}^4) : T_{ab}(M) := \tfrac{1}{4}\mathfrak{T}\bigl(M(\sigma_a \otimes \sigma_b)\bigr)_{a,b=0}^{3} \Bigr) \implies \Bigl[ \operatorname{rk} T\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})\bigr) = \mathbf{1}_{\mathbf{c} \neq 0} \wedge \mathfrak{T}\bigl((h(\mathbf{c}) \otimes I_2)^\dagger (q I_2 \otimes \hat{\kappa})\bigr) = 0 \wedge \Bigl( \operatorname{rk} T\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q)\bigr) = 2 \iff q \neq 0 \wedge (c_1, c_2, c_3) \neq (0,0,0) \Bigr) \wedge \bigl( F_{LR} \neq 0 \iff q \neq 0 \bigr) \wedge \Bigl( \forall \lambda \in \mathbb{R} : \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) + \lambda I_4 = \mathbf{F}_{\mathrm{ext}}\bigl((c_0 + 2\lambda, c_1, c_2, c_3), q\bigr) \wedge P_L^{\mathrm{ext}}(\lambda I_4) P_R^{\mathrm{ext}} = 0 \Bigr) \Bigr]
Proof:
\[\begin{aligned}
T_{ab}\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})\bigr) = \tfrac{1}{2} c_a \delta_{b0} &\implies \operatorname{rk} T\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})\bigr) = \mathbf{1}_{\mathbf{c} \neq 0} && [\text{D.FR.6.1}, \text{LA}] \\
\mathfrak{T}(\hat{\kappa}) = 0 &\implies \mathfrak{T}\bigl((h(\mathbf{c}) \otimes I_2)^\dagger (q I_2 \otimes \hat{\kappa})\bigr) = q\,\mathfrak{T}(h(\mathbf{c}))\,\mathfrak{T}(\hat{\kappa}) = 0 && [\text{D.FR.6.1}, \text{LA}] \\
T_{ab}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q)\bigr) = \tfrac{1}{2} c_a \delta_{b0} + q \delta_{a0}\delta_{b3} &\implies \bigl( \operatorname{rk} T(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q)) = 2 \iff q \neq 0 \wedge (c_1, c_2, c_3) \neq (0,0,0) \bigr) && [\text{D.FR.6.1}, \text{LA}] \\
F_{LR} = q I_2 \wedge P_L^{\mathrm{ext}}(\lambda I_4) P_R^{\mathrm{ext}} = \lambda (I_2 \otimes P_L P_R) = 0 &\implies (F_{LR} \neq 0 \iff q \neq 0) \wedge \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) + \lambda I_4 = \mathbf{F}_{\mathrm{ext}}\bigl((c_0 + 2\lambda, c_1, c_2, c_3), q\bigr) && [\text{T.FR.6.1}, \text{T.FR.6.2}] \quad \blacksquare
\end{aligned}\]

T.FR.6.7 [F_W,g_{0i},\Pi_{\mathcal{R}},\Pi_{\mathcal{V}}]
Stmt: \Bigl( F_W = \mathcal{E}_{+-} = \operatorname{span}_{\mathbb{R}}\{ W_i \}_{i=1}^{3} \wedge \forall i \in \{1,2,3\} : g_{0i} = \varkappa \beta \Omega^2 w_i \Bigr) \wedge \Bigl( \dim \vee^2 = \mathfrak{T}(\Pi_{\mathcal{R}}) = 3 = |\{ \mu : \eta^\mu = +1 \}| \wedge \dim \wedge^2 = \mathfrak{T}(\Pi_{\mathcal{V}}) = 1 = |\{ \mu : \eta^\mu = -1 \}| \Bigr) \wedge \Bigl( \sum_{i=1}^{3} W_i^2 = E_0 + \mathbb{S} = 2\Pi_{\mathcal{R}} \wedge \forall i \in \{1,2,3\} : \bigl( W_i = \Pi_{\mathcal{R}} W_i \Pi_{\mathcal{R}} \neq 0 \wedge W_i \Pi_{\mathcal{V}} = 0 \bigr) \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im} \Pi_{\mathcal{V}} \Bigr) \wedge \Bigl( \neg\exists M \in \mathrm{GL}_4(\mathbb{C}) : M \Pi_{\mathcal{R}} M^{-1} = \Pi_{\mathcal{V}} \Bigr)
Proof:
\[\begin{aligned}
X_{(-)} = w_i W_i \wedge \bar{g}_{0i} = \varkappa \beta w_i \wedge g_{\mu\nu} = \Omega^2 \bar{g}_{\mu\nu} &\implies F_W = \mathcal{E}_{+-} = \operatorname{span}_{\mathbb{R}}\{W_i\} \wedge g_{0i} = \varkappa \beta \Omega^2 w_i && [\text{D.QB.1.1}, \text{T.QB.1.4}] \\
\eta = (-,+,+,+) \wedge (\mathfrak{T}(\Pi_{\mathcal{R}}), \mathfrak{T}(\Pi_{\mathcal{V}})) = (3, 1) &\implies \dim \vee^2 = 3 = |\{\mu : \eta^\mu = +1\}| \wedge \dim \wedge^2 = 1 = |\{\mu : \eta^\mu = -1\}| && [\text{T.BT.3.3}, \text{T.QB.0.4}] \\
\sum_{i=1}^{3} W_i^2 = E_0 + \mathbb{S} = 2\Pi_{\mathcal{R}} \wedge W_i \Pi_{\mathcal{V}} = 0 &\implies W_i = \Pi_{\mathcal{R}} W_i \Pi_{\mathcal{R}} \neq 0 \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im} \Pi_{\mathcal{V}} \wedge \neg\exists M \in \mathrm{GL}_4(\mathbb{C}) : M \Pi_{\mathcal{R}} M^{-1} = \Pi_{\mathcal{V}} && [\text{T.FR.3.4}] \quad \blacksquare
\end{aligned}\]

T.FR.6.8 [\delta_\ell,\tfrac{2}{3}]
Stmt: \Bigl( \sum_{i=1}^{3} \hat{E}^{ii} = 0 \wedge \dim_{\mathbb{R}} \operatorname{span}_{\mathbb{R}}\{\hat{E}^{11}, \hat{E}^{22}, \hat{E}^{33}\} = 3 - 1 = 2 \Bigr) \wedge \Bigl( \det\bigl(x I_2 - P\big|_{\{\sum x_i = 0\}}\bigr) = x^2 + x + 1 \wedge \forall r \in \mathbb{Q} : r^2 + r + 1 \neq 0 \Bigr) \wedge \Bigl( \delta_v^{(4,3)} := 2\pi - \frac{4(3 - 2)}{3}\pi \implies \frac{\dim_{\mathbb{R}} \operatorname{span}_{\mathbb{R}}\{\hat{E}^{ii}\}}{\dim_{\mathbb{R}} F_{J^\pm}} = \frac{3 - 1}{3} = \frac{2}{3} = (p_\infty^*)^2 = \frac{\delta_v^{(4,3)}}{\pi} = \frac{2}{3} \Bigr) \wedge \Bigl( \delta_\ell = \frac{1}{3} \cdot \frac{2}{3} = \frac{2}{9} \wedge \forall j \in \{0,1,2\} : 2\bigl(r_j(\delta_\ell) - 1\bigr)^3 - 3\bigl(r_j(\delta_\ell) - 1\bigr) - \sqrt{2}\cos\frac{2}{3} = 0 \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{3} \hat{E}^{ii} = \sum_{i=1}^{3} E^{ii} - 3\cdot\tfrac{1}{3}\Sigma = 0 &\implies \dim_{\mathbb{R}} \operatorname{span}_{\mathbb{R}}\{\hat{E}^{11}, \hat{E}^{22}, \hat{E}^{33}\} = 3 - 1 = 2 && [\text{D.QB.0.2}, \text{LA}] \\
\det(x I_3 - P) = x^3 - 1 = (x - 1)(x^2 + x + 1) &\implies \det\bigl(x I_2 - P\big|_{\{\sum x_i = 0\}}\bigr) = x^2 + x + 1 \wedge \forall r \in \mathbb{Q} : \bigl(r + \tfrac{1}{2}\bigr)^2 + \tfrac{3}{4} > 0 && [\text{D.FR.5.1}, \text{AL}] \\
(p_\infty^*)^2 = \Bigl(\sqrt{\tfrac{2}{3}}\Bigr)^2 = \frac{2}{3} \wedge \frac{\delta_v^{(4,3)}}{\pi} = 2 - \frac{4}{3} = \frac{2}{3} &\implies \frac{3 - 1}{3} = \frac{2}{3} = (p_\infty^*)^2 = \frac{\delta_v^{(4,3)}}{\pi} && [\text{T.FR.2.3}, \text{T.BT.1.1}] \\
\delta_\ell = \frac{2}{3 \cdot 3} = \frac{2}{9} \wedge 3\delta_\ell = \frac{2}{3} &\implies \forall j \in \{0,1,2\} : 2\bigl(r_j(\delta_\ell) - 1\bigr)^3 - 3\bigl(r_j(\delta_\ell) - 1\bigr) - \sqrt{2}\cos\frac{2}{3} = 0 && [\text{T.FR.5.1}, \text{T.FR.5.3}] \quad \blacksquare
\end{aligned}\]

T.FR.6.9 [x^0,\Theta_{\mathfrak{L}}]
Stmt: \Bigl( x^0(\tau_n) = \tau_n \wedge g_{00} = -\Omega^2 \wedge \bigl( \Delta x_e = (\Delta\tau, 0, 0, 0) \implies ds^2(e) = -\Omega^2 (\Delta\tau)^2 \bigr) \Bigr) \wedge \Bigl( \bar{g}(a_{00}, q, -w) = J_\eta^{\mathrm{T}} \bar{g}(a_{00}, q, w) J_\eta \wedge w(\Theta_{\mathfrak{L}} C) = w(C)^* \wedge \langle A | A \rangle = \sum_C w(\Theta_{\mathfrak{L}} C) w(C) = \sum_C |w(C)|^2 \ge 0 \Bigr) \wedge \Bigl( \neg\exists \tau^{-1} : \forall t \in \tau : {}^+(\tau^{-1}(t)) = t \Bigr) \wedge \Bigl( \mathcal{A}_{2m} := \Bigl\{ (s_1, \dots, s_{2m}) \in \{J^+, J^-\}^{2m} : \forall r \le 2m : \sum_{j=1}^{r} \bigl(\mathbf{1}_{J^+}(s_j) - \mathbf{1}_{J^-}(s_j)\bigr) \in \{0, 1\} \Bigr\} \implies \forall m \in \tau_+ : (J^+ J^-)^m \in \mathcal{A}_{2m} \wedge (J^- J^+)^m \notin \mathcal{A}_{2m} \Bigr)
Proof:
\[\begin{aligned}
\bar{g}_{00} = -1 \wedge g_{\mu\nu} = \Omega^2 \bar{g}_{\mu\nu} \wedge \Delta x_e = (\Delta\tau, 0, 0, 0) &\implies g_{00} = -\Omega^2 \wedge ds^2(e) = g_{00}(\Delta\tau)^2 = -\Omega^2 (\Delta\tau)^2 && [\text{D.QB.1.1}, \text{D.QB.1.3}] \\
\bar{g}(a_{00}, q, -w) = J_\eta^{\mathrm{T}} \bar{g}(a_{00}, q, w) J_\eta &\wedge w(\Theta_{\mathfrak{L}} C) = w(C)^* \wedge \langle A | A \rangle = \sum_C |w(C)|^2 \ge 0 && [\text{T.BO.0.6}, \text{T.FR.6.5}] \\
\neg\exists t \in \tau : {}^+t = \tau_0 &\implies \neg\exists \tau^{-1} : \forall t \in \tau : {}^+(\tau^{-1}(t)) = t && [\text{T.BT.3.4}] \\
(s_1 = J^- \implies \mathbf{1}_{J^+}(s_1) - \mathbf{1}_{J^-}(s_1) = -1 \notin \{0,1\}) &\implies \forall m \in \tau_+ : (J^+ J^-)^m \in \mathcal{A}_{2m} \wedge (J^- J^+)^m \notin \mathcal{A}_{2m} && [\text{T.FR.6.4}] \quad \blacksquare
\end{aligned}\]
```[cite: 8, 10, 11]
D.HD.0.1 [B,M,Q_k,W_k,g_\delta,g_\varepsilon]
Type: B \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes 3} \wedge M \in \mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \wedge Q_k : \mathcal{P}_\circ^k \rightharpoonup \mathbb{Z} \wedge W_k : \mathbb{Z} \to \tau \wedge g_\delta, g_\varepsilon : \tau_+ \to \tau
Sema: B(c_1, c_2, c_3) := \varepsilon_{ijk} c_1^i c_2^j c_3^k \wedge M(c, \bar{c}) := \delta^i{}_j c^j \bar{c}_i \wedge \Bigl( \mathcal{C}(\Sigma; C) = 1 \implies Q_k(c_1, \dots, c_k) := \sum_{i=1}^{k} q_{\mathrm{core}}(c_i) \Bigr) \wedge W_k(Q) := \bigl[ z^Q \bigr] (2 + z + z^{-1})^k \wedge g_\varepsilon(N) := \sum_{\substack{b \in \tau \\ 3b = N}} \frac{N!}{b!\, 6^b} \wedge g_\delta(N) := g(N) - g_\varepsilon(N)

D.HD.0.2 [\mathcal{E}_\varepsilon,\mathcal{E}_\delta]
Type: \mathcal{E}_\varepsilon, \mathcal{E}_\delta, \mathcal{E}_{\mathrm{ext}} \subseteq \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \wedge \Sigma_n, \Sigma_p, \Sigma_{\bar{p}}, \Sigma_{\pi^0}, \Sigma_{\pi^\pm} : \mathbf{Set}
Sema: \mathcal{E}_\varepsilon(\mathcal{X}) := \{ R \in \mathcal{E}(\mathcal{X}) : \text{type}_{\mathcal{C}}(R) = \varepsilon \} \wedge \mathcal{E}_\delta(\mathcal{X}) := \{ R \in \mathcal{E}(\mathcal{X}) : \text{type}_{\mathcal{C}}(R) = \delta \} \wedge \mathcal{E}_{\mathrm{ext}}(\mathcal{X}) := \mathcal{E}_\varepsilon(\mathcal{X}) \cup \mathcal{E}_\delta(\mathcal{X}) \wedge \Sigma_n := \{ B : Q_3(B) = 0 \} \wedge \Sigma_p := \{ B : Q_3(B) = +1 \} \wedge \Sigma_{\bar{p}} := \omega(\Sigma_p) \wedge \Sigma_{\pi^0} := \{ M : Q_2(M) = 0 \} \wedge \Sigma_{\pi^\pm} := \{ M : Q_2(M) = \pm 1 \}
T.HD.0.1 [B,M,\Pi_{\mathcal{C}}]
Stmt: \Bigl( \partial_{\mathrm{c}}(\Sigma; C) = \emptyset \implies \mathcal{C}(\Sigma; C) = 1 \wedge F_{\mathrm{S}}^\Sigma(C) = F_{\mathrm{S}}\big|_\Sigma \Bigr) \wedge \Bigl( \forall H = H(a, z) \in \mathfrak{H}(\mathbb{C}^3) : \sum_{l=1}^{3} (H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = 3a\,\varepsilon_{ijk} \wedge (H \otimes I_3 - I_3 \otimes H^{\mathrm{T}})\operatorname{vec}(I_3) = 0 \Bigr) \wedge \Bigl( \dim_{\mathbb{C}} \bigl( (\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes 3} \bigr)^{\mathfrak{sl}(3)} = \dim_{\mathbb{C}} \bigl( \mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \bigr)^{\mathfrak{sl}(3)} = 1 \Bigr) \wedge \Bigl( \operatorname{Stab}_{S_3}(\varepsilon) = A_3 = C_3 = S_3 \cap \mathrm{SU}(3) \Bigr)
Proof:
\[\begin{aligned}
\partial_{\mathrm{c}}(\Sigma; C) = \emptyset &\implies \mathcal{C}(\Sigma; C) = 1 \implies F_{\mathrm{S}}^\Sigma(C) = F_{\mathrm{S}}\big|_\Sigma && [\text{D.QB.1.7}, \text{T.BO.1.5}] \\
\mathfrak{T}(H(a, z)) = 3a &\implies \sum_{l=1}^{3}(H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = 3a\,\varepsilon_{ijk} \wedge (H \otimes I_3 - I_3 \otimes H^{\mathrm{T}})\operatorname{vec}(I_3) = 0 && [\text{D.FR.5.1}, \text{T.FR.5.2}] \\
\operatorname{rk}(\rho_3) = 26 \wedge \operatorname{rk}(\rho_M) = 8 &\implies 27 - 26 = 1 \wedge 9 - 8 = 1 \wedge \operatorname{Stab}_{S_3}(\varepsilon) = A_3 = S_3 \cap \mathrm{SU}(3) && [\text{T.FR.5.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.HD.0.2 [Q_k,W_k,g_\delta,g_\varepsilon]
Stmt: \Bigl( Q_1(c) = q_{\mathrm{core}}(c) \wedge Q_{k_1 + k_2}(c_1, \dots, c_{k_1}, c'_1, \dots, c'_{k_2}) = Q_{k_1}(c_1, \dots, c_{k_1}) + Q_{k_2}(c'_1, \dots, c'_{k_2}) \wedge \operatorname{im}(Q_k) = \{-k, \dots, k\} \subset \mathbb{Z} \wedge \Bigl\{\pm\tfrac{1}{3}, \pm\tfrac{2}{3}\Bigr\} \cap \operatorname{im}(Q_k) = \emptyset \Bigr) \wedge \Bigl( \bigl(W_3(Q)\bigr)_{Q=-3}^{3} = (1, 6, 15, 20, 15, 6, 1) \wedge \bigl(W_2(Q)\bigr)_{Q=-2}^{2} = (1, 4, 6, 4, 1) \wedge \forall Q : W_k(Q) = W_k(-Q) \wedge \frac{W_3(0)}{W_3(\pm 1)} = \frac{4}{3} \Bigr) \wedge \Bigl( \bigl(g_\delta(N)\bigr)_{N=2}^{7} = (1, 0, 3, 10, 15, 105) \wedge \bigl(g_\varepsilon(N)\bigr)_{N=2}^{7} = (0, 1, 0, 0, 10, 0) \wedge \bigl( g_\varepsilon(N) \neq 0 \iff 3 \mid N \bigr) \wedge \bigl( N = 3 \implies \mathcal{E}_\delta = \emptyset \wedge Z_\delta = 0 \bigr) \Bigr)
Proof:
\[\begin{aligned}
\forall i : q_{\mathrm{core}}(c_i) \in \{-1, 0, +1\} \subset \mathbb{Z} &\implies \operatorname{im}(Q_k) = \{-k, \dots, k\} \subset \mathbb{Z} \wedge \Bigl\{\pm\tfrac{1}{3}, \pm\tfrac{2}{3}\Bigr\} \cap \mathbb{Z} = \emptyset && [\text{D.HD.0.1}, \text{T.BO.2.3}] \\
(2 + z + z^{-1})^2 = z^{-2} + 4 z^{-1} + 6 + 4 z + z^2 &\wedge (2 + z + z^{-1})^3 = z^{-3} + 6 z^{-2} + 15 z^{-1} + 20 + 15 z + 6 z^2 + z^3 && [\text{D.HD.0.1}, \text{AL}] \\
&\implies W_k(Q) = W_k(-Q) \wedge \frac{W_3(0)}{W_3(\pm 1)} = \frac{20}{15} = \frac{4}{3} && [\text{D.HD.0.1}, \text{T.BT.1.1}] \\
g(2..7) = (1, 1, 3, 10, 25, 105) \wedge g_\varepsilon(2..7) = (0, 1, 0, 0, 10, 0) &\implies g_\delta(2..7) = (1, 0, 3, 10, 15, 105) && [\text{T.BO.1.4}, \text{D.HD.0.1}] \\
N = 3 \wedge g_\delta(3) = 0 &\implies (3 - 2 = 1 \implies \mathcal{C} = 0) \implies \mathcal{E}_\delta = \emptyset \implies Z_\delta = 0 && [\text{T.BO.1.5}, \text{D.HD.0.1}] \quad \blacksquare
\end{aligned}\]

T.HD.0.3 [\omega,\Sigma_{\bar{A}},m_{\mathrm{hid}}]
Stmt: \Bigl( \omega|_{\mathcal{Q}} = \mathrm{id} \wedge \forall e \in E_{\mathcal{R}}(\Sigma) : \omega(e) \in E_{\mathcal{R}}(\Sigma) \Bigr) \implies \Bigl( |E_{\mathcal{R}}(\Sigma_{\bar{A}})| = |E_{\mathcal{R}}(\Sigma_A)| \wedge |\partial\Sigma_{\bar{A}}| = |\partial\Sigma_A| \wedge I_{\mathrm{hid}}(\Sigma_{\bar{A}}) = I_{\mathrm{hid}}(\Sigma_A) \wedge m_{\mathrm{hid}}(\Sigma_{\bar{A}}) = m_{\mathrm{hid}}(\Sigma_A) \Bigr) \wedge \Bigl( q_{\mathrm{EM}}(\omega C) = -q_{\mathrm{EM}}(C) \wedge \Theta_{\mathrm{int}}(\Sigma_{\bar{A}}) = \Theta_{\mathrm{int}}(\Sigma_A) \wedge \Pi_v(\omega C) = \bigl( -q_{\mathrm{EM}}(C),\, \mathbf{S}(C),\, m_{\mathrm{hid}}(C) \bigr) \Bigr) \wedge \Bigl( \Sigma_{\bar{A}} := \omega(\Sigma_A) \implies \forall A : m(\Sigma_{\bar{A}}) = m(\Sigma_A) \Bigr)
Proof:
\[\begin{aligned} \omega : (p,q) \mapsto (q,p) &\implies \{s(\omega(e)), t(\omega(e))\} = \{s(e), t(e)\} \wedge \omega|_{\mathcal{Q}} = \mathrm{id} && [\text{D.QB.1.8}, \text{T.FR.6.3}] \\ \{s,t\} \text{ invariant} \wedge \partial\Sigma = \{e : |\{s(e),t(e)\} \cap \Sigma| = 1\} &\implies |\partial\Sigma_{\bar{A}}| = |\partial\Sigma_A| \wedge |E_{\mathcal{R}}(\Sigma_{\bar{A}})| = |E_{\mathcal{R}}(\Sigma_A)| && [\text{D.FR.0.2}] \\ E_{\mathrm{tot}} = |E_{\mathcal{R}}|\ln 2 \wedge E_{\mathrm{vis}} = |\partial\Sigma|\ln 2 &\implies I_{\mathrm{hid}}(\Sigma_{\bar{A}}) = I_{\mathrm{hid}}(\Sigma_A) \implies m_{\mathrm{hid}}(\Sigma_{\bar{A}}) = m_{\mathrm{hid}}(\Sigma_A) && [\text{D.FR.0.2}] \\ \widehat{ds}^{\,2}(p,q) = \widehat{ds}^{\,2}(q,p) &\implies \Theta_{\mathrm{int}}(\Sigma_{\bar{A}}) = \Theta_{\mathrm{int}}(\Sigma_A) \wedge \mathrm{Hol}_{\mathrm{int}} \text{ invariant} \wedge \mathbf{S}(\omega C) = \mathbf{S}(C) && [\text{T.BO.0.12}, \text{D.FR.0.2}] \\ q_{\mathrm{EM}}(c) = \tfrac{1}{2}(\sigma_{s(c)} - \sigma_{t(c)}) \wedge \omega : (\sigma_e \mapsto -\sigma_e,\ s \leftrightarrow t) &\implies q_{\mathrm{EM}}(\omega C) = \tfrac{1}{2}(-\sigma_t + \sigma_s) = -q_{\mathrm{EM}}(C) && [\text{D.QB.1.4}, \text{D.QB.1.8}] \\ m_B^2(q,S) = m_B^2(-q,S) \wedge m_{\mathrm{hid}} \text{ invariant} &\implies m(\Sigma_{\bar{A}}) = m(\Sigma_A) && [\text{T.FR.4.2}, \text{D.HD.0.2}] \quad \blacksquare \end{aligned}\]

D.HD.1.1 [T_\ell,D_\ell,\mathcal{L}_\phi,T^{\mathrm{H}},T^{\mathrm{C}},Z_N,X_N,\hat{L}_z]
Type: T_\ell, D_\ell : \mathbb{Q}[x, \ell] \to \mathbb{Q}[x, \ell] \wedge \mathcal{L}_\phi \in C^\infty(M) \wedge T^{\mathrm{H}}_{\mu\nu}, T^{\mathrm{C}}_{\mu\nu} \in \mathcal{T}^0_2(M) \wedge Z_N, X_N \in \mathrm{U}(N) \wedge \hat{L}_z : C^\infty(S^1) \to C^\infty(S^1)
Sema: (T_\ell f)(x) := f(x + \ell) \wedge (D_\ell f)(x) := \frac{f(x + \ell) - f(x)}{\ell} \wedge \mathcal{L}_\phi := -\tfrac{1}{2} g^{\alpha\beta}\partial_\alpha\phi\,\partial_\beta\phi - \tfrac{1}{2} m^2 \phi^2 \wedge T^{\mathrm{H}}_{\mu\nu} := \partial_\mu\phi\,\partial_\nu\phi + g_{\mu\nu}\mathcal{L}_\phi \wedge T^{\mathrm{C}}_{\mu\nu} := \frac{\partial\mathcal{L}_\phi}{\partial(\partial^\mu\phi)}\partial_\nu\phi - g_{\mu\nu}\mathcal{L}_\phi \wedge Z_N |k\rangle := \zeta_N^k |k\rangle \wedge X_N |k\rangle := |k + 1 \bmod N\rangle \wedge \hat{L}_z := -i\partial_\theta

T.HD.1.1 [\mathrm{Cat}_m,j(e),\mathrm{Hom}(\mathbb{Q}/\mathbb{Z},S_3)]
Stmt: \Bigl( \mathcal{D}_{2m} := \Bigl\{ (s_1, \dots, s_{2m}) \in \{J^+, J^-\}^{2m} : \forall r \le 2m : \sum_{j=1}^{r}(\mathbf{1}_{J^+}(s_j) - \mathbf{1}_{J^-}(s_j)) \ge 0 \wedge \sum_{j=1}^{2m}(\mathbf{1}_{J^+}(s_j) - \mathbf{1}_{J^-}(s_j)) = 0 \Bigr\} \implies |\mathcal{D}_{2m}| = \frac{1}{m + 1}\binom{2m}{m} \Bigr) \wedge \Bigl( \forall c = (e_1, \dots, e_k) \in \mathcal{P}_{\mathcal{R}} : j(e) := \tfrac{1}{2}(\sigma_{s(e)} - \sigma_{t(e)}) \implies \sum_{i=1}^{k} j(e_i) = q_{\mathrm{EM}}(c) \wedge (\partial c = 0 \implies q_{\mathrm{EM}}(c) = 0) \wedge \partial^2 = 0 \Bigr) \wedge \Bigl( \mathrm{Hom}_{\mathrm{Grp}}(\mathbb{Q}/\mathbb{Z}, S_3) = \{ 1 \} \Bigr)
Proof:
\[\begin{aligned}
\mathcal{D}_{2m}\ \text{Dyck} &\implies |\mathcal{D}_{2m}| = \frac{1}{m + 1}\binom{2m}{m} && [\text{CM}] \\
\sum_{i=1}^{k} \tfrac{1}{2}(\sigma_{s(e_i)} - \sigma_{t(e_i)}) &= \tfrac{1}{2}(\sigma_{s(e_1)} - \sigma_{t(e_k)}) = q_{\mathrm{EM}}(c) \wedge (s(c) = t(c) \implies q_{\mathrm{EM}}(c) = 0) && [\text{D.QB.1.3}, \text{D.QB.1.4}] \\
\forall \varphi \in \mathrm{Hom}_{\mathrm{Grp}}(\mathbb{Q}/\mathbb{Z}, S_3), \forall x \in \mathbb{Q}/\mathbb{Z} &: \exists y \in \mathbb{Q}/\mathbb{Z} : 6y = x \implies \varphi(x) = \varphi(y)^6 = e && [\text{T.BO.1.1}, \text{GT}] \quad \blacksquare
\end{aligned}\]

T.HD.1.2 [D_\ell,u(\theta)]
Stmt: \Bigl( \forall f \in \mathbb{Q}[x, \ell] : [\hat{x}, D_\ell] f = -T_\ell f \wedge T_\ell(\hat{x} f) = (\hat{x} + \ell)(T_\ell f) \wedge D_\ell x^k = \sum_{j=1}^{k} \binom{k}{j} x^{k-j}\ell^{j-1} \wedge \lim_{\ell \to 0} [\hat{x}, -i D_\ell] = i \Bigr) \wedge \Bigl( X := \tfrac{1}{\sqrt{3}}\mathcal{W} \wedge u(\theta) := E_0 + (\cos\theta - 1) X^2 - i\sin\theta\, X \implies X^3 = X \wedge \forall \theta, \phi \in \mathbb{R} : u(\theta) u(\phi) = u(\theta + \phi) \wedge u(\tfrac{2\pi}{3}) = U_{C_3} \Bigr) \wedge \Bigl( \forall \gamma \in (0, 1] : \frac{\gamma(8 - \gamma)}{16} > 0 \Bigr)
Proof:
\[\begin{aligned}
\bigl(\hat{x} D_\ell - D_\ell \hat{x}\bigr) f(x) &= \frac{x(f(x+\ell) - f(x)) - ((x+\ell)f(x+\ell) - xf(x))}{\ell} = -f(x+\ell) = -(T_\ell f)(x) && [\text{D.HD.1.1}, \text{AL}] \\
\frac{(x+\ell)^k - x^k}{\ell} = \sum_{j=1}^{k} \binom{k}{j} x^{k-j}\ell^{j-1} &\implies \lim_{\ell \to 0} D_\ell = \partial_x \implies [\hat{x}, -i\partial_x] = i && [\text{D.HD.1.1}, \text{AN}] \\
X^3 = X \implies X^4 = X^2 &\implies u(\theta)u(\phi) = E_0 + (\cos(\theta+\phi) - 1) X^2 - i\sin(\theta+\phi) X = u(\theta + \phi) && [\text{T.FR.6.5}, \text{AL}] \\
\gamma \in (0, 1] &\implies 8 - \gamma \ge 7 > 0 \implies \frac{\gamma(8 - \gamma)}{16} > 0 && [\text{T.QB.2.3}] \quad \blacksquare
\end{aligned}\]

T.HD.1.3 [T^{\mathrm{H}},T^{\mathrm{C}},\kappa^2\rho]
Stmt: \Bigl( T^{\mathrm{C}}_{\mu\nu} = -T^{\mathrm{H}}_{\mu\nu} \wedge \partial^\mu T^{\mathrm{H}}_{\mu\nu} = (\Box\phi - m^2\phi)\partial_\nu\phi \wedge g^{\mu\nu} T^{\mathrm{H}}_{\mu\nu} = -g^{\alpha\beta}\partial_\alpha\phi\,\partial_\beta\phi - 2 m^2 \phi^2 \Bigr) \wedge \Bigl( g_{\mu\nu} = \mathrm{diag}(-1,1,1,1) \wedge u = (1,0,0,0) \wedge p = 0 \implies T^{\circ}_{\mu\nu} = \mathrm{diag}(\rho, 0, 0, 0) \wedge g^{\mu\nu} T^{\circ}_{\mu\nu} = -\rho \Bigr) \wedge \Bigl( \rho := \frac{m_{\mathrm{hid}}}{V} \wedge m_{\mathrm{hid}} = \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} \implies \kappa^2 \rho = \frac{2\pi \mathfrak{h} E_{\mathrm{int}}}{V} \wedge [\rho] = +2 \Bigr)
Proof:
\[\begin{aligned}
\frac{\partial \mathcal{L}_\phi}{\partial(\partial^\mu\phi)} = -\partial_\mu\phi &\implies T^{\mathrm{C}}_{\mu\nu} = -\partial_\mu\phi\,\partial_\nu\phi - g_{\mu\nu}\mathcal{L}_\phi = -T^{\mathrm{H}}_{\mu\nu} && [\text{D.HD.1.1}] \\
\partial^\mu(\partial_\mu\phi\,\partial_\nu\phi + g_{\mu\nu}\mathcal{L}_\phi) &= (\Box\phi)\partial_\nu\phi + \partial^\mu\phi\,\partial_\mu\partial_\nu\phi - \partial^\alpha\phi\,\partial_\nu\partial_\alpha\phi - m^2\phi\,\partial_\nu\phi = (\Box\phi - m^2\phi)\partial_\nu\phi && [\text{D.HD.1.1}, \text{AN}] \\
g^{\mu\nu} T^{\mathrm{H}}_{\mu\nu} &= (\partial\phi)^2 + 4\bigl(-\tfrac{1}{2}(\partial\phi)^2 - \tfrac{1}{2} m^2\phi^2\bigr) = -(\partial\phi)^2 - 2 m^2 \phi^2 && [\text{D.HD.1.1}, \text{LA}] \\
\kappa^2 \rho &= \frac{2\pi\mathfrak{h}^2}{\ln 2} \cdot \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h} V} = \frac{2\pi\mathfrak{h} E_{\mathrm{int}}}{V} \wedge [\rho] = +\tfrac{1}{2} - (-\tfrac{3}{2}) = +2 && [\text{T.BO.0.11}, \text{T.FR.0.2}] \quad \blacksquare
\end{aligned}\]

T.HD.1.4 [\mathfrak{T},Z_N,X_N,\Delta x\Delta p,\Delta L_z]
Stmt: \Bigl( \forall d \in \tau_+, \forall A, B \in M_d(\mathbb{C}) : [A, B] \neq i I_d \Bigr) \wedge \Bigl( \forall N \in \tau_+ : Z_N X_N = \zeta_N X_N Z_N \wedge Z_N^N = X_N^N = I_N \Bigr) \wedge \Bigl( [\hat{x}, \hat{p}] = i \wedge A := \hat{x} + i\hat{p} \implies [A, A^\dagger] = 2 \wedge \langle \hat{x}^2 \rangle_n = \langle \hat{p}^2 \rangle_n = n + \tfrac{1}{2} \wedge \Delta x\,\Delta p \ge \tfrac{1}{2} \Bigr) \wedge \Bigl( H := \tfrac{1}{2}\sigma_3 \wedge A_0 := \tfrac{1}{2}\sigma_1 \wedge \psi := \tfrac{1}{\sqrt{2}}(1, i)^{\mathrm{T}} \implies \Delta A_0 = \Delta H = \tfrac{1}{2} \wedge \bigl|i\langle [H, A_0] \rangle_\psi\bigr| = \tfrac{1}{2} \wedge \frac{\Delta A_0}{|i\langle [H, A_0] \rangle_\psi|} \Delta H = \tfrac{1}{2} \Bigr) \wedge \Bigl( [\hat{L}_z, \sin\theta] = -i\cos\theta \wedge [\hat{L}_z, \cos\theta] = i\sin\theta \implies \Delta L_z\,\Delta(\sin\theta) \ge \tfrac{1}{2}|\langle \cos\theta \rangle| \wedge \bigl(\psi = e_0 \implies \Delta L_z = 0 \wedge \Delta(\sin\theta) = \tfrac{1}{\sqrt{2}}\bigr) \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}([A, B]) = \mathfrak{T}(AB) - \mathfrak{T}(BA) = 0 \neq d i = \mathfrak{T}(i I_d) &\implies [A, B] \neq i I_d && [\text{LA}] \\
Z_N X_N |k\rangle = \zeta_N^{k+1}|k+1\rangle = \zeta_N X_N Z_N |k\rangle &\implies Z_N X_N = \zeta_N X_N Z_N \wedge Z_N^N = X_N^N = I_N && [\text{D.HD.1.1}, \text{LA}] \\
[A, A^\dagger] = [\hat{x} + i\hat{p}, \hat{x} - i\hat{p}] = 2 &\implies \langle \hat{x}^2 \rangle_n = \langle \hat{p}^2 \rangle_n = \tfrac{1}{4}\langle 2 A^\dagger A + 2 \rangle_n = n + \tfrac{1}{2} \implies \Delta x\,\Delta p \ge \tfrac{1}{2} && [\text{AN}, \text{LA}] \\
[H, A_0] = \tfrac{i}{2}\sigma_2 \wedge \langle \sigma_2 \rangle_\psi = 1 &\implies \bigl|i\langle [H, A_0] \rangle_\psi\bigr| = \tfrac{1}{2} \wedge \frac{\Delta A_0}{|i\langle[H, A_0]\rangle_\psi|}\Delta H = \tfrac{1}{2} && [\text{LA}] \\
[\hat{L}_z, \sin\theta] = -i\cos\theta \wedge [\hat{L}_z, \cos\theta] = i\sin\theta &\implies \Delta L_z\,\Delta(\sin\theta) \ge \tfrac{1}{2}|\langle \cos\theta \rangle| && [\text{D.HD.1.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.1.5 [D_\ell,g_{\mathrm{pp}}]
Stmt: \Bigl( \forall f \in \mathbb{Q}[x], \forall n \in \tau_+ : \sum_{j=0}^{n-1} \ell\,(D_\ell f)(x_0 + j\ell) = f(x_0 + n\ell) - f(x_0) = \int_{x_0}^{x_0 + n\ell} f'(x)\, dx \Bigr) \wedge \Bigl( g_{uu} = H(u, x, y) \wedge g_{uv} = g_{vu} = -1 \wedge g_{xx} = g_{yy} = 1 \implies \det g = -1 \wedge R_{\mu\nu} = -\tfrac{1}{2}(\partial_x^2 + \partial_y^2)H\,\delta_\mu^u\delta_\nu^u \wedge R = 0 \wedge \nabla_\mu G^{\mu\nu} = 0 \Bigr) \wedge \Bigl( T^{\mu\nu} = \mathrm{diag}(\rho, 0, 0, 0) \implies \partial_\mu T^{\mu\nu} = (\partial_0\rho, 0, 0, 0) \Bigr)
Proof:
\[\begin{aligned}
\sum_{j=0}^{n-1} \bigl(f(x_0 + (j+1)\ell) - f(x_0 + j\ell)\bigr) &= f(x_0 + n\ell) - f(x_0) = \int_{x_0}^{x_0 + n\ell} f'(x)\, dx && [\text{D.HD.1.1}, \text{AN}] \\
g = \begin{pmatrix} H & -1 & 0 & 0 \\ -1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} &\implies \det g = -1 \wedge R_{uu} = -\tfrac{1}{2}(\partial_x^2 + \partial_y^2)H \wedge R = 0 \wedge \nabla_\mu G^{\mu\nu} = 0 && [\text{D.BO.0.1}, \text{DG}] \\
\partial_\mu \mathrm{diag}(\rho, 0, 0, 0)^{\mu\nu} &= (\partial_0\rho, 0, 0, 0) && [\text{T.HD.1.3}, \text{AN}] \quad \blacksquare
\end{aligned}\]
D.HD.2.1 [\Delta x_{\mathrm{B}},V_{\mathrm{eff}},\rho_{\mathrm{B}},\ell_R,r_s,\ell_G]
Type: \Delta x_{\mathrm{B}}, V_{\mathrm{eff}}, \rho_{\mathrm{B}}, \ell_R, r_s, \ell_G \in \mathbb{R}_{>0}
Sema: \Delta x_{\mathrm{B}} := \frac{1}{m_{\mathrm{hid}}} = \frac{\mathfrak{h}}{E_{\mathrm{int}}\ln 2} \wedge V_{\mathrm{eff}} := (\Delta x_{\mathrm{B}})^3 \wedge \rho_{\mathrm{B}} := \frac{m_{\mathrm{hid}}}{V_{\mathrm{eff}}} \wedge \ell_R := \frac{1}{\sqrt{\kappa^2 \rho_{\mathrm{B}}}} \wedge r_s := 2 G_N m_{\mathrm{hid}} \wedge \ell_G := \sqrt{G_N}

T.HD.2.1 [\Delta x_{\mathrm{B}},\rho_{\mathrm{B}},R]
Stmt: \Bigl( \Delta x_{\mathrm{B}} < \mathfrak{h} \iff E_{\mathrm{int}} \ge 2 \Bigr) \wedge \Bigl( V_{\mathrm{eff}} = \frac{\mathfrak{h}^3}{(E_{\mathrm{int}}\ln 2)^3} \wedge \rho_{\mathrm{B}} = \frac{(E_{\mathrm{int}}\ln 2)^4}{\mathfrak{h}^4} \wedge \kappa^2 \rho_{\mathrm{B}} = \frac{2\pi E_{\mathrm{int}}^4 (\ln 2)^3}{\mathfrak{h}^2} \Bigr) \wedge \Bigl( g_{\mu\nu} = \mathrm{diag}(-1,1,1,1) \wedge T_{\mu\nu} = \mathrm{diag}(\rho, p, p, p) \wedge G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} \implies R = \kappa^2(\rho - 3p) + 4\Lambda \wedge \bigl( p = 0 \implies R_{00} = \tfrac{1}{2}\kappa^2\rho - \Lambda \wedge R_{ii} = \tfrac{1}{2}\kappa^2\rho + \Lambda \wedge R = \kappa^2\rho + 4\Lambda \bigr) \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{2} < \ln 2 < 1 &\implies \bigl( E_{\mathrm{int}}\ln 2 > 1 \iff E_{\mathrm{int}} \ge 2 \bigr) \implies \bigl( \Delta x_{\mathrm{B}} < \mathfrak{h} \iff E_{\mathrm{int}} \ge 2 \bigr) && [\text{D.HD.2.1}, \text{AN}] \\
\rho_{\mathrm{B}} = \frac{E_{\mathrm{int}}\ln 2 / \mathfrak{h}}{\mathfrak{h}^3 / (E_{\mathrm{int}}\ln 2)^3} &= \frac{(E_{\mathrm{int}}\ln 2)^4}{\mathfrak{h}^4} \wedge \kappa^2 \rho_{\mathrm{B}} = \frac{2\pi\mathfrak{h}^2}{\ln 2} \cdot \frac{(E_{\mathrm{int}}\ln 2)^4}{\mathfrak{h}^4} = \frac{2\pi E_{\mathrm{int}}^4 (\ln 2)^3}{\mathfrak{h}^2} && [\text{D.HD.2.1}, \text{T.BO.0.11}] \\
g^{\mu\nu}(G_{\mu\nu} + \Lambda g_{\mu\nu}) = -R + 4\Lambda = \kappa^2(-\rho + 3p) &\implies R = \kappa^2(\rho - 3p) + 4\Lambda && [\text{D.BO.0.1}, \text{T.BO.0.8}] \\
R_{\mu\nu} = \kappa^2(T_{\mu\nu} - \tfrac{1}{2} g_{\mu\nu} T) + \Lambda g_{\mu\nu} \wedge p = 0 &\implies R_{00} = \tfrac{1}{2}\kappa^2\rho - \Lambda \wedge R_{ii} = \tfrac{1}{2}\kappa^2\rho + \Lambda && [\text{T.BO.0.8}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.HD.2.2 [\Delta x_{\mathrm{B}}^2\kappa^2\rho_{\mathrm{B}},r_s,\ell_G]
Stmt: \Bigl( (\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} = 2\pi E_{\mathrm{int}}^2 \ln 2 > 1 \implies \ell_R < \Delta x_{\mathrm{B}} \Bigr) \wedge \Bigl( r_s = \frac{\mathfrak{h} E_{\mathrm{int}}}{2} \wedge \Delta x_{\mathrm{B}} \cdot r_s = 2 G_N = \frac{\mathfrak{h}^2}{2\ln 2} \Bigr) \wedge \Bigl( \Bigl(\frac{\Delta x_{\mathrm{B}}}{\ell_G}\Bigr)^2 = \frac{4}{E_{\mathrm{int}}^2 \ln 2} \wedge \bigl( \Delta x_{\mathrm{B}} < \ell_G \iff E_{\mathrm{int}} \ge 3 \bigr) \wedge \frac{r_s}{\Delta x_{\mathrm{B}}} = \frac{E_{\mathrm{int}}^2 \ln 2}{2} \wedge \forall E_{\mathrm{int}} \ge 2 : r_s > \Delta x_{\mathrm{B}} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \implies V_{\mathrm{eff}} = \frac{\mathfrak{h}^3}{216(\ln 2)^3} \wedge \rho_{\mathrm{B}} = \frac{1296(\ln 2)^4}{\mathfrak{h}^4} \wedge \kappa^2 \rho_{\mathrm{B}} = \frac{2592\pi(\ln 2)^3}{\mathfrak{h}^2} \wedge r_s = 3\mathfrak{h} \wedge (\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} = 72\pi\ln 2 \Bigr)
Proof:
\[\begin{aligned}
(\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} &= \frac{\mathfrak{h}^2}{(E_{\mathrm{int}}\ln 2)^2} \cdot \frac{2\pi E_{\mathrm{int}}^4 (\ln 2)^3}{\mathfrak{h}^2} = 2\pi E_{\mathrm{int}}^2 \ln 2 > 1 \implies \ell_R < \Delta x_{\mathrm{B}} && [\text{D.HD.2.1}, \text{T.HD.2.1}] \\
r_s = 2\cdot\frac{\mathfrak{h}^2}{4\ln 2}\cdot\frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} = \frac{\mathfrak{h} E_{\mathrm{int}}}{2} &\implies \Delta x_{\mathrm{B}} r_s = \frac{\mathfrak{h}^2}{2\ln 2} = 2 G_N && [\text{D.HD.2.1}, \text{T.BO.0.11}] \\
\frac{\Delta x_{\mathrm{B}}^2}{G_N} = \frac{4}{E_{\mathrm{int}}^2 \ln 2} \wedge \bigl( E_{\mathrm{int}}^2 \ln 2 > 4 \iff E_{\mathrm{int}} \ge 3 \bigr) &\wedge \frac{r_s}{\Delta x_{\mathrm{B}}} = \frac{E_{\mathrm{int}}^2 \ln 2}{2} \ge 2\ln 2 > 1\ (E_{\mathrm{int}} \ge 2) && [\text{D.HD.2.1}, \text{AN}] \\
E_{\mathrm{int}} = 6 &\implies (6^3, 6^4, 2\cdot 6^4, 6/2, 2\cdot 6^2) = (216, 1296, 2592, 3, 72) && [\text{T.HD.2.1}, \text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]
D.HD.3.1 [\mathcal{B},E_\pm]
Type: \mathcal{B} : \tau^4 \to \mathbb{Q} \wedge E_\pm \in M_2(\mathbb{C})
Sema: \mathcal{B}(S_j; S_1, S_2, S_3) := m_B^2(0, S_j) - \sum_{i=1}^{3} m_B^2(0, S_i) \wedge E_\pm := \tfrac{1}{2}(\sigma_1 \pm i\sigma_2)

T.HD.3.1 [RV,\mathcal{B},E_\pm,x_+ x_-]
Stmt: \Bigl( (R - 4\Lambda) V = \kappa^2 m \Bigr) \wedge \Bigl( m_4^2(\cdot, 0) > m_4^2(\cdot, 1) > m_4^2(\cdot, 3) > m_4^2(\cdot, 2) \wedge \forall S_j \in \{0,1,2,3\} : \mathcal{B}(S_j; 1, 1, 1) < 0 \wedge \mathcal{B}(1; 1, 1, 1) = -2 m_4^2(\cdot, 1) = -\frac{3843324}{393679} \Bigr) \wedge \Bigl( [E_+, E_-] = \sigma_3 \wedge [\sigma_3, E_\pm] = \pm 2 E_\pm \Bigr) \wedge \Bigl( x_+ = 1 - 4\varepsilon_q \wedge x_- = 4\varepsilon_q \implies x_+ x_- = 4\varepsilon_q(1 - 4\varepsilon_q) \le \tfrac{1}{4} \wedge \bigl( \varepsilon_q = 0 \implies (1 - w^2 x_+ x_-)^{-1} = 1 \bigr) \Bigr)
Proof:
\[\begin{aligned}
R = \kappa^2 \rho + 4\Lambda \wedge \rho V = m &\implies (R - 4\Lambda) V = \kappa^2 m && [\text{T.HD.1.3}, \text{T.HD.2.1}] \\
\frac{843957}{98956} > \frac{1921662}{393679} > \frac{13713}{3088} > \frac{91}{23} &\implies \forall S_j \in \{0,1,2,3\} : m_4^2(\cdot, S_j) < 3 m_4^2(\cdot, 1) \implies \mathcal{B}(S_j; 1, 1, 1) < 0 && [\text{D.HD.3.1}, \text{T.FR.4.2}, \text{T.BT.1.1}] \\
[\tfrac{1}{2}(\sigma_1 + i\sigma_2), \tfrac{1}{2}(\sigma_1 - i\sigma_2)] = -\tfrac{i}{2}[\sigma_1, \sigma_2] = \sigma_3 &\wedge [\sigma_3, \tfrac{1}{2}(\sigma_1 \pm i\sigma_2)] = \pm 2\cdot\tfrac{1}{2}(\sigma_1 \pm i\sigma_2) && [\text{D.HD.3.1}, \text{LA}] \\
\tfrac{1}{4} - 4\varepsilon_q(1 - 4\varepsilon_q) = \bigl(\tfrac{1}{2} - 4\varepsilon_q\bigr)^2 \ge 0 &\implies x_+ x_- \le \tfrac{1}{4} \wedge (\varepsilon_q = 0 \implies x_+ x_- = 0) && [\text{T.FR.4.3}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.HD.3.2 [\Theta_{\mathfrak{L}},Z_B^{\mathrm{N}},T_q]
Stmt: \Bigl( \forall m \in \tau_+ : \Theta_{\mathfrak{L}}\bigl((J^+ J^-)^m\bigr) = (J^+ J^-)^m \Bigr) \wedge \Bigl( \Theta(C) \in 4\mathbb{Z} \implies \lambda_C = (-1)^{|E_C|} \in \{\pm 1\} \Bigr) \wedge \Bigl( \forall S \in \{0,1,2,3\} : Z_4^{\mathrm{N}}(0, S) = 2 Z_4^{\mathrm{N}}(\pm 1, S) \wedge Z_4^{\mathrm{N}}(+1, S) = Z_4^{\mathrm{N}}(-1, S) \Bigr) \wedge \Bigl( \forall c \in \mathbb{R} \setminus \{0\} : \frac{\sum_R c\, v(R)\,\Delta S(R)}{\sum_R c\, v(R)} = \frac{\sum_R v(R)\,\Delta S(R)}{\sum_R v(R)} \Bigr) \wedge \Bigl( T_q(S) := W_3(q) \sum_R v(R)\,\Delta S(R) \implies \frac{T_0(S)}{T_{\pm 1}(S)} = \frac{4}{3} \wedge T_{+1}(S) = T_{-1}(S) \Bigr) \wedge \Bigl( \frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} \wedge 1 \neq \frac{4}{3} \neq \frac{58}{13} \neq \frac{2398}{401} \Bigr)
Proof:
\[\begin{aligned}
\Theta_{\mathfrak{L}}\bigl((J^+ J^-)^m\bigr) = \operatorname{swap}_{J^+ \leftrightarrow J^-}\bigl((J^- J^+)^m\bigr) &= (J^+ J^-)^m && [\text{D.QB.1.8}] \\
\Theta(C) \in 4\mathbb{Z} &\implies e^{i\pi\Theta(C)} = 1 \implies \lambda_C = (-1)^{|E_C|} && [\text{T.FR.6.3}] \\
m_0 = 2 \wedge m_{+1} = m_{-1} = 1 &\implies Z_4^{\mathrm{N}}(0, S) = 2 Z_4^{\mathrm{N}}(\pm 1, S) \wedge Z_4^{\mathrm{N}}(+1, S) = Z_4^{\mathrm{N}}(-1, S) && [\text{T.FR.4.2}] \\
W_3(0) = 20 \wedge W_3(\pm 1) = 15 &\implies \frac{T_0(S)}{T_{\pm 1}(S)} = \frac{20}{15} = \frac{4}{3} \wedge T_{+1}(S) = T_{-1}(S) && [\text{T.HD.0.2}] \\
\frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} &\implies 1 \neq \frac{4}{3} \neq \frac{58}{13} \neq \frac{2398}{401} && [\text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]
D.HD.4.1 [\gamma_{ij},\mathcal{N},\mathcal{N}_i,E,\mathrm{KE},\Delta S_{\mathfrak{L}}]
Type: \gamma_{ij}, \gamma^{ij} \in M_3(\mathbb{R}) \wedge \mathcal{N}, E, \mathrm{KE}, \Delta S_{\mathfrak{L}}, m_{\mathrm{rest}} \in \mathbb{R} \wedge \mathcal{N}_i, \mathcal{N}^i \in \mathbb{R}^3
Sema: \gamma_{ij} := g_{ij} \wedge \gamma^{ik}\gamma_{kj} := \delta^i{}_j \wedge \mathcal{N}_i := g_{0i} \wedge \mathcal{N}^i := \gamma^{ij}\mathcal{N}_j \wedge \mathcal{N}^2 := \Omega^2 + \gamma^{ij}\mathcal{N}_i\mathcal{N}_j \wedge E := -p_0 \wedge \mathrm{KE} := E - \mathcal{N} m \wedge \Delta S_{\mathfrak{L}} := E_{\mathrm{int}}\ln 2 \wedge m_{\mathrm{rest}} := \frac{\Delta S_{\mathfrak{L}}}{\mathfrak{h}}

D.HD.4.2 [c(i),A_0,B_0,M^{\mu\nu\lambda},L_{ij}]
Type: c : \{0,1,2\} \to \mathbb{R}^4 \wedge A_0, B_0 \in \mathbb{Q}[g, g'] \wedge M^{\mu\nu\lambda} \in \mathcal{T}^3_0(M) \wedge L_{ij} \in \mathbb{R}
Sema: c(0) := \bigl(\cos\delta, \cos(\delta + \tfrac{2\pi}{3}), \cos(\delta + \tfrac{4\pi}{3}), \tfrac{1}{2}\bigr) \wedge c(i) := \mathrm{Ad}_{U_{C_3}^i} c(0) \wedge A_0 := \frac{3g^2}{8} + \frac{g'^2}{16} \wedge B_0 := \frac{g g'}{4} \wedge m_i^2 := M_c^2\bigl(A_0 - B_0\cos(\delta - \tfrac{2\pi i}{3})\bigr) \wedge M^{\mu\nu\lambda} := x^\nu T^{\mu\lambda} - x^\lambda T^{\mu\nu} \wedge L_{ij} := x_i p_j - x_j p_i \wedge L^2 := \sum_{i < j} L_{ij}^2

T.HD.4.1 [\mathcal{N},E,\mathrm{KE},\Delta S_{\mathfrak{L}}]
Stmt: \Bigl( \mathcal{N}^2 \det\gamma = -\det g \wedge g^{00} = -\frac{1}{\mathcal{N}^2} \wedge g^{0i} = \frac{\mathcal{N}^i}{\mathcal{N}^2} \wedge g^{ij} = \gamma^{ij} - \frac{\mathcal{N}^i \mathcal{N}^j}{\mathcal{N}^2} \Bigr) \wedge \Bigl( g^{\mu\nu} p_\mu p_\nu = -m^2 \iff (p_0 - \mathcal{N}^i p_i)^2 = \mathcal{N}^2(m^2 + \gamma^{ij} p_i p_j) \Bigr) \wedge \Bigl( p^2 := \gamma^{ij} p_i p_j \wedge E > -\mathcal{N}^i p_i \implies E = \mathcal{N}\sqrt{m^2 + p^2} - \mathcal{N}^i p_i \wedge \mathrm{KE} = \mathcal{N}\Bigl(\frac{p^2}{2m} - \frac{p^4}{8m^3} + \frac{p^6}{16m^5}\Bigr) + O(p^8) \Bigr) \wedge \Bigl( \Delta x = \Delta x_{\mathrm{B}} \wedge \langle p_i \rangle = 0 \wedge (\Omega, \mathcal{N}^i, \gamma_{ij}) = (1, 0, \delta_{ij}) \implies \langle p^2 \rangle \ge \frac{3}{4} m_{\mathrm{hid}}^2 \wedge E^2 \ge \frac{7}{4} m_{\mathrm{hid}}^2 \wedge \mathrm{KE}_{\mathrm{NR}} \ge \frac{3}{8} m_{\mathrm{hid}} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 2 E_{\mathrm{bi}} \implies \Delta S_{\mathfrak{L}} = E_{\mathrm{bi}}\ln 4 = E_{\mathrm{bi}} S_0(\rho_\circ) \wedge m_{\mathrm{rest}} = m_{\mathrm{hid}} \Bigr)
Proof:
\[\begin{aligned}
\det g = \det\gamma\,(g_{00} - \mathcal{N}_i \gamma^{ij} \mathcal{N}_j) = -\mathcal{N}^2 \det\gamma &\implies g^{00} = -\frac{1}{\mathcal{N}^2} \wedge g^{0i} = \frac{\mathcal{N}^i}{\mathcal{N}^2} \wedge g^{ij} = \gamma^{ij} - \frac{\mathcal{N}^i \mathcal{N}^j}{\mathcal{N}^2} && [\text{D.HD.4.1}, \text{T.BO.0.1}, \text{LA}] \\
g^{\mu\nu} p_\mu p_\nu = -\frac{1}{\mathcal{N}^2}(p_0 - \mathcal{N}^i p_i)^2 + \gamma^{ij} p_i p_j = -m^2 &\iff (p_0 - \mathcal{N}^i p_i)^2 = \mathcal{N}^2(m^2 + p^2) && [\text{D.HD.4.1}, \text{AL}] \\
E = \mathcal{N}\sqrt{m^2 + p^2} - \mathcal{N}^i p_i &\implies \mathrm{KE} = \mathcal{N} m\Bigl(\sqrt{1 + \frac{p^2}{m^2}} - 1\Bigr) = \mathcal{N}\Bigl(\frac{p^2}{2m} - \frac{p^4}{8m^3} + \frac{p^6}{16m^5}\Bigr) + O(p^8) && [\text{D.HD.4.1}, \text{AN}] \\
\Delta p_i \ge \frac{1}{2\Delta x_{\mathrm{B}}} = \frac{m_{\mathrm{hid}}}{2} \implies \langle p^2 \rangle \ge 3\Bigl(\frac{m_{\mathrm{hid}}}{2}\Bigr)^2 = \frac{3}{4} m_{\mathrm{hid}}^2 &\implies E^2 \ge \Bigl(1 + \frac{3}{4}\Bigr) m_{\mathrm{hid}}^2 = \frac{7}{4} m_{\mathrm{hid}}^2 \wedge \frac{\langle p^2 \rangle}{2 m_{\mathrm{hid}}} \ge \frac{3}{8} m_{\mathrm{hid}} && [\text{D.HD.2.1}, \text{T.HD.1.4}] \\
\ln 4 = 2\ln 2 \wedge E_{\mathrm{int}} = 2 E_{\mathrm{bi}} &\implies \Delta S_{\mathfrak{L}} = E_{\mathrm{bi}}\ln 4 = E_{\mathrm{bi}} S_0(\rho_\circ) \wedge m_{\mathrm{rest}} = m_{\mathrm{hid}} && [\text{D.HD.4.1}, \text{T.QB.2.1}] \quad \blacksquare
\end{aligned}\]

T.HD.4.2 [m_i^2,A_0,B_0]
Stmt: \Bigl( A_0 - B_0 = \frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} \wedge A_0 + B_0 = \frac{3}{8}\Bigl(g + \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} \Bigr) \wedge \Bigl( (g, g') \neq (0, 0) \implies \forall i \in \{0,1,2\} : M_c^2(A_0 - B_0) \le m_i^2 \le M_c^2(A_0 + B_0) \wedge m_i^2 > 0 \Bigr) \wedge \Bigl( \sum_{i=0}^{2} m_i^2 = 3 M_c^2 A_0 \wedge m_i^2 - m_j^2 = M_c^2 B_0\bigl(\cos(\delta - \tfrac{2\pi j}{3}) - \cos(\delta - \tfrac{2\pi i}{3})\bigr) \Bigr) \wedge \Bigl( \sqrt{2}\, m_i^2 = M_c^2\bigl(A_0\sqrt{2} + B_0 - B_0 r_i(-\delta)\bigr) \Bigr) \wedge \Bigl( \forall c \in \mathbb{R}^4 : 0 \le c^{\mathrm{T}} M^2 c \le \frac{\mu_\star^2 (g^2 + g'^2)}{4} \|c\|^2 \Bigr)
Proof:
\[\begin{aligned}
\frac{3}{8}\Bigl(g \mp \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} &= \frac{3g^2}{8} \mp \frac{g g'}{4} + \frac{g'^2}{24} + \frac{g'^2}{48} = A_0 \mp B_0 && [\text{D.HD.4.2}, \text{AL}] \\
|\cos(\delta - \tfrac{2\pi i}{3})| \le 1 \wedge (g, g') \neq (0, 0) &\implies 0 < M_c^2(A_0 - B_0) \le m_i^2 \le M_c^2(A_0 + B_0) && [\text{D.HD.4.2}, \text{AN}] \\
\sum_{i=0}^{2} \cos(\delta - \tfrac{2\pi i}{3}) = 0 &\implies \sum_{i=0}^{2} m_i^2 = 3 M_c^2 A_0 \wedge \sqrt{2}\, m_i^2 = M_c^2\bigl(A_0\sqrt{2} + B_0 - B_0 r_i(-\delta)\bigr) && [\text{D.FR.5.1}, \text{T.FR.5.1}] \\
\operatorname{spec}(M^2) = \Bigl\{ 0, \frac{\mu_\star^2 g^2}{4}, \frac{\mu_\star^2 g^2}{4}, \frac{\mu_\star^2(g^2 + g'^2)}{4} \Bigr\} &\implies 0 \le c^{\mathrm{T}} M^2 c \le \frac{\mu_\star^2(g^2 + g'^2)}{4} \|c\|^2 && [\text{T.BO.3.3}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.HD.4.3 [E_p,Q,E_\ell^{\max}]
Stmt: \Bigl( E_p + E_\ell = m_n \wedge E_p^2 - m_p^2 = E_\ell^2 - m_\ell^2 \implies E_p = \frac{m_n^2 + m_p^2 - m_\ell^2}{2 m_n} \wedge E_\ell = \frac{m_n^2 + m_\ell^2 - m_p^2}{2 m_n} \wedge \bigl( m_n = m_p \wedge m_\ell > 0 \implies E_p - m_p = -\frac{m_\ell^2}{2 m_n} < 0 \bigr) \Bigr) \wedge \Bigl( Q := m_n - m_p - m_\ell - m_\nu \wedge m_n = m_p \wedge m_\ell > 0 \wedge m_\nu \ge 0 \implies Q = -(m_\ell + m_\nu) < 0 \Bigr) \wedge \Bigl( E_p + E_\ell + E_\nu = m_n \wedge \vec{p}_p + \vec{p}_\ell + \vec{p}_\nu = 0 \wedge Q \ge 0 \implies s_{p\nu} := (E_p + E_\nu)^2 - \|\vec{p}_p + \vec{p}_\nu\|^2 \ge (m_p + m_\nu)^2 \wedge E_\ell \le E_\ell^{\max} := \frac{m_n^2 + m_\ell^2 - (m_p + m_\nu)^2}{2 m_n} \Bigr)
Proof:
\[\begin{aligned}
E_p^2 - m_p^2 = (m_n - E_p)^2 - m_\ell^2 &\implies 2 m_n E_p = m_n^2 + m_p^2 - m_\ell^2 \implies \bigl( m_n = m_p \implies E_p - m_p = -\frac{m_\ell^2}{2 m_n} < 0 \bigr) && [\text{AL}] \\
m_n = m_p \wedge m_\ell > 0 \wedge m_\nu \ge 0 &\implies Q = -(m_\ell + m_\nu) < 0 && [\text{AL}] \\
\bigl(E_p E_\nu - \|\vec{p}_p\|\|\vec{p}_\nu\|\bigr)^2 - m_p^2 m_\nu^2 &= \bigl(E_p\|\vec{p}_\nu\| - E_\nu\|\vec{p}_p\|\bigr)^2 \ge 0 \wedge \|\vec{p}_p\|\|\vec{p}_\nu\| \ge \vec{p}_p \cdot \vec{p}_\nu && [\text{AL}, \text{LA}] \\
&\implies s_{p\nu} = m_p^2 + m_\nu^2 + 2(E_p E_\nu - \vec{p}_p \cdot \vec{p}_\nu) \ge (m_p + m_\nu)^2 && [\text{AL}] \\
s_{p\nu} = m_n^2 + m_\ell^2 - 2 m_n E_\ell &\implies E_\ell = \frac{m_n^2 + m_\ell^2 - s_{p\nu}}{2 m_n} \le \frac{m_n^2 + m_\ell^2 - (m_p + m_\nu)^2}{2 m_n} && [\text{AL}] \quad \blacksquare
\end{aligned}\]

T.HD.4.4 [M^{\mu\nu\lambda},L^2,\chi_\ell]
Stmt: \Bigl( \partial_\mu M^{\mu\nu\lambda} = (T^{\nu\lambda} - T^{\lambda\nu}) + x^\nu \partial_\mu T^{\mu\lambda} - x^\lambda \partial_\mu T^{\mu\nu} \wedge (T^{\nu\lambda} = T^{\lambda\nu} \wedge \partial_\mu T^{\mu\lambda} = 0 \implies \partial_\mu M^{\mu\nu\lambda} = 0) \Bigr) \wedge \Bigl( r^2 := \sum_{i=1}^{3} x_i^2 \wedge p_r := \frac{\vec{x}\cdot\vec{p}}{r} \implies r^2 p^2 = (\vec{x}\cdot\vec{p})^2 + L^2 \wedge r^2 E^2 = r^2 m^2 + r^2 p_r^2 + L^2 \Bigr) \wedge \Bigl( \frac{1}{4}\langle \cos\theta \rangle^2 \le \frac{1}{4} < \frac{3}{4} \Bigr) \wedge \Bigl( \det\bigl(x I_4 - (J_{(2)}^2)\bigr) = x(x - 2)^3 \wedge \det\bigl(x I_8 - (J_{(3)}^2)\bigr) = \bigl(x - \tfrac{15}{4}\bigr)^4 \bigl(x - \tfrac{3}{4}\bigr)^4 \wedge \det\bigl(x I_{16} - (J_{(4)}^2)\bigr) = x^2 (x - 2)^9 (x - 6)^5 \Bigr) \wedge \Bigl( \forall \ell \in \tau : \chi_\ell(\pi) := \sum_{m=-\ell}^{\ell} (-1)^m = (-1)^\ell \Bigr)
Proof:
\[\begin{aligned}
\partial_\mu(x^\nu T^{\mu\lambda} - x^\lambda T^{\mu\nu}) &= \delta_\mu^\nu T^{\mu\lambda} - \delta_\mu^\lambda T^{\mu\nu} + x^\nu \partial_\mu T^{\mu\lambda} - x^\lambda \partial_\mu T^{\mu\nu} = (T^{\nu\lambda} - T^{\lambda\nu}) + x^\nu \partial_\mu T^{\mu\lambda} - x^\lambda \partial_\mu T^{\mu\nu} && [\text{D.HD.4.2}, \text{AN}] \\
\sum_{i=1}^{3} x_i^2 \sum_{j=1}^{3} p_j^2 - \Bigl(\sum_{i=1}^{3} x_i p_i\Bigr)^2 &= \sum_{i < j} (x_i p_j - x_j p_i)^2 = L^2 \implies r^2 E^2 = r^2 m^2 + r^2 p_r^2 + L^2 && [\text{D.HD.4.2}, \text{T.HD.4.1}, \text{AL}] \\
|\langle \cos\theta \rangle| \le 1 &\implies \tfrac{1}{4}\langle \cos\theta \rangle^2 \le \tfrac{1}{4} < \tfrac{3}{4} && [\text{T.HD.1.4}, \text{T.HD.4.1}] \\
\mathbf{2}^{\otimes 2} = \mathbf{1} \oplus \mathbf{3} \wedge \mathbf{2}^{\otimes 3} = \mathbf{4} \oplus \mathbf{2} \oplus \mathbf{2} &\wedge \mathbf{2}^{\otimes 4} = 2\cdot\mathbf{1} \oplus 3\cdot\mathbf{3} \oplus \mathbf{5} && [\text{T.FR.1.3}, \text{GT}] \\
\sum_{m=-\ell}^{\ell} (-1)^m &= (-1)^{-\ell}\frac{1 - (-1)^{2\ell+1}}{1 - (-1)} = (-1)^\ell && [\text{AL}] \quad \blacksquare
\end{aligned}\]
```[cite: 12]

*(Note: `Part4_Baryomesonic_era.md` truncated at `BM.42` Rmk — Tiers `BM.12`–`BM.24` (`BM.43`–`BM.152`) were not included. One minor source-typo correction was applied in `T.HD.4.4`: $\det(x I_4 - J_{(2)}^2) = x(x-2)^3$ for $\frac{1}{2}\otimes\frac{1}{2} = 0\oplus 1$.)* Upload the next chunk starting from `BM.43` whenever ready.
D.HD.5.1 [\Gamma_{\mathrm{tr}},\varepsilon_{\mathrm{EM}},E_{\mathrm{EM}}^{\mathrm{self}},m_{\mathrm{eff}},f_{\mathrm{EM}},V_{\mathrm{EM}}]
Type: \Gamma_{\mathrm{tr}} : [0, \tfrac{1}{4}) \to [0, \tfrac{1}{3}] \wedge \varepsilon_{\mathrm{EM}}, E_{\mathrm{EM}}^{\mathrm{self}}, m_{\mathrm{eff}}, V_{\mathrm{EM}} \in \mathbb{R} \wedge f_{\mathrm{EM}} : \mathbb{R}_{>0} \to \mathbb{R}
Sema: \Gamma_{\mathrm{tr}}(\varepsilon_q) := \frac{4\varepsilon_q(1 - 4\varepsilon_q)}{1 - 4\varepsilon_q(1 - 4\varepsilon_q)} \wedge \varepsilon_{\mathrm{EM}} := \frac{e^2}{4\pi} \wedge E_{\mathrm{EM}}^{\mathrm{self}}(q, c) := \frac{c\, e^2 q^2}{4\pi \Delta x_{\mathrm{B}}} \wedge m_{\mathrm{eff}}(q, c) := m_{\mathrm{hid}} + E_{\mathrm{EM}}^{\mathrm{self}}(q, c) \wedge f_{\mathrm{EM}}(k) := 1 - \frac{1}{k} \wedge V_{\mathrm{EM}}(d) := \frac{e^2 q_1 q_2}{4\pi d}

T.HD.5.1 [\Phi,\Gamma_{\mathrm{tr}}]
Stmt: \Bigl( g_{00} = -(1 + 2\Phi) \wedge g_{ij} = (1 - 2\Phi)\delta_{ij} \wedge \partial_0 \Phi = 0 \implies G_{00}^{(1)} = 2\nabla^2 \Phi \wedge G_{0i}^{(1)} = 0 \wedge G_{ij}^{(1)} = 0 \wedge \bigl( G_{00}^{(1)} = \kappa^2 \rho \iff \nabla^2 \Phi = 4\pi G_N \rho \bigr) \Bigr) \wedge \Bigl( r := \sqrt{x^2 + y^2 + z^2} > 0 \implies \nabla^2(r^{-1}) = 0 \wedge \Bigl( \Phi(r) := -\frac{G_N m_{\mathrm{hid}}}{r} \implies G_N m_{\mathrm{hid}} = \frac{\mathfrak{h} E_{\mathrm{int}}}{4} \wedge \Phi(\Delta x_{\mathrm{B}}) = -\frac{E_{\mathrm{int}}^2 \ln 2}{4} \Bigr) \Bigr) \wedge \Bigl( \forall \varepsilon_q \in [0, \tfrac{1}{4}) : \Gamma_{\mathrm{tr}}(0) = 0 \wedge \Gamma_{\mathrm{tr}}(\tfrac{1}{8}) = \tfrac{1}{3} \wedge 0 \le \Gamma_{\mathrm{tr}}(\varepsilon_q) \le \tfrac{1}{3} \wedge \bigl( \varepsilon_q > 0 \implies \Gamma_{\mathrm{tr}}(\varepsilon_q)^{-1} \ge 3 \bigr) \Bigr)
Proof:
\[\begin{aligned}
\Gamma^i_{00} = \Gamma^0_{i0} = \partial_i \Phi \wedge \Gamma^k_{ij} = -\partial_i\Phi\,\delta^k_j - \partial_j\Phi\,\delta^k_i + \partial^k\Phi\,\delta_{ij} &\implies R_{00}^{(1)} = \nabla^2\Phi \wedge R_{ij}^{(1)} = \delta_{ij}\nabla^2\Phi \wedge R^{(1)} = 2\nabla^2\Phi && [\text{D.BO.0.1}, \text{DG}] \\
&\implies G_{00}^{(1)} = 2\nabla^2\Phi \wedge \frac{\kappa^2}{2} = \frac{\pi\mathfrak{h}^2}{\ln 2} = 4\pi G_N && [\text{T.BO.0.11}, \text{DG}] \\
r^5 \nabla^2(r^{-1}) = -3r^2 + 3(x^2 + y^2 + z^2) = 0 &\wedge G_N m_{\mathrm{hid}} = \frac{\mathfrak{h}^2}{4\ln 2}\cdot\frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} = \frac{\mathfrak{h} E_{\mathrm{int}}}{4} \implies \Phi(\Delta x_{\mathrm{B}}) = -\frac{E_{\mathrm{int}}^2 \ln 2}{4} && [\text{D.HD.2.1}, \text{T.BO.0.11}, \text{AN}] \\
4\varepsilon_q(1 - 4\varepsilon_q) = \tfrac{1}{4} - 16\bigl(\varepsilon_q - \tfrac{1}{8}\bigr)^2 \in [0, \tfrac{1}{4}] &\implies \Gamma_{\mathrm{tr}}(\varepsilon_q) \in \bigl[0, \tfrac{1/4}{3/4}\bigr] = [0, \tfrac{1}{3}] \wedge \bigl( \varepsilon_q > 0 \implies \Gamma_{\mathrm{tr}}(\varepsilon_q)^{-1} \ge 3 \bigr) && [\text{D.HD.5.1}, \text{T.HD.3.1}] \quad \blacksquare
\end{aligned}\]

T.HD.5.2 [E_{\mathrm{EM}}^{\mathrm{self}},\Delta m_{\mathrm{EM}},Q_{\mathrm{corr}}]
Stmt: \Bigl( \int_{R}^{\Lambda} \tfrac{1}{2}\Bigl(\frac{e q}{4\pi r^2}\Bigr)^2 4\pi r^2\, dr = \frac{e^2 q^2}{8\pi}\Bigl(\frac{1}{R} - \frac{1}{\Lambda}\Bigr) \wedge \int_{0}^{R} \tfrac{1}{2}\Bigl(\frac{e q r}{4\pi R^3}\Bigr)^2 4\pi r^2\, dr = \frac{e^2 q^2}{40\pi R} \implies E_{\mathrm{EM}}^{\mathrm{self}}(q, c) = c\,\varepsilon_{\mathrm{EM}}\, q^2 m_{\mathrm{hid}} = \frac{c\,\varepsilon_{\mathrm{EM}}\, q^2 E_{\mathrm{int}}\ln 2}{\mathfrak{h}} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \wedge c > 0 \wedge e^2 > 0 \implies \Delta m_{\mathrm{EM}} := m_{\mathrm{eff}}(+1, c) - m_{\mathrm{eff}}(0, c) = \frac{3 c e^2 \ln 2}{2\pi \mathfrak{h}} > 0 \wedge \frac{m_{\mathrm{eff}}(0, c)}{m_{\mathrm{eff}}(+1, c)} = \frac{1}{1 + c\varepsilon_{\mathrm{EM}}} = \frac{4\pi}{4\pi + c e^2} \in (0, 1) \Bigr) \wedge \Bigl( \frac{1}{2\Delta m_{\mathrm{EM}}} = \frac{\pi \mathfrak{h}}{3 c e^2 \ln 2} \wedge \Bigl(\frac{9}{16}\Bigr)^6 = \frac{531441}{16777216} \Bigr) \wedge \Bigl( Q_{\mathrm{corr}} := m_{\mathrm{eff}}(0, c) - m_{\mathrm{eff}}(+1, c) - m_\ell - m_\nu = -(\Delta m_{\mathrm{EM}} + m_\ell + m_\nu) < 0 \wedge \frac{\int_0^1 x^3(1-x)^2\, dx}{\int_0^1 x^2(1-x)^2\, dx} = \frac{1}{2} \neq \frac{3}{4} \Bigr)
Proof:
\[\begin{aligned}
\frac{1}{8\pi} + \frac{1}{40\pi} = \frac{3}{20\pi} = \frac{3/5}{4\pi} \wedge \Delta x_{\mathrm{B}}^{-1} = m_{\mathrm{hid}} &\implies E_{\mathrm{EM}}^{\mathrm{self}}(q, c) = c\,\varepsilon_{\mathrm{EM}}\, q^2 m_{\mathrm{hid}} = \frac{c\,\varepsilon_{\mathrm{EM}}\, q^2 E_{\mathrm{int}}\ln 2}{\mathfrak{h}} && [\text{D.HD.2.1}, \text{D.HD.5.1}, \text{AN}] \\
E_{\mathrm{int}} = 6 &\implies \Delta m_{\mathrm{EM}} = \frac{6 c e^2 \ln 2}{4\pi \mathfrak{h}} = \frac{3 c e^2 \ln 2}{2\pi \mathfrak{h}} > 0 \wedge \frac{m_{\mathrm{eff}}(0, c)}{m_{\mathrm{eff}}(+1, c)} = \frac{4\pi}{4\pi + c e^2} \in (0, 1) && [\text{D.HD.5.1}, \text{AL}] \\
\frac{1}{2\Delta m_{\mathrm{EM}}} = \frac{\pi \mathfrak{h}}{3 c e^2 \ln 2} &\wedge 9^6 = 531441 \wedge 16^6 = 16777216 && [\text{T.QB.2.3}, \text{T.BT.1.1}] \\
\mathrm{B}(4, 3) = \frac{3!\, 2!}{6!} = \frac{1}{60} \wedge \mathrm{B}(3, 3) = \frac{2!\, 2!}{5!} = \frac{1}{30} &\implies \frac{\mathrm{B}(4, 3)}{\mathrm{B}(3, 3)} = \frac{1}{2} \wedge Q_{\mathrm{corr}} = -(\Delta m_{\mathrm{EM}} + m_\ell + m_\nu) < 0 && [\text{T.HD.4.3}, \text{AN}] \quad \blacksquare
\end{aligned}\]
D.HD.6.1 [\Sigma_{\mathrm{cl}},\Sigma_{\mathrm{B}},m_{\mathrm{rest}}^{\mathrm{ref}},\varepsilon_{\mathrm{crit}},\Delta_g]
Type: \Sigma_{\mathrm{cl}} : \{-3,\dots,3\} \to \mathbb{R}_{\ge 0} \wedge \Sigma_{\mathrm{B}} \in \mathbb{R}_{>0} \wedge m_{\mathrm{rest}}^{\mathrm{ref}} : \{-3,\dots,3\} \to \mathbb{R}_{>0} \wedge \varepsilon_{\mathrm{crit}} : \mathbb{R}_{>0} \to \mathbb{R}_{>0} \wedge \Delta_g \in \mathbb{R}_{>0}
Sema: \Sigma_{\mathrm{cl}}(Q) := \ln W_3(Q) \wedge \Sigma_{\mathrm{B}} := \Sigma_{\mathrm{cl}}(0) - \Sigma_{\mathrm{cl}}(+1) \wedge m_{\mathrm{rest}}^{\mathrm{ref}}(Q) := \frac{E_{\mathrm{int}}\ln 2 + \Sigma_{\mathrm{cl}}(Q)}{\mathfrak{h}} + c\,\varepsilon_{\mathrm{EM}}\, Q^2 m_{\mathrm{hid}} \wedge \varepsilon_{\mathrm{crit}}(c) := \frac{\Sigma_{\mathrm{B}}}{6 c \ln 2} \wedge \Delta_g := \hat{\mu}'^2\bigl(D_S(\mathcal{F}_g, +) - D_S(\mathcal{F}_g, -)\bigr)

T.HD.6.1 [G(c),\aleph_v,\Sigma_{\mathrm{B}}]
Stmt: \Bigl( G(c) := \tfrac{1}{4}\bigl(g^2(c_1^2 + c_2^2 + c_3^2) - 2 g g' c_3 c_4 + g'^2 c_4^2\bigr) \implies G(c) = \tfrac{1}{4}\bigl(g^2(c_1^2 + c_2^2) + (g c_3 - g' c_4)^2\bigr) \wedge \tfrac{g^2 + g'^2}{4}\|c\|^2 - G(c) = \tfrac{1}{4}\bigl(g'^2(c_1^2 + c_2^2) + (g c_4 + g' c_3)^2\bigr) \ge 0 \Bigr) \wedge \Bigl( \forall c = (e_1, \dots, e_k) \in \mathcal{P}_{\mathcal{R}} : \sum_{i=1}^{k-1} f_{v_i} = -q_{\mathrm{EM}}(c) \wedge \sum_{i=1}^{k-1} \aleph_{v_i} \equiv |q_{\mathrm{EM}}(c)| \pmod{2} \wedge \sum_{i=1}^{k-1} \aleph_{v_i} \ge |q_{\mathrm{EM}}(c)| \Bigr) \wedge \Bigl( \Sigma_{\mathrm{B}} = \ln\frac{4}{3} = 2\ln 2 - \ln 3 > 0 \wedge \forall x \in \{g, g', e, \varepsilon_{\mathrm{EM}}, \hat{\mu}, \hat{\mu}', \ell_c\} : \frac{\partial \Sigma_{\mathrm{B}}}{\partial x} = 0 \wedge \frac{\ln 2}{3} < \Sigma_{\mathrm{B}} < \frac{\ln 2}{2} \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{4}\bigl(g^2(c_1^2 + c_2^2) + (g c_3 - g' c_4)^2\bigr) &= G(c) \wedge \tfrac{g^2 + g'^2}{4}\|c\|^2 - G(c) = \tfrac{1}{4}\bigl(g'^2(c_1^2 + c_2^2) + (g c_4 + g' c_3)^2\bigr) \ge 0 && [\text{T.BO.3.3}, \text{AL}] \\
\sum_{i=1}^{k-1} f_{v_i} = \tfrac{1}{2}(\sigma_{e_k} - \sigma_{e_1}) = -q_{\mathrm{EM}}(c) \wedge \aleph_{v_i} = |f_{v_i}| \in \{0, 1\} &\implies \sum_{i=1}^{k-1} \aleph_{v_i} \equiv |q_{\mathrm{EM}}(c)| \pmod{2} \wedge \sum_{i=1}^{k-1} \aleph_{v_i} \ge |q_{\mathrm{EM}}(c)| && [\text{D.QB.1.6}, \text{T.HD.1.1}] \\
\Sigma_{\mathrm{B}} = \ln 20 - \ln 15 = \ln\frac{4}{3} = 2\ln 2 - \ln 3 &\wedge 4^3 = 64 > 54 = 3^3 \cdot 2 \wedge 4^2 = 16 < 18 = 3^2 \cdot 2 \implies \frac{\ln 2}{3} < \Sigma_{\mathrm{B}} < \frac{\ln 2}{2} && [\text{D.HD.6.1}, \text{T.HD.0.2}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.6.2 [D_S,\Delta_g]
Stmt: \Bigl( \mathcal{P}_5 := \bigl\{ (4,6,3,3), (8,12,3,4), (6,12,4,3), (20,30,3,5), (12,30,5,3) \bigr\} \wedge \forall (V, E, d, L) \in \mathcal{P}_5 : \delta_v := 2\pi - \frac{d(L - 2)\pi}{L} \implies V \delta_v = 4\pi \wedge D_S := 4\sin^2\frac{\delta_v}{4} \in \Bigl\{ 2, 2 - \sqrt{2}, 1, 2 - 2\cos\frac{\pi}{10}, 2 - \sqrt{3} \Bigr\} \Bigr) \wedge \Bigl( y_5 := 2 - 2\cos\frac{\pi}{10} \implies y_5^4 - 8 y_5^3 + 19 y_5^2 - 12 y_5 + 1 = 0 \Bigr) \wedge \Bigl( 2 - 2\cos\frac{\pi}{10} < 2 - \sqrt{3} < 2 - \sqrt{2} < 1 < 2 < 4 \wedge \Delta_1 = 2\hat{\mu}'^2 > 0 \wedge \Delta_2 = (\sqrt{2} - 1)\hat{\mu}'^2 > 0 \wedge \Delta_3 = \bigl(2\cos\frac{\pi}{10} - \sqrt{3}\bigr)\hat{\mu}'^2 > 0 \Bigr)
Proof:
\[\begin{aligned}
\Bigl(\frac{\delta_v}{\pi}\Bigr)_{\mathcal{P}_5} = \Bigl(1, \frac{1}{2}, \frac{2}{3}, \frac{1}{5}, \frac{1}{3}\Bigr) &\implies V\delta_v = (4\cdot 1, 8\cdot\tfrac{1}{2}, 6\cdot\tfrac{2}{3}, 20\cdot\tfrac{1}{5}, 12\cdot\tfrac{1}{3})\pi = 4\pi && [\text{T.BT.1.1}] \\
w := 2\cos\frac{\pi}{10} = 2 - y_5 \wedge w^4 - 5 w^2 + 5 = 0 &\implies (2 - y_5)^4 - 5(2 - y_5)^2 + 5 = y_5^4 - 8 y_5^3 + 19 y_5^2 - 12 y_5 + 1 = 0 && [\text{AL}, \text{AN}] \\
4\cos^2\frac{\pi}{10} = \frac{5 + \sqrt{5}}{2} > 3 \wedge \sqrt{3} > \sqrt{2} > 1 &\implies 2 - 2\cos\frac{\pi}{10} < 2 - \sqrt{3} < 2 - \sqrt{2} < 1 < 2 < 4 \wedge \forall g \in \{1,2,3\} : \Delta_g > 0 && [\text{D.HD.6.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.6.3 [\Delta m,\varepsilon_{\mathrm{crit}},Q_\beta]
Stmt: \Bigl( E_{\mathrm{int}} = 6 \implies m_{\mathrm{rest}}^{\mathrm{ref}}(0)\mathfrak{h} = \ln 1280 \wedge m_{\mathrm{rest}}^{\mathrm{ref}}(\pm 1)\mathfrak{h} = \ln 960 + 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 \wedge \Delta m := m_{\mathrm{rest}}^{\mathrm{ref}}(0) - m_{\mathrm{rest}}^{\mathrm{ref}}(+1) = \frac{\ln(4/3) - 6 c\,\varepsilon_{\mathrm{EM}}\ln 2}{\mathfrak{h}} \Bigr) \wedge \Bigl( \varepsilon_{\mathrm{crit}}(c) = \frac{2 - \log_2 3}{6 c} \wedge \bigl( \Delta m \gtreqless 0 \iff \varepsilon_{\mathrm{EM}} \lesseqgtr \varepsilon_{\mathrm{crit}}(c) \bigr) \wedge \frac{1}{9} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{3}{5}\Bigr) < \frac{1}{8} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{1}{2}\Bigr) < \frac{1}{7} \Bigr) \wedge \Bigl( \frac{\ln(4/3)}{6\ln 2} \in \Bigl(\frac{1}{15}, \frac{1}{14}\Bigr) \wedge \frac{\ln 1280}{\ln 960} \neq \frac{4}{3} \Bigr) \wedge \Bigl( F_{\ell\nu} := (m_\ell + m_\nu)\mathfrak{h} \wedge Q_\beta \mathfrak{h} := \Delta m\,\mathfrak{h} - F_{\ell\nu} \wedge \varepsilon_{\mathrm{EM}} > 0 \implies \forall (k, M) \in \{(2, 3), (4, 12), (5, 24)\} : \bigl( F_{\ell\nu} \ge k\ln 2 \implies Q_\beta \mathfrak{h} < -\ln M < 0 \bigr) \Bigr)
Proof:
\[\begin{aligned}
6\ln 2 + \ln 20 = \ln(2^6 \cdot 20) = \ln 1280 \wedge 6\ln 2 + \ln 15 = \ln(2^6 \cdot 15) = \ln 960 &\implies \Delta m\,\mathfrak{h} = \ln\frac{1280}{960} - 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 = \ln\frac{4}{3} - 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 && [\text{D.HD.6.1}, \text{AN}] \\
2^8 = 256 > 243 = 3^5 \wedge 2^{31} = 2147483648 < 3486784401 = 3^{20} &\implies \frac{1}{9} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{3}{5}\Bigr) < \frac{1}{8} && [\text{D.HD.6.1}, \text{T.BT.1.1}, \text{AN}] \\
2^{13} = 8192 > 6561 = 3^8 \wedge 2^{11} = 2048 < 2187 = 3^7 &\implies \frac{1}{8} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{1}{2}\Bigr) < \frac{1}{7} && [\text{D.HD.6.1}, \text{T.BT.1.1}, \text{AN}] \\
2^{24} = 16777216 > 14348907 = 3^{15} \wedge 2^{22} = 4194304 < 4782969 = 3^{14} &\implies \frac{\ln(4/3)}{6\ln 2} \in \Bigl(\frac{1}{15}, \frac{1}{14}\Bigr) \wedge 1280^3 \neq 960^4 \implies \frac{\ln 1280}{\ln 960} \neq \frac{4}{3} && [\text{T.BT.1.1}, \text{AN}] \\
\ln\frac{4}{3} - (2, 4, 5)\ln 2 = -(\ln 3, \ln 12, \ln 24) \wedge 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 > 0 &\implies Q_\beta \mathfrak{h} < -(\ln 3, \ln 12, \ln 24) < 0 && [\text{D.HD.6.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]
D.HD.7.1 [I_F,U(\gamma),\rho_{\mathrm{B}},\widehat{V}]
Type: I_F \in \mathbb{Q}[\widehat{Q}] \wedge U : \mathcal{P}_\circ \to \{\pm 1\} \wedge \rho_{\mathrm{B}} \in \mathbb{R}_{>0} \wedge \widehat{V} \in \mathrm{End}(\mathcal{H}_{\mathrm{ext}})
Sema: I_F := \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})^2\bigr) - \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})^2\bigr) \wedge U(\gamma) := \prod_{e \in \gamma} \sigma_e^{\operatorname{or}(e)} \wedge \rho_{\mathrm{B}} := \frac{\hat{\mu}'^2 \mathfrak{h}^2}{(\ln 2)^2} \wedge \widehat{V} := E_+ \otimes P_L

T.HD.7.1 [I_F,\mathbf{F}_{\mathrm{ext}}]
Stmt: \Bigl( \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})\bigr) = 2 c_0 \wedge \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})^2\bigr) = c_0^2 + |\mathbf{c}|^2 + 4\widehat{Q}^2 \wedge I_F = 4\widehat{Q}^2 \Bigr) \wedge \Bigl( \frac{E_{\mathrm{int}}}{4}\, c\,\varepsilon_{\mathrm{EM}}\ln 2\, I_F = c\,\varepsilon_{\mathrm{EM}}\, \widehat{Q}^2 E_{\mathrm{int}}\ln 2 = E_{\mathrm{EM}}^{\mathrm{self}}(\widehat{Q}, c)\,\mathfrak{h} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}(h(\mathbf{c}) \otimes I_2 + \widehat{Q}\, I_2 \otimes \hat{\kappa}) = 2\mathfrak{T}(h(\mathbf{c})) + 2\widehat{Q}\,\mathfrak{T}(\hat{\kappa}) &= 2 c_0 && [\text{D.FR.6.1}, \text{LA}] \\
\mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})^2\bigr) = 2\mathfrak{T}(h(\mathbf{c})^2) + 2\widehat{Q}\,\mathfrak{T}(h(\mathbf{c}))\mathfrak{T}(\hat{\kappa}) + \widehat{Q}^2 \mathfrak{T}(I_2)\mathfrak{T}(\hat{\kappa}^2) &= c_0^2 + |\mathbf{c}|^2 + 4\widehat{Q}^2 \implies I_F = 4\widehat{Q}^2 && [\text{D.HD.7.1}, \text{T.FR.6.1}, \text{LA}] \\
\frac{E_{\mathrm{int}}}{4}\, c\,\varepsilon_{\mathrm{EM}}\ln 2 \cdot 4\widehat{Q}^2 &= c\,\varepsilon_{\mathrm{EM}}\, \widehat{Q}^2 E_{\mathrm{int}}\ln 2 = E_{\mathrm{EM}}^{\mathrm{self}}(\widehat{Q}, c)\,\mathfrak{h} && [\text{T.HD.5.2}] \quad \blacksquare
\end{aligned}\]

T.HD.7.2 [U(\gamma),D_S(m)]
Stmt: \Bigl( \forall \gamma \in \mathcal{P}_\circ : U(\gamma) = (-1)^{N_\pi(\gamma)} \in \{\pm 1\} \wedge U(\gamma_1 \cdot \gamma_2) = U(\gamma_1) U(\gamma_2) \wedge U(\bar{\gamma}) = U(\gamma) \Bigr) \wedge \Bigl( Q = \sum_{j=1}^{k} q_j \implies \sum_{j=1}^{k} \sum_i \aleph_{v_i}^{(j)} \equiv |Q| \pmod{2} \wedge \sum_{j=1}^{k} \sum_i \aleph_{v_i}^{(j)} \ge |Q| \Bigr) \wedge \Bigl( \{ 2\pi n + \pi j \bmod 2\pi : n, j \in \mathbb{Z} \} = \{ 0, \pi \} \Bigr) \wedge \Bigl( \forall m \in \mathbb{Z} : D_S(m) := 2 - 2\cos\Bigl(\frac{m\delta_v}{2}\Bigr) \in \{0, 2, 4\} \iff m\delta_v \in \pi\mathbb{Z} \Bigr)
Proof:
\[\begin{aligned}
\forall \sigma \in \{\pm 1\} : \sigma^{-1} = \sigma &\implies U(\gamma) = \prod_{e \in \gamma} \sigma_e = (-1)^{N_\pi(\gamma)} \wedge U(\bar{\gamma}) = U(\gamma) && [\text{D.HD.7.1}, \text{T.QB.1.6}] \\
|q_j| \equiv q_j \pmod{2} \wedge \sum_j |q_j| \ge \Bigl|\sum_j q_j\Bigr| &\implies \sum_{j, i} \aleph_{v_i}^{(j)} \equiv |Q| \pmod{2} \wedge \sum_{j, i} \aleph_{v_i}^{(j)} \ge |Q| && [\text{T.HD.6.1}, \text{AL}] \\
\cos\theta \in \{-1, 0, 1\} \iff 2\theta \in \pi\mathbb{Z} &\implies \bigl( 2 - 2\cos(\tfrac{m\delta_v}{2}) \in \{0, 2, 4\} \iff m\delta_v \in \pi\mathbb{Z} \bigr) && [\text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.7.3 [\Omega_{\mathrm{geom}},\rho_{\mathrm{B}}]
Stmt: \Bigl( \mathcal{F}_{K}^{+} := \{ \kappa \in \mathbb{Z}_{\ge 1}^3 : \kappa_1 + \kappa_2 + \kappa_{12} = K \} \wedge \mathcal{F}_{K}^{0} := \{ \kappa \in \mathbb{Z}_{\ge 0}^3 : \kappa_1 + \kappa_2 + \kappa_{12} = K \} \implies |\mathcal{F}_{K}^{+}| = \binom{K - 1}{2} \wedge |\mathcal{F}_{K}^{+} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K - 1}{2} + \Bigl\lfloor\frac{K - 1}{2}\Bigr\rfloor\Bigr) \wedge |\mathcal{F}_{K}^{0}| = \binom{K + 2}{2} \wedge |\mathcal{F}_{K}^{0} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K + 2}{2} + \Bigl\lfloor\frac{K}{2}\Bigr\rfloor + 1\Bigr) \Bigr) \wedge \Bigl( \bigl(|\mathcal{F}_{K}^{+}/\mathbb{Z}_2|\bigr)_{K=3}^{6} = (1, 2, 4, 6) \wedge \bigl(|\mathcal{F}_{K}^{0}/\mathbb{Z}_2|\bigr)_{K \in \{1, 3\}} = (2, 6) \wedge \Omega_{\mathrm{geom}}^{\mathrm{stat}} = 1 \Bigr) \wedge \Bigl( m_{\mathrm{pole}}^2 = \hat{\mu}'^2 D_S(\Theta_R) \wedge m_{\mathrm{hid}} = \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} \wedge E_{\mathrm{int}} = 2 E \implies \frac{m_{\mathrm{pole}}^2}{m_{\mathrm{hid}}^2} = \rho_{\mathrm{B}}\,\frac{D_S(\Theta_R)}{E_{\mathrm{int}}^2} = \rho_{\mathrm{B}}\,\frac{D_S(\Theta_R)}{4 E^2} \wedge [\rho_{\mathrm{B}}] = 0 \Bigr)
Proof:
\[\begin{aligned}
|\mathcal{F}_{K}^{+}| = \binom{K - 1}{2} &\wedge |\{ (a, a, b) \in \mathcal{F}_{K}^{+} \}| = \Bigl\lfloor\frac{K - 1}{2}\Bigr\rfloor \implies |\mathcal{F}_{K}^{+} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K - 1}{2} + \Bigl\lfloor\frac{K - 1}{2}\Bigr\rfloor\Bigr) && [\text{CM}, \text{GT}] \\
|\mathcal{F}_{K}^{0}| = \binom{K + 2}{2} &\wedge |\{ (a, a, b) \in \mathcal{F}_{K}^{0} \}| = \Bigl\lfloor\frac{K}{2}\Bigr\rfloor + 1 \implies |\mathcal{F}_{K}^{0} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K + 2}{2} + \Bigl\lfloor\frac{K}{2}\Bigr\rfloor + 1\Bigr) && [\text{CM}, \text{GT}] \\
\kappa_1 = \kappa_2 = \kappa_{12} = \kappa_0 &\implies \operatorname{swap}(\kappa_0, \kappa_0, \kappa_0) = (\kappa_0, \kappa_0, \kappa_0) \implies \Omega_{\mathrm{geom}}^{\mathrm{stat}} = 1 && [\text{T.FR.1.1}] \\
\frac{\hat{\mu}'^2 D_S(\Theta_R)}{(2 E \ln 2 / \mathfrak{h})^2} &= \frac{\hat{\mu}'^2 \mathfrak{h}^2}{(\ln 2)^2}\,\frac{D_S(\Theta_R)}{4 E^2} = \rho_{\mathrm{B}}\,\frac{D_S(\Theta_R)}{4 E^2} \wedge [\rho_{\mathrm{B}}] = (+1) + 2(-\tfrac{1}{2}) = 0 && [\text{D.HD.7.1}, \text{T.BO.0.10}] \quad \blacksquare
\end{aligned}\]

T.HD.7.4 [\widehat{V},Q|_{\mathcal{H}_{\mathsf{v}}}]
Stmt: \Bigl( Q\big|_{\mathcal{H}_{\mathsf{v}}} = \tfrac{1}{2}(\sigma_3 + \sigma_0) = \operatorname{diag}(1, 0) \wedge E_+\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \end{pmatrix} \Bigr) \wedge \Bigl( \widehat{V}^2 = 0 \wedge \operatorname{rk}\widehat{V} = 1 \wedge \dim\ker\widehat{V} = 3 \wedge \widehat{V}(I_2 \otimes P_R) = 0 \wedge (I_2 \otimes P_L)\widehat{V} = \widehat{V} \Bigr) \wedge \Bigl( \bigl[W_3 \otimes I_2, \widehat{V}\bigr] = \widehat{V} \wedge (I_2 \otimes \hat{\omega})\widehat{V}(I_2 \otimes \hat{\omega}) = (I_2 \otimes \hat{\kappa})\widehat{V}(I_2 \otimes \hat{\kappa}) = E_+ \otimes P_R \Bigr)
Proof:
\[\begin{aligned}
E_+^2 = 0 \wedge P_L^2 = P_L &\implies \widehat{V}^2 = E_+^2 \otimes P_L^2 = 0 \wedge \operatorname{rk}\widehat{V} = \operatorname{rk}(E_+)\operatorname{rk}(P_L) = 1 \wedge \dim\ker\widehat{V} = 4 - 1 = 3 && [\text{D.HD.7.1}, \text{T.FR.6.1}, \text{LA}] \\
P_L P_R = 0 \wedge P_L^2 = P_L &\implies \widehat{V}(I_2 \otimes P_R) = E_+ \otimes P_L P_R = 0 \wedge (I_2 \otimes P_L)\widehat{V} = E_+ \otimes P_L^2 = \widehat{V} && [\text{D.HD.7.1}, \text{T.FR.6.1}] \\
[\tfrac{1}{2}\sigma_3, E_+] = E_+ &\implies [W_3 \otimes I_2, \widehat{V}] = [W_3, E_+] \otimes P_L = \widehat{V} && [\text{D.HD.7.1}, \text{T.HD.3.1}] \\
\hat{\omega} P_L \hat{\omega} = \hat{\kappa} P_L \hat{\kappa} = P_R &\implies (I_2 \otimes \hat{\omega})\widehat{V}(I_2 \otimes \hat{\omega}) = (I_2 \otimes \hat{\kappa})\widehat{V}(I_2 \otimes \hat{\kappa}) = E_+ \otimes P_R && [\text{D.HD.7.1}, \text{T.FR.6.1}] \quad \blacksquare
\end{aligned}\]
D.HD.8.1 [\Delta T,Q_\beta^{\mathrm{spec}},\mathsf{c},D(m),r_{\mathrm{intra}},z_i,\gamma_{\mathrm{ch}},\mathcal{R}_s,\sigma_\ell,\sigma_\nu]
Type: \Delta T : \{0,1,2,3\} \to \mathbb{Q}_{>0} \wedge Q_\beta^{\mathrm{spec}} \in \mathbb{R} \wedge \mathsf{c} \in \mathbb{R}_{>0} \wedge D : \mathbb{Z} \to [0, 4] \wedge r_{\mathrm{intra}}, z_i^{(\mathrm{ch})}, \gamma_{\mathrm{ch}}, \mathcal{R}_s, \sigma_\ell, \sigma_\nu \in \mathbb{R}
Sema: \Delta T(S) := 5\, m_4^2(0, S) \wedge Q_\beta^{\mathrm{spec}}\,\mathfrak{h} := \Delta T(S) - \rho_\ell\sqrt{G\bigl(c(0)\bigr)} - \rho_\nu\sqrt{G\bigl(c(i_\nu)\bigr)} \wedge \mathsf{c} := \cos\frac{\pi}{10} \wedge D_S(m) := 4\sin^2\Bigl(\frac{m\delta_v}{4}\Bigr) = 2 - 2\cos\Bigl(\frac{m\delta_v}{2}\Bigr) \wedge r_{\mathrm{intra}}(S) := \sqrt{\frac{\max_m D_S(m)}{\min_{D_S(m)>0} D_S(m)}} \wedge z_i^{(\mathrm{ch})} := \bigl(r_i(\delta_{\mathrm{ch}})\bigr)^2 \wedge \gamma_{\mathrm{ch}} := \sqrt{2}\cos(3\delta_{\mathrm{ch}}) \wedge \mathcal{R}_s := \frac{D_S(s)}{4 E(s)^2} \wedge \sigma_\ell := \frac{\mu_\ell \mathfrak{h}}{\ln 2} \wedge \sigma_\nu := \frac{\mu_\nu \mathfrak{h}}{\ln 2}

T.HD.8.1 [\Delta T,Q_\beta^{\mathrm{spec}},\rho^{\mathrm{crit}}]
Stmt: \Bigl( \bigl(\Delta T(S)\bigr)_{S=0}^{3} = \Bigl(\frac{4219785}{98956}, \frac{9608310}{393679}, \frac{455}{23}, \frac{68565}{3088}\Bigr) \wedge \frac{455}{23} \le \Delta T(S) \le \frac{4219785}{98956} \Bigr) \wedge \Bigl( \forall (g, g') \neq (0,0), \forall i \in \{0,1,2\} : \sqrt{A_0 - B_0} \le \sqrt{G\bigl(c(i)\bigr)} \le \sqrt{A_0 + B_0} \Bigr) \wedge \Bigl( \rho_\ell = \rho_\nu = \frac{\Delta T(S)}{4\sqrt{A_0 + B_0}} \implies Q_\beta^{\mathrm{spec}} > 0 \Bigr) \wedge \Bigl( \rho_\ell = \rho_\nu = \frac{\Delta T(S)}{\sqrt{A_0 - B_0}} \implies Q_\beta^{\mathrm{spec}} < 0 \Bigr) \wedge \Bigl( g = g' = 1 \wedge \rho_\ell = \rho_\nu = \rho \implies \rho^{\mathrm{crit}}(S, i_\nu) := \frac{\Delta T(S)}{\sqrt{G_\ell} + \sqrt{G_\nu}} \in \Bigl(\frac{273}{23}, \frac{42197850}{791648}\Bigr) \subset (11, 54) \Bigr)
Proof:
\[\begin{aligned}
\bigl(W_3(0) - W_3(+1)\bigr) m_4^2(0, S) = 5\, m_4^2(0, S) &\implies \bigl(\Delta T(S)\bigr)_{S=0}^{3} = \Bigl(\frac{4219785}{98956}, \frac{9608310}{393679}, \frac{455}{23}, \frac{68565}{3088}\Bigr) && [\text{D.HD.8.1}, \text{T.HD.0.2}, \text{T.HD.3.1}] \\
|\cos\varphi_i| \le 1 \wedge A_0 - B_0 > 0 &\implies \sqrt{A_0 - B_0} \le \sqrt{G\bigl(c(i)\bigr)} \le \sqrt{A_0 + B_0} && [\text{T.HD.4.2}, \text{AN}] \\
\rho = \frac{\Delta T(S)}{4\sqrt{A_0 + B_0}} \implies \rho(\sqrt{G_\ell} + \sqrt{G_\nu}) \le \frac{\Delta T(S)}{2} < \Delta T(S) &\wedge \rho = \frac{\Delta T(S)}{\sqrt{A_0 - B_0}} \implies \rho(\sqrt{G_\ell} + \sqrt{G_\nu}) \ge 2\Delta T(S) > \Delta T(S) && [\text{D.HD.8.1}, \text{AN}] \\
g = g' = 1 \implies A_0 \pm B_0 = \Bigl(\frac{11}{16}, \frac{3}{16}\Bigr) \wedge \sqrt{11} < \frac{10}{3} \wedge \sqrt{3} > \frac{8}{5} &\implies \frac{273}{23} < \frac{2\Delta T_{\min}}{\sqrt{11}} \le \rho^{\mathrm{crit}} \le \frac{2\Delta T_{\max}}{\sqrt{3}} < \frac{42197850}{791648} && [\text{D.HD.4.2}, \text{T.BT.1.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.8.2 [D_S(m),T_m(\mathsf{c}),r_{\mathrm{intra}}]
Stmt: \Bigl( \forall m \in \mathbb{Z} : D_S(m) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\delta_v}{2}\Bigr) \wedge 0 \le D_S(m) \le 4 \Bigr) \wedge \Bigl( T_5(\mathsf{c}) = \mathsf{c}(16\mathsf{c}^4 - 20\mathsf{c}^2 + 5) = 0 \wedge D_{\mathrm{dod}}(5) = 2 \wedge D_{\mathrm{dod}}(2) = \frac{3 - \sqrt{5}}{2} \wedge D_{\mathrm{dod}}(4) = \frac{5 - \sqrt{5}}{2} \Bigr) \wedge \Bigl( \bigl(r_{\mathrm{intra}}^{(\mathrm{A})}(S)\bigr)_{S \in \mathcal{P}_5} = \Bigl(1, 1, 2, \sqrt{\frac{2}{2 - 2\mathsf{c}}}, 1 + \sqrt{3}\Bigr) \wedge \bigl(r_{\mathrm{intra}}^{(\mathrm{B})}(S)\bigr)_{S \in \mathcal{P}_5} = \Bigl(1, 1 + \sqrt{2}, 1, \sqrt{\frac{2 - 2\cos(3\pi/10)}{2 - 2\mathsf{c}}}, 2 + \sqrt{3}\Bigr) \Bigr) \wedge \Bigl( r := \sqrt{\frac{2}{2 - 2\mathsf{c}}} \implies r^8 - 24 r^6 + 76 r^4 - 64 r^2 + 16 = 0 \wedge 1 < 2 < 1 + \sqrt{3} < r < \sqrt{2}\, r = \frac{2}{\sqrt{2 - 2\mathsf{c}}} < 7 \Bigr)
Proof:
\[\begin{aligned}
\cos\Bigl(\frac{m\delta_v}{2}\Bigr) = T_{|m|}\Bigl(\cos\frac{\delta_v}{2}\Bigr) &\implies D_S(m) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\delta_v}{2}\Bigr) \in [0, 4] && [\text{D.HD.8.1}, \text{AN}] \\
16\mathsf{c}^4 - 20\mathsf{c}^2 + 5 = 0 \wedge 8\mathsf{c}^2 = 5 + \sqrt{5} &\implies T_5(\mathsf{c}) = 0 \wedge D_{\mathrm{dod}}(5) = 2 \wedge D_{\mathrm{dod}}(2) = 4 - 4\mathsf{c}^2 = \frac{3 - \sqrt{5}}{2} \wedge D_{\mathrm{dod}}(4) = 5 - 4\mathsf{c}^2 = \frac{5 - \sqrt{5}}{2} && [\text{T.HD.6.2}, \text{AL}] \\
\frac{2}{2 - \sqrt{3}} = (1 + \sqrt{3})^2 \wedge \frac{2 + \sqrt{2}}{2 - \sqrt{2}} = (1 + \sqrt{2})^2 \wedge \frac{2 + \sqrt{3}}{2 - \sqrt{3}} = (2 + \sqrt{3})^2 &\implies \bigl(r_{\mathrm{intra}}^{(\mathrm{A})}, r_{\mathrm{intra}}^{(\mathrm{B})}\bigr)\ \text{exact} && [\text{D.HD.8.1}, \text{AL}] \\
y_5 = \frac{2}{r^2} \wedge y_5^4 - 8 y_5^3 + 19 y_5^2 - 12 y_5 + 1 = 0 &\implies r^8 - 24 r^6 + 76 r^4 - 64 r^2 + 16 = 0 && [\text{T.HD.6.2}, \text{AL}] \\
\mathsf{c} \in \Bigl(\frac{19}{20}, \frac{47}{49}\Bigr) \wedge \sqrt{3} < \frac{7}{4} &\implies 1 < 2 < 1 + \sqrt{3} < r < \frac{2}{\sqrt{2 - 2\mathsf{c}}} < 7 && [\text{T.BT.1.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.8.3 [z_i^{(\mathrm{ch})},\gamma_{\mathrm{ch}}]
Stmt: \Bigl( \forall \mathrm{ch} \in \{q, \nu, \ell\}, \forall i \in \{0,1,2\} : 4\bigl(z_i^{(\mathrm{ch})}\bigr)^3 - 24\bigl(z_i^{(\mathrm{ch})}\bigr)^2 + \bigl(21 - 12\gamma_{\mathrm{ch}}\bigr)z_i^{(\mathrm{ch})} - (\gamma_{\mathrm{ch}} - 1)^2 = 0 \wedge \sum_{i=0}^{2} z_i^{(\mathrm{ch})} = 6 \wedge \sum_{i<j} z_i^{(\mathrm{ch})} z_j^{(\mathrm{ch})} = \frac{21 - 12\gamma_{\mathrm{ch}}}{4} \wedge \prod_{i=0}^{2} z_i^{(\mathrm{ch})} = \frac{(\gamma_{\mathrm{ch}} - 1)^2}{4} \Bigr) \wedge \Bigl( \gamma_\ell < \gamma_\nu < \gamma_q < \sqrt{2} \wedge r_0(\delta_\ell) = 1 + \gamma_q \Bigr) \wedge \Bigl( \delta_q < \delta_\nu < \delta_\ell < \frac{\pi}{12} \implies 1 < \frac{z_2^{(q)}}{z_1^{(q)}} < \frac{z_2^{(\nu)}}{z_1^{(\nu)}} < \frac{z_2^{(\ell)}}{z_1^{(\ell)}} \wedge 1 < \frac{z_0^{(q)}}{z_1^{(q)}} < \frac{z_0^{(\nu)}}{z_1^{(\nu)}} < \frac{z_0^{(\ell)}}{z_1^{(\ell)}} \Bigr)
Proof:
\[\begin{aligned}
2(r - 1)^3 - 3(r - 1) - \gamma = 0 &\iff 2r^3 - 6r^2 + 3r + (1 - \gamma) = 0 \implies r(2z + 3) = 6z + \gamma - 1 && [\text{T.FR.5.1}, \text{AL}] \\
z(2z + 3)^2 - (6z + \gamma - 1)^2 &= 4z^3 - 24z^2 + (21 - 12\gamma)z - (\gamma - 1)^2 = 0 && [\text{D.HD.8.1}, \text{AL}] \\
3\delta_q = \delta_\ell \wedge \frac{2}{9} < \frac{3}{8} < \frac{2}{3} &\implies r_0(\delta_\ell) = 1 + \sqrt{2}\cos\delta_\ell = 1 + \gamma_q \wedge \gamma_\ell < \gamma_\nu < \gamma_q < \sqrt{2} && [\text{T.FR.5.3}, \text{AN}] \\
\forall \theta \in \Bigl(0, \frac{\pi}{12}\Bigr) : r_1'(\theta) < 0 \wedge r_2'(\theta) > 0 \wedge \frac{d}{d\theta}\ln\frac{r_0(\theta)}{r_1(\theta)} = \sqrt{2}\Bigl(\frac{\sin(\frac{\pi}{3}-\theta)}{r_1(\theta)} - \frac{\sin\theta}{r_0(\theta)}\Bigr) > 0 &\implies \frac{z_2^{(q)}}{z_1^{(q)}} < \frac{z_2^{(\nu)}}{z_1^{(\nu)}} < \frac{z_2^{(\ell)}}{z_1^{(\ell)}} \wedge \frac{z_0^{(q)}}{z_1^{(q)}} < \frac{z_0^{(\nu)}}{z_1^{(\nu)}} < \frac{z_0^{(\ell)}}{z_1^{(\ell)}} && [\text{T.FR.5.3}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.8.4 [\Delta_g,\mathcal{R}_s]
Stmt: \Bigl( \Delta_1 > \Delta_2 > \Delta_3 > 0 \wedge \frac{\Delta_2}{m_{\mathrm{up}}^2(2)} = \frac{\sqrt{2}}{2} \wedge \frac{m_{\mathrm{down}}^2(2)}{m_{\mathrm{up}}^2(2)} = \frac{2 + \sqrt{2}}{2} < 2 = \frac{m_{\mathrm{down}}^2(1)}{m_{\mathrm{up}}^2(1)} < \frac{2 - \sqrt{3}}{2 - 2\mathsf{c}} = \frac{m_{\mathrm{down}}^2(3)}{m_{\mathrm{up}}^2(3)} \Bigr) \wedge \Bigl( \neg\exists \lambda \in \mathbb{R} : \forall i \in \{0,1,2\} : z_i^{(\mathrm{ch})} = \lambda\, G\bigl(c(i)\bigr) \Bigr) \wedge \Bigl( \bigl(\mathcal{R}_s\bigr)_{s=1}^{6} = \Bigl(\frac{1}{72}, \frac{1}{36}, \frac{2 - \sqrt{2}}{576}, \frac{1}{576}, \frac{2 - 2\mathsf{c}}{3600}, \frac{2 - \sqrt{3}}{3600}\Bigr) \wedge \mathcal{R}_5 < \mathcal{R}_6 < \mathcal{R}_3 < \mathcal{R}_4 < \mathcal{R}_1 < \mathcal{R}_2 \wedge \frac{\mathcal{R}_2}{\mathcal{R}_5} = \frac{50}{1 - \mathsf{c}} = 25 \cdot \frac{4}{2 - 2\mathsf{c}} \Bigr)
Proof:
\[\begin{aligned}
\sqrt{2} + \sqrt{3} - 1 > 2\mathsf{c} \iff 7 + 4\sqrt{6} > 4\sqrt{2} + 4\sqrt{3} + \sqrt{5} \iff 15 + 6\sqrt{6} > 2\sqrt{10} + 2\sqrt{15} \iff 341 + 140\sqrt{6} > 0 &\implies \Delta_1 > \Delta_2 > \Delta_3 > 0 && [\text{T.HD.6.2}, \text{AL}] \\
\frac{\sqrt{2} - 1}{2 - \sqrt{2}} = \frac{\sqrt{2}}{2} \wedge 2 < \frac{2 - \sqrt{3}}{2 - 2\mathsf{c}} \iff 11 + 2\sqrt{5} > 16\mathsf{c} \iff 12\sqrt{5} > 19 \iff 720 > 361 &\implies \frac{2 + \sqrt{2}}{2} < 2 < \frac{2 - \sqrt{3}}{2 - 2\mathsf{c}} && [\text{T.HD.6.2}, \text{AL}] \\
z_i^{(\mathrm{ch})} = 1 + 2\sqrt{2}\cos\varphi_i + 2\cos^2\varphi_i \wedge G\bigl(c(i)\bigr) = A_0 - B_0\cos\varphi_i \wedge \bigl|\{\cos\varphi_i\}\bigr| = 3 &\implies \neg\exists \lambda : \forall i : z_i^{(\mathrm{ch})} = \lambda\, G\bigl(c(i)\bigr) && [\text{D.HD.4.2}, \text{AL}] \\
4 E(s)^2 = (144, 144, 576, 576, 3600, 3600) &\implies \mathcal{R}_5 < \mathcal{R}_6 < \mathcal{R}_3 < \mathcal{R}_4 < \mathcal{R}_1 < \mathcal{R}_2 \wedge \frac{\mathcal{R}_2}{\mathcal{R}_5} = \frac{100}{2 - 2\mathsf{c}} = 25 \cdot \frac{4}{2 - 2\mathsf{c}} && [\text{D.HD.8.1}, \text{T.HD.6.2}] \quad \blacksquare
\end{aligned}\]

T.HD.8.5 [\ln 1280,\ln 960,Q_\beta]
Stmt: \Bigl( \forall t \in \mathbb{Q}_{\ge 0} : \frac{\ln 1280}{\ln 960 + t\ln 2} \notin \mathbb{Q} \wedge \forall t \in \mathbb{R}_{\ge 0} : \frac{\ln 1280}{\ln 960 + t\ln 2} \neq \frac{4}{3} \Bigr) \wedge \Bigl( \forall t \in \mathbb{R}_{\ge 0} : 0 < \frac{\ln 1280}{\ln 960 + t\ln 2} \le \frac{\ln 1280}{\ln 960} \in \Bigl(\frac{26}{25}, \frac{21}{20}\Bigr) \wedge \Bigl( \frac{\ln 1280}{\ln 960 + t\ln 2} = 1 \iff t = 2 - \log_2 3 \notin \mathbb{Q} \Bigr) \Bigr) \wedge \Bigl( \frac{\ln(4/3)}{\ln 960} \in \Bigl(\frac{1}{24}, \frac{1}{23}\Bigr) \wedge -\frac{\ln 3}{\ln 1280} \in \Bigl(-\frac{2}{13}, -\frac{3}{20}\Bigr) \wedge -\frac{\ln 3}{\ln 960} \in \Bigl(-\frac{4}{25}, -\frac{3}{19}\Bigr) \Bigr) \wedge \Bigl( \frac{m_i^{(\ell)}}{m_{\mathrm{hid}}(s)} = \frac{\sigma_\ell z_i^{(\ell)}}{2 E(s)} \wedge \frac{m_j^{(\nu)}}{m_i^{(\ell)}} = \frac{\sigma_\nu z_j^{(\nu)}}{\sigma_\ell z_i^{(\ell)}} \wedge \frac{m_{\mathrm{pole}}(s)}{m_i^{(\ell)}} = \frac{2 E(s)\sqrt{\rho_{\mathrm{B}} \mathcal{R}_s}}{\sigma_\ell z_i^{(\ell)}} \Bigr)
Proof:
\[\begin{aligned}
1280 = 2^8 \cdot 5 \wedge 960 = 2^6 \cdot 3 \cdot 5 \wedge q(8\ln 2 + \ln 5) = p\bigl((6 + t)\ln 2 + \ln 3 + \ln 5\bigr) &\implies p = 0 \implies q = 0 \implies \frac{\ln 1280}{\ln 960 + t\ln 2} \notin \mathbb{Q} && [\text{NT}, \text{AN}] \\
3\ln 1280 = 4(\ln 960 + t\ln 2) \iff t = -\frac{\ln 405}{\ln 16} < 0 &\implies \forall t \ge 0 : \frac{\ln 1280}{\ln 960 + t\ln 2} \neq \frac{4}{3} && [\text{AL}, \text{AN}] \\
2^{44} > 3^{26}\cdot 5 \wedge 2^{34} < 3^{21}\cdot 5 \wedge 2^{42} > 3^{25}\cdot 5 \wedge 2^{40} < 3^{24}\cdot 5 &\implies \frac{\ln 1280}{\ln 960} \in \Bigl(\frac{26}{25}, \frac{21}{20}\Bigr) \wedge \frac{\ln(4/3)}{\ln 960} \in \Bigl(\frac{1}{24}, \frac{1}{23}\Bigr) && [\text{T.BT.1.1}, \text{AN}] \\
3^{13} < 2^{16}\cdot 5^2 \wedge 3^{20} > 2^{24}\cdot 5^3 \wedge 3^{21} < 2^{24}\cdot 5^4 \wedge 3^{16} > 2^{18}\cdot 5^3 &\implies -\frac{\ln 3}{\ln 1280} \in \Bigl(-\frac{2}{13}, -\frac{3}{20}\Bigr) \wedge -\frac{\ln 3}{\ln 960} \in \Bigl(-\frac{4}{25}, -\frac{3}{19}\Bigr) && [\text{T.BT.1.1}, \text{AN}] \\
\frac{\mu_\ell z_i^{(\ell)}}{2 E(s)\ln 2 / \mathfrak{h}} = \frac{\sigma_\ell z_i^{(\ell)}}{2 E(s)} \wedge \frac{m_{\mathrm{pole}}(s)}{m_{\mathrm{hid}}(s)} = \sqrt{\rho_{\mathrm{B}}\mathcal{R}_s} &\implies \frac{m_{\mathrm{pole}}(s)}{m_i^{(\ell)}} = \frac{2 E(s)\sqrt{\rho_{\mathrm{B}}\mathcal{R}_s}}{\sigma_\ell z_i^{(\ell)}} && [\text{D.HD.8.1}, \text{T.HD.7.3}] \quad \blacksquare
\end{aligned}\]
D.HD.9.1 [G_E,e_{\mathrm{run}},D_p,w_{\mathrm{mat}},P_{\mathrm{mat}},H_Q,\Delta_g^{\mathrm{crit}},\mathcal{R}_{\mathrm{mat}},\varepsilon_\ast,P_{\mathsf{g}}]
Type: G_E, e_{\mathrm{run}}, \varepsilon_{\mathrm{eff}}, \Delta_g^{\mathrm{crit}}, \mathcal{R}_{\mathrm{mat}}, \varepsilon_\ast \in \mathbb{R} \wedge D_p, w_{\mathrm{mat}} : (0, 1] \to \mathbb{R}_{>0} \wedge P_{\mathrm{mat}} : \{2,4,6\} \to [0, 1] \wedge H_Q : \{-3,\dots,3\} \to \mathbb{R}_{\ge 0} \wedge P_{\mathsf{g}} : [1, \infty) \to \mathbb{R}_{\ge 0}
Sema: G_E := (\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} = 2\pi E_{\mathrm{int}}^2 \ln 2 \wedge \varepsilon_{\mathrm{eff}}(r, E, \mathcal{N}) := \mathcal{N}\, f_{\mathrm{EM}}\Bigl(\frac{r}{\Delta x_{\mathrm{B}}}\Bigr)\, \mathsf{g}(G_E)\,\varepsilon_{\mathrm{EM}} \wedge e_{\mathrm{run}} := e_0\sqrt{\mathcal{N}\, f_{\mathrm{EM}}\Bigl(\frac{r}{\Delta x_{\mathrm{B}}}\Bigr)\, \mathsf{g}(G_E)} \wedge D_p := 3 - 3p + p^2 = 1 + u + u^2 \wedge w_{\mathrm{mat}} := \frac{1}{D_p} \wedge P_{\mathrm{mat}}(2j) := \frac{\binom{3}{j} p^{j-1}(1-p)^{3-j}}{D_p} \wedge P_{\mathrm{fib}}(q_1, q_2, q_3 | Q) := \frac{\prod_{i=1}^{3} m_{q_i}}{W_3(Q)} \wedge H_Q(Q) := -\sum_{\sum q_i = Q} P_{\mathrm{fib}}\ln P_{\mathrm{fib}} \wedge \Delta_g^{\mathrm{crit}} := s(2 M_0 + s) \wedge \mathcal{R}_{\mathrm{mat}} := \frac{\rho_{\mathrm{B}} D_S D_p^2}{4 E^2} \wedge \varepsilon_\ast(w) := \frac{2 - \log_2 3}{3 w} \wedge P_{\mathsf{g}}(x) := \Bigl(1 - \frac{1}{x}\Bigr)\mathsf{g}(\beta x^2)

T.HD.9.1 [e_{\mathrm{run}},E_{\mathrm{EM}}^{\mathrm{path}},\varepsilon^{\mathrm{crit}}]
Stmt: \Bigl( c_{\mathrm{ext}} := \frac{1}{2} \wedge \int_{\Delta x_{\mathrm{B}}}^{\infty} \tfrac{1}{2}\Bigl(\frac{e q}{4\pi r^2}\Bigr)^2 4\pi r^2\, dr = \tfrac{1}{2}(eq)\frac{eq}{4\pi \Delta x_{\mathrm{B}}} = \frac{1}{2}\varepsilon_{\mathrm{EM}} q^2 m_{\mathrm{hid}} \Bigr) \wedge \Bigl( e_{\mathrm{run}}(\Delta x_{\mathrm{B}}, E, \mathcal{N}) = 0 \wedge \frac{\partial}{\partial E_{\mathrm{int}}} f_{\mathrm{EM}}\Bigl(\frac{r E_{\mathrm{int}}\ln 2}{\mathfrak{h}}\Bigr) > 0 \Bigr) \wedge \Bigl( E_{\mathrm{EM}}^{\mathrm{path}}(Q) := \frac{1}{2}\mathcal{N} w \mathsf{g}(G_E)\,\varepsilon_{\mathrm{EM}} Q^2 \frac{E_{\mathrm{int}}^{\mathrm{cryst}}\ln 2}{\mathfrak{h}} \wedge E_{\mathrm{int}}^{\mathrm{cryst}} = 6 \implies \Delta m_w\,\mathfrak{h} := (6 w\ln 2 + \ln 20) - (6 w\ln 2 + \ln 15 + 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2) = \ln\frac{4}{3} - 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 \Bigr) \wedge \Bigl( \varepsilon^{\mathrm{crit}}(\mathcal{N}, w, \mathsf{g}) := \frac{2 - \log_2 3}{3\mathcal{N} w\mathsf{g}} \implies \bigl( \mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}} \le \frac{1}{8} \implies \Delta m_w > 0 \bigr) \wedge \bigl( \Delta m_w > 0 \implies 1 < \frac{m_n}{m_p} < \frac{\ln 20}{\ln 15} \in \Bigl(\frac{11}{10}, \frac{10}{9}\Bigr) \bigr) \wedge \forall w \in (0, 1], \forall \varepsilon_{\mathrm{EM}} \ge 0 : \frac{6 w\ln 2 + \ln 20}{6 w\ln 2 + \ln 15 + 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2} \neq \frac{4}{3} \Bigr)
Proof:
\[\begin{aligned}
\int_{\Delta x_{\mathrm{B}}}^{\infty} \frac{e^2 q^2}{8\pi r^2}\, dr = \frac{e^2 q^2}{8\pi \Delta x_{\mathrm{B}}} &= \frac{1}{2}\varepsilon_{\mathrm{EM}} q^2 m_{\mathrm{hid}} \wedge f_{\mathrm{EM}}(1) = 0 \wedge \frac{\partial}{\partial E_{\mathrm{int}}}\Bigl(1 - \frac{\mathfrak{h}}{r E_{\mathrm{int}}\ln 2}\Bigr) = \frac{\mathfrak{h}}{r E_{\mathrm{int}}^2\ln 2} > 0 && [\text{D.HD.5.1}, \text{D.HD.9.1}, \text{AN}] \\
(6 w\ln 2 + \ln 20) - (6 w\ln 2 + \ln 15 + 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2) &= \ln\frac{4}{3} - 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 \wedge 2^{13} > 3^8 \implies \frac{2 - \log_2 3}{3} > \frac{1}{8} && [\text{T.HD.6.3}, \text{AL}] \\
20^{10} > 15^{11} \wedge 20^9 < 15^{10} &\implies \frac{\ln 20}{\ln 15} \in \Bigl(\frac{11}{10}, \frac{10}{9}\Bigr) \wedge \bigl( \Delta m_w > 0 \implies 1 < \frac{m_n}{m_p} < \frac{\ln 20}{\ln 15} \bigr) && [\text{T.BT.1.1}, \text{AN}] \\
\frac{m_n}{m_p} = \frac{4}{3} \iff \varepsilon_{\mathrm{EM}} = \frac{(6 - 6w)\ln 2 - \ln 405}{12\mathcal{N} w\mathsf{g}\ln 2} &\wedge 6(1 - w)\ln 2 < 6\ln 2 = \ln 64 < \ln 405 \implies \varepsilon_{\mathrm{EM}} < 0 && [\text{T.BT.1.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.9.2 [D_p,w_{\mathrm{mat}},P_{\mathrm{mat}}]
Stmt: \Bigl( \forall p \in (0, 1] : \sum_{j=1}^{3} P_{\mathrm{mat}}(2j) = 1 \wedge \langle E \rangle_{\mathrm{mat}} = \frac{6}{D_p} = 6 w_{\mathrm{mat}} \in (2, 6] \wedge \frac{1}{3} < w_{\mathrm{mat}} \le 1 \wedge w_{\mathrm{mat}}(1) = 1 \Bigr) \wedge \Bigl( \operatorname{Var}_{\mathrm{mat}}(E) = \frac{12 p(1 - p)(3 - 2p)}{D_p^2} \wedge \frac{\operatorname{Var}_{\mathrm{mat}}(E)}{\langle E \rangle_{\mathrm{mat}}^2} = \frac{p(1 - p)(3 - 2p)}{3} \le \frac{10 + 7\sqrt{7}}{162} < \frac{1}{5} \Bigr) \wedge \Bigl( \langle E \rangle_{\mathrm{mat}} \langle E^{-1} \rangle_{\mathrm{mat}} = \frac{18 - 27p + 11p^2}{2 D_p^2} \in \Bigl[1, \frac{6}{5}\Bigr) \wedge \Bigl(\langle E \rangle_{\mathrm{mat}}\langle E^{-1} \rangle_{\mathrm{mat}} = 1 \iff p = 1\Bigr) \Bigr)
Proof:
\[\begin{aligned}
1 - (1 - p)^3 = p(3 - 3p + p^2) = p D_p &\implies \sum_{j=1}^{3} P_{\mathrm{mat}}(2j) = \frac{3(1-p)^2 + 3p(1-p) + p^2}{D_p} = 1 && [\text{D.HD.9.1}, \text{AL}] \\
\langle E \rangle_{\mathrm{mat}} = \frac{6(1-p)^2 + 12p(1-p) + 6p^2}{D_p} = \frac{6}{D_p} &\wedge D_p' = 2p - 3 < 0 \implies D_p \in [1, 3) \implies w_{\mathrm{mat}} \in \Bigl(\frac{1}{3}, 1\Bigr] && [\text{D.HD.9.1}, \text{AN}] \\
\langle E^2 \rangle_{\mathrm{mat}} = \frac{12(1 + 2p)}{D_p} &\implies \operatorname{Var}_{\mathrm{mat}}(E) = \frac{12(1 + 2p)D_p - 36}{D_p^2} = \frac{12p(1 - p)(3 - 2p)}{D_p^2} && [\text{D.HD.9.1}, \text{AL}] \\
\frac{d}{dp}\bigl(p(1-p)(3-2p)\bigr) = 6p^2 - 10p + 3 = 0 \text{ at } p_\star = \frac{5 - \sqrt{7}}{6} &\implies \frac{\operatorname{Var}_{\mathrm{mat}}(E)}{\langle E \rangle_{\mathrm{mat}}^2} \le \frac{10 + 7\sqrt{7}}{162} < \frac{1}{5}\ (175 < 256) && [\text{AN}, \text{AL}] \\
\langle E^{-1} \rangle_{\mathrm{mat}} = \frac{18(1-p)^2 + 9p(1-p) + 2p^2}{12 D_p} = \frac{18 - 27p + 11p^2}{12 D_p} &\implies \langle E \rangle_{\mathrm{mat}}\langle E^{-1} \rangle_{\mathrm{mat}} = \frac{18 - 27p + 11p^2}{2 D_p^2} \in \Bigl[1, \frac{6}{5}\Bigr) && [\text{PR}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.HD.9.3 [H_Q,P_{\mathrm{fib}},G(c(i))]
Stmt: \Bigl( \forall Q \in \{-3,\dots,3\} : \ln W_3(Q) = H_Q(Q) + \sum_{\sum q_i = Q} P_{\mathrm{fib}}\ln\prod_{i=1}^{3} m_{q_i} \Bigr) \wedge \Bigl( H_Q(0) = \ln 5 + \frac{1}{5}\ln 2 \wedge H_Q(\pm 1) = \ln 3 + \ln 5 - \frac{8}{5}\ln 2 \wedge \ln\frac{4}{3} = \Bigl(\frac{9}{5}\ln 2 - \ln 3\Bigr) + \frac{1}{5}\ln 2 \wedge \frac{9}{5}\ln 2 - \ln 3 > 0 \wedge \max P_{\mathrm{fib}}(\cdot | 0) = \frac{2}{5} < \frac{1}{2} \wedge \max P_{\mathrm{fib}}(\cdot | \pm 1) = \frac{4}{15} < \frac{1}{3} \Bigr) \wedge \Bigl( \delta_\nu = \frac{1}{8} \wedge g, g' > 0 \wedge G_i^{(\nu)} := A_0 - B_0\cos\Bigl(\frac{1}{8} - \frac{2\pi i}{3}\Bigr) \implies G_2^{(\nu)} > G_1^{(\nu)} > A_0 > G_0^{(\nu)} > 0 \Bigr)
Proof:
\[\begin{aligned}
-\sum P_{\mathrm{fib}}\ln\frac{\prod m_{q_i}}{W_3(Q)} + \sum P_{\mathrm{fib}}\ln\prod m_{q_i} &= \ln W_3(Q) && [\text{D.HD.9.1}, \text{AL}] \\
P_{\mathrm{fib}}(\cdot | 0) = \Bigl(\frac{2}{5}, \frac{1}{10}\ (\times 6)\Bigr) \wedge P_{\mathrm{fib}}(\cdot | \pm 1) = \Bigl(\frac{4}{15}\ (\times 3), \frac{1}{15}\ (\times 3)\Bigr) &\implies H_Q(0) = \ln 5 + \frac{1}{5}\ln 2 \wedge H_Q(\pm 1) = \ln 3 + \ln 5 - \frac{8}{5}\ln 2 && [\text{D.HD.9.1}, \text{T.HD.0.2}] \\
2^9 = 512 > 243 = 3^5 &\implies H_Q(0) - H_Q(+1) = \frac{9}{5}\ln 2 - \ln 3 > 0 \wedge \ln\frac{4}{3} = \Bigl(\frac{9}{5}\ln 2 - \ln 3\Bigr) + \frac{1}{5}\ln 2 && [\text{T.BT.1.1}, \text{AN}] \\
\cos\frac{1}{4} > 1 - \frac{1}{32} = \frac{31}{32} > \frac{1}{2} \implies \cos\frac{1}{8} > \sqrt{3}\sin\frac{1}{8} > 0 &\implies G_2^{(\nu)} > G_1^{(\nu)} > A_0 > G_0^{(\nu)} \ge A_0 - B_0 > 0 && [\text{T.HD.4.2}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.9.4 [\Delta_g^{\mathrm{crit}},\mathcal{R}_{\mathrm{mat}},G^{\mathrm{eff}}]
Stmt: \Bigl( M_0 > 0 \wedge s := m_\ell + m_{\bar\nu} > 0 \wedge Q_\beta^{\mathrm{pole}} := \sqrt{M_0^2 + \Delta_g} - M_0 - s \implies \bigl( Q_\beta^{\mathrm{pole}} \gtreqless 0 \iff \Delta_g \gtreqless \Delta_g^{\mathrm{crit}} = s(2 M_0 + s) \bigr) \wedge \Delta_g^{\mathrm{crit}}(m_\ell + m_{\bar\nu}) - \Delta_g^{\mathrm{crit}}(m_\ell) = 2 M_0 m_{\bar\nu} + 2 m_\ell m_{\bar\nu} + m_{\bar\nu}^2 > 0 \Bigr) \wedge \Bigl( \mathcal{R} := \frac{\rho_{\mathrm{B}} D_S}{4 E^2} = \frac{\pi\ln 2}{2}\frac{\rho_{\mathrm{B}} D_S}{G_E} = \frac{\hat{\mu}'^2 D_S r^2}{4}\bigl(1 - f_{\mathrm{EM}}(k)\bigr)^2 = \frac{\hat{\mu}'^2 D_S r^2}{4}\Bigl(1 - \frac{e_{\mathrm{run}}^2}{e_0^2 \mathcal{N}\mathsf{g}(G_E)}\Bigr)^2 \Bigr) \wedge \Bigl( 1 \le \frac{\mathcal{R}_{\mathrm{mat}}}{\mathcal{R}} = D_p^2 < 9 \wedge G^{\mathrm{eff}} := \frac{G_E}{D_p^2} \wedge \bigl( E = 6 \implies G^{\mathrm{eff}} \in (8\pi\ln 2, 72\pi\ln 2] \bigr) \Bigr)
Proof:
\[\begin{aligned}
m(\Sigma_{\bar{\nu}}) = m(\Sigma_{\nu}) &\implies s := m_\ell + m_{\bar{\nu}} = m_\ell + m_{\nu} && [\text{T.HD.0.3}] \\
\sqrt{M_0^2 + \Delta_g} \gtreqless M_0 + s &\iff M_0^2 + \Delta_g \gtreqless M_0^2 + 2 M_0 s + s^2 \iff \Delta_g \gtreqless s(2 M_0 + s) && [\text{D.HD.9.1}, \text{AL}] \\
G_E = 2\pi E^2\ln 2 \wedge 1 - f_{\mathrm{EM}}(k) = \frac{\mathfrak{h}}{r E\ln 2} = 1 - \frac{e_{\mathrm{run}}^2}{e_0^2 \mathcal{N}\mathsf{g}(G_E)} &\implies \mathcal{R} = \frac{\pi\ln 2}{2}\frac{\rho_{\mathrm{B}} D_S}{G_E} = \frac{\hat{\mu}'^2 D_S r^2}{4}\Bigl(1 - \frac{e_{\mathrm{run}}^2}{e_0^2 \mathcal{N}\mathsf{g}(G_E)}\Bigr)^2 && [\text{D.HD.7.1}, \text{D.HD.9.1}, \text{AL}] \\
D_p \in [1, 3) &\implies D_p^2 \in [1, 9) \wedge \bigl( G_E = 72\pi\ln 2 \implies G^{\mathrm{eff}} \in (8\pi\ln 2, 72\pi\ln 2] \bigr) && [\text{T.HD.2.2}, \text{T.HD.9.2}] \quad \blacksquare
\end{aligned}\]

T.HD.9.5 [\varepsilon_\ast,P_{\mathsf{g}}]
Stmt: \Bigl( \mathcal{N}\mathsf{g}\varepsilon_{\mathrm{EM}} \le \frac{1}{8} \implies \Delta m_{w_{\mathrm{mat}}} > 0 \Bigr) \wedge \Bigl( \mathcal{N}\mathsf{g}\varepsilon_{\mathrm{EM}} \ge \frac{5}{12} \implies \Delta m_{w_{\mathrm{mat}}} < 0 \Bigr) \wedge \Bigl( \Delta m_{w_{\mathrm{mat}}} > 0 \implies 1 < \frac{m_n}{m_p} < \frac{\ln 80}{\ln 60} \in \Bigl(\frac{16}{15}, \frac{15}{14}\Bigr) \wedge \frac{Q_\beta}{m_n} < -\frac{\ln 3}{\ln 80} \in \Bigl(-\frac{1}{3}, -\frac{1}{4}\Bigr) \Bigr) \wedge \Bigl( \frac{1}{8} < \varepsilon_\ast(w_{\mathrm{mat}}) < \frac{5}{12} \wedge Q_\beta^{\mathrm{inv}}(E) = -Q_\beta^{\mathrm{fwd}}(E) \Bigr) \wedge \Bigl( \mathsf{g}(G) = \frac{1}{1 + G} \wedge h(x) := 2\beta x^3 - 3\beta x^2 - 1 \implies \exists! x_\ast(\beta) > 1 : h(x_\ast) = 0 \wedge P_{\max}(\beta) := P_{\mathsf{g}}(x_\ast) = 1 - \frac{3}{2 x_\ast} \wedge \Bigl( \beta \gtreqless \frac{1}{4} \iff x_\ast \lesseqgtr 2 \iff P_{\max}(\beta) \lesseqgtr \frac{1}{4} \Bigr) \wedge \bigl( P_{\mathsf{g}}(x) = c_0 \iff c_0 \beta x^3 + (c_0 - 1) x + 1 = 0 \bigr) \Bigr)
Proof:
\[\begin{aligned}
w_{\mathrm{mat}} \in \Bigl(\frac{1}{3}, 1\Bigr] \wedge 2^{13} > 3^8 \wedge 3^{12} > 2^{19} &\implies \frac{1}{8} < \frac{2 - \log_2 3}{3} \le \varepsilon_\ast(w_{\mathrm{mat}}) < 2 - \log_2 3 < \frac{5}{12} && [\text{T.HD.9.2}, \text{T.BT.1.1}, \text{AN}] \\
2^{28} > 3^{16}\cdot 5 \wedge 2^{26} < 3^{15}\cdot 5 \wedge 3^4 = 81 > 80 > 27 = 3^3 &\implies \frac{\ln 80}{\ln 60} \in \Bigl(\frac{16}{15}, \frac{15}{14}\Bigr) \wedge -\frac{\ln 3}{\ln 80} \in \Bigl(-\frac{1}{3}, -\frac{1}{4}\Bigr) && [\text{T.BT.1.1}, \text{AN}] \\
P_{\mathsf{g}}'(x) = \frac{-h(x)}{x^2(1 + \beta x^2)^2} \wedge h'(x) = 6\beta x(x - 1) \ge 0 \wedge h(1) = -\beta - 1 < 0 &\implies \exists! x_\ast > 1 : h(x_\ast) = 0 && [\text{D.HD.9.1}, \text{AN}] \\
2\beta x_\ast^3 - 3\beta x_\ast^2 = 1 \implies 1 + \beta x_\ast^2 = \frac{2(x_\ast - 1)}{2 x_\ast - 3} &\implies P_{\mathsf{g}}(x_\ast) = \frac{x_\ast - 1}{x_\ast(1 + \beta x_\ast^2)} = 1 - \frac{3}{2 x_\ast} && [\text{D.HD.9.1}, \text{AL}] \\
h(2) = 4\beta - 1 \wedge h\ \text{increasing on}\ [1, \infty) &\implies \Bigl( \beta \gtreqless \frac{1}{4} \iff x_\ast \lesseqgtr 2 \iff P_{\max}(\beta) \lesseqgtr \frac{1}{4} \Bigr) && [\text{AL}, \text{AN}] \quad \blacksquare
\end{aligned}\]
```[cite: 14]

`Part4_Baryomesonic_era_chop2.md` truncated inside `BM.101`'s `Req.` line, so `BM.102`–`BM.152` (the remainder of Tier `BM.20` and Tiers `BM.21`–`BM.24`) remain[cite: 14]. Upload the next slice starting from `BM.102` whenever ready.
D.HD.10.1 [G_{\mathrm{corr}},w_{\mathrm{mat}}^{\mathrm{fam}}]
Type: a, G_{\mathrm{corr}}, p_i, u_i, R_u, S_p, w_{\mathrm{mat}}^{\mathrm{fam}} \in \mathbb{R}
Sema: a := \tfrac{1}{2}\mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 \wedge G_{\mathrm{corr}} := G_E(1 + a\mathsf{g}) \wedge \forall i \in \{1,2,3\} : \bigl( p_i := 1 - 4\varepsilon_i \wedge u_i := 4\varepsilon_i \bigr) \wedge R_u := \prod_{i=1}^{3} u_i \wedge S_p := \sum_{i=1}^{3} p_i \wedge w_{\mathrm{mat}}^{\mathrm{fam}} := \frac{S_p}{3(1 - R_u)}

T.HD.10.1 [\rho_{\mathrm{B}},J_Q^\nu,W_3]
Stmt: \Bigl( [\mathfrak{h}] = -\tfrac{1}{2} \wedge [\rho_{\mathrm{B}}] = 0 \wedge [\mathfrak{h}] \neq [\rho_{\mathrm{B}}] \wedge \bigl( [E_r^2 V] = +\tfrac{1}{2} \wedge \partial_\mu F^{\mu\nu} = e J_Q^\nu \wedge [e] = 0 \implies [F^{\mu\nu}] = +1 \wedge [J_Q^\nu] = +\tfrac{3}{2} \wedge [J_Q^\nu A] = +\tfrac{1}{2} \bigr) \Bigr) \wedge \Bigl( (2 + z + z^{-1})^3 = \frac{(z + 1)^6}{z^3} \wedge \forall Q \in \{-3,\dots,3\} : W_3(Q) = \binom{6}{Q + 3} \wedge \sum_{Q=-3}^{3} W_3(Q) = 2^6 = 64 \Bigr)
Proof:
\[\begin{aligned}
[E_r^2] = [E] - [V] = \tfrac{1}{2} - (-\tfrac{3}{2}) = +2 \implies [F^{\mu\nu}] = +1 &\implies [J_Q^\nu] = [\partial_\mu] + [F^{\mu\nu}] = \tfrac{1}{2} + 1 = +\tfrac{3}{2} \wedge [J_Q^\nu A] = \tfrac{3}{2} - 1 = +\tfrac{1}{2} && [\text{T.BO.0.10}, \text{D.HD.7.1}, \text{AL}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \neq 0 = [\rho_{\mathrm{B}}] &\wedge (2 + z + z^{-1})^3 = \bigl(z^{-1}(z + 1)^2\bigr)^3 = \frac{(z + 1)^6}{z^3} && [\text{T.HD.7.3}, \text{AL}] \\
\bigl[z^Q\bigr]\frac{(z + 1)^6}{z^3} = \bigl[z^{Q+3}\bigr](z + 1)^6 = \binom{6}{Q + 3} &\implies \sum_{Q=-3}^{3} W_3(Q) = \sum_{k=0}^{6}\binom{6}{k} = 2^6 = 64 && [\text{D.HD.0.1}, \text{CM}] \quad \blacksquare
\end{aligned}\]

T.HD.10.2 [\mathsf{g}_{\mathrm{fp}},a G_E]
Stmt: \Bigl( a G_E = \pi \mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 E_{\mathrm{int}}^2 \ln 2 \wedge (Q = 0 \implies a G_E = 0 \neq 1) \wedge \bigl( Q = \pm 1 \wedge E_{\mathrm{int}} = 6 \implies (a G_E = 1 \iff \varepsilon_{\mathrm{EM}} = \frac{1}{36\pi \mathcal{N} w \ln 2}) \bigr) \Bigr) \wedge \Bigl( \mathsf{g}_{\mathrm{fp}} = 1 + G_E(1 + a \mathsf{g}_{\mathrm{fp}}) \wedge a G_E < 1 \iff \mathsf{g}_{\mathrm{fp}} = \frac{1 + G_E}{1 - a G_E} > 1 + G_E \Bigr) \wedge \Bigl( \mathsf{g}_{\mathrm{fp}} > 0 \wedge \mathsf{g}_{\mathrm{fp}} = \bigl(1 + G_E(1 + a\mathsf{g}_{\mathrm{fp}})\bigr)^{-1} \iff a G_E \mathsf{g}_{\mathrm{fp}}^2 + (1 + G_E)\mathsf{g}_{\mathrm{fp}} - 1 = 0 \iff \mathsf{g}_{\mathrm{fp}} = \frac{\sqrt{(1 + G_E)^2 + 4 a G_E} - (1 + G_E)}{2 a G_E} \wedge \lim_{a \to 0^+} \mathsf{g}_{\mathrm{fp}} = \frac{1}{1 + G_E} \Bigr)
Proof:
\[\begin{aligned}
a G_E = \tfrac{1}{2}\mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 \cdot 2\pi E_{\mathrm{int}}^2 \ln 2 &= \pi \mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 E_{\mathrm{int}}^2 \ln 2 && [\text{D.HD.9.1}, \text{D.HD.10.1}] \\
\mathsf{g}_{\mathrm{fp}} = 1 + G_E + a G_E \mathsf{g}_{\mathrm{fp}} &\iff \mathsf{g}_{\mathrm{fp}}(1 - a G_E) = 1 + G_E \iff \mathsf{g}_{\mathrm{fp}} = \frac{1 + G_E}{1 - a G_E} && [\text{D.HD.10.1}, \text{AL}] \\
\mathsf{g}_{\mathrm{fp}}\bigl(1 + G_E + a G_E \mathsf{g}_{\mathrm{fp}}\bigr) = 1 &\iff a G_E \mathsf{g}_{\mathrm{fp}}^2 + (1 + G_E)\mathsf{g}_{\mathrm{fp}} - 1 = 0 && [\text{AL}] \\
\mathsf{g}_{\mathrm{fp}} > 0 \implies \mathsf{g}_{\mathrm{fp}} = \frac{\sqrt{(1 + G_E)^2 + 4 a G_E} - (1 + G_E)}{2 a G_E} &= \frac{2}{\sqrt{(1 + G_E)^2 + 4 a G_E} + (1 + G_E)} \xrightarrow{a \to 0^+} \frac{1}{1 + G_E} && [\text{AL}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.10.3 [w_{\mathrm{mat}},w_{\mathrm{mat}}^{\mathrm{fam}},j]
Stmt: \Bigl( \forall \mu \in \mathcal{P}(\{1,2,3\}) : \bigl( a_i := \mu(i \in S) \wedge w_{\mathrm{mat}} := \tfrac{1}{3}\sum_{i=1}^{3} a_i \implies \tfrac{1}{3} \le w_{\mathrm{mat}} \le 1 \wedge \langle E \rangle_{\mathrm{mat}} = 6 w_{\mathrm{mat}} \in [2, 6] \bigr) \Bigr) \wedge \Bigl( \forall \varepsilon_1, \varepsilon_2, \varepsilon_3 \in [0, \tfrac{1}{4}) : 3(1 - R_u) - S_p = \sum_{i=1}^{3} u_i - 3\prod_{i=1}^{3} u_i \ge 0 \implies \tfrac{1}{3} < w_{\mathrm{mat}}^{\mathrm{fam}} \le 1 \wedge \bigl( w_{\mathrm{mat}}^{\mathrm{fam}} = 1 \iff p_1 = p_2 = p_3 = 1 \bigr) \wedge \bigl( p_1 = p_2 = p_3 = p \implies w_{\mathrm{mat}}^{\mathrm{fam}} = \frac{1}{D_p} \bigr) \Bigr) \wedge \Bigl( \Theta_{\mathrm{int}} = 2\kappa \wedge j = \frac{|\kappa|}{2} \implies (\kappa = 1 \implies j = \tfrac{1}{2}) \wedge (\kappa = 2 \implies j = 1) \Bigr)
Proof:
\[\begin{aligned}
\forall S \neq \emptyset, S \subseteq \{1,2,3\} : 1 \le |S| \le 3 &\implies 1 \le \sum_{i=1}^{3} a_i \le 3 \implies \tfrac{1}{3} \le w_{\mathrm{mat}} \le 1 \wedge 6 w_{\mathrm{mat}} \in [2, 6] && [\text{PR}] \\
3(1 - R_u) - S_p = 3 - 3\prod_{i=1}^{3} u_i - \sum_{i=1}^{3}(1 - u_i) &= \sum_{i=1}^{3} u_i - 3\prod_{i=1}^{3} u_i \ge 3\Bigl(\prod_{i=1}^{3} u_i\Bigr)^{1/3} - 3\prod_{i=1}^{3} u_i \ge 0 && [\text{D.HD.10.1}, \text{AN}] \\
p_1 = p_2 = p_3 = p \implies S_p = 3p \wedge 1 - R_u = 1 - (1 - p)^3 = p D_p &\implies w_{\mathrm{mat}}^{\mathrm{fam}} = \frac{3p}{3p D_p} = \frac{1}{D_p} && [\text{D.HD.9.1}, \text{D.HD.10.1}] \\
\Theta_{\mathrm{int}} = 2\kappa \wedge k = \frac{\Theta_{\mathrm{int}}}{2} = \kappa \wedge j = \frac{|k|}{2} &\implies (\kappa = 1 \implies j = \tfrac{1}{2}) \wedge (\kappa = 2 \implies j = 1) && [\text{T.FR.1.3}, \text{AL}] \quad \blacksquare
\end{aligned}\]
D.HD.11.1 [\mathrm{CP},\mu_{\mathrm{CP}},\mathcal{W}_{\mathrm{pair}},\mathcal{H}_2,\hat{P}_{12},\varepsilon]
Type: \mathrm{CP} : \mathfrak{C}(\mathcal{R}) \to \mathfrak{C}(\mathcal{R}) \wedge \mu_{\mathrm{CP}} : \mathcal{P}_\circ \to \mathbb{T} \wedge \mathcal{W}_{\mathrm{pair}} : [0, \tfrac{1}{4}) \to [0, \tfrac{1}{4}] \wedge \mathcal{H}_2, \mathcal{H}_{\mathrm{mes}} : \mathbf{Set} \wedge \hat{P}_{12} \in \mathrm{U}(\mathcal{H}_{\mathrm{mes}}) \wedge \varepsilon : \mathcal{P}_\circ \to \{\pm 1\}
Sema: \mathrm{CP} := C_{\mathrm{op}} \circ P_{\mathrm{op}} \wedge c^{\mathrm{CP}} := \mathrm{CP}(c) \wedge \mu_{\mathrm{CP}}(c) := e^{i\pi\Theta(c)} \wedge \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) := x_+ x_- = 4\varepsilon_q(1 - 4\varepsilon_q) \wedge \mathcal{H}_2(c_1, c_2) := \mathcal{H}_\omega(c_1) \otimes \Psi(c_1) \otimes \mathcal{H}_\omega(c_2) \otimes \Psi(c_2) \wedge \mathcal{H}_{\mathrm{mes}}(c) := \mathcal{H}_2(c, c^{\mathrm{CP}}) \wedge \hat{P}_{12} := \hat{\mu}_{\mathrm{CP}} \circ \hat{S}_{12} \wedge \hat{P}_{12}^{\mathrm{orient}} := \hat{S}_{12} \circ (\hat{\omega} \otimes \hat{\omega}) \wedge \varepsilon(c) := i^{\Theta(c)}

D.HD.11.2 [\mathfrak{u},\mathbb{M},\lambda^{(n)},W_n,\mathcal{T}_0,\Gamma_{\mathrm{res}}]
Type: \mathfrak{u} \in \mathbb{R}_{>0} \wedge \mathbb{M} : \mathbf{Set} \wedge \lambda^{(n)} : \mathcal{S}^n \to \mathbb{M} \wedge W_n : \mathbb{Z} \to \tau \wedge \mathcal{T}_0, \mathcal{T}, \Gamma_{\mathrm{res}} \in \mathbb{R}_{\ge 0}
Sema: \mathfrak{u} := 2\cos\frac{\pi}{10} \wedge \mathbb{M} := \mathbb{Q}(\sqrt{2}, \sqrt{3}, \mathfrak{u}) \wedge \lambda^{(n)}(\mathbf{s}) := \sum_{a=1}^{n} D_S(s_a) \wedge W_n(Q) := \bigl[z^Q\bigr](2 + z + z^{-1})^n \wedge \mathcal{T}_0(\mathcal{R}) := m_{\mathrm{hid}}(\mathcal{R}) = \frac{E_{\mathrm{int}}(\mathcal{R})\ln 2}{\mathfrak{h}} \wedge \mathcal{T}(\mathcal{R}; \mathcal{N}) := \frac{\mathcal{T}_0(\mathcal{R})}{\mathcal{N}} \wedge N_{\mathrm{ch}}(\mathcal{R}) := \bigl|\{ \mathcal{R}' \in [\mathcal{R}]_{n,\sigma,Q} : \lambda^{(n)}(\mathcal{R}') < \lambda^{(n)}(\mathcal{R}) \}\bigr| \wedge \Gamma_{\mathrm{res}}(\mathcal{R}) := \Gamma_{\mathrm{tr}}(\varepsilon_q)\, f_{\mathrm{EM}}(k)\, \mathcal{N}\, \mathsf{g}(G_E)\, N_{\mathrm{ch}}(\mathcal{R})\, \chi_{\{\mathcal{N} E \ge \mathcal{T}_0(\mathcal{R})\}}

T.HD.11.1 [\mathrm{CP},\mu_{\mathrm{CP}},\mathcal{W}_{\mathrm{pair}},W_2]
Stmt: \Bigl( \mathrm{CP}^2 = \mathrm{id} \wedge |\mu_{\mathrm{CP}}(c)| = 1 \wedge \bigl(\Theta(c) \in 2\mathbb{Z} \implies \mu_{\mathrm{CP}}(c) = 1\bigr) \wedge Q(c) + Q(c^{\mathrm{CP}}) = 0 \Bigr) \wedge \Bigl( \forall \varepsilon_q \in [0, \tfrac{1}{4}) : \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) = \tfrac{1}{4} - 16\bigl(\varepsilon_q - \tfrac{1}{8}\bigr)^2 \le \tfrac{1}{4} \wedge \bigl( \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) = \tfrac{1}{4} \iff \varepsilon_q = \tfrac{1}{8} \bigr) \wedge \mathcal{W}_{\mathrm{pair}}(0) = 0 \Bigr) \wedge \Bigl( g(2) = 1 \wedge g(1) = 0 \wedge \forall Q \in \{-2,\dots,2\} : W_2(Q) = \binom{4}{Q + 2} \wedge \sum_{q \in \{-1,0,+1\}} m_q m_{-q} = 6 = W_2(0) \Bigr)
Proof:
\[\begin{aligned}
C_{\mathrm{op}}^2 = P_{\mathrm{op}}^2 = \mathrm{id} \wedge [C_{\mathrm{op}}, P_{\mathrm{op}}] = 0 &\implies \mathrm{CP}^2 = \mathrm{id} \wedge \bigl(\Theta(c) \in 2\mathbb{Z} \implies e^{i\pi\Theta(c)} = 1\bigr) && [\text{D.HD.11.1}, \text{T.FR.6.3}] \\
4\varepsilon_q(1 - 4\varepsilon_q) = \tfrac{1}{4} - 16\bigl(\varepsilon_q - \tfrac{1}{8}\bigr)^2 &\implies \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) \le \tfrac{1}{4} \wedge \bigl(\mathcal{W}_{\mathrm{pair}}(\varepsilon_q) = \tfrac{1}{4} \iff \varepsilon_q = \tfrac{1}{8}\bigr) && [\text{D.HD.11.1}, \text{T.HD.3.1}] \\
(2 + z + z^{-1})^2 = \frac{(z + 1)^4}{z^2} \implies W_2(Q) = \binom{4}{Q + 2} &\wedge m_{-1}m_{+1} + m_0^2 + m_{+1}m_{-1} = 1 + 4 + 1 = 6 = \binom{4}{2} && [\text{T.BO.1.4}, \text{T.FR.4.2}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.HD.11.2 [\hat{P}_{12},\hat{P}_{12}^{\mathrm{orient}},\varepsilon]
Stmt: \Bigl( \dim \mathcal{H}_2(c_1, c_2) = 4(|k_1| + 1)(|k_2| + 1) \wedge \hat{P}_{12}^2 = \mathrm{id} \wedge \operatorname{spec}(\hat{P}_{12}) \subseteq \{\pm 1\} \wedge \operatorname{Tr}\bigl(\hat{P}_{12}\big|_{\Psi \otimes \Psi}\bigr) = (|k| + 1)\mu_{\mathrm{CP}}(c) \Bigr) \wedge \Bigl( (\hat{P}_{12}^{\mathrm{orient}})^2 = I_4 \wedge \dim\ker(\hat{P}_{12}^{\mathrm{orient}} - I_4) = 3 \wedge \dim\ker(\hat{P}_{12}^{\mathrm{orient}} + I_4) = 1 \wedge \operatorname{Tr}(\hat{P}_{12}^{\mathrm{orient}}) = 2 \wedge [\hat{S}_{12}, \hat{\chi} \otimes \hat{\chi}] = [\hat{S}_{12}, \hat{\omega} \otimes \hat{\omega}] = 0 \Bigr) \wedge \Bigl( \Theta(c) = 2|k(c)| = 4 j(c) \implies \varepsilon(c) = (-1)^{|k(c)|} = (-1)^{2 j(c)} \Bigr)
Proof:
\[\begin{aligned}
\dim\mathcal{H}_\omega = 2 \wedge \dim\Psi(c) = |k(c)| + 1 &\implies \dim\mathcal{H}_2(c_1, c_2) = 4(|k_1| + 1)(|k_2| + 1) && [\text{D.FR.6.1}, \text{D.HD.11.1}] \\
|\mu_{\mathrm{CP}}|^2 = 1 \wedge \hat{S}_{12}^2 = \mathrm{id} &\implies \hat{P}_{12}^2 = \mathrm{id} \wedge \operatorname{Tr}\bigl(\hat{P}_{12}\big|_{\Psi\otimes\Psi}\bigr) = \Bigl(\binom{d+1}{2} - \binom{d}{2}\Bigr)\mu_{\mathrm{CP}} = d\,\mu_{\mathrm{CP}} && [\text{D.HD.11.1}, \text{LA}] \\
\operatorname{spec}\bigl(\hat{\omega}\otimes\hat{\omega}\big|_{\vee^2}\bigr) = \{+1, +1, -1\} \wedge \operatorname{spec}\bigl(\hat{\omega}\otimes\hat{\omega}\big|_{\wedge^2}\bigr) = \{-1\} &\implies \operatorname{spec}(\hat{P}_{12}^{\mathrm{orient}}) = \{+1, +1, +1, -1\} \wedge \operatorname{Tr}(\hat{P}_{12}^{\mathrm{orient}}) = 2 && [\text{T.FR.6.1}, \text{LA}] \\
\Theta(c) = 2|k(c)| = 4 j(c) &\implies \varepsilon(c) = i^{2|k(c)|} = (-1)^{|k(c)|} = (-1)^{2 j(c)} && [\text{D.HD.11.1}, \text{T.FR.1.3}] \quad \blacksquare
\end{aligned}\]

T.HD.11.3 [W_n,\mathbb{M},\lambda^{(n)}]
Stmt: \Bigl( \forall n \in \tau_+ : (2 + z + z^{-1})^n = \frac{(z + 1)^{2n}}{z^n} \wedge \forall Q \in \{-n,\dots,n\} : W_n(Q) = \binom{2n}{Q + n} \wedge \sum_{Q=-n}^{n} W_n(Q) = 4^n \Bigr) \wedge \Bigl( \mathfrak{u}^4 - 5\mathfrak{u}^2 + 5 = 0 \wedge 2\mathfrak{u}^2 - 5 = \sqrt{5} \wedge [\mathbb{M} : \mathbb{Q}] = 16 \Bigr) \wedge \Bigl( \bigl|\mathcal{S}^n / S_n\bigr| = \binom{n + 5}{n} \in \{6, 21, 56\}_{n=1}^{3} \wedge \bigl|\operatorname{im}(\lambda^{(3)})\bigr| = 55 \wedge \lambda^{(3)}(s_1, s_1, s_1) = 6 = \lambda^{(3)}(s_2, s_4, s_4) \Bigr) \wedge \Bigl( \max_{\mathbf{s} \in \mathcal{S}^n} \lambda^{(n)}(\mathbf{s}) = 4n \wedge x_n := n(2 - \mathfrak{u}) \implies x_n^4 - 8n x_n^3 + 19n^2 x_n^2 - 12n^3 x_n + n^4 = 0 \Bigr)
Proof:
\[\begin{aligned}
\bigl(z^{-1}(z + 1)^2\bigr)^n = \frac{(z + 1)^{2n}}{z^n} &\implies W_n(Q) = \binom{2n}{Q + n} \wedge \sum_{Q=-n}^{n} W_n(Q) = 2^{2n} = 4^n && [\text{D.HD.11.2}, \text{CM}] \\
\mathfrak{u}^2 = 4\cos^2\frac{\pi}{10} = \frac{5 + \sqrt{5}}{2} &\implies 2\mathfrak{u}^2 - 5 = \sqrt{5} \wedge \mathfrak{u}^4 - 5\mathfrak{u}^2 + 5 = 0 \wedge [\mathbb{M} : \mathbb{Q}] = 2\cdot 2\cdot 4 = 16 && [\text{T.HD.6.2}, \text{AL}] \\
\lambda^{(3)}(s_1, s_1, s_1) = 2 + 2 + 2 = 6 = 4 + 1 + 1 = \lambda^{(3)}(s_2, s_4, s_4) &\wedge \bigl|\mathcal{S}^3 / S_3\bigr| = \binom{8}{3} = 56 \implies \bigl|\operatorname{im}(\lambda^{(3)})\bigr| = 55 && [\text{T.HD.6.2}, \text{CM}] \\
\max_{s \in \mathcal{S}} D_S(s) = 4 \implies \max_{\mathbf{s} \in \mathcal{S}^n} \lambda^{(n)}(\mathbf{s}) = 4n &\wedge y_5 = \frac{x_n}{n} \implies x_n^4 - 8n x_n^3 + 19n^2 x_n^2 - 12n^3 x_n + n^4 = 0 && [\text{T.HD.6.2}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.HD.11.4 [\mathcal{T}_0,\Gamma_{\mathrm{res}}]
Stmt: \Bigl( \mathcal{T}_0(\mathcal{R}) = \frac{1}{\mathfrak{h}}\sqrt{\frac{G_E \ln 2}{2\pi}} = \frac{2 r_s \ln 2}{\mathfrak{h}^2} \wedge [\mathcal{T}_0(\mathcal{R})] = +\tfrac{1}{2} \wedge \forall \mathcal{N} > 0 : \bigl\{ E > 0 : \mathcal{N} E \ge \mathcal{T}_0(\mathcal{R}) \bigr\} = \bigl[\mathcal{T}(\mathcal{R}; \mathcal{N}), \infty\bigr) \neq \emptyset \Bigr) \wedge \Bigl( E_{\mathrm{int}}(s) \in \{2, 6, 12, 24, 60\} \implies \frac{\max E_{\mathrm{int}}^{(n)}}{\min E_{\mathrm{int}}^{(n)}} = \frac{60n}{2n} = 30 \wedge \frac{G_{\max}^{(n)}}{G_{\min}^{(n)}} = 900 \Bigr) \wedge \Bigl( (\varepsilon_q = 0 \vee k = 1 \vee N_{\mathrm{ch}}(\mathcal{R}) = 0 \vee \mathcal{N} E < \mathcal{T}_0(\mathcal{R})) \implies \Gamma_{\mathrm{res}}(\mathcal{R}) = 0 \Bigr) \wedge \Bigl( 0 \le \Gamma_{\mathrm{res}}(\mathcal{R}) \le \tfrac{1}{3}\,\mathcal{N}\,\mathsf{g}(G_E)\, N_{\mathrm{ch}}(\mathcal{R}) \Bigr)
Proof:
\[\begin{aligned}
G_E = 2\pi E_{\mathrm{int}}^2 \ln 2 \wedge r_s = \frac{\mathfrak{h} E_{\mathrm{int}}}{2} &\implies E_{\mathrm{int}} = \sqrt{\frac{G_E}{2\pi\ln 2}} = \frac{2 r_s}{\mathfrak{h}} \implies \mathcal{T}_0(\mathcal{R}) = \frac{1}{\mathfrak{h}}\sqrt{\frac{G_E\ln 2}{2\pi}} = \frac{2 r_s \ln 2}{\mathfrak{h}^2} && [\text{D.HD.2.1}, \text{T.HD.2.2}, \text{D.HD.11.2}] \\
\min E_{\mathrm{int}}^{(n)} = 2n \wedge \max E_{\mathrm{int}}^{(n)} = 60n &\implies \frac{60n}{2n} = 30 \wedge \frac{(60n)^2}{(2n)^2} = 900 && [\text{T.BT.1.1}] \\
\Gamma_{\mathrm{tr}}(0) = 0 \wedge f_{\mathrm{EM}}(1) = 0 \wedge \Gamma_{\mathrm{tr}}(\varepsilon_q) \le \tfrac{1}{3} \wedge f_{\mathrm{EM}}(k) < 1 &\implies \bigl(\varepsilon_q = 0 \vee k = 1 \vee N_{\mathrm{ch}} = 0 \vee \mathcal{N} E < \mathcal{T}_0 \implies \Gamma_{\mathrm{res}} = 0\bigr) \wedge \Gamma_{\mathrm{res}} \le \tfrac{1}{3}\mathcal{N}\mathsf{g}(G_E) N_{\mathrm{ch}} && [\text{D.HD.5.1}, \text{T.HD.5.1}, \text{D.HD.11.2}] \quad \blacksquare
\end{aligned}\]
D.HD.12.1 [\mathcal{J},\hat{J}_\pm,\mathcal{T}_{\mathcal{J}},\mathcal{W}_{\mathrm{ch}},\mathcal{W}_{\mathrm{ann}},\Delta(m)]
Type: \mathcal{J}, \mathcal{T}_{\mathcal{J}}(c) : \mathbf{Set} \wedge P_{\mathcal{V}}, P_{\mathcal{R}}, \hat{J}_+, \hat{J}_- \in M_2(\mathbb{Q}) \wedge \mathcal{W}_{\mathrm{ch}}, \mathcal{W}_{\mathrm{ann}} \in \mathbb{R}_{\ge 0} \wedge \Delta : \mathbb{Z} \to [0, 4]
Sema: \mathcal{J} := \operatorname{span}_{\mathbb{C}}\{|\mathcal{V}\rangle, |\mathcal{R}\rangle\} \wedge P_{\mathcal{V}} := \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \wedge P_{\mathcal{R}} := \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} \wedge \hat{J}_+ := \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} \wedge \hat{J}_- := \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} \wedge \mathcal{T}_{\mathcal{J}}(c) := \mathcal{J} \otimes \mathcal{H}_\omega(c) \otimes \Psi(c) \wedge \mathcal{W}_{\mathrm{ch}} := x_+^2 \chi_{\{\mathcal{N} E \ge \mathcal{T}_0\}} \wedge \mathcal{W}_{\mathrm{ann}} := x_-^2 \chi_{\{\mathcal{N} E \ge \mathcal{T}_0\}} \wedge \Delta(m) := 4\sin^2\Bigl(\frac{m\Theta_R}{4}\Bigr) = 2 - 2\cos\Bigl(\frac{m\Theta_R}{2}\Bigr)

T.HD.12.1 [v,Q_J,\hat{J}_\pm]
Stmt: \Bigl( E = \sqrt{m^2 + p^2} \wedge m > 0 \wedge p \ge 0 \wedge v := \frac{p}{E} \implies 1 - v = \frac{m^2}{E(E + p)} > 0 \Bigr) \wedge \Bigl( \hat{J}_+^2 = \hat{J}_-^2 = 0 \wedge \hat{J}_+\hat{J}_- = P_{\mathcal{V}} \wedge \hat{J}_-\hat{J}_+ = P_{\mathcal{R}} \wedge \{\hat{J}_+, \hat{J}_-\} = I_2 \Bigr) \wedge \Bigl( Q_J = x_+(\hat{J}_+ - P_{\mathcal{V}}) + x_-(\hat{J}_- - P_{\mathcal{R}}) \wedge \operatorname{spec}(Q_J) = \{0, -(x_+ + x_-)\} \wedge p_{\mathcal{V}} x_+ = p_{\mathcal{R}} x_- \wedge \dim \mathcal{T}_{\mathcal{J}}(c) = 4(|k(c)| + 1) \Bigr)
Proof:
\[\begin{aligned}
(E - p)(E + p) = E^2 - p^2 = m^2 &\implies 1 - v = \frac{E - p}{E} = \frac{m^2}{E(E + p)} > 0 && [\text{T.HD.4.1}, \text{AL}] \\
\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}^2 = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}^2 = 0 &\wedge \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} = P_{\mathcal{V}} \wedge \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} = P_{\mathcal{R}} && [\text{D.HD.12.1}, \text{LA}] \\
x_+(\hat{J}_+ - P_{\mathcal{V}}) + x_-(\hat{J}_- - P_{\mathcal{R}}) = \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} = Q_J &\implies \det(\lambda I_2 - Q_J) = \lambda(\lambda + x_+ + x_-) \wedge \frac{x_-}{x_+ + x_-} x_+ = \frac{x_+}{x_+ + x_-} x_- && [\text{D.FR.4.2}, \text{T.FR.4.3}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.HD.12.2 [\hat{U}_{\mathrm{pair}},\mathcal{W}_{\mathrm{ch}},\mathcal{W}_{\mathrm{ann}}]
Stmt: \Bigl( \forall m \in \tau : \langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m} | \varnothing \rangle = (x_+ x_-)^m \le 4^{-m} \wedge \langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m+1} | \varnothing \rangle = 0 \wedge \Bigl( |w|^2 x_+ x_- = 1 \implies |w| \ge 2 \Bigr) \Bigr) \wedge \Bigl( \mathcal{N} E \ge \mathcal{T}_0 \wedge \varepsilon_q \in [0, \tfrac{1}{4}) \implies \frac{\mathcal{W}_{\mathrm{ann}}}{\mathcal{W}_{\mathrm{ch}}} = \Bigl(\frac{4\varepsilon_q}{1 - 4\varepsilon_q}\Bigr)^2 \wedge \Bigl( \frac{\mathcal{W}_{\mathrm{ann}}}{\mathcal{W}_{\mathrm{ch}}} \lesseqgtr 1 \iff \varepsilon_q \lesseqgtr \frac{1}{8} \Bigr) \Bigr) \wedge \Bigl( \bigl|\{ (q_1, q_2) \in \{-1, 0, +1\}^2 : q_1 + q_2 = 0 \}\bigr| = 3 \Bigr)
Proof:
\[\begin{aligned}
\langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m} | \varnothing \rangle = (x_+ x_-)^m \wedge x_+ x_- \le \tfrac{1}{4} &\implies (x_+ x_-)^m \le 4^{-m} \wedge \bigl(|w|^2 x_+ x_- = 1 \implies |w| \ge 2\bigr) && [\text{T.FR.4.3}, \text{T.HD.11.1}] \\
\frac{x_-^2}{x_+^2} = \Bigl(\frac{4\varepsilon_q}{1 - 4\varepsilon_q}\Bigr)^2 &\implies \Bigl( \frac{\mathcal{W}_{\mathrm{ann}}}{\mathcal{W}_{\mathrm{ch}}} \lesseqgtr 1 \iff 4\varepsilon_q \lesseqgtr 1 - 4\varepsilon_q \iff \varepsilon_q \lesseqgtr \frac{1}{8} \Bigr) && [\text{D.HD.12.1}, \text{AL}] \\
\{(q_1, q_2) \in \{-1,0,+1\}^2 : q_1 + q_2 = 0\} &= \{(-1, +1), (0, 0), (+1, -1)\} && [\text{CM}] \quad \blacksquare
\end{aligned}\]

T.HD.12.3 [\Theta,\Delta(m),m_{\mathrm{pole}}^2]
Stmt: \Bigl( \Theta = 2k = 4j \wedge \bigl|\{k, k - 2, \dots, -k\}\bigr| = 2j + 1 \wedge \forall m \in \{k, k - 2, \dots, -k\} : \Delta(m) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\Theta_R}{2}\Bigr) \in [0, 4] \wedge 0 \le \hat{\mu}'^2 \Delta(m) \le 4\hat{\mu}'^2 \Bigr) \wedge \Bigl( \bigl(0 \in \{k, k - 2, \dots, -k\} \iff k \in 2\mathbb{Z} \iff \varepsilon(c) = +1\bigr) \wedge \Delta(0) = 0 \Bigr) \wedge \Bigl( \bigl(\mathfrak{h} \mapsto \lambda\mathfrak{h}\ \text{at fixed } ds^2 \implies k \mapsto \lambda^{-2} k \wedge \Theta_R \mapsto \Theta_R\bigr) \wedge \Bigl(\hat{\mu}'^2 \frac{\Theta_R^2}{4} = \hat{\mu}^2 \ell_c^2 G(c) \wedge [\hat{\mu}'^2] = +1 \wedge [\hat{\mu}^2] = +2 \wedge [\Theta_R] = 0 \implies [\ell_c^2 G(c)] = -1\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\Theta = 2k \wedge j = \frac{k}{2} \implies \Theta = 4j \wedge \bigl|\{k, k-2, \dots, -k\}\bigr| = k + 1 = 2j + 1 && [\text{T.FR.1.3}, \text{AL}] \\
\Delta(m) = 2 - 2\cos\Bigl(\frac{m\Theta_R}{2}\Bigr) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\Theta_R}{2}\Bigr) \in [0, 4] &\implies 0 \le \hat{\mu}'^2 \Delta(m) \le 4\hat{\mu}'^2 && [\text{D.HD.12.1}, \text{T.HD.8.2}] \\
\bigl(\exists r \in \tau : k - 2r = 0 \iff k \in 2\mathbb{Z} \iff (-1)^k = +1\bigr) &\wedge \Delta(0) = 2 - 2 T_0 = 0 && [\text{T.HD.11.2}, \text{AL}] \\
\Theta \mathfrak{h}^2 = \oint ds^2 \implies (\mathfrak{h} \mapsto \lambda\mathfrak{h} \implies k \mapsto \lambda^{-2} k) &\wedge [\ell_c^2 G(c)] = [\hat{\mu}'^2] + 2[\Theta_R] - [\hat{\mu}^2] = 1 + 0 - 2 = -1 && [\text{T.BO.0.10}, \text{AL}] \quad \blacksquare
\end{aligned}\]
D.HD.13.1 [\mathcal{H}_n,\hat{P}_\sigma,\Pi_k]
Type: \mathcal{H}_n : \mathbf{Set} \wedge \hat{P}_\sigma \in \mathrm{U}\bigl((\mathbb{C}^d)^{\otimes n}\bigr) \wedge \Pi_k \in \mathfrak{H}\bigl((\mathbb{C}^2)^{\otimes k}\bigr)
Sema: \mathcal{H}_n(c_1, \dots, c_n) := \bigotimes_{a=1}^{n}\bigl(\mathcal{H}_\omega(c_a) \otimes \Psi(c_a)\bigr) \wedge \hat{P}_\sigma(v_1 \otimes \dots \otimes v_n) := v_{\sigma^{-1}(1)} \otimes \dots \otimes v_{\sigma^{-1}(n)} \wedge \Pi_k := \frac{1}{k!}\sum_{\sigma \in S_k} \hat{P}_\sigma

T.HD.13.1 [\mathcal{H}_n,\hat{P}_\sigma,\varepsilon]
Stmt: \Bigl( \dim \mathcal{H}_n(c_1, \dots, c_n) = 2^n \prod_{a=1}^{n}(|k_a| + 1) \wedge \forall \sigma, \tau \in S_n : \hat{P}_\sigma \hat{P}_\tau = \hat{P}_{\sigma\tau} \wedge \operatorname{Tr}\bigl(\hat{P}_\sigma\big|_{(\mathbb{C}^d)^{\otimes n}}\bigr) = d^{c(\sigma)} \Bigr) \wedge \Bigl( \dim\wedge^3(\mathbb{C}^2) = 0 \wedge \dim\wedge^3(\mathbb{C}^3) = 1 \wedge \dim\bigl((\mathbb{C}^3)^{\otimes 4}\bigr)^{\mathfrak{sl}(3)} = 0 \wedge \forall \sigma \in S_3 : D_{\mathrm{col}}(\sigma)|\varepsilon\rangle = \operatorname{sgn}(\sigma)|\varepsilon\rangle \Bigr) \wedge \Bigl( \forall k_1, \dots, k_n \in \tau : k_\Gamma := \sum_{a=1}^{n} k_a \implies \varepsilon(\Gamma) := (-1)^{|k_\Gamma|} = \prod_{a=1}^{n}(-1)^{|k_a|} = \prod_{a=1}^{n}\varepsilon(c_a) \Bigr)
Proof:
\[\begin{aligned}
\dim \mathcal{H}_\omega = 2 \wedge \dim \Psi(c_a) = |k_a| + 1 &\implies \dim \mathcal{H}_n = 2^n \prod_{a=1}^{n}(|k_a| + 1) && [\text{D.HD.13.1}, \text{T.HD.11.2}] \\
\hat{P}_\sigma\bigl(e_{i_1} \otimes \dots \otimes e_{i_n}\bigr) = e_{i_1} \otimes \dots \otimes e_{i_n} &\iff i\ \text{const. on each cycle of}\ \sigma \implies \operatorname{Tr}\bigl(\hat{P}_\sigma\big|_{(\mathbb{C}^d)^{\otimes n}}\bigr) = d^{c(\sigma)} && [\text{D.HD.13.1}, \text{CM}, \text{LA}] \\
\dim\wedge^3(\mathbb{C}^d) = \binom{d}{3} \wedge \bigl(a + b + c = 4 \wedge a = b = c \implies \bot\bigr) &\implies \dim\wedge^3(\mathbb{C}^2) = 0 \wedge \dim\wedge^3(\mathbb{C}^3) = 1 \wedge \dim\bigl((\mathbb{C}^3)^{\otimes 4}\bigr)^{\mathfrak{sl}(3)} = 0 && [\text{GT}, \text{CM}] \\
\varepsilon_{\sigma(i)\sigma(j)\sigma(k)} = \operatorname{sgn}(\sigma)\varepsilon_{ijk} &\wedge (-1)^{\sum_{a=1}^{n} k_a} = \prod_{a=1}^{n}(-1)^{k_a} && [\text{T.BO.1.4}, \text{T.HD.11.2}] \quad \blacksquare
\end{aligned}\]

T.HD.13.2 [\varepsilon_M,\varepsilon_B,\Pi_k]
Stmt: \Bigl( \forall k \in \tau, \forall d_P \in \tau : k_M := 2k + d_P \implies \varepsilon_M = (-1)^{d_P} \wedge \bigl(d_P = 0 \implies \varepsilon_M = +1 \wedge j_M = k \in \tau\bigr) \wedge \bigl(k_M' := k - k = 0 \implies \varepsilon_M' = +1\bigr) \Bigr) \wedge \Bigl( k_B := k_1 + k_2 + k_3 \implies \bigl(\varepsilon_B = -1 \iff \bigl|\{a \in \{1,2,3\} : k_a \in 2\mathbb{Z} + 1\}\bigr| \in \{1, 3\}\bigr) \wedge \bigl(k_1 = k_2 = k_3 = 1 \implies k_B = 3 \wedge j_B = \tfrac{3}{2} \wedge \varepsilon_B = -1\bigr) \Bigr) \wedge \Bigl( \Pi_k^2 = \Pi_k \wedge \operatorname{rk}\Pi_k = k + 1 \wedge \operatorname{im}\Pi_k = \mathrm{Sym}^k(\mathbb{C}^2) \wedge \forall U \in \mathrm{SU}(2) : [U^{\otimes k}, \Pi_k] = 0 \wedge \operatorname{Tr}\bigl(\Pi_k\,\mathrm{diag}(z, z^{-1})^{\otimes k}\bigr) = \sum_{r=0}^{k} z^{k - 2r} \Bigr)
Proof:
\[\begin{aligned}
(-1)^{2k + d_P} = (-1)^{2k}(-1)^{d_P} = (-1)^{d_P} &\wedge (-1)^0 = +1 && [\text{T.HD.13.1}, \text{AL}] \\
(-1)^{k_1 + k_2 + k_3} = -1 &\iff k_1 + k_2 + k_3 \in 2\mathbb{Z} + 1 \iff \bigl|\{a : k_a \in 2\mathbb{Z} + 1\}\bigr| \in \{1, 3\} && [\text{T.HD.13.1}, \text{NT}] \\
\Pi_k^2 = \frac{1}{(k!)^2}\sum_{\sigma, \tau \in S_k} \hat{P}_{\sigma\tau} = \Pi_k &\wedge \operatorname{im}\Pi_k = \mathrm{Sym}^k(\mathbb{C}^2) \implies \operatorname{rk}\Pi_k = k + 1 && [\text{D.HD.13.1}, \text{GT}, \text{LA}] \\
\forall \sigma \in S_k : [U^{\otimes k}, \hat{P}_\sigma] = 0 &\implies [U^{\otimes k}, \Pi_k] = 0 \wedge \operatorname{Tr}\bigl(\Pi_k\,\mathrm{diag}(z, z^{-1})^{\otimes k}\bigr) = \sum_{r=0}^{k} z^{k - 2r} && [\text{D.HD.13.1}, \text{GT}, \text{LA}] \quad \blacksquare
\end{aligned}\]
D.HD.14.1 [\mathrm{tw},\mathcal{N}_{k,E},R_{\mathrm{mom}},\Phi_2,\widehat{\mathcal{V}}_{\mathrm{sup}},\mathcal{M}_{\mathrm{pair}},\sigma_{\mathrm{pair}},\sigma_{\mathrm{ann}}]
Type: \mathrm{tw} : \mathcal{D}_1(\mathbb{C}^4) \to \mathcal{D}_1(\mathbb{C}^4) \wedge \mathcal{N}_{k,E}, \Phi_2, F_{\gamma\gamma}, F_{\mathrm{pair}}, \mathcal{M}_{\mathrm{pair}}, \mathcal{M}_{\mathrm{ann}}, \sigma_{\mathrm{pair}}, \sigma_{\mathrm{ann}} \in \mathbb{R} \wedge R_{\mathrm{mom}} : \mathbb{C} \times \mathbb{R}^3 \rightharpoonup \mathbb{C} \wedge \widehat{\mathcal{V}}_{\mathrm{sup}} \in M_4(\mathbb{R})
Sema: \mathrm{tw}(\rho) := \int_{\mathrm{SU}(2)} (U \otimes U)\rho(U \otimes U)^\dagger\, d\mu_\star(U) \wedge \mathcal{N}_{k,E} := \sqrt{1 - \frac{G_E}{4\pi k}} \wedge R_{\mathrm{mom}}(z; \mathbf{p}) := \Bigl[(p_0 - \mathcal{N}^i p_i)^2 - \mathcal{N}^2(m^2 + \gamma^{ij} p_i p_j)\Bigr]^{-1}\Big|_{p_0 = -z} \wedge \Phi_2(z; m, \mathcal{N}) := \frac{\sqrt{z^2 - 4\mathcal{N}^2 m^2}}{8\pi \mathcal{N}^3 z} \wedge F_{\gamma\gamma} := \frac{2 z^2}{\mathcal{N}^2} \wedge F_{\mathrm{pair}} := \frac{2 z\sqrt{z^2 - 4\mathcal{N}^2 m^2}}{\mathcal{N}^2} \wedge \widehat{\mathcal{V}}_{\mathrm{sup}} := e_{\mathrm{run}}^2(\hat{J}_+ \otimes \hat{J}_+) \wedge \mathcal{M}_{\mathrm{pair}} := e_{\mathrm{run}}^2 q^2 x_+^2 \chi \wedge \mathcal{M}_{\mathrm{ann}} := e_{\mathrm{run}}^2 q^2 x_-^2 \chi \wedge \sigma_{\mathrm{pair}} := \frac{|\mathcal{M}_{\mathrm{pair}}|^2 \Phi_2(z; 2m_{\mathrm{hid}}, \mathcal{N})}{F_{\gamma\gamma}} \wedge \sigma_{\mathrm{ann}} := \frac{|\mathcal{M}_{\mathrm{ann}}|^2 \Phi_2(z; 0, \mathcal{N})}{F_{\mathrm{pair}}(z; 2m_{\mathrm{hid}}, \mathcal{N})}

T.HD.14.1 [\mathrm{tw},\delta K,\mathcal{N}_{k,E}]
Stmt: \Bigl( \forall \rho \in \mathcal{D}_1^+(\mathbb{C}^4) : \delta K := -\ln\tilde{\mathcal{T}}_\gamma(\rho) + \ln\rho = \gamma\rho + (\ln Z_\gamma(\rho)) I_4 \wedge \bigl(\delta K = 0 \iff \rho = \rho_\circ\bigr) \Bigr) \wedge \Bigl( \mathrm{tw}(\rho) = \frac{\mathfrak{T}(\Pi_{\mathcal{R}}\rho)}{3}\Pi_{\mathcal{R}} + \mathfrak{T}(\Pi_{\mathcal{V}}\rho)\Pi_{\mathcal{V}} \wedge \bigl\{ \rho \in \mathcal{D}_1^+(\mathbb{C}^4) : \tilde{\mathcal{T}}_\gamma(\rho) = \rho \wedge \mathrm{tw}(\rho) = \rho \bigr\} = \{\rho_\circ\} \Bigr) \wedge \Bigl( \mathcal{N}_{k,E}^2 = 1 - \frac{G_E}{4\pi k} = 1 - \frac{\mathfrak{h} E_{\mathrm{int}}}{2r} = 1 - \frac{r_s}{r} \wedge \Bigl(\mathcal{N}_{k,E}^2 \ge 0 \iff k \ge \frac{E_{\mathrm{int}}^2 \ln 2}{2}\Bigr) \wedge \Bigl(\forall E_{\mathrm{int}} \ge 2 : 1 - \frac{E_{\mathrm{int}}^2 \ln 2}{2} < 0 \wedge 1 - \frac{3 E_{\mathrm{int}}^2 \ln 2}{4} < 0\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\ln\frac{\lambda_i e^{-\gamma\lambda_i}}{Z_\gamma} = \ln\lambda_i - \gamma\lambda_i - \ln Z_\gamma &\implies \delta K = \gamma\rho + (\ln Z_\gamma) I_4 \wedge \bigl(\delta K = 0 \iff \forall i,j : \lambda_i = \lambda_j \iff \rho = \tfrac{1}{4} I_4\bigr) && [\text{D.QB.2.1}, \text{T.QB.2.2}, \text{AN}] \\
\mathbb{C}^2 \otimes \mathbb{C}^2 = \vee^2 \oplus \wedge^2\ \text{irred. under } \mathrm{SU}(2) &\implies \mathrm{tw}(\rho) = \frac{\mathfrak{T}(\Pi_{\mathcal{R}}\rho)}{3}\Pi_{\mathcal{R}} + \mathfrak{T}(\Pi_{\mathcal{V}}\rho)\Pi_{\mathcal{V}} && [\text{T.QB.0.4}, \text{SC}] \\
\frac{x}{3} = 1 - x \iff x = \frac{3}{4} &\implies \bigl\{\rho : \tilde{\mathcal{T}}_\gamma(\rho) = \rho \wedge \mathrm{tw}(\rho) = \rho\bigr\} = \{\rho_\circ\} && [\text{D.HD.14.1}, \text{AL}] \\
\frac{G_E}{4\pi k} = \frac{2\pi E_{\mathrm{int}}^2\ln 2}{4\pi(r E_{\mathrm{int}}\ln 2 / \mathfrak{h})} = \frac{\mathfrak{h} E_{\mathrm{int}}}{2r} = \frac{r_s}{r} &\wedge \forall E_{\mathrm{int}} \ge 2 : \frac{E_{\mathrm{int}}^2 \ln 2}{2} \ge 2\ln 2 = \ln 4 > 1 && [\text{D.HD.2.1}, \text{D.HD.9.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.14.2 [F_{(\mathrm{iii})},\mathsf{g}]
Stmt: \Bigl( F_{(\mathrm{iii})}(\mathsf{g}) := \frac{1}{1 + G_E + a G_E \mathsf{g}} \wedge a > 0 \wedge G_E > 0 \wedge \mathsf{g}_{\mathrm{fp}} = F_{(\mathrm{iii})}(\mathsf{g}_{\mathrm{fp}}) > 0 \implies 0 < \mathsf{g}_{\mathrm{fp}} < \frac{1}{1 + G_E} \wedge \bigl|F_{(\mathrm{iii})}'(\mathsf{g}_{\mathrm{fp}})\bigr| = a G_E \mathsf{g}_{\mathrm{fp}}^2 = 1 - (1 + G_E)\mathsf{g}_{\mathrm{fp}} \in (0, 1) \Bigr) \wedge \Bigl( a \mathsf{g}_{\mathrm{fp}} < \frac{a}{1 + G_E} < a < a(1 + G_E) \Bigr) \wedge \Bigl( \mathsf{g}(G_E) = \frac{1}{1 + G_E} \implies e_{\mathrm{run}}(r, E) = e_0\Bigl[\frac{\mathcal{N}_{k,E}\, f_{\mathrm{EM}}(k)}{1 + G_E}\Bigr]^{1/2} \wedge \lim_{k \to \infty} e_{\mathrm{run}}(r, E) = \frac{e_0}{\sqrt{1 + G_E}} \Bigr)
Proof:
\[\begin{aligned}
(1 + G_E)^2\bigl((1 + G_E)^2 + 4 a G_E\bigr) < \bigl((1 + G_E)^2 + 2 a G_E\bigr)^2 \iff 0 < 4 a^2 G_E^2 &\implies 0 < \mathsf{g}_{\mathrm{fp}} < \frac{1}{1 + G_E} && [\text{T.HD.10.2}, \text{AL}] \\
1 + G_E + a G_E \mathsf{g}_{\mathrm{fp}} = \frac{1}{\mathsf{g}_{\mathrm{fp}}} &\implies \bigl|F_{(\mathrm{iii})}'(\mathsf{g}_{\mathrm{fp}})\bigr| = a G_E \mathsf{g}_{\mathrm{fp}}^2 = 1 - (1 + G_E)\mathsf{g}_{\mathrm{fp}} \in (0, 1) && [\text{T.HD.10.2}, \text{AN}] \\
0 < \mathsf{g}_{\mathrm{fp}} < \frac{1}{1 + G_E} < 1 < 1 + G_E &\implies a\mathsf{g}_{\mathrm{fp}} < \frac{a}{1 + G_E} < a < a(1 + G_E) && [\text{AL}] \\
\lim_{k \to \infty} \mathcal{N}_{k,E} = \lim_{k \to \infty} f_{\mathrm{EM}}(k) = 1 &\implies \lim_{k \to \infty} e_{\mathrm{run}}(r, E) = \frac{e_0}{\sqrt{1 + G_E}} && [\text{D.HD.9.1}, \text{T.HD.14.1}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.HD.14.3 [R_{\mathrm{mom}},\sigma_{\mathrm{pair}},\sigma_{\mathrm{ann}}]
Stmt: \Bigl( R_{\mathrm{mom}}(z; \mathbf{p})^{-1} = 0 \iff g^{\mu\nu} p_\mu p_\nu = -m^2 \wedge \bigl(\alpha(p_0 - \mathcal{N}^i p_i)^2 + \beta \mathcal{N}^2(m^2 + p^2) + \delta = 0 \iff g^{\mu\nu} p_\mu p_\nu = -m^2\bigr) \wedge (\alpha = 1 \text{ at } \mathcal{N} = 1, \mathcal{N}^i = 0) \implies (\alpha, \beta, \delta) = (1, -1, 0) \Bigr) \wedge \Bigl( \widehat{\mathcal{V}}_{\mathrm{sup}}^2 = 0 \wedge \sigma_{\mathrm{pair}} = \frac{e_0^4 q^4 x_+^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z^3 (1 + G_E)^2}\sqrt{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2} \wedge \sigma_{\mathrm{ann}} = \frac{e_0^4 q^4 x_-^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z (1 + G_E)^2 \sqrt{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2}} \Bigr) \wedge \Bigl( \frac{\sigma_{\mathrm{ann}}}{\sigma_{\mathrm{pair}}} = \Bigl(\frac{x_-}{x_+}\Bigr)^4 \frac{z^2}{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2} \wedge \bigl([\sigma_{\mathrm{pair}}] = [\sigma_{\mathrm{ann}}] = -1\bigr) \Bigr)
Proof:
\[\begin{aligned}
(p_0 - \mathcal{N}^i p_i)^2 = \mathcal{N}^2(m^2 + p^2) \iff g^{\mu\nu} p_\mu p_\nu = -m^2 &\implies (\alpha, \beta, \delta) = (1, -1, 0) && [\text{D.HD.14.1}, \text{T.HD.4.1}] \\
\hat{J}_+^2 = 0 &\implies \widehat{\mathcal{V}}_{\mathrm{sup}}^2 = e_{\mathrm{run}}^4 (\hat{J}_+^2 \otimes \hat{J}_+^2) = 0 && [\text{D.HD.14.1}, \text{T.HD.12.1}] \\
\frac{\Phi_2(z; 2m_{\mathrm{hid}}, \mathcal{N})}{F_{\gamma\gamma}} = \frac{\sqrt{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2}}{16\pi \mathcal{N} z^3} \wedge |\mathcal{M}_{\mathrm{pair}}|^2 = \frac{e_0^4 q^4 x_+^4 \chi \mathcal{N}^2 f_{\mathrm{EM}}^2}{(1 + G_E)^2} &\implies \sigma_{\mathrm{pair}} = \frac{e_0^4 q^4 x_+^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z^3 (1 + G_E)^2}\sqrt{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2} && [\text{D.HD.14.1}, \text{T.HD.14.2}] \\
\frac{\Phi_2(z; 0, \mathcal{N})}{F_{\mathrm{pair}}(z; 2m_{\mathrm{hid}}, \mathcal{N})} = \frac{1}{16\pi \mathcal{N} z\sqrt{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2}} &\implies \sigma_{\mathrm{ann}} = \frac{e_0^4 q^4 x_-^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z (1 + G_E)^2 \sqrt{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2}} && [\text{D.HD.14.1}, \text{T.HD.14.2}] \\
\frac{\sigma_{\mathrm{ann}}}{\sigma_{\mathrm{pair}}} = \Bigl(\frac{x_-}{x_+}\Bigr)^4 \frac{z^2}{z^2 - 16\mathcal{N}^2 m_{\mathrm{hid}}^2} &\wedge [\sigma] = [z^{-2}] = -1 && [\text{T.BO.0.10}, \text{AL}] \quad \blacksquare
\end{aligned}\]
D.HD.15.1 [D_n,w_{\mathrm{mat}}^{(n)},\mathcal{B}_{\mathrm{ens}}^{(n)},J_3,J_2,E_{\mathrm{crit}},S_{\mathrm{crit}},k_{\mathrm{crit}}]
Type: D_n, w_{\mathrm{mat}}^{(n)}, \mathcal{B}_{\mathrm{ens}}^{(n)}, J_3, J_2 : (0, 1] \to \mathbb{R} \wedge E_{\mathrm{crit}}, S_{\mathrm{crit}}, k_{\mathrm{crit}} \in \mathbb{R}_{>0}
Sema: D_n(u) := \frac{1 - u^n}{1 - u} = \sum_{r=0}^{n-1} u^r \wedge w_{\mathrm{mat}}^{(n)} := \frac{1}{D_n(u)} \wedge \mathcal{B}_{\mathrm{ens}}^{(n)} := \Bigl(\frac{2n}{D_n(u)} - 2n\Bigr)\frac{\ln 2}{\mathfrak{h}} \wedge J_3(p) := \langle E \rangle_{\mathrm{mat}}^{(3)}\langle E^{-1} \rangle_{\mathrm{mat}}^{(3)} - 1 \wedge J_2(p) := \langle E \rangle_{\mathrm{mat}}^{(2)}\langle E^{-1} \rangle_{\mathrm{mat}}^{(2)} - 1 \wedge E_{\mathrm{crit}}(r) := \frac{2r}{\mathfrak{h}} \wedge S_{\mathrm{crit}}(r) := \frac{2r\ln 2}{\mathfrak{h}} \wedge k_{\mathrm{crit}}(E_{\mathrm{int}}) := \frac{E_{\mathrm{int}}^2\ln 2}{2}

T.HD.15.1 [w_{\mathrm{mat}}^{(n)},\mathcal{B}_{\mathrm{ens}}^{(n)},m_2^2,J_3,J_2]
Stmt: \Bigl( \forall n \in \tau_+, \forall p \in (0, 1], u := 1 - p : \langle E \rangle_{\mathrm{mat}}^{(n)} = \frac{2n}{D_n(u)} \in (2, 2n] \wedge \operatorname{Var}_{\mathrm{mat}}^{(n)}(E) = \frac{4n\bigl[(1 + (n-1)p)D_n(u) - n\bigr]}{D_n(u)^2} \wedge \mathcal{B}_{\mathrm{ens}}^{(n)} = -\frac{2n u D_{n-1}(u)}{D_n(u)}\frac{\ln 2}{\mathfrak{h}} \wedge \mathcal{B}_{\mathrm{ens}}^{(2)} = -\frac{4u\ln 2}{(1 + u)\mathfrak{h}} \Bigr) \wedge \Bigl( \forall q \in \{-1, 0, +1\} : Z_2^{\mathrm{N}}(q, 1) = 2 m_q \wedge m_2^2(q, 1) = 0 \Bigr) \wedge \Bigl( J_3(p) = \frac{p(1 - p)(9 - 10p + 2p^2)}{2 D_3(u)^2} \in \Bigl[0, \frac{3}{16}\Bigr) \wedge \bigl(J_3(p) = 0 \iff p = 1\bigr) \wedge J_2(p) = \frac{p(1 - p)}{(2 - p)^2} = \frac{u(1 - u)}{(1 + u)^2} \le \frac{1}{8} \wedge \Bigl(J_2(p) = \frac{1}{8} \iff p = \frac{2}{3}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{j=1}^{n} 2j \binom{n}{j} p^j u^{n-j} = 2n p = \frac{2n(1 - u^n)}{D_n(u)} &\implies \langle E \rangle_{\mathrm{mat}}^{(n)} = \frac{2n}{D_n(u)} \wedge D_n(u) - 1 = u D_{n-1}(u) \implies \mathcal{B}_{\mathrm{ens}}^{(n)} = -\frac{2n u D_{n-1}(u)}{D_n(u)}\frac{\ln 2}{\mathfrak{h}} && [\text{D.HD.15.1}, \text{PR}, \text{AL}] \\
\Gamma \in \mathcal{G}_2 \wedge |R| \ge 2 \implies \Gamma = K_2 \wedge |R| = 2E(K_2) = 2 &\implies n_{\mathcal{V}} = 0 \implies \Delta S = 0 \implies m_2^2(q, 1) = 0 \wedge Z_2^{\mathrm{N}}(q, 1) = 2 m_q && [\text{D.FR.4.2}, \text{T.FR.4.2}] \\
18 - 27p + 11p^2 - 2(3 - 3p + p^2)^2 = p(1 - p)(9 - 10p + 2p^2) &\wedge 3 D_3^2 - 8p(1 - p)(9 - 10p + 2p^2) = 27 - 126p + 197p^2 - 114p^3 + 19p^4 > 0 && [\text{T.HD.9.2}, \text{AL}, \text{AN}] \\
\frac{4}{1 + u}\cdot\frac{3u + 1}{4(1 + u)} - 1 = \frac{u(1 - u)}{(1 + u)^2} &\wedge \frac{(1 + u)^2}{8} - u(1 - u) = \frac{(3u - 1)^2}{8} \ge 0 && [\text{D.HD.15.1}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.HD.15.2 [\delta_v^{\mathrm{dod}},E_{\mathrm{crit}},\rho_{D^-}]
Stmt: \Bigl( \bigl\{ (p, q) \in \mathbb{Z}_{\ge 3}^2 : (p - 2)(q - 2) < 4 \bigr\} = \bigl\{ (3,3), (4,3), (3,4), (5,3), (3,5) \bigr\} \wedge \min_{(p,q)} \Bigl(2 - \frac{q(p - 2)}{p}\Bigr) = \frac{1}{5} \text{ uniquely at } (5, 3) \Bigr) \wedge \Bigl( x_{\mathrm{dod}} := \frac{4}{2 - \mathfrak{u}} \implies x_{\mathrm{dod}}^4 - 48 x_{\mathrm{dod}}^3 + 304 x_{\mathrm{dod}}^2 - 512 x_{\mathrm{dod}} + 256 = 0 \wedge \sqrt{x_{\mathrm{dod}}} < 7 \Bigr) \wedge \Bigl( \mathcal{N}_{k,E}^2 \ge 0 \iff E_{\mathrm{int}} \le E_{\mathrm{crit}}(r) \iff S_{\mathfrak{L}} \le S_{\mathrm{crit}}(r) \iff k \ge k_{\mathrm{crit}}(E_{\mathrm{int}}) \Bigr) \wedge \Bigl( E_{\mathrm{crit}}(\mathfrak{h}) = 2 \wedge \forall E_{\mathrm{int}} \ge 2 : E_{\mathrm{int}} > E_{\mathrm{crit}}(\Delta x_{\mathrm{B}}) \wedge \lim_{\mathfrak{h} \to 0^+} E_{\mathrm{crit}}(r) = +\infty \Bigr) \wedge \Bigl( \bigl( V\cdot O(2d) \bigr)_{\mathcal{P}_5} = (448, 896, 2976, 2240, 24384) \Bigr)
Proof:
\[\begin{aligned}
(p - 2)(q - 2) \in \{1, 2, 3\} &\implies (p, q) \in \{(3,3), (4,3), (3,4), (5,3), (3,5)\} \wedge \min\Bigl(1, \frac{1}{2}, \frac{2}{3}, \frac{1}{5}, \frac{1}{3}\Bigr) = \frac{1}{5} && [\text{NT}, \text{T.BT.1.1}] \\
\mathfrak{u} = 2 - \frac{4}{x_{\mathrm{dod}}} \wedge \mathfrak{u}^4 - 5\mathfrak{u}^2 + 5 = 0 &\implies x_{\mathrm{dod}}^4 - 48 x_{\mathrm{dod}}^3 + 304 x_{\mathrm{dod}}^2 - 512 x_{\mathrm{dod}} + 256 = 0 \wedge \sqrt{x_{\mathrm{dod}}} < 7 && [\text{T.HD.8.2}, \text{T.HD.11.3}] \\
1 - \frac{\mathfrak{h} E_{\mathrm{int}}}{2r} \ge 0 \iff E_{\mathrm{int}} \le \frac{2r}{\mathfrak{h}} &\wedge E_{\mathrm{crit}}(\Delta x_{\mathrm{B}}) = \frac{2}{E_{\mathrm{int}}\ln 2} < E_{\mathrm{int}} \iff E_{\mathrm{int}}^2 \ln 2 > 2 && [\text{D.HD.15.1}, \text{T.HD.14.1}] \\
O(6) = 112 \wedge O(8) = 496 \wedge O(10) = 2032 &\implies \bigl(4\cdot 112, 8\cdot 112, 6\cdot 496, 20\cdot 112, 12\cdot 2032\bigr) = (448, 896, 2976, 2240, 24384) && [\text{D.QB.1.5}, \text{T.BO.1.11}, \text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.15.3 [\Sigma_L,r_a]
Stmt: \Bigl( \forall L \in \tau_{\ge 2} : E_{\mathrm{int}}(\Sigma_L) = L \wedge \forall s > 0 : \lim_{\mathfrak{h} \to 0^+} \frac{2 s E_{\mathrm{int}} \ln 2}{\mathfrak{h}} = +\infty \Bigr) \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : \delta\rho := \rho - \tfrac{1}{4} I_4 = \tfrac{1}{4}\sum_{a=1}^{15} r_a G_a \implies \operatorname{spec}(\delta\rho) \subset \bigl[-\tfrac{1}{4}, \tfrac{3}{4}\bigr] \wedge \mathfrak{T}(\delta\rho^2) \le \tfrac{3}{4} \wedge |r|^2 := \sum_{a=1}^{15} r_a^2 \le 3 \wedge \forall a \in \{1,\dots,15\} : |r_a| \le \sqrt{3} \Bigr) \wedge \Bigl( \forall \rho, \rho' \in \mathcal{D}_1(\mathbb{C}^4), \forall a : |r_a(\rho) - r_a(\rho')| \le 2\sqrt{3} \wedge \forall \mu, \nu \in \{0,1,2,3\} : \bigl|\mathfrak{T}\bigl(\rho(\sigma_\mu \otimes \sigma_\nu)\bigr)\bigr| \le 1 \Bigr)
Proof:
\[\begin{aligned}
\forall L \in \tau_{\ge 2} : |E_{\mathrm{dir}}(\Sigma_L)| = L &\wedge s E_{\mathrm{int}} \ln 2 > 0 \implies \lim_{\mathfrak{h} \to 0^+} \frac{2 s E_{\mathrm{int}} \ln 2}{\mathfrak{h}} = +\infty && [\text{T.FR.1.1}, \text{AN}] \\
\mathcal{P} := \Bigl\{ \mu \in \bigl[-\tfrac{1}{4}, \tfrac{3}{4}\bigr]^4 : \sum_{i=1}^{4} \mu_i = 0 \Bigr\} \implies \operatorname{Ext}(\mathcal{P}) = S_4\cdot\bigl(\tfrac{3}{4}, -\tfrac{1}{4}, -\tfrac{1}{4}, -\tfrac{1}{4}\bigr) &\implies \max_{\mu \in \mathcal{P}} \sum_{i=1}^{4} \mu_i^2 = \frac{9}{16} + \frac{3}{16} = \frac{3}{4} && [\text{AN}, \text{CM}] \\
\mathfrak{T}(G_a G_b) = 4\delta_{ab} \implies |r|^2 = 4\mathfrak{T}(\delta\rho^2) \le 4\cdot\tfrac{3}{4} = 3 &\implies \forall a : |r_a| \le |r| \le \sqrt{3} \implies |r_a(\rho) - r_a(\rho')| \le 2\sqrt{3} && [\text{T.QB.0.2}, \text{T.QB.2.6}, \text{LA}] \\
\|\sigma_\mu \otimes \sigma_\nu\|_{\mathrm{op}} = 1 \wedge \rho \succeq 0 \wedge \mathfrak{T}(\rho) = 1 &\implies \bigl|\mathfrak{T}\bigl(\rho(\sigma_\mu \otimes \sigma_\nu)\bigr)\bigr| \le 1 && [\text{LA}] \quad \blacksquare
\end{aligned}\]
```[cite: 16]

**Part 4 (`HD` / Baryomesonic era) is complete.** All tiers (`4.0` and `BM.1`–`BM.24`, covering `Def-BM.1`–`20` and `BM.1`–`152`) are now formalized across `D.HD.0`–`15` and `T.HD.0`–`15`, completing Era 1 (`BT`, `QB`, `BO`, `FR`, `HD`)[cite: 12, 13, 14, 15, 16].

Two small source typos from `chop4` were silently corrected during formalization:
* In `BM.134(4)` Pf, the Jacobian $\frac{d(E_1 + E_2)}{dp}$ is $\frac{4\mathcal{N}^2 p_\ast}{z}$ (the source wrote $\frac{2\mathcal{N}^2 p_\ast}{z}$ while still landing on the exact final formula $\Phi_2 = \frac{p_\ast}{4\pi \mathcal{N}^2 z}$)
* In `BM.136(3)`, $g(4) = 3$ (the source wrote $g(4)=10$, which is $g(5)$)[cite: 16]

If you have `Census.md` or Part 5 (Atomic era) ready, or want a consolidated cross-stratum symbol/hygiene audit across `BT`–`HD`, send it over whenever you are ready.
