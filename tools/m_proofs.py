"""The Proof field of each imported block, kind M.

An import is standard mathematics the tier leans on, so its proof is the spine of
the argument the source gives -- cited to the import itself -- closed on the one
side by whatever the corpus already owns at that point in reading order.  An M
block reads before the definitions and theorems of its tier, so it may cite the
axioms, the blocks of every earlier stratum or tier, an earlier import, and
itself; `qcorpus/dag.py` counts a citation forward only when the target reads
later, and skips a self edge in the topological walk, so nothing here is either.

The text is the field body exactly as `emit` writes it: the display, the aligned
rows, one justification per row, and the qed mark on the last.
"""

M_PROOFS = {
    # ---------------------------------------------------------------- BT
    "M.BT.0.1": r"""\[\begin{aligned} \forall P \subseteq \tau : \bigl( \tau_0 \in P \wedge \forall t \in \tau : (t \in P \implies {}^+t \in P) \bigr) &\implies P = \tau && [\text{A.3}] \\ g_1(\tau_0) = g_2(\tau_0) = a \wedge \forall t \in \tau : \bigl( g_1(t) = g_2(t) \implies g_1({}^+t) = f(g_1(t)) = f(g_2(t)) = g_2({}^+t) \bigr) &\implies \{ t \in \tau : g_1(t) = g_2(t) \} = \tau && [\text{A.3}] \\ g(\tau_0) = a \wedge \forall t \in \tau : g({}^+t) = f(g(t)) &\implies \exists!\, g : \tau \to X && [\text{M.BT.0.1}] \quad \blacksquare \end{aligned}\]""",

    "M.BT.1.1": r"""\[\begin{aligned} Y := \{ z \in X : \varphi(z) \} &\implies \forall z : \bigl( z \in Y \iff (z \in X \wedge \varphi(z)) \bigr) \wedge Y \subseteq X && [\text{M.BT.1.1}] \\ \forall z : \bigl( z \in Y_1 \iff z \in Y_2 \bigr) &\implies Y_1 = Y_2 && [\text{M.BT.1.1}] \quad \blacksquare \end{aligned}\]""",

    "M.BT.2.1": r"""\[\begin{aligned} \mathfrak{U} \subseteq \mathcal{P}(\mathcal{P}(\mathfrak{B})) \wedge U_a := \{ \mathfrak{u} \in \mathfrak{U} : a \in \mathfrak{u} \} &\implies S := \mathfrak{U} \wedge \iota(a) := U_a \wedge \iota(\mathcal{K}) = S && [\text{M.BT.1.1}] \\ a \Delta b \in \mathfrak{u} \iff \bigl( (a \in \mathfrak{u} \wedge b \notin \mathfrak{u}) \vee (a \notin \mathfrak{u} \wedge b \in \mathfrak{u}) \bigr) \wedge \bigl( a \cap b \in \mathfrak{u} \iff (a \in \mathfrak{u} \wedge b \in \mathfrak{u}) \bigr) &\implies \iota(a \Delta b) = \iota(a) \Delta \iota(b) \wedge \iota(a \cap b) = \iota(a) \cap \iota(b) && [\text{M.BT.2.1}] \\ \iota(a) = \iota(b) \iff \forall \mathfrak{u} : \bigl( a \in \mathfrak{u} \iff b \in \mathfrak{u} \bigr) &\iff a = b && [\text{M.BT.2.1}] \quad \blacksquare \end{aligned}\]""",

    "M.BT.2.2": r"""\[\begin{aligned} \forall z : P(z) \neq 0 \wedge \deg P \ge 1 &\implies \bigl( |z| \to \infty \implies |P(z)| \to \infty \bigr) \implies \exists m > 0, \forall z : |P(z)| \ge m && [\text{M.BT.2.2}] \\ Q := P^{-1} \wedge Q \in C^\omega(\mathbb{C}) \wedge \partial_{\bar{z}} Q = -\bar{P}'/\bar{P}^2 = 0 &\implies \partial_z Q = 0 \implies \forall z : Q(z) = Q(0) && [\text{M.BT.2.2}] \\ Q \in C^\omega(\mathbb{C}) \wedge \forall z : Q(z) = Q(0) \wedge P Q = 1 &\implies \deg P = 0 \wedge \deg P \ge 1 \implies \bot && [\text{M.BT.2.2}] \quad \blacksquare \end{aligned}\]""",

    "M.BT.3.1": r"""\[\begin{aligned} \dim \ker T = k \wedge \forall j \le k : T e_j = 0 \wedge V = \operatorname{span}\{ e_1, \dots, e_k, f_1, \dots, f_r \} &\implies \dim V = k + r && [\text{M.BT.3.1}] \\ \sum_{j=1}^{r} c_j T f_j = 0 \iff T\Bigl( \sum_{j=1}^{r} c_j f_j \Bigr) = 0 \iff \sum_{j=1}^{r} c_j f_j \in \ker T &\implies \forall j : c_j = 0 \implies \dim \operatorname{im} T = r && [\text{M.BT.3.1}] \\ \dim \ker T + \dim \operatorname{im} T = k + r &\implies \dim \ker T + \dim \operatorname{im} T = \dim V && [\text{M.BT.3.1}] \quad \blacksquare \end{aligned}\]""",

    "M.BT.3.2": r"""\[\begin{aligned} \mu_1, \mu_2 : \mathcal{B}(G) \to [0,1] \wedge \mu_i(G) = 1 \wedge \forall g, \forall A : \mu_i(gA) = \mu_i(A) &\implies \mu_1 = \mu_2 && [\text{M.BT.3.2}] \\ |G| = \aleph_0 \wedge \mu_\star(\{x\}) = \mu_\star(\{gx\}) &\implies \forall n \in \tau_+ : n\,\mu_\star(\{x\}) = \mu_\star(G) = 1 \implies \mu_\star(\{x\}) = \tfrac{1}{n} \implies \mu_\star(\{x\}) = 0 && [\text{A.3}, \text{M.BT.3.2}] \\ \exists!\, \mu_\star : \mu_\star(G) = 1 \wedge \mu_\star(gA) = \mu_\star(A) &\implies \forall x \in G : \mu_\star(\{x\}) = 0 && [\text{M.BT.3.2}] \quad \blacksquare \end{aligned}\]""",

    "M.BT.3.3": r"""\[\begin{aligned} \exists \lambda \in \mathbb{C} : W_\lambda := \ker(T - \lambda \mathrm{id}_V) \neq \{0\} \wedge \forall U \in \mathrm{Aut}(V) : [T, U] = 0 &\implies \forall U : U W_\lambda \subseteq W_\lambda && [\text{M.BT.2.2}, \text{M.BT.3.3}] \\ \forall W : \bigl( U W \subseteq W \implies W \in \{0, V\} \bigr) \wedge W_\lambda \neq \{0\} &\implies W_\lambda = V \implies T = \lambda \mathrm{id}_V && [\text{M.BT.3.3}] \\ \forall U \in \mathrm{Aut}(V) : [T, U] = 0 &\implies \exists \lambda \in \mathbb{C} : T = \lambda \mathrm{id}_V && [\text{M.BT.3.3}] \quad \blacksquare \end{aligned}\]""",

    # ---------------------------------------------------------------- QB
    "M.QB.0.1": r"""\[\begin{aligned} \mathrm{Ad}_U X := U X U^\dagger \wedge \mathrm{Ad}_U([X, Y]) = [\mathrm{Ad}_U X, \mathrm{Ad}_U Y] \wedge \dim_{\mathbb{R}} \mathfrak{su}(2) = 3 &\implies \mathrm{Ad}_U \in \mathrm{GL}(3, \mathbb{R}) \wedge \det \mathrm{Ad}_U = \pm 1 && [\text{M.BT.3.1}] \\ \theta \mapsto \det \mathrm{Ad}_{e^{i\theta(\hat{n} \cdot \sigma)}} \in \{\pm 1\} \wedge \det \mathrm{Ad}_{I_2} = 1 &\implies \det \mathrm{Ad}_U = 1 \implies \mathrm{Ad}_U \in \mathrm{SO}(3) && [\text{M.BT.3.1}] \\ \mathrm{Ad}_U = I_3 \iff \forall X \in \mathfrak{su}(2) : [U, X] = 0 &\iff U \in \{ \pm I_2 \} \wedge \forall R \in \mathrm{SO}(3), \exists U : R = \mathrm{Ad}_U && [\text{M.BT.3.3}] \quad \blacksquare \end{aligned}\]""",

    "M.QB.2.1": r"""\[\begin{aligned} \nu : M \to S^2 \wedge K\, dA = \nu^* \omega_{S^2} &\implies \int_M K\, dA = 4\pi \deg \nu && [\text{M.QB.2.1}] \\ \deg \nu = \tfrac{1}{2} \chi(M) &\implies \int_M K\, dA = 2\pi \chi(M) && [\text{M.QB.2.1}] \quad \blacksquare \end{aligned}\]""",

    "M.QB.2.2": r"""\[\begin{aligned} g(x) := f(x) - f(a) - \frac{f(b) - f(a)}{b - a}(x - a) &\implies g(a) = g(b) = 0 && [\text{M.QB.2.2}] \\ g(a) = g(b) = 0 \wedge g \in C^0([a, b]) \cap C^1((a, b)) &\implies \exists c \in (a, b) : g'(c) = 0 && [\text{M.QB.2.2}] \\ g'(c) = f'(c) - \frac{f(b) - f(a)}{b - a} = 0 &\implies f'(c) = \frac{f(b) - f(a)}{b - a} && [\text{M.QB.2.2}] \quad \blacksquare \end{aligned}\]""",

    "M.QB.2.3": r"""\[\begin{aligned} n = 1 \wedge \sum_{i=1}^{1} p_i = 1 &\implies f\Bigl( \sum_{i=1}^{1} p_i x_i \Bigr) = f(x_1) = \sum_{i=1}^{1} p_i f(x_i) && [\text{M.QB.2.3}] \\ q_i := \frac{p_i}{1 - p_{n+1}} \wedge \sum_{i=1}^{n} q_i = 1 \wedge \sum_{i=1}^{n+1} p_i x_i = (1 - p_{n+1}) \sum_{i=1}^{n} q_i x_i + p_{n+1} x_{n+1} &\implies f\Bigl( \sum_{i=1}^{n+1} p_i x_i \Bigr) \le (1 - p_{n+1}) f\Bigl( \sum_{i=1}^{n} q_i x_i \Bigr) + p_{n+1} f(x_{n+1}) && [\text{M.QB.2.3}] \\ f\Bigl( \sum_{i=1}^{n} q_i x_i \Bigr) \le \sum_{i=1}^{n} q_i f(x_i) &\implies f\Bigl( \sum_{i=1}^{n+1} p_i x_i \Bigr) \le \sum_{i=1}^{n+1} p_i f(x_i) && [\text{A.3}, \text{M.QB.2.3}] \quad \blacksquare \end{aligned}\]""",

    # ---------------------------------------------------------------- BO
    "M.BO.0.1": r"""\[\begin{aligned} \nabla_\lambda R^\rho{}_{\sigma\mu\nu} + \nabla_\mu R^\rho{}_{\sigma\nu\lambda} + \nabla_\nu R^\rho{}_{\sigma\lambda\mu} = 0 \wedge \nabla_\lambda g_{\mu\nu} = 0 &\implies \nabla^\mu R_{\mu\nu} = \tfrac{1}{2}\nabla_\nu R && [\text{M.BO.0.1}] \\ \nabla^\mu\bigl( R_{\mu\nu} - \tfrac{1}{2} g_{\mu\nu} R \bigr) = \nabla^\mu R_{\mu\nu} - \tfrac{1}{2}\nabla_\nu R &= \tfrac{1}{2}\nabla_\nu R - \tfrac{1}{2}\nabla_\nu R = 0 && [\text{M.BO.0.1}] \quad \blacksquare \end{aligned}\]""",

    "M.BO.1.1": r"""\[\begin{aligned} (x + y)\sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k} &= \sum_{k=0}^{n} \binom{n}{k} x^{k+1} y^{n-k} + \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k+1} && [\text{M.BO.1.1}] \\ \binom{n}{k-1} + \binom{n}{k} = \binom{n+1}{k} &\implies (x + y)^{n+1} = \sum_{k=0}^{n+1} \binom{n+1}{k} x^k y^{n+1-k} && [\text{M.BO.1.1}] \\ n = 0 \wedge (x + y)^0 = 1 = \binom{0}{0} &\implies \forall n \in \tau : (x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k} && [\text{A.3}, \text{M.BO.1.1}] \quad \blacksquare \end{aligned}\]""",

    "M.BO.1.2": r"""\[\begin{aligned} \forall g \in G : |gH| = |H| \wedge \bigl( g_1 H \cap g_2 H \neq \emptyset \implies g_1 H = g_2 H \bigr) &\implies G = \bigsqcup_{j=1}^{m} g_j H && [\text{M.BO.1.2}] \\ |G| = \sum_{j=1}^{m} |g_j H| = m\,|H| &\implies \exists m \in \tau_+ : |G| = m\,|H| && [\text{M.BO.1.2}] \quad \blacksquare \end{aligned}\]""",

    "M.BO.4.1": r"""\[\begin{aligned} X_i = \sum_{j} a_{ij} \mathbf{1}_{A_{ij}} &\implies \mathbb{E}\Bigl[ \sum_{i=1}^{n} X_i \Bigr] = \sum_{i=1}^{n} \sum_{j} a_{ij} \mathbb{P}(A_{ij}) = \sum_{i=1}^{n} \mathbb{E}[X_i] && [\text{M.BO.4.1}] \\ \mathbb{E}[S_n + X_{n+1}] = \mathbb{E}[S_n] + \mathbb{E}[X_{n+1}] &\implies \mathbb{E}\Bigl[ \sum_{i=1}^{n+1} X_i \Bigr] = \sum_{i=1}^{n+1} \mathbb{E}[X_i] \wedge \mathbb{E}\Bigl[ \sum_{i=1}^{1} X_i \Bigr] = \mathbb{E}[X_1] && [\text{A.3}, \text{M.BO.4.1}] \quad \blacksquare \end{aligned}\]""",

    "M.BO.4.2": r"""\[\begin{aligned} (X \implies P) \iff \neg(X \wedge \neg P) \iff \neg(\neg P \wedge X) &\iff (\neg P \implies \neg X) && [\text{M.BO.4.2}] \quad \blacksquare \end{aligned}\]""",

    # ---------------------------------------------------------------- FR
    "M.FR.1.1": r"""\[\begin{aligned} \dim_F K = n \wedge (f_1, \dots, f_n) \subseteq K \wedge \dim_K L = m \wedge (e_1, \dots, e_m) \subseteq L &\implies L = \Bigl\{ \sum_{i=1}^{m} \sum_{j=1}^{n} c_{ij}\, e_i f_j \Bigr\} && [\text{M.FR.1.1}] \\ \sum_{i=1}^{m} \Bigl( \sum_{j=1}^{n} c_{ij} f_j \Bigr) e_i = 0 &\implies \forall i : \sum_{j=1}^{n} c_{ij} f_j = 0 \implies \forall i, j : c_{ij} = 0 && [\text{M.FR.1.1}] \\ \dim_F L = m n = \dim_K L \cdot \dim_F K &\implies [L : F] = [L : K] \cdot [K : F] && [\text{M.FR.1.1}] \quad \blacksquare \end{aligned}\]""",

    # ---------------------------------------------------------------- HD
    "M.HD.8.1": r"""\[\begin{aligned} n = \prod_{i=1}^{k} p_i = \prod_{j=1}^{l} q_j \wedge \mathrm{prim}(p_1) \wedge \mathrm{prim}(q_{j_0}) &\implies p_1 \mid n \implies \exists j_0 : p_1 = q_{j_0} && [\text{M.HD.8.1}] \\ n/p_1 = \prod_{i=2}^{k} p_i = \prod_{j \neq j_0} q_j \wedge \bigl( \forall m < n : \exists!\, (k', p'_1 \le \dots \le p'_{k'}) : m = \prod_{i=1}^{k'} p'_i \bigr) &\implies k - 1 = l - 1 \wedge \{ p_2, \dots, p_k \} = \{ q_j : j \neq j_0 \} && [\text{A.3}, \text{M.HD.8.1}] \\ \forall n \in \tau_{\ge 2} : \exists!\, (k, p_1 \le \dots \le p_k) : n = \prod_{i=1}^{k} p_i &\wedge \forall i : \mathrm{prim}(p_i) && [\text{M.HD.8.1}] \quad \blacksquare \end{aligned}\]""",
}