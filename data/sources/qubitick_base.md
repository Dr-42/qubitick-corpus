A.1 [\mathfrak{E}]
Stmt: \langle \mathfrak{E}, \Delta, \cap, \emptyset, \mathcal{K} \rangle \wedge \mathbb{E} \subseteq \mathfrak{E} \wedge |\mathbb{E}| = \aleph_0 \wedge \mathbb{V} \neq \emptyset \wedge \pi : \mathbb{E} \to (\mathbb{V} \times \mathbb{V}) \setminus \Delta_{\mathbb{V}} \wedge \mathfrak{E}_{<\omega} := \langle \mathbb{E} \rangle_{\Delta} \wedge \forall a,b,c \in \mathfrak{E} : \Bigl[ (a \Delta b) \Delta c = a \Delta (b \Delta c) \wedge (a \cap b) \cap c = a \cap (b \cap c) \wedge a \Delta \emptyset = a \wedge a \Delta a = \emptyset \wedge a \cap \mathcal{K} = a \wedge \mathcal{K} \cap a = a \wedge a \cap a = a \wedge a \cap (b \Delta c) = (a \cap b) \Delta (a \cap c) \wedge (a \Delta b) \cap c = (a \cap c) \Delta (b \cap c) \Bigr] \wedge \forall e,e' \in \mathbb{E} : \Bigl[ e \neq \emptyset \wedge (\forall x \in \mathfrak{E} : x \cap e = x \implies (x = \emptyset \vee x = e)) \wedge (e \neq e' \implies e \cap e' = \emptyset) \Bigr]

A.2 [\Phi_0]
Stmt: \forall (p,q) \in (\mathbb{V} \times \mathbb{V}) \setminus \Delta_{\mathbb{V}} : C(p,q) = 1 \cdot \mathfrak{q} \wedge \Phi_0 := \{0, \pi\} \wedge \forall x : \bigl( x \in \Phi_0 \iff (x = 0 \vee x = \pi) \bigr) \wedge \sigma(0) = +1 \wedge \sigma(\pi) = -1 \wedge (0 \perp \pi) \wedge (1 \neq \mathcal{K})

A.3 [\tau,\mathfrak{L}]
Stmt: \langle \tau, \tau_0, {}^+ \rangle \wedge \mathcal{R} : \tau \to \mathfrak{E}_{<\omega} \wedge \mathcal{E}_{\mathcal{R}} \subseteq \mathcal{K} \wedge \mathfrak{L} \in \mathfrak{E} \wedge \mathfrak{L} : \tau \to \mathfrak{E}_{<\omega} \wedge (\neg \exists t \in \tau : {}^+t = \tau_0) \wedge \forall t,s \in \tau : ({}^+t = {}^+s \implies t = s) \wedge \forall P \subseteq \tau : \Bigl[ \bigl( \tau_0 \in P \wedge \forall t \in \tau : (t \in P \implies {}^+t \in P) \bigr) \implies P = \tau \Bigr] \wedge \mathfrak{L}(\tau_0) = \emptyset \wedge \forall t \in \tau : \mathfrak{L}({}^+t) = \mathfrak{L}(t) \Delta \bigl( \mathcal{R}(t) \cap (\mathcal{K} \Delta \mathfrak{L}(t)) \bigr) \wedge \forall a \in \mathfrak{E}_{<\omega} : \bigl( a \cap \mathfrak{L} = a \iff \exists t \in \tau : a \cap \mathfrak{L}(t) = a \bigr) \wedge \mathfrak{L} = \bigvee_{t \in \tau} \mathfrak{L}(t)

A.4 [\|\cdot\|]
Stmt: \forall x \in \mathfrak{E}_{<\omega} : \Bigl[ x \cap \mathfrak{L} = x \implies \bigl( \|x\| = \tau_0 \iff x \cap \mathfrak{L}(\tau_0) = x \bigr) \Bigr] \wedge \forall x \in \mathfrak{E}_{<\omega}, \forall t \in \tau : \Bigl[ x \cap \mathfrak{L} = x \implies \bigl( \|x\| = {}^+t \iff (x \cap \mathfrak{L}({}^+t) = x \wedge \neg(x \cap \mathfrak{L}(t) = x)) \bigr) \Bigr]

A.5 [\infty_{\mathfrak{E}}]
Stmt: \infty_{\mathfrak{E}} := \mathcal{K} \Delta \mathfrak{L} \wedge \neg(\mathcal{K} \cap \mathfrak{L} = \mathcal{K}) \wedge \forall e \in \mathbb{E} : \bigl( e \cap \mathfrak{L} = e \vee e \cap \mathfrak{L} = \emptyset \bigr)

A.6 [\mathcal{U}_\odot]
Stmt: \mathcal{U}_\odot = \mathfrak{L}_\odot \wedge \mathcal{U}_\odot \in \mathfrak{S}(\mathfrak{L}) \wedge \exists l,m \in \mathfrak{S}(\mathfrak{L}) : l \neq m \wedge \Bigl[ \bigl( \mathcal{U}_\odot \notin \mathfrak{S}(\mathfrak{L}) \vee \neg \exists l,m \in \mathfrak{S}(\mathfrak{L}) : l \neq m \bigr) \implies \neg \bigwedge_{k=1}^{6} \mathrm{A}.k \Bigr]
A.1 [\mathfrak{E}]
Stmt: \langle \mathfrak{E}, \Delta, \cap, \emptyset, \mathcal{K} \rangle \wedge \mathbb{E} \subseteq \mathfrak{E} \wedge |\mathbb{E}| = \aleph_0 \wedge \mathbb{V} \neq \emptyset \wedge \pi : \mathbb{E} \to (\mathbb{V} \times \mathbb{V}) \setminus \Delta_{\mathbb{V}} \wedge \mathfrak{E}_{<\omega} := \langle \mathbb{E} \rangle_{\Delta} \wedge \forall a,b,c \in \mathfrak{E} : \Bigl[ (a \Delta b) \Delta c = a \Delta (b \Delta c) \wedge (a \cap b) \cap c = a \cap (b \cap c) \wedge a \Delta \emptyset = a \wedge a \Delta a = \emptyset \wedge a \cap \mathcal{K} = a \wedge \mathcal{K} \cap a = a \wedge a \cap a = a \wedge a \cap (b \Delta c) = (a \cap b) \Delta (a \cap c) \wedge (a \Delta b) \cap c = (a \cap c) \Delta (b \cap c) \Bigr] \wedge \forall e,e' \in \mathbb{E} : \Bigl[ e \neq \emptyset \wedge (\forall x \in \mathfrak{E} : x \cap e = x \implies (x = \emptyset \vee x = e)) \wedge (e \neq e' \implies e \cap e' = \emptyset) \Bigr]

A.2 [\Phi_0]
Stmt: \forall (p,q) \in (\mathbb{V} \times \mathbb{V}) \setminus \Delta_{\mathbb{V}} : C(p,q) = 1 \cdot \mathfrak{q} \wedge \Phi_0 := \{0, \pi\} \wedge \forall x : \bigl( x \in \Phi_0 \iff (x = 0 \vee x = \pi) \bigr) \wedge \sigma(0) = +1 \wedge \sigma(\pi) = -1 \wedge (0 \perp \pi) \wedge (1 \neq \mathcal{K})

A.3 [\tau,\mathfrak{L}]
Stmt: \langle \tau, \tau_0, {}^+ \rangle \wedge \mathcal{R} : \tau \to \mathfrak{E}_{<\omega} \wedge \mathcal{E}_{\mathcal{R}} \subseteq \mathcal{K} \wedge \mathfrak{L} \in \mathfrak{E} \wedge \mathfrak{L} : \tau \to \mathfrak{E}_{<\omega} \wedge (\neg \exists t \in \tau : {}^+t = \tau_0) \wedge \forall t,s \in \tau : ({}^+t = {}^+s \implies t = s) \wedge \forall P \subseteq \tau : \Bigl[ \bigl( \tau_0 \in P \wedge \forall t \in \tau : (t \in P \implies {}^+t \in P) \bigr) \implies P = \tau \Bigr] \wedge \mathfrak{L}(\tau_0) = \emptyset \wedge \forall t \in \tau : \mathfrak{L}({}^+t) = \mathfrak{L}(t) \Delta \bigl( \mathcal{R}(t) \cap (\mathcal{K} \Delta \mathfrak{L}(t)) \bigr) \wedge \forall a \in \mathfrak{E}_{<\omega} : \bigl( a \cap \mathfrak{L} = a \iff \exists t \in \tau : a \cap \mathfrak{L}(t) = a \bigr) \wedge \mathfrak{L} = \bigvee_{t \in \tau} \mathfrak{L}(t)

A.4 [\|\cdot\|]
Stmt: \forall x \in \mathfrak{E}_{<\omega} : \Bigl[ x \cap \mathfrak{L} = x \implies \bigl( \|x\| = \tau_0 \iff x \cap \mathfrak{L}(\tau_0) = x \bigr) \Bigr] \wedge \forall x \in \mathfrak{E}_{<\omega}, \forall t \in \tau : \Bigl[ x \cap \mathfrak{L} = x \implies \bigl( \|x\| = {}^+t \iff (x \cap \mathfrak{L}({}^+t) = x \wedge \neg(x \cap \mathfrak{L}(t) = x)) \bigr) \Bigr]

A.5 [\infty_{\mathfrak{E}}]
Stmt: \infty_{\mathfrak{E}} := \mathcal{K} \Delta \mathfrak{L} \wedge \neg(\mathcal{K} \cap \mathfrak{L} = \mathcal{K}) \wedge \forall e \in \mathbb{E} : \bigl( e \cap \mathfrak{L} = e \vee e \cap \mathfrak{L} = \emptyset \bigr)

A.6 [\mathcal{U}_\odot]
Stmt: \mathcal{U}_\odot = \mathfrak{L}_\odot \wedge \mathcal{U}_\odot \in \mathfrak{S}(\mathfrak{L}) \wedge \exists l,m \in \mathfrak{S}(\mathfrak{L}) : l \neq m \wedge \Bigl[ \bigl( \mathcal{U}_\odot \notin \mathfrak{S}(\mathfrak{L}) \vee \neg \exists l,m \in \mathfrak{S}(\mathfrak{L}) : l \neq m \bigr) \implies \neg \bigwedge_{k=1}^{6} \mathrm{A}.k \Bigr]
D.BT.1.1 [\mathbb{Z},\mathbb{Q}]
Type: \mathbb{Z}, \mathbb{Q} : \mathbf{Set} \wedge \Delta_{m-1}(\mathbb{Q}) \subset \mathbb{Q}^m
Sema: \bigl( (a,b) \sim_{\mathbb{Z}} (c,d) :\iff a + d = b + c \bigr) \wedge \mathbb{Z} := (\tau \times \tau) / {\sim_{\mathbb{Z}}} \wedge \bigl( (p,q) \sim_{\mathbb{Q}} (r,s) :\iff p \cdot s = q \cdot r \bigr) \wedge \mathbb{Q} := (\mathbb{Z} \times (\mathbb{Z} \setminus \{0\})) / {\sim_{\mathbb{Q}}} \wedge \Delta_{m-1}(\mathbb{Q}) := \Bigl\{ s \in \mathbb{Q}_{\ge 0}^m : \sum_{j=1}^{m} s_j = 1 \Bigr\}

D.BT.1.2 [D_\tau]
Type: D_\tau : \tau_+ \to \mathbb{Q}_{>0}
Sema: \forall n \in \tau_+ : D_\tau(n) := \frac{S_\Xi(n)}{n}

D.BT.1.3 [\mathfrak{G}_{<\omega}]
Type: \mathfrak{G}_{<\omega} : \mathbf{Set}
Sema: \mathfrak{G}_{<\omega} := \Bigl\{ (V_G, E_G) : V_G \subseteq \mathbb{V} \wedge |V_G| < \aleph_0 \wedge E_G \subseteq (V_G \times V_G) \setminus \Delta_{V_G} \wedge \neg \exists k \in \tau_+, \exists (v_0, \dots, v_k) \in V_G^{k+1} : \bigl( v_0 = v_k \wedge \forall j < k : (v_j, v_{j+1}) \in E_G \bigr) \Bigr\}

D.BT.1.4 [\partial_s,\mathcal{F}]
Type: \partial_s : \mathfrak{G}_{<\omega} \to \mathbb{Q}[\mathbb{V}] \wedge \mathcal{F} \subseteq \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G}
Sema: \partial_s G := \sum_{(u,v) \in E_G} s(u,v)(v - u) \wedge V_G^{\partial} := \{ v \in V_G : (\partial_s G)_v \neq 0 \} \wedge V_G^\circ := V_G \setminus V_G^{\partial} \wedge \bigl( \mathcal{F}(G,s) :\iff \forall v \in V_G^\circ : (\partial_s G)_v = 0 \bigr)

D.BT.1.5 [\sim_\partial,\Delta|\mathfrak{L}|]
Type: (\sim_\partial) \subseteq \Bigl( \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G} \Bigr)^2 \wedge \Delta|\mathfrak{L}| : \mathfrak{G}_{<\omega}^2 \to \mathbb{Z}
Sema: \bigl( (G_1, s_1) \sim_\partial (G_2, s_2) :\iff \mathcal{F}(G_1, s_1) \wedge \mathcal{F}(G_2, s_2) \wedge \partial_{s_1} G_1 = \partial_{s_2} G_2 \bigr) \wedge \Delta|\mathfrak{L}|(G_1, G_2) := |E_{G_1}| - |E_{G_2}|

D.BT.1.6 [\Omega_N]
Type: \mathcal{C} : \tau \times \mathbb{Q}[\mathbb{V}] \to \mathbf{Set} \wedge \Omega : \tau \times \mathbb{Q}[\mathbb{V}] \to \tau
Sema: \mathcal{C}_N(\beta) := \bigl\{ G \in \mathfrak{G}_{<\omega} : |E_G| \le N \wedge \exists s \in \mathbb{Q}_{>0}^{E_G} : (\mathcal{F}(G,s) \wedge \partial_s G = \beta) \bigr\} \wedge \Omega_N(\beta) := |\mathcal{C}_N(\beta)|

D.BT.1.7 [\circ,\Omega^\perp]
Type: (\circ) : \Bigl( \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G} \Bigr)^2 \rightharpoonup \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G} \wedge \Omega_{N_1, N_2}^{\perp} : \mathbb{Q}[\mathbb{V}]^2 \to \tau
Sema: \bigl( \partial_{s_1} G_1 = M - A \wedge \partial_{s_2} G_2 = B - M \wedge V_{G_1}^\circ \cap V_{G_2}^\circ = \emptyset \wedge E_{G_1} \cap E_{G_2} = \emptyset \bigr) \implies (G_2, s_2) \circ (G_1, s_1) := \bigl( (V_{G_1} \cup V_{G_2}, E_{G_1} \sqcup E_{G_2}),\, s_1 \sqcup s_2 \bigr) \wedge \Omega_{N_1, N_2}^{\perp}(\beta_1, \beta_2) := \bigl|\{ (G_1, G_2) \in \mathcal{C}_{N_1}(\beta_1) \times \mathcal{C}_{N_2}(\beta_2) : V_{G_1}^\circ \cap V_{G_2}^\circ = \emptyset \wedge E_{G_1} \cap E_{G_2} = \emptyset \}\bigr|

T.BT.1.1 [\mathbb{Q}]
Stmt: \tau \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \wedge \forall x,y,z \in \mathbb{Q} : \bigl( (x \neq 0 \implies \exists!\, x^{-1} \in \mathbb{Q} : x \cdot x^{-1} = 1) \wedge (x \le y \implies x + z \le y + z) \wedge (0 \le x \wedge 0 \le y \implies 0 \le x \cdot y) \bigr)
Proof:
\[\begin{aligned}
(\tau, +, \cdot, \tau_0, {}^+\tau_0, \le) &\cong (\mathbb{N}, +, \cdot, 0, 1, \le) && [\text{D.BT.0.5}, \text{T.BT.0.2}] \\
\mathbb{Z} = (\tau \times \tau) / {\sim_{\mathbb{Z}}} &\implies \tau \hookrightarrow \mathbb{Z} && [\text{D.BT.1.1}, \text{ZFC}] \\
\mathbb{Q} = (\mathbb{Z} \times (\mathbb{Z} \setminus \{0\})) / {\sim_{\mathbb{Q}}} &\implies \tau \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} && [\text{D.BT.1.1}, \text{ZFC}] \quad \blacksquare
\end{aligned}\]

T.BT.1.2 [D_\tau]
Stmt: \forall n \in \tau_+ : D_\tau(n) = 2^{n+1}
Proof:
\[\begin{aligned}
D_\tau(n) &= \frac{S_\Xi(n)}{n} = \frac{n \cdot 2^{n+1}}{n} = 2^{n+1} && [\text{T.BT.0.4}, \text{D.BT.1.2}, \text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.BT.1.3 [\Omega_N]
Stmt: \forall V_0 = \{a,b,c,d,e,f\} \subseteq \mathbb{V} : \Bigl[ |V_0| = 6 \wedge E_1 := \{(a,b),(b,c),(b,d),(c,e),(d,e),(e,f)\} \wedge E_2 := \{(a,b),(b,e),(e,f)\} \wedge G_1 := (V_0, E_1) \wedge G_2 := (\{a,b,e,f\}, E_2) \wedge \beta := f - a \implies \bigl( \neg \exists w \in \tau_+^{E_1} : \partial_w G_1 = \beta \bigr) \wedge \bigl( \forall p \in \mathbb{Q} \cap (0,1) : s_1 := (1,p,1-p,p,1-p,1) \wedge s_2 := (1,1,1) \implies (G_1, s_1) \sim_\partial (G_2, s_2) \bigr) \wedge \bigl( \Delta|\mathfrak{L}|(G_1, G_2) = 3 \wedge \forall N \ge 6 : \Omega_N(\beta) \ge 2 \bigr) \Bigr]
Proof:
\[\begin{aligned}
\partial_w G_1 = f - a &\implies (\partial_w G_1)_a = -w(a,b) = -1 \implies w(a,b) = 1 && [\text{D.BT.1.4}] \\
(\partial_w G_1)_b = 0 &\implies w(a,b) - w(b,c) - w(b,d) = 0 \implies w(b,c) + w(b,d) = 1 && [\text{D.BT.1.4}] \\
w(b,c), w(b,d) \in \tau_+ &\implies w(b,c) + w(b,d) \ge 2 > 1 \implies \bot && [\text{T.BT.0.2}] \\
\partial_{s_1} G_1 &= (b - a) + p(c - b) + (1 - p)(d - b) + p(e - c) + (1 - p)(e - d) + (f - e) = f - a && [\text{D.BT.1.4}, \text{T.BT.1.1}] \\
\partial_{s_2} G_2 &= (b - a) + (e - b) + (f - e) = f - a = \partial_{s_1} G_1 \implies (G_1, s_1) \sim_\partial (G_2, s_2) && [\text{D.BT.1.5}] \\
\Delta|\mathfrak{L}|(G_1, G_2) &= |E_1| - |E_2| = 6 - 3 = 3 \wedge (N \ge 6 \implies \{G_1, G_2\} \subseteq \mathcal{C}_N(\beta) \implies \Omega_N(\beta) \ge 2) && [\text{D.BT.1.5}, \text{D.BT.1.6}] \quad \blacksquare
\end{aligned}\]

T.BT.1.4 [\circ]
Stmt: \bigl( \partial_{s_1} G_1 = M - A \wedge \partial_{s_2} G_2 = B - M \wedge V_{G_1}^\circ \cap V_{G_2}^\circ = \emptyset \wedge E_{G_1} \cap E_{G_2} = \emptyset \wedge \mathcal{F}(G_1, s_1) \wedge \mathcal{F}(G_2, s_2) \bigr) \implies \Bigl[ \mathcal{F}\bigl( (G_2, s_2) \circ (G_1, s_1) \bigr) \wedge \partial_{s_1 \sqcup s_2}(G_1 \cup G_2) = B - A \wedge |E_{G_1} \sqcup E_{G_2}| = |E_{G_1}| + |E_{G_2}| \wedge \bigl( (G_1, s_1) \sim_\partial (G_1', s_1') \wedge (G_2, s_2) \sim_\partial (G_2', s_2') \implies (G_2, s_2) \circ (G_1, s_1) \sim_\partial (G_2', s_2') \circ (G_1', s_1') \bigr) \wedge \Omega_{N_1 + N_2}(B - A) \ge \Omega_{N_1, N_2}^{\perp}(M - A, B - M) \Bigr]
Proof:
\[\begin{aligned}
\partial_{s_1 \sqcup s_2}(G_1 \cup G_2) &= \sum_{e \in E_{G_1}} s_1(e)\,\partial e + \sum_{e \in E_{G_2}} s_2(e)\,\partial e = (M - A) + (B - M) = B - A && [\text{D.BT.1.4}, \text{D.BT.1.7}] \\
V_{G_1 \cup G_2}^\circ &= V_{G_1}^\circ \cup V_{G_2}^\circ \cup \operatorname{supp}(M) \implies \forall v \in V_{G_1 \cup G_2}^\circ : (\partial_{s_1 \sqcup s_2}(G_1 \cup G_2))_v = 0 && [\text{D.BT.1.4}] \\
\partial(G_2' \circ G_1') &= (B - M) + (M - A) = B - A = \partial(G_2 \circ G_1) \implies (G_2 \circ G_1) \sim_\partial (G_2' \circ G_1') && [\text{D.BT.1.5}] \\
(|E_{G_1}| \le N_1 \wedge |E_{G_2}| \le N_2) &\implies |E_{G_1} \sqcup E_{G_2}| \le N_1 + N_2 \implies \Omega_{N_1 + N_2}(B - A) \ge \Omega_{N_1, N_2}^{\perp}(M - A, B - M) && [\text{D.BT.1.6}, \text{D.BT.1.7}] \quad \blacksquare
\end{aligned}\]
D.BT.2.1 [\mathfrak{B}_\omega]
Type: \mathbb{E}_{\mathfrak{L}} \subseteq \mathbb{E} \wedge \mathfrak{B}_\omega(\mathfrak{L}) \subseteq \mathfrak{E}
Sema: \mathbb{E}_{\mathfrak{L}} := \{ e \in \mathbb{E} : e \subseteq \mathfrak{L} \} \wedge \mathfrak{B}_\omega(\mathfrak{L}) := \{ a \in \mathfrak{E} : a \subseteq \mathfrak{L} \wedge (a \in \mathfrak{E}_{<\omega} \vee (\mathfrak{L} \Delta a) \in \mathfrak{E}_{<\omega}) \}

D.BT.2.2 [\widehat{\mathfrak{L}}]
Type: \mathfrak{U} : \mathbf{Set} \to \mathbf{Set} \wedge \widehat{\mathfrak{L}} : \mathbf{Set} \wedge \mathcal{T}_{\mathrm{St}} \subseteq \mathcal{P}(\widehat{\mathfrak{L}})
Sema: \mathfrak{U}(\mathfrak{B}) := \Bigl\{ \mathfrak{u} \subset \mathfrak{B} : \emptyset \notin \mathfrak{u} \wedge \forall a,b \in \mathfrak{B} : \bigl[ (a \in \mathfrak{u} \wedge b \in \mathfrak{u} \implies a \cap b \in \mathfrak{u}) \wedge (a \in \mathfrak{u} \wedge a \subseteq b \implies b \in \mathfrak{u}) \wedge (a \in \mathfrak{u} \vee (\mathfrak{L} \Delta a) \in \mathfrak{u}) \bigr] \Bigr\} \wedge \widehat{\mathfrak{L}} := \mathfrak{U}(\mathfrak{B}_\omega(\mathfrak{L})) \wedge \mathfrak{u}_e := \{ a \in \mathfrak{B}_\omega(\mathfrak{L}) : e \subseteq a \} \wedge \mathfrak{u}_\infty := \{ a \in \mathfrak{B}_\omega(\mathfrak{L}) : (\mathfrak{L} \Delta a) \in \mathfrak{E}_{<\omega} \} \wedge U_a := \{ \mathfrak{u} \in \widehat{\mathfrak{L}} : a \in \mathfrak{u} \} \wedge \mathcal{T}_{\mathrm{St}} := \langle \{ U_a : a \in \mathfrak{B}_\omega(\mathfrak{L}) \} \rangle

D.BT.2.3 [\mathbb{R},S_N]
Type: \mathbb{R} : \mathbf{Set} \wedge \Delta_{m-1}(\mathbb{R}) \subset \mathbb{R}^m \wedge S_N : \mathbb{Q}[\mathbb{V}] \to \mathbb{R}_{\ge 0}
Sema: \mathbb{R} := \Bigl\{ L \subset \mathbb{Q} : L \neq \emptyset \wedge L \neq \mathbb{Q} \wedge \bigl( \forall x \in L, \forall y \in \mathbb{Q} : y < x \implies y \in L \bigr) \wedge \bigl( \forall x \in L, \exists z \in L : x < z \bigr) \Bigr\} \wedge \Delta_{m-1}(\mathbb{R}) := \Bigl\{ s \in \mathbb{R}_{\ge 0}^m : \sum_{j=1}^{m} s_j = 1 \Bigr\} \wedge S_N(\beta) := \ln \Omega_N(\beta)

D.BT.2.4 [\mathbb{C}]
Type: \mathbb{C} : \mathbf{Set} \wedge i \in \mathbb{C} \wedge (\cdot)^* : \mathbb{C} \to \mathbb{C} \wedge |\cdot|^2 : \mathbb{C} \to \mathbb{R}_{\ge 0}
Sema: \mathbb{C} := \mathbb{R}[X]/(X^2 + 1) \wedge i := [X] \wedge \arg(i) := +\tfrac{\pi}{2} \wedge \forall x,y \in \mathbb{R} : \bigl( (x + iy)^* := x - iy \wedge |x + iy|^2 := (x + iy)^*(x + iy) \bigr)

T.BT.2.1 [\widehat{\mathfrak{L}}]
Stmt: |\mathbb{E}_{\mathfrak{L}}| = \aleph_0 \implies \Bigl[ \widehat{\mathfrak{L}} = \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} \sqcup \{ \mathfrak{u}_\infty \} \wedge \mathfrak{u}_\infty \notin \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} \wedge \mathfrak{B}_\omega(\mathfrak{L}) \cong \{ U \subseteq \widehat{\mathfrak{L}} : U = \overline{U} = U^\circ \} \Bigr]
Proof:
\[\begin{aligned}
\forall a,b \in \mathfrak{B}_\omega(\mathfrak{L}) &: a \Delta b \in \mathfrak{B}_\omega(\mathfrak{L}) \wedge a \cap b \in \mathfrak{B}_\omega(\mathfrak{L}) && [\text{D.BT.2.1}, \text{T.BT.0.1}] \\
\mathfrak{u} \in \widehat{\mathfrak{L}} \wedge \mathfrak{u} \cap \mathfrak{E}_{<\omega} \neq \emptyset &\implies \exists!\, e \in \mathbb{E}_{\mathfrak{L}} : e \in \mathfrak{u} \implies \mathfrak{u} = \mathfrak{u}_e && [\text{A.1}, \text{D.BT.2.2}] \\
\mathfrak{u} \in \widehat{\mathfrak{L}} \wedge \mathfrak{u} \cap \mathfrak{E}_{<\omega} = \emptyset &\implies \forall a \in \mathfrak{E}_{<\omega} : (\mathfrak{L} \Delta a) \in \mathfrak{u} \implies \mathfrak{u} = \mathfrak{u}_\infty && [\text{D.BT.2.2}] \\
|\mathbb{E}_{\mathfrak{L}}| = \aleph_0 &\implies \emptyset \notin \mathfrak{u}_\infty \wedge \mathfrak{u}_\infty \notin \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} && [\text{D.BT.2.2}] \\
(a \mapsto U_a) &: \mathfrak{B}_\omega(\mathfrak{L}) \xrightarrow{\sim} \{ U \subseteq \widehat{\mathfrak{L}} : U = \overline{U} = U^\circ \} && [\text{D.BT.2.2}, \text{ST}] \quad \blacksquare
\end{aligned}\]

T.BT.2.2 [\mathbb{R},S_N]
Stmt: \Bigl( \forall S \subseteq \mathbb{R} : (S \neq \emptyset \wedge \exists u \in \mathbb{R} : \forall x \in S : x \le u) \implies \exists!\, \sup S \in \mathbb{R} \Bigr) \wedge \overline{\Delta_{m-1}(\mathbb{Q})} = \Delta_{m-1}(\mathbb{R}) \wedge \bigl( \forall N \ge 6 : S_N(f - a) \ge \ln 2 > 0 \bigr) \wedge \bigl( S_{N_1 + N_2}(B - A) \ge \ln \Omega_{N_1, N_2}^{\perp}(M - A, B - M) \bigr)
Proof:
\[\begin{aligned}
\forall S \subseteq \mathbb{R} &: \bigl( (S \neq \emptyset \wedge \exists u : \forall x \in S : x \le u) \implies \sup S = \bigcup_{L \in S} L \in \mathbb{R} \bigr) && [\text{D.BT.2.3}, \text{T.BT.1.1}] \\
\overline{\mathbb{Q}} = \mathbb{R} &\implies \overline{\Delta_{m-1}(\mathbb{Q})} = \Delta_{m-1}(\mathbb{R}) && [\text{D.BT.1.1}, \text{D.BT.2.3}] \\
\Omega_N(f - a) \ge 2 &\implies S_N(f - a) = \ln \Omega_N(f - a) \ge \ln 2 > 0 && [\text{D.BT.2.3}, \text{T.BT.1.3}] \\
\Omega_{N_1 + N_2}(B - A) \ge \Omega_{N_1, N_2}^{\perp}(M - A, B - M) &\implies S_{N_1 + N_2}(B - A) \ge \ln \Omega_{N_1, N_2}^{\perp}(M - A, B - M) && [\text{D.BT.2.3}, \text{T.BT.1.4}] \quad \blacksquare
\end{aligned}\]

T.BT.2.3 [\mathbb{C}]
Stmt: \Bigl( \forall P \in \mathbb{C}[X] : \deg P \ge 1 \implies \exists z \in \mathbb{C} : P(z) = 0 \Bigr) \wedge \mathrm{Gal}(\mathbb{C}/\mathbb{R}) = \{ \mathrm{id}, (\cdot)^* \} \cong \mathbb{Z}_2 \wedge \Bigl( \forall \phi \in \Phi_0 : e^{i\phi} = \sigma(\phi) \in \{+1, -1\} \wedge (e^{i\phi})^* = e^{i\phi} \Bigr)
Proof:
\[\begin{aligned}
\mathbb{C} = \mathbb{R}[X]/(X^2 + 1) &\implies \forall P \in \mathbb{C}[X] : (\deg P \ge 1 \implies \exists z \in \mathbb{C} : P(z) = 0) && [\text{D.BT.2.4}, \text{T.BT.2.2}, \text{FTA}] \\
X^2 + 1 = (X - i)(X + i) &\implies \mathrm{Gal}(\mathbb{C}/\mathbb{R}) = \{ \mathrm{id}, (\cdot)^* \} \cong \mathbb{Z}_2 && [\text{D.BT.2.4}] \\
e^{i \cdot 0} = +1 = \sigma(0) \wedge e^{i\pi} = -1 = \sigma(\pi) &\implies \forall \phi \in \Phi_0 : (e^{i\phi} = \sigma(\phi) \wedge (e^{i\phi})^* = e^{i\phi}) && [\text{A.2}, \text{D.BT.2.4}] \quad \blacksquare
\end{aligned}\]
D.BT.3.1 [\mathcal{H}_q,\mathcal{D}_1]
Type: \mathcal{Q} : \mathbf{Set} \wedge \mathcal{H}_q, \mathcal{H}_{pq} : \mathbf{Set} \wedge \mathfrak{H}(\mathcal{H}_{pq}) \subset \mathrm{End}(\mathcal{H}_{pq}) \wedge \mathcal{D}_1^+(\mathcal{H}_{pq}) \subset \mathcal{D}_1(\mathcal{H}_{pq}) \subset \mathfrak{H}(\mathcal{H}_{pq})
Sema: \mathcal{Q} := \mathbb{V} \wedge \mathcal{H}_q := \operatorname{span}_{\mathbb{C}}\{ |0\rangle, |\pi\rangle \} \wedge \forall x,y \in \Phi_0 : \langle x | y \rangle := \delta_{xy} \wedge \mathcal{H}_{pq} := \mathcal{H}_p \otimes \mathcal{H}_q \wedge \mathfrak{H}(\mathcal{H}_{pq}) := \{ A \in \mathrm{End}(\mathcal{H}_{pq}) : A^\dagger = A \} \wedge \mathcal{D}_1(\mathcal{H}_{pq}) := \{ \rho \in \mathfrak{H}(\mathcal{H}_{pq}) : \rho \succeq 0 \wedge \mathfrak{T}(\rho) = 1 \} \wedge \mathcal{D}_1^+(\mathcal{H}_{pq}) := \{ \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) : \rho \succ 0 \} \wedge \forall \Pi \in \mathfrak{H}(\mathcal{H}_{pq}) : (\Pi^2 = \Pi \implies |\Pi X| := \mathfrak{T}(\Pi X \Pi) = \mathfrak{T}(\Pi X))

D.BT.3.2 [\sigma_\mu,S,T]
Type: \sigma_\mu \in \mathfrak{H}(\mathcal{H}_q) \wedge \mathbb{S} \in \mathrm{End}(\mathcal{H}_{pq}) \wedge S, T \in \mathrm{End}(\mathfrak{H}(\mathcal{H}_{pq})) \wedge \vartheta \in \mathrm{End}(\mathfrak{H}(\mathcal{H}_q)) \wedge \eta \in \{\pm 1\}^4
Sema: \sigma_0 := I_2 \wedge \sigma_1 := \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \wedge \sigma_2 := \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} \wedge \sigma_3 := \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \wedge \forall x,y \in \Phi_0 : \mathbb{S}(|x\rangle \otimes |y\rangle) := |y\rangle \otimes |x\rangle \wedge S(X) := \mathbb{S} X \mathbb{S} \wedge \omega_2(u,v) := u^{\mathrm{T}}(i\sigma_2)v \wedge \vartheta(A) := \sigma_2 A^{\mathrm{T}} \sigma_2 \wedge T := \vartheta \otimes \vartheta \wedge \eta := (-,+,+,+)

D.BT.3.3 [\mathrm{SU}(2),\mu_\star,\mathcal{T}]
Type: \mathrm{SU}(2) \subset \mathrm{End}(\mathcal{H}_q) \wedge \mu_\star : \mathcal{B}(\mathrm{SU}(2)) \to [0,1] \wedge \mathcal{T}_U : \mathcal{D}_1(\mathcal{H}_q) \to \mathcal{D}_1(\mathcal{H}_q)
Sema: \mathrm{SU}(2) := \{ U \in \mathrm{End}(\mathcal{H}_q) : U^\dagger U = I_2 \wedge \det U = 1 \} \wedge \mu_\star := \mu_{\mathrm{H}}(\mathrm{SU}(2)) \wedge \bigl( U \sim \mu_\star \wedge U \notin \mathfrak{L} \implies \mathcal{T}_U(\rho) := U \rho U^\dagger \bigr)

D.BT.3.4 [\Pi_{\mathcal{V}},p_{\mathcal{V}}]
Type: \Pi_{\mathcal{V}}, \Pi_{\mathcal{R}} \in \mathfrak{H}(\mathcal{H}_{pq}) \wedge p_{\mathcal{V}} : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathbb{R}
Sema: \Pi_{\mathcal{V}} := \tfrac{1}{2}(I_4 - \mathbb{S}) \wedge \Pi_{\mathcal{R}} := \tfrac{1}{2}(I_4 + \mathbb{S}) \wedge p_{\mathcal{V}}(\rho) := |\Pi_{\mathcal{V}} \rho| = \mathfrak{T}(\Pi_{\mathcal{V}} \rho)

D.BT.3.5 [C_{\mathfrak{q}},O]
Type: C_{\mathfrak{q}} \in \tau_+ \wedge O : \tau_+ \to \tau
Sema: C_{\mathfrak{q}} := \dim_{\mathbb{R}} \mathfrak{H}(\mathcal{H}_{pq}) \wedge \forall n \in \tau_+ : O(n) := \max(0, D_\tau(n) - C_{\mathfrak{q}})

T.BT.3.1 [\mathcal{H}_q]
Stmt: \forall q \in \mathcal{Q} : \mathcal{H}_q \cong \mathbb{C}^2 \wedge \forall (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : \Bigl( \mathcal{H}_{pq} \cong \mathbb{C}^4 \wedge \mathcal{D}_1(\mathcal{H}_{pq}) \neq \emptyset \wedge \operatorname{diag}_{\Phi_0^2}\bigl( \mathcal{D}_1(\mathcal{H}_{pq}) \bigr) = \Delta_3(\mathbb{R}) = \overline{\Delta_3(\mathbb{Q})} \Bigr)
Proof:
\[\begin{aligned}
|\Phi_0| = 2 \wedge (0 \perp \pi) &\implies \mathcal{H}_q = \operatorname{span}_{\mathbb{C}}\{|0\rangle, |\pi\rangle\} \cong \mathbb{C}^2 \wedge \mathcal{H}_{pq} = \mathcal{H}_p \otimes \mathcal{H}_q \cong \mathbb{C}^4 && [\text{A.2}, \text{D.BT.3.1}, \text{T.BT.2.3}] \\
\forall s \in \Delta_3(\mathbb{R}) &: \rho_s := \sum_{x,y \in \Phi_0} s_{xy} |xy\rangle\langle xy| \in \mathcal{D}_1(\mathcal{H}_{pq}) \implies \mathcal{D}_1(\mathcal{H}_{pq}) \neq \emptyset && [\text{D.BT.3.1}, \text{LA}] \\
\operatorname{diag}_{\Phi_0^2}(\mathcal{D}_1(\mathcal{H}_{pq})) &= \Delta_3(\mathbb{R}) = \overline{\Delta_3(\mathbb{Q})} && [\text{T.BT.2.2}] \quad \blacksquare
\end{aligned}\]

T.BT.3.2 [C_{\mathfrak{q}},O]
Stmt: C_{\mathfrak{q}} = 16 \wedge \Bigl( \forall n \in \tau_+ : D_\tau(n) \le C_{\mathfrak{q}} \iff n \le 3 \Bigr) \wedge \Bigl( \forall n \in \{1,2,3\} : O(n) = 0 \Bigr) \wedge O(4) = 16
Proof:
\[\begin{aligned}
\mathcal{H}_{pq} \cong \mathbb{C}^4 &\implies C_{\mathfrak{q}} = \dim_{\mathbb{R}} \mathfrak{H}(\mathbb{C}^4) = 4^2 = 16 && [\text{D.BT.3.5}, \text{T.BT.3.1}, \text{LA}] \\
D_\tau(n) \le C_{\mathfrak{q}} &\iff 2^{n+1} \le 16 \iff n + 1 \le 4 \iff n \le 3 && [\text{T.BT.1.2}] \\
n \in \{1,2,3\} &\implies O(n) = \max(0, 2^{n+1} - 16) = 0 \wedge O(4) = \max(0, 2^5 - 16) = 16 && [\text{D.BT.3.5}, \text{T.BT.1.2}] \quad \blacksquare
\end{aligned}\]

T.BT.3.3 [S,T]
Stmt: \mathcal{H}_{pq} = \vee^2 \oplus \wedge^2 \wedge (\dim \vee^2, \dim \wedge^2) = (3,1) \wedge \Bigl( \forall \mu,\nu \in \{0,1,2,3\} : S(\sigma_\mu \otimes \sigma_\nu) = \sigma_\nu \otimes \sigma_\mu \wedge T(\sigma_\mu \otimes \sigma_\nu) = \eta^\mu \eta^\nu (\sigma_\mu \otimes \sigma_\nu) \Bigr) \wedge S^2 = \mathbb{1} \wedge T^2 = \mathbb{1} \wedge [S,T] = 0 \wedge \Bigl( \forall X,Y \in \mathrm{End}(\mathcal{H}_{pq}) : T(XY) = T(Y)T(X) \Bigr) \wedge \Bigl( \forall U \in \mathrm{SU}(2) : T \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T \Bigr) \wedge \Bigl( \mathfrak{o} = 0 \wedge \forall i \in \{1,2,3\} : \eta^0 = -\eta^i \Bigr)
Proof:
\[\begin{aligned}
\mathbb{S}^2 = I_4 \wedge \mathbb{S}^\dagger = \mathbb{S} &\implies \mathcal{H}_{pq} = \ker(\mathbb{S} - I_4) \oplus \ker(\mathbb{S} + I_4) = \vee^2 \oplus \wedge^2 \wedge (\dim \vee^2, \dim \wedge^2) = (3,1) && [\text{D.BT.3.2}, \text{LA}] \\
S(\sigma_\mu \otimes \sigma_\nu) &= \mathbb{S}(\sigma_\mu \otimes \sigma_\nu)\mathbb{S} = \sigma_\nu \otimes \sigma_\mu \implies S^2 = \mathbb{1} && [\text{D.BT.3.2}, \text{LA}] \\
\vartheta(AB) &= \sigma_2 (AB)^{\mathrm{T}} \sigma_2 = (\sigma_2 B^{\mathrm{T}} \sigma_2)(\sigma_2 A^{\mathrm{T}} \sigma_2) = \vartheta(B)\vartheta(A) \implies T(XY) = T(Y)T(X) && [\text{D.BT.3.2}, \text{LA}] \\
U \in \mathrm{SU}(2) &\implies \omega_2(Uu, Uv) = \det(U)\,\omega_2(u,v) = \omega_2(u,v) \iff \sigma_2 U^{\mathrm{T}} \sigma_2 = U^\dagger \iff \sigma_2 \bar{U} \sigma_2 = U && [\text{D.BT.3.2}, \text{D.BT.3.3}] \\
\vartheta(UAU^\dagger) &= (\sigma_2 \bar{U} \sigma_2)(\sigma_2 A^{\mathrm{T}} \sigma_2)(\sigma_2 U^{\mathrm{T}} \sigma_2) = U\,\vartheta(A)\,U^\dagger \implies T \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T && [\text{D.BT.3.2}] \\
\vartheta(\sigma_0) &= +\sigma_0 \wedge \forall i \in \{1,2,3\} : \vartheta(\sigma_i) = -\sigma_i && [\text{D.BT.3.2}, \text{LA}] \\
\eta = (-,+,+,+) &\implies \forall \mu,\nu : T(\sigma_\mu \otimes \sigma_\nu) = \eta^\mu \eta^\nu (\sigma_\mu \otimes \sigma_\nu) \wedge T^2 = \mathbb{1} \wedge [S,T] = 0 \wedge \mathfrak{o} = 0 && [\text{D.BT.3.2}] \quad \blacksquare
\end{aligned}\]

T.BT.3.4 [\rho_\circ,\mathcal{T}]
Stmt: \bigl( \exists!\, \mu_\star = \mu_{\mathrm{H}}(\mathrm{SU}(2)) \bigr) \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathcal{H}_q), \forall U \in \mathrm{SU}(2) : \mathcal{T}_U^{-1}(\rho) = U^\dagger \rho U \wedge \mathfrak{T}(\mathcal{T}_U(\rho)) = \mathfrak{T}(\rho) \Bigr) \wedge \mu_\star(\{ U \in \mathrm{SU}(2) : \mathcal{T}_U^2 \neq \mathbb{1} \}) = 1 \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) : \rho_\circ := \iint_{\mathrm{SU}(2)^2} (U \otimes V)\,\rho\,(U \otimes V)^\dagger \, d\mu_\star(U)\, d\mu_\star(V) = \tfrac{1}{4} I_4 \Bigr) \wedge (\neg \exists \tau^{-1} : \tau \to \tau : \forall t \in \tau : {}^+(\tau^{-1}(t)) = t)
Proof:
\[\begin{aligned}
\mathrm{SU}(2) \cong S^3 &\implies \exists!\, \mu_\star = \mu_{\mathrm{H}}(\mathrm{SU}(2)) && [\text{D.BT.3.3}, \text{HR}] \\
U^\dagger U = I_2 &\implies \mathcal{T}_U^{-1}(\mathcal{T}_U(\rho)) = U^\dagger U \rho U^\dagger U = \rho \wedge \mathfrak{T}(U \rho U^\dagger) = \mathfrak{T}(\rho) && [\text{D.BT.3.3}, \text{LA}] \\
\mathcal{T}_U^2 = \mathbb{1} &\iff U^2 \in \{\pm I_2\} \iff \mathfrak{T}(U) \in \{-2, 0, +2\} \implies \mu_\star(\{ U : \mathcal{T}_U^2 = \mathbb{1} \}) = 0 && [\text{HR}, \text{LA}] \\
\forall (W_1, W_2) \in \mathrm{SU}(2)^2 &: (W_1 \otimes W_2) \rho_\circ (W_1 \otimes W_2)^\dagger = \rho_\circ \implies \exists c \in \mathbb{C} : \rho_\circ = c I_4 && [\text{HR}, \text{SC}] \\
\mathfrak{T}(\rho_\circ) &= \iint \mathfrak{T}(\rho) \, d\mu_\star \, d\mu_\star = 1 \implies 4c = 1 \implies \rho_\circ = \tfrac{1}{4} I_4 && [\text{D.BT.3.1}, \text{LA}] \\
\neg \exists t \in \tau : {}^+t = \tau_0 &\implies \neg \exists \tau^{-1} : \forall t \in \tau : {}^+(\tau^{-1}(t)) = t && [\text{A.3}] \quad \blacksquare
\end{aligned}\]

T.BT.3.5 [p_{\mathcal{V}}]
Stmt: \{ M \in \mathrm{End}(\mathcal{H}_{pq}) : \forall U \in \mathrm{SU}(2) : [M, U \otimes U] = 0 \} = \operatorname{span}_{\mathbb{C}}\{ \Pi_{\mathcal{R}}, \Pi_{\mathcal{V}} \} \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) : p_{\mathcal{V}}(\rho) \in [0,1] \Bigr) \wedge p_{\mathcal{V}}(\rho_\circ) = \tfrac{1}{4} \wedge \Bigl( \exists \rho_0, \rho_\pi \in \mathcal{D}_1(\mathcal{H}_{pq}) : p_{\mathcal{V}}(\rho_0) = 0 \wedge p_{\mathcal{V}}(\rho_\pi) = 1 \Bigr)
Proof:
\[\begin{aligned}
\mathcal{H}_{pq} = \vee^2 \oplus \wedge^2 &\implies \{ M \in \mathrm{End}(\mathcal{H}_{pq}) : \forall U \in \mathrm{SU}(2) : [M, U \otimes U] = 0 \} = \operatorname{span}_{\mathbb{C}}\{ \Pi_{\mathcal{R}}, \Pi_{\mathcal{V}} \} && [\text{T.BT.3.3}, \text{SC}] \\
0 \preceq \Pi_{\mathcal{V}} \preceq I_4 \wedge \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) &\implies 0 \le \mathfrak{T}(\Pi_{\mathcal{V}} \rho) \le \mathfrak{T}(\rho) = 1 \implies p_{\mathcal{V}}(\rho) \in [0,1] && [\text{D.BT.3.1}, \text{D.BT.3.4}, \text{LA}] \\
p_{\mathcal{V}}(\rho_\circ) &= \mathfrak{T}(\Pi_{\mathcal{V}} \cdot \tfrac{1}{4} I_4) = \tfrac{1}{4} \mathfrak{T}(\Pi_{\mathcal{V}}) = \tfrac{1}{4} \dim \wedge^2 = \tfrac{1}{4} && [\text{T.BT.3.3}, \text{T.BT.3.4}] \\
\rho_0 := \tfrac{1}{3} \Pi_{\mathcal{R}} \in \mathcal{D}_1(\mathcal{H}_{pq}) &\implies p_{\mathcal{V}}(\rho_0) = \tfrac{1}{3} \mathfrak{T}(\Pi_{\mathcal{V}} \Pi_{\mathcal{R}}) = 0 && [\text{D.BT.3.4}, \text{T.BT.3.3}] \\
\rho_\pi := \Pi_{\mathcal{V}} \in \mathcal{D}_1(\mathcal{H}_{pq}) &\implies p_{\mathcal{V}}(\rho_\pi) = \mathfrak{T}(\Pi_{\mathcal{V}}^2) = 1 && [\text{D.BT.3.4}, \text{T.BT.3.3}] \quad \blacksquare
\end{aligned}\]
D.QB.0.1 [\mathcal{E}_{st},f_{AB}{}^C]
Type: \mathcal{E}_{st} \subseteq \mathfrak{H}(\mathbb{C}^4) \wedge f_{AB}{}^C \in \mathbb{R}
Sema: \forall s,t \in \{+,-\} : \mathcal{E}_{st} := \{ X \in \mathfrak{H}(\mathbb{C}^4) : S(X) = s X \wedge T(X) = t X \} \wedge \bigl( T_A^\dagger = T_A \implies [T_A, T_B] = i\, f_{AB}{}^C T_C \bigr)

D.QB.0.2 [E_0,\Sigma,W_i,J_i,K_i,E^{ij}]
Type: E_0, \Sigma, W_i, J_i, K_i, E^{ij}, \hat{E}^{ij} \in \mathfrak{H}(\mathbb{C}^4)
Sema: E_0 := \sigma_0 \otimes \sigma_0 \wedge \Sigma := \sum_{i=1}^{3} \sigma_i \otimes \sigma_i \wedge W_i := \tfrac{1}{2}(\sigma_0 \otimes \sigma_i + \sigma_i \otimes \sigma_0) \wedge J_i := \tfrac{1}{2}\sum_{a,b=1}^{3} \varepsilon_{iab}(\sigma_a \otimes \sigma_b) \wedge K_i := \tfrac{1}{2}(\sigma_0 \otimes \sigma_i - \sigma_i \otimes \sigma_0) \wedge E^{ij} := \tfrac{1}{2}(\sigma_i \otimes \sigma_j + \sigma_j \otimes \sigma_i) \wedge \hat{E}^{ij} := E^{ij} - \tfrac{1}{3}\delta^{ij}\Sigma

D.QB.0.3 [\mathfrak{P}_4,\mathfrak{F}_4,\gamma_{\mathcal{F}}]
Type: \mathfrak{P}_4 \subset \mathfrak{H}(\mathbb{C}^4) \wedge \mathfrak{F}_4 \subset \mathcal{P}(\mathfrak{P}_4) \wedge \gamma_{\mathcal{F}}, P_\pm^{(\mathcal{F})} \in \mathfrak{H}(\mathbb{C}^4)
Sema: \mathfrak{P}_4 := \{ \sigma_\mu \otimes \sigma_\nu : (\mu,\nu) \in \{0,1,2,3\}^2 \setminus \{(0,0)\} \} \wedge \mathfrak{F}_4 := \bigl\{ \{e_1,e_2,e_3,e_4\} \subseteq \mathfrak{P}_4 : \forall a \neq b : \{e_a, e_b\} = 0 \bigr\} \wedge \gamma_{\mathcal{F}} := e_1 e_2 e_3 e_4 \wedge P_\pm^{(\mathcal{F})} := \tfrac{1}{2}(I_4 \mp \gamma_{\mathcal{F}})

D.QB.0.4 [\mathcal{R},\mathcal{V},\alpha]
Type: \varepsilon_q \in [0,1] \wedge \mathcal{R}, E_{\mathcal{R}}, \mathcal{V} \subseteq (\mathcal{Q} \times \mathcal{Q}) \setminus \Delta_{\mathcal{Q}} \wedge n_{\mathcal{R}} : \mathcal{Q} \to \tau \wedge \alpha : \mathcal{R} \to \Phi_0
Sema: \bigl( (p,q) \in \mathcal{R} :\iff p_{\mathcal{V}}(\rho_{pq}) \le \varepsilon_q \vee p_{\mathcal{V}}(\rho_{pq}) \ge 1 - \varepsilon_q \bigr) \wedge E_{\mathcal{R}} := \mathcal{R} \wedge \mathcal{V} := ((\mathcal{Q} \times \mathcal{Q}) \setminus \Delta_{\mathcal{Q}}) \setminus \mathcal{R} \wedge n_{\mathcal{R}}(p) := |\{ q \in \mathcal{Q} : (p,q) \in \mathcal{R} \}| \wedge n_{\mathcal{R}} := \sum_{p \in \mathcal{Q}} n_{\mathcal{R}}(p) \wedge \alpha_{pq} := 0 \cdot \mathbf{1}_{[0, \varepsilon_q]}(p_{\mathcal{V}}(\rho_{pq})) + \pi \cdot \mathbf{1}_{[1 - \varepsilon_q, 1]}(p_{\mathcal{V}}(\rho_{pq}))

D.QB.0.5 [\Phi,\sigma_e,V_n,\mathcal{G}_n]
Type: \Phi \subset \mathbb{R} \wedge \phi : E_{\mathcal{R}} \to \Phi \wedge \sigma : E_{\mathcal{R}} \to \{+1,-1\} \wedge V, \mathcal{G} : \tau \to \mathcal{P}(\mathcal{Q}) \wedge \mathcal{R}_\to : \mathcal{Q} \to \mathcal{P}(E_{\mathcal{R}})
Sema: \Phi := \Phi_0 \wedge \forall e \in E_{\mathcal{R}} : \sigma_e := e^{i\phi_e} = (-1)^{\phi_e/\pi} \wedge V_n := \{ v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) = n \} \wedge \mathcal{G}_n := V_n \wedge \mathcal{R}_\to(p) := \{ (p,q) \in E_{\mathcal{R}} : q \in \mathcal{Q} \}

D.QB.0.6 [\mathcal{H}_{\mathfrak{s}}^{(n)}]
Type: \mathcal{H}_{\mathfrak{s}}^{(n)} : \mathbf{Set}
Sema: \forall n \in \tau_+ : \mathcal{H}_{\mathfrak{s}}^{(n)} := \operatorname{span}_{\mathbb{C}}\{ |1\rangle, \dots, |n\rangle \} \cong \mathbb{C}^n

T.QB.0.1 [\eta,\mathfrak{o}]
Stmt: \forall \eta' \in \{\pm 1\}^4 : \Bigl[ \bigl( \exists!\, \mathfrak{o} \in \{0,1,2,3\} : \forall \mu \neq \mathfrak{o} : \eta'^{\mathfrak{o}} = -\eta'^\mu \bigr) \wedge T_{\eta'}(\sigma_\mu \otimes \sigma_\nu) := \eta'^\mu \eta'^\nu (\sigma_\mu \otimes \sigma_\nu) \implies \bigl( T_{\eta'} = T_{-\eta'} \wedge [S, T_{\eta'}] = 0 \wedge (\forall k,l \in \{1,2,3\} : \exists U \in \mathrm{SU}(2) : \mathrm{Ad}_{U \otimes U} \circ T_{\eta^{(k)}} \circ \mathrm{Ad}_{U \otimes U}^{-1} = T_{\eta^{(l)}}) \wedge (\forall k \in \{1,2,3\}, \forall U \in \mathrm{SU}(2) : \mathrm{Ad}_{U \otimes U} \circ T_{\eta^{(0)}} \circ \mathrm{Ad}_{U \otimes U}^{-1} \neq T_{\eta^{(k)}}) \wedge (\forall U \in \mathrm{SU}(2) : T_{\eta'} \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T_{\eta'} \iff \mathfrak{o} = 0) \bigr) \Bigr]
Proof:
\[\begin{aligned}
(-\eta'^\mu)(-\eta'^\nu) = \eta'^\mu \eta'^\nu &\implies T_{\eta'} = T_{-\eta'} \wedge S T_{\eta'}(\sigma_\mu \otimes \sigma_\nu) = \eta'^\mu \eta'^\nu (\sigma_\nu \otimes \sigma_\mu) = T_{\eta'} S(\sigma_\mu \otimes \sigma_\nu) && [\text{T.BT.3.3}] \\
\zeta_i := \eta'^0 \eta'^i \wedge \mathsf{D}_\zeta(\sigma_\mu) := \zeta_\mu \sigma_\mu &\implies T_{\eta'} = \mathsf{D}_\zeta \otimes \mathsf{D}_\zeta \wedge \mathrm{Ad}_U \mathsf{D}_\zeta \mathrm{Ad}_U^{-1} = \mathsf{D}_{\zeta'} && [\text{SO3}, \text{LA}] \\
\mathfrak{o} = 0 \implies \operatorname{spec}(\mathsf{D}_\zeta|_{\operatorname{span}\{\sigma_i\}}) = \{-1,-1,-1\} &\wedge \mathfrak{o} = k \ge 1 \implies \operatorname{spec}(\mathsf{D}_\zeta|_{\operatorname{span}\{\sigma_i\}}) = \{-1,+1,+1\} && [\text{LA}] \\
&\implies T_{\eta^{(1)}} \sim T_{\eta^{(2)}} \sim T_{\eta^{(3)}} \wedge T_{\eta^{(0)}} \not\sim T_{\eta^{(k)}} && [\text{SO3}, \text{LA}] \\
\mathfrak{o} = 0 &\implies T_{\eta'} = T \implies \forall U \in \mathrm{SU}(2) : T_{\eta'} \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T_{\eta'} && [\text{T.BT.3.3}] \\
U_c := \tfrac{1}{2}\bigl(I_2 - i(\sigma_1 + \sigma_2 + \sigma_3)\bigr) \in \mathrm{SU}(2) &\implies \forall i \in \{1,2,3\} : \mathrm{Ad}_{U_c}(\sigma_i) = \sigma_{(i \bmod 3) + 1} && [\text{LA}] \\
T_{\eta'} \circ \mathrm{Ad}_{U_c \otimes U_c}(\sigma_0 \otimes \sigma_i) = \mathrm{Ad}_{U_c \otimes U_c} \circ T_{\eta'}(\sigma_0 \otimes \sigma_i) &\implies \eta'^0 \eta'^{(i \bmod 3) + 1} = \eta'^0 \eta'^i \implies \eta'^1 = \eta'^2 = \eta'^3 \implies \mathfrak{o} = 0 && [\text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.2 [\mathcal{E}_{st}]
Stmt: \mathfrak{H}(\mathbb{C}^4) = \mathcal{E}_{++} \oplus \mathcal{E}_{+-} \oplus \mathcal{E}_{-+} \oplus \mathcal{E}_{--} \wedge (\dim \mathcal{E}_{++}, \dim \mathcal{E}_{+-}, \dim \mathcal{E}_{-+}, \dim \mathcal{E}_{--}) = (7,3,3,3)
Proof:
\[\begin{aligned}
S^2 = T^2 = \mathbb{1} \wedge [S,T] = 0 &\implies \mathfrak{H}(\mathbb{C}^4) = \bigoplus_{s,t \in \{+,-\}} \mathcal{E}_{st} && [\text{T.BT.3.3}, \text{D.QB.0.1}, \text{LA}] \\
\eta = (-,+,+,+) &\implies (\dim \mathcal{E}_{++}, \dim \mathcal{E}_{+-}, \dim \mathcal{E}_{-+}, \dim \mathcal{E}_{--}) = (4+3, 3, 3, 3) = (7,3,3,3) && [\text{T.BT.3.3}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.3 [\mathfrak{B}_{16}]
Stmt: E_0 \in \mathcal{E}_{++} \wedge \Sigma \in \mathcal{E}_{++} \wedge \forall i,j : \hat{E}^{ij} \in \mathcal{E}_{++} \wedge \forall i : \bigl( W_i \in \mathcal{E}_{+-} \wedge J_i \in \mathcal{E}_{-+} \wedge K_i \in \mathcal{E}_{--} \bigr) \wedge \mathfrak{H}(\mathbb{C}^4) = \operatorname{span}_{\mathbb{R}}\{ E_0, \Sigma, \hat{E}^{ij}, W_i, J_i, K_i \}
Proof:
\[\begin{aligned}
S(E_0) = +E_0 \wedge T(E_0) = \eta^0\eta^0 E_0 = +E_0 &\implies E_0 \in \mathcal{E}_{++} && [\text{D.QB.0.2}, \text{T.BT.3.3}] \\
S(E^{ij}) = +E^{ij} \wedge T(E^{ij}) = \eta^i\eta^j E^{ij} = +E^{ij} &\implies \Sigma, \hat{E}^{ij} \in \mathcal{E}_{++} && [\text{D.QB.0.2}, \text{T.BT.3.3}] \\
S(W_i) = +W_i \wedge T(W_i) = \eta^0\eta^i W_i = -W_i &\implies W_i \in \mathcal{E}_{+-} && [\text{D.QB.0.2}, \text{T.BT.3.3}] \\
S(J_i) = -J_i \wedge T(J_i) = \eta^j\eta^k J_i = +J_i &\implies J_i \in \mathcal{E}_{-+} && [\text{D.QB.0.2}, \text{T.BT.3.3}] \\
S(K_i) = -K_i \wedge T(K_i) = \eta^0\eta^i K_i = -K_i &\implies K_i \in \mathcal{E}_{--} && [\text{D.QB.0.2}, \text{T.BT.3.3}] \\
1 + 1 + 5 + 3 + 3 + 3 = 16 = \dim_{\mathbb{R}} \mathfrak{H}(\mathbb{C}^4) &\implies \mathfrak{H}(\mathbb{C}^4) = \operatorname{span}_{\mathbb{R}}\{ E_0, \Sigma, \hat{E}^{ij}, W_i, J_i, K_i \} && [\text{T.BT.3.2}, \text{T.QB.0.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.4 [\mathbb{S},\Pi_{\mathcal{R}},\Pi_{\mathcal{V}}]
Stmt: \mathbb{S} = \tfrac{1}{2}(E_0 + \Sigma) \wedge \Pi_{\mathcal{R}} = \tfrac{1}{4}(3E_0 + \Sigma) \wedge \Pi_{\mathcal{V}} = \tfrac{1}{4}(E_0 - \Sigma) \wedge \mathfrak{T}(\Pi_{\mathcal{R}}) = 3 \wedge \mathfrak{T}(\Pi_{\mathcal{V}}) = 1 \wedge \Bigl( \forall X \in \mathfrak{H}(\mathbb{C}^4) : \bigl[ (S(X) = X \iff [\mathbb{S}, X] = 0) \wedge (S(X) = -X \iff \{\mathbb{S}, X\} = 0) \bigr] \Bigr) \wedge \sum_{i=1}^{3} W_i^2 = \tfrac{3}{2}E_0 + \tfrac{1}{2}\Sigma = 2\Pi_{\mathcal{R}}
Proof:
\[\begin{aligned}
\forall a,b \in \Phi_0 &: \tfrac{1}{2}(E_0 + \Sigma)|ab\rangle = |ba\rangle = \mathbb{S}|ab\rangle \implies \mathbb{S} = \tfrac{1}{2}(E_0 + \Sigma) && [\text{D.BT.3.2}, \text{D.QB.0.2}, \text{LA}] \\
\Pi_{\mathcal{R}} &= \tfrac{1}{2}(E_0 + \mathbb{S}) = \tfrac{1}{4}(3E_0 + \Sigma) \wedge \Pi_{\mathcal{V}} = \tfrac{1}{2}(E_0 - \mathbb{S}) = \tfrac{1}{4}(E_0 - \Sigma) && [\text{D.BT.3.4}] \\
\mathfrak{T}(E_0) = 4 \wedge \mathfrak{T}(\Sigma) = 0 &\implies \mathfrak{T}(\Pi_{\mathcal{R}}) = 3 \wedge \mathfrak{T}(\Pi_{\mathcal{V}}) = 1 && [\text{D.QB.0.2}, \text{LA}] \\
S(X) = \pm X &\iff \mathbb{S}X\mathbb{S} = \pm X \iff \mathbb{S}X = \pm X\mathbb{S} && [\text{D.BT.3.2}, \text{T.BT.3.3}] \\
\sum_{i=1}^{3} W_i^2 &= \tfrac{1}{4}\sum_{i=1}^{3}(\sigma_0 \otimes \sigma_i + \sigma_i \otimes \sigma_0)^2 = \tfrac{1}{4}(6E_0 + 2\Sigma) = \tfrac{3}{2}E_0 + \tfrac{1}{2}\Sigma = 2\Pi_{\mathcal{R}} && [\text{D.QB.0.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.5 [E_0,W_i]
Stmt: \Bigl( \forall X \in \mathfrak{H}(\mathbb{C}^4) : [E_0, X] = 0 \Bigr) \wedge \Bigl( \forall i,j \in \{1,2,3\} : [W_i, W_j] = i\varepsilon_{ijk} W_k \Bigr) \wedge \bigl( \operatorname{span}_{\mathbb{R}}\{W_i\}, -i[\cdot,\cdot] \bigr) \cong \mathfrak{su}(2)
Proof:
\[\begin{aligned}
E_0 = I_2 \otimes I_2 = I_4 &\implies \forall X \in \mathfrak{H}(\mathbb{C}^4) : [E_0, X] = I_4 X - X I_4 = 0 && [\text{D.QB.0.2}, \text{LA}] \\
[W_i, W_j] &= \tfrac{1}{4}\bigl( \sigma_0 \otimes [\sigma_i, \sigma_j] + [\sigma_i, \sigma_j] \otimes \sigma_0 \bigr) = \tfrac{1}{4}\bigl( 2i\varepsilon_{ijk}(\sigma_0 \otimes \sigma_k + \sigma_k \otimes \sigma_0) \bigr) = i\varepsilon_{ijk} W_k && [\text{D.QB.0.2}, \text{LA}] \\
&\implies \bigl( \operatorname{span}_{\mathbb{R}}\{W_i\}, -i[\cdot,\cdot] \bigr) \cong \mathfrak{su}(2) && [\text{D.QB.0.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.6 [\Sigma]
Stmt: \forall i \in \{1,2,3\} : \bigl( [\Sigma, J_i] = 4i K_i \wedge [\Sigma, K_i] = -4i J_i \wedge [\Sigma, W_i] = 0 \bigr)
Proof:
\[\begin{aligned}
\sum_{a=1}^{3} [\sigma_a \otimes \sigma_a, J_i] &= 2i K_i + 2i K_i = 4i K_i && [\text{D.QB.0.2}, \text{LA}] \\
\sum_{a=1}^{3} [\sigma_a \otimes \sigma_a, K_i] &= -2i J_i - 2i J_i = -4i J_i && [\text{D.QB.0.2}, \text{LA}] \\
\Sigma = 2\mathbb{S} - E_0 \wedge [\mathbb{S}, W_i] = 0 \wedge [E_0, W_i] = 0 &\implies [\Sigma, W_i] = 2[\mathbb{S}, W_i] - [E_0, W_i] = 0 && [\text{T.QB.0.3}, \text{T.QB.0.4}, \text{T.QB.0.5}] \quad \blacksquare
\end{aligned}\]

T.QB.0.7 [J_i,K_j]
Stmt: \forall i,j \in \{1,2,3\} : \bigl( [J_i, J_j] = i\varepsilon_{ijk} W_k \wedge [K_i, K_j] = i\varepsilon_{ijk} W_k \wedge [J_i, K_j] = i(\delta_{ij}\Sigma - E^{ij}) \wedge [W_i, J_j] = i\varepsilon_{ijk} J_k \wedge [W_i, K_j] = i\varepsilon_{ijk} K_k \bigr)
Proof:
\[\begin{aligned}
[J_1, J_2] &= \tfrac{1}{4}[\sigma_2 \otimes \sigma_3 - \sigma_3 \otimes \sigma_2,\, \sigma_3 \otimes \sigma_1 - \sigma_1 \otimes \sigma_3] = \tfrac{1}{4}\bigl( -[\sigma_2, \sigma_1] \otimes I_2 - I_2 \otimes [\sigma_2, \sigma_1] \bigr) = i W_3 && [\text{D.QB.0.2}, \text{LA}] \\
[K_1, K_2] &= \tfrac{1}{4}\bigl( I_2 \otimes [\sigma_1, \sigma_2] + [\sigma_1, \sigma_2] \otimes I_2 \bigr) = i W_3 && [\text{D.QB.0.2}, \text{LA}] \\
[J_i, K_j] &= \tfrac{i}{2}\varepsilon_{iab}\bigl( \varepsilon_{bjm}(\sigma_a \otimes \sigma_m) - \varepsilon_{ajm}(\sigma_m \otimes \sigma_b) \bigr) = \tfrac{i}{2}\bigl( (\delta_{ij}\Sigma - \sigma_j \otimes \sigma_i) - (\sigma_i \otimes \sigma_j - \delta_{ij}\Sigma) \bigr) = i(\delta_{ij}\Sigma - E^{ij}) && [\text{D.QB.0.2}, \text{LA}] \\
[W_3, J_1] &= \tfrac{1}{4}\bigl( -\sigma_3 \otimes [\sigma_3, \sigma_2] + [\sigma_3, \sigma_2] \otimes \sigma_3 \bigr) = i J_2 \wedge [W_3, K_1] = \tfrac{1}{4}\bigl( I_2 \otimes [\sigma_3, \sigma_1] - [\sigma_3, \sigma_1] \otimes I_2 \bigr) = i K_2 && [\text{D.QB.0.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.8 [\mathfrak{u}(4)]
Stmt: \bigl( \mathfrak{H}(\mathbb{C}^4), (X,Y) \mapsto -i[X,Y] \bigr) \cong \mathfrak{u}(4) \wedge Z(\mathfrak{u}(4)) = \operatorname{span}_{\mathbb{R}}\{ E_0 \} \wedge \mathfrak{su}(4) = \operatorname{span}_{\mathbb{R}}\{ \Sigma, \hat{E}^{ij}, W_i, J_i, K_i \} \wedge \dim_{\mathbb{R}} \mathfrak{su}(4) = 15
Proof:
\[\begin{aligned}
\forall X,Y \in \mathfrak{H}(\mathbb{C}^4) : (-i[X,Y])^\dagger = -i[X,Y] &\wedge \dim_{\mathbb{R}} \mathfrak{H}(\mathbb{C}^4) = 16 \implies \bigl( \mathfrak{H}(\mathbb{C}^4), -i[\cdot,\cdot] \bigr) \cong \mathfrak{u}(4) && [\text{T.BT.3.2}, \text{D.QB.0.1}, \text{LA}] \\
\forall X \in \mathfrak{H}(\mathbb{C}^4) : [E_0, X] = 0 \wedge (\forall Y : [X, Y] = 0 \implies X \in \operatorname{span}_{\mathbb{R}}\{E_0\}) &\implies Z(\mathfrak{u}(4)) = \operatorname{span}_{\mathbb{R}}\{ E_0 \} && [\text{T.QB.0.5}, \text{LA}] \\
\mathfrak{T}(\sigma_\mu \otimes \sigma_\nu) = 4\delta_{\mu 0}\delta_{\nu 0} &\implies \ker\mathfrak{T} \cap \mathfrak{H}(\mathbb{C}^4) = \operatorname{span}_{\mathbb{R}}\{ \Sigma, \hat{E}^{ij}, W_i, J_i, K_i \} \wedge \dim_{\mathbb{R}} \mathfrak{su}(4) = 15 && [\text{T.QB.0.3}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.9 [\mathcal{E}_{++}]
Stmt: \mathcal{E}_{++} = \operatorname{span}_{\mathbb{R}}\{E_0\} \oplus \operatorname{span}_{\mathbb{R}}\{\hat{E}^{ij}\} \oplus \operatorname{span}_{\mathbb{R}}\{\Sigma\} \cong \mathbf{1} \oplus \mathbf{5} \oplus \mathbf{1} \wedge \Bigl( \forall a,i,j : [W_a, \hat{E}^{ij}] = i(\varepsilon_{aik}\hat{E}^{kj} + \varepsilon_{ajk}\hat{E}^{ik}) \Bigr) \wedge \Bigl( \forall c \in \mathbb{R} \setminus \{0\} : E_0 \neq c\Sigma \Bigr)
Proof:
\[\begin{aligned}
[W_a, E_0] = 0 \wedge [W_a, \Sigma] = 0 &\implies \operatorname{span}_{\mathbb{R}}\{E_0\} \cong \mathbf{1} \wedge \operatorname{span}_{\mathbb{R}}\{\Sigma\} \cong \mathbf{1} && [\text{T.QB.0.5}, \text{T.QB.0.6}] \\
[W_a, \hat{E}^{ij}] = [W_a, E^{ij}] - \tfrac{1}{3}\delta^{ij}[W_a, \Sigma] &= i(\varepsilon_{aik}\hat{E}^{kj} + \varepsilon_{ajk}\hat{E}^{ik}) \wedge \delta_{ij}\hat{E}^{ij} = 0 \implies \operatorname{span}_{\mathbb{R}}\{\hat{E}^{ij}\} \cong \mathbf{5} && [\text{D.QB.0.2}, \text{T.QB.0.6}, \text{SO3}] \\
E_0 \in Z(\mathfrak{u}(4)) \wedge [\Sigma, J_1] = 4i K_1 \neq 0 &\implies \Sigma \notin Z(\mathfrak{u}(4)) \implies \forall c \in \mathbb{R} \setminus \{0\} : E_0 \neq c\Sigma && [\text{T.QB.0.5}, \text{T.QB.0.6}, \text{T.QB.0.8}] \quad \blacksquare
\end{aligned}\]

T.QB.0.10 [\mathfrak{F}_4]
Stmt: |\mathfrak{F}_4| = 30 \wedge \Bigl( \forall \mathcal{F} \in \mathfrak{F}_4 : \gamma_{\mathcal{F}}^\dagger = \gamma_{\mathcal{F}} \wedge \gamma_{\mathcal{F}}^2 = I_4 \wedge \mathfrak{T}(\gamma_{\mathcal{F}}) = 0 \wedge \forall e \in \mathcal{F} : \{\gamma_{\mathcal{F}}, e\} = 0 \wedge \langle \mathcal{F} \rangle_{\mathbb{R}} \cong Cl(4,0) \Bigr) \wedge \Bigl( \forall P \in \mathfrak{P}_4 : |\{\mathcal{F} \in \mathfrak{F}_4 : \gamma_{\mathcal{F}} = \pm P\}| = 2 \Bigr) \wedge \Bigl( \mathcal{F}_0 := (\sigma_1 \otimes \sigma_2, \sigma_2 \otimes \sigma_2, \sigma_3 \otimes \sigma_2, \sigma_0 \otimes \sigma_1) \in \mathfrak{F}_4 \implies \gamma_{\mathcal{F}_0} = \sigma_0 \otimes \sigma_3 \wedge \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{R}}) = 2 \wedge \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{V}}) = 1 \Bigr) \wedge \bigl( \{ M \in \mathrm{End}(\mathbb{C}^4) : \forall i : [M, W_i] = 0 \} = \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} \wedge \neg \exists M \in \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} : (M^2 = I_4 \wedge \mathfrak{T}(M) = 0) \bigr) \wedge \bigl( \{ M \in \mathrm{End}(\mathbb{C}^4) : \forall i : \{M, W_i\} = 0 \} = \mathbb{C}\,\Pi_{\mathcal{V}} \wedge \operatorname{rk}(\Pi_{\mathcal{V}}) = 1 \bigr) \wedge \bigl( \{ m \in \mathrm{End}(\mathbb{C}^2) : \forall i : [m, \sigma_i] = 0 \} = \mathbb{C}\,I_2 \wedge \{ m \in \mathrm{End}(\mathbb{C}^2) : \forall i : \{m, \sigma_i\} = 0 \} = \{0\} \bigr) \wedge \bigl( \forall i : W_i \Pi_{\mathcal{V}} = 0 \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im} \Pi_{\mathcal{V}} \bigr) \wedge \bigl( \forall \mathcal{F} \in \mathfrak{F}_4 : [\gamma_{\mathcal{F}}, \mathbb{S}] = 0 \iff \exists i \in \{1,2,3\} : \gamma_{\mathcal{F}} = \pm \sigma_i \otimes \sigma_i \bigr)
Proof:
\[\begin{aligned}
\gamma_{\mathcal{F}}^2 &= (-1)^{\binom{4}{2}} e_1^2 e_2^2 e_3^2 e_4^2 = I_4 \wedge \mathfrak{T}(\gamma_{\mathcal{F}}) = -\mathfrak{T}(e_2 e_3 e_4 e_1) = -\mathfrak{T}(\gamma_{\mathcal{F}}) \implies \mathfrak{T}(\gamma_{\mathcal{F}}) = 0 && [\text{D.QB.0.3}, \text{LA}] \\
|\mathfrak{F}_4| &= 30 \wedge \forall P \in \mathfrak{P}_4 : |\{\mathcal{F} \in \mathfrak{F}_4 : \gamma_{\mathcal{F}} = \pm P\}| = 2 \wedge \forall \mathcal{F} \in \mathfrak{F}_4 : \dim_{\mathbb{R}} \langle \mathcal{F} \rangle_{\mathbb{R}} = 16 \implies \langle \mathcal{F} \rangle_{\mathbb{R}} \cong Cl(4,0) && [\text{D.QB.0.3}, \text{LA}] \\
\gamma_{\mathcal{F}_0} &= (\sigma_1\sigma_2\sigma_3\sigma_0) \otimes (\sigma_2^3\sigma_1) = (i I_2) \otimes (-i\sigma_3) = \sigma_0 \otimes \sigma_3 \implies \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{R}}) = 2 \wedge \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{V}}) = 1 && [\text{D.QB.0.3}, \text{T.QB.0.4}, \text{LA}] \\
[M, W_i] = 0\ (\forall i) &\iff M \in \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} && [\text{T.BT.3.5}, \text{T.QB.0.5}] \\
M = a\Pi_{\mathcal{R}} + b\Pi_{\mathcal{V}} \wedge M^2 = I_4 &\implies a^2 = b^2 = 1 \implies \mathfrak{T}(M) = 3a + b \in \{\pm 4, \pm 2\} \implies \mathfrak{T}(M) \neq 0 && [\text{T.QB.0.4}] \\
M \in \mathrm{GL}_4(\mathbb{C}) \wedge \{M, W_i\} = 0\ (\forall i) &\implies \mathrm{Ad}_M([W_1, W_2]) = [-W_1, -W_2] = i W_3 \neq -i W_3 = \mathrm{Ad}_M(i W_3) \implies \bot && [\text{T.QB.0.5}] \\
\sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} &\implies \forall i : W_i \Pi_{\mathcal{V}} = 0 \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im}\Pi_{\mathcal{V}} \wedge \{M : \{M, W_i\} = 0\} = \mathbb{C}\Pi_{\mathcal{V}} && [\text{T.QB.0.4}, \text{LA}] \\
\mathbb{C}^2\ \mathrm{SU}(2)\text{-irr.} &\implies \{m : \forall i : [m,\sigma_i] = 0\} = \mathbb{C}I_2 \wedge \{m : \forall i : \{m,\sigma_i\} = 0\} = \{0\} && [\text{SC}, \text{LA}] \\
[\sigma_\mu \otimes \sigma_\nu, \mathbb{S}] = 0 &\iff \sigma_\mu \otimes \sigma_\nu = \sigma_\nu \otimes \sigma_\mu \iff \mu = \nu && [\text{T.BT.3.3}, \text{D.QB.0.3}] \quad \blacksquare
\end{aligned}\]

T.QB.0.11 [\mathcal{R}\sqcup\mathcal{V}]
Stmt: \Bigl( \forall (p,q) \in (\mathcal{Q} \times \mathcal{Q}) \setminus \Delta_{\mathcal{Q}} : \bigl[ (p,q) \in \mathcal{R} \bigr] \underline{\vee} \bigl[ (p,q) \in \mathcal{V} \bigr] \Bigr) \wedge \Bigl( \exists \rho_0, \rho_\pi \in \mathcal{D}_1(\mathcal{H}_{pq}) : p_{\mathcal{V}}(\rho_0) \le \varepsilon_q \wedge p_{\mathcal{V}}(\rho_\pi) \ge 1 - \varepsilon_q \Bigr)
Proof:
\[\begin{aligned}
p_{\mathcal{V}}(\rho_{pq}) &\in [0,1] \subset \mathbb{R} \wedge \varepsilon_q \in [0,1] && [\text{T.BT.3.5}, \text{D.QB.0.4}] \\
\forall x \in \mathbb{R} &: \bigl( (x \le \varepsilon_q \vee x \ge 1 - \varepsilon_q) \underline{\vee} (\varepsilon_q < x < 1 - \varepsilon_q) \bigr) && [\text{T.BT.2.2}] \\
\mathcal{V} = ((\mathcal{Q} \times \mathcal{Q}) \setminus \Delta_{\mathcal{Q}}) \setminus \mathcal{R} &\implies \bigl[ (p,q) \in \mathcal{R} \bigr] \underline{\vee} \bigl[ (p,q) \in \mathcal{V} \bigr] && [\text{D.QB.0.4}] \\
\exists \rho_0, \rho_\pi \in \mathcal{D}_1(\mathcal{H}_{pq}) &: p_{\mathcal{V}}(\rho_0) = 0 \le \varepsilon_q \wedge p_{\mathcal{V}}(\rho_\pi) = 1 \ge 1 - \varepsilon_q && [\text{T.BT.3.5}, \text{D.QB.0.4}] \quad \blacksquare
\end{aligned}\]

T.QB.0.12 [\varepsilon_q]
Stmt: \bigl( n_{\mathcal{R}} = 0 \implies \forall (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : \rho_{pq} = \rho_\circ \notin \mathcal{R} \bigr) \implies \Bigl( 0 \le \varepsilon_q < \tfrac{1}{4} \wedge [0, \varepsilon_q] \cap [1 - \varepsilon_q, 1] = \emptyset \Bigr) \wedge \Bigl( \varepsilon_q = 0 \implies \bigl[ (p,q) \in \mathcal{R} \iff (\operatorname{supp}(\rho_{pq}) \subseteq \vee^2 \vee \rho_{pq} = \Pi_{\mathcal{V}}) \bigr] \Bigr)
Proof:
\[\begin{aligned}
p_{\mathcal{V}}(\rho_\circ) &= \tfrac{1}{4} && [\text{T.BT.3.5}] \\
\rho_\circ \notin \mathcal{R} &\iff \neg\bigl( \tfrac{1}{4} \le \varepsilon_q \vee \tfrac{1}{4} \ge 1 - \varepsilon_q \bigr) \iff \varepsilon_q < \tfrac{1}{4} \wedge \varepsilon_q < \tfrac{3}{4} && [\text{D.QB.0.4}] \\
\varepsilon_q \in [0,1] \wedge \varepsilon_q < \tfrac{1}{4} &\implies 0 \le \varepsilon_q < \tfrac{1}{4} < \tfrac{1}{2} < 1 - \varepsilon_q \implies [0, \varepsilon_q] \cap [1 - \varepsilon_q, 1] = \emptyset && [\text{D.QB.0.4}, \text{T.BT.2.2}] \\
\varepsilon_q = 0 \wedge \rho_{pq} \succeq 0 \wedge \Pi_{\mathcal{V}} \succeq 0 &\implies \bigl( \mathfrak{T}(\Pi_{\mathcal{V}} \rho_{pq}) = 0 \iff \Pi_{\mathcal{V}} \rho_{pq} \Pi_{\mathcal{V}} = 0 \iff \operatorname{supp}(\rho_{pq}) \subseteq \vee^2 \bigr) && [\text{D.BT.3.1}, \text{T.QB.0.4}, \text{LA}] \\
\varepsilon_q = 0 \wedge \operatorname{rk}(\Pi_{\mathcal{V}}) = 1 &\implies \bigl( \mathfrak{T}(\Pi_{\mathcal{V}} \rho_{pq}) = 1 \wedge \mathfrak{T}(\rho_{pq}) = 1 \iff \rho_{pq} = \Pi_{\mathcal{V}} \bigr) && [\text{D.BT.3.1}, \text{T.QB.0.4}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.0.13 [\Phi]
Stmt: \forall e \in E_{\mathcal{R}} : \Bigl( e^{i\phi_e} \in \mathrm{O}(\wedge^2_{\mathbb{R}}) \implies e^{i\phi_e} \in \{+1, -1\} = e^{i\Phi_0} \wedge \phi_e \in \Phi_0 \pmod{2\pi} \wedge \log_2 |\Phi_0| = 1 \Bigr)
Proof:
\[\begin{aligned}
\dim_{\mathbb{C}} \mathcal{H}_q = 2 &\implies \dim_{\mathbb{R}} \wedge^2_{\mathbb{R}} = \binom{2}{2} = 1 && [\text{T.BT.3.1}, \text{T.BT.3.3}, \text{LA}] \\
e^{i\phi_e} \in \mathrm{O}(1) &\implies e^{i\phi_e} \in \{+1, -1\} = e^{i\Phi_0} && [\text{T.BT.2.3}] \\
&\implies \phi_e \in \Phi_0 \pmod{2\pi} \wedge \log_2 |\Phi_0| = \log_2 2 = 1 && [\text{A.2}, \text{D.QB.0.5}, \text{T.BT.2.2}] \quad \blacksquare
\end{aligned}\]

T.QB.0.14 [\mathcal{R}_\to]
Stmt: \forall e = (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : \bigl( e \in \mathcal{R}_\to(p) \iff e \mapsto (\mathcal{G}_{n_{E_{\mathcal{R}}}(q)}, \phi_e) \bigr)
Proof:
\[\begin{aligned}
e \in \mathcal{R}_\to(p) &\implies e \in E_{\mathcal{R}} \implies \exists \phi_e \in \Phi \wedge q \in V_{n_{E_{\mathcal{R}}}(q)} = \mathcal{G}_{n_{E_{\mathcal{R}}}(q)} \implies e \mapsto (\mathcal{G}_{n_{E_{\mathcal{R}}}(q)}, \phi_e) && [\text{D.QB.0.5}] \\
e \mapsto (\mathcal{G}_{n_{E_{\mathcal{R}}}(q)}, \phi_e) &\implies e \notin \mathcal{V} \implies e \in \mathcal{R}_\to(p) && [\text{T.QB.0.11}] \quad \blacksquare
\end{aligned}\]

T.QB.0.15 [n_{\max},N_{\mathrm{c}}]
Stmt: \bigl( \forall v \in \mathcal{Q} : D_\tau(n_{E_{\mathcal{R}}}(v)) \le C_{\mathfrak{q}} \iff n_{E_{\mathcal{R}}}(v) \le 3 \bigr) \wedge \max_{n \le 3} \dim_{\mathbb{C}} \mathcal{H}_{\mathfrak{s}}^{(n)} = 3 = \lfloor \log_2 C_{\mathfrak{q}} \rfloor - 1 \wedge \Bigl( \forall S \subseteq E_{\mathcal{R}} : \bigl[ (\forall (p,q) \in S : (q,p) \in S) \wedge d_S(v) := |\{\{p,q\} : (p,q) \in S \wedge v \in \{p,q\}\}| \implies \forall v \in \mathcal{Q} : \bigl( n_{E_{\mathcal{R}}}(v) \ge 2 d_S(v) \wedge (d_S(v) \ge 2 \implies O(n_{E_{\mathcal{R}}}(v)) > 0) \bigr) \bigr] \Bigr)
Proof:
\[\begin{aligned}
D_\tau(n) \le C_{\mathfrak{q}} &\iff 2^{n+1} \le 16 \iff n \le 3 && [\text{T.BT.3.2}] \\
\dim_{\mathbb{C}} \mathcal{H}_{\mathfrak{s}}^{(n)} = n \wedge n \le 3 &\implies \max_{n \le 3} \dim_{\mathbb{C}} \mathcal{H}_{\mathfrak{s}}^{(n)} = 3 = \lfloor \log_2 16 \rfloor - 1 && [\text{D.QB.0.6}, \text{T.BT.3.2}] \\
\forall \{p,q\} \in S : (p,q), (q,p) \in E_{\mathcal{R}} &\implies \partial_{E_{\mathcal{R}}}^{\leftarrow}(v) \ge d_S(v) \wedge \partial_{E_{\mathcal{R}}}^{\rightarrow}(v) \ge d_S(v) \implies n_{E_{\mathcal{R}}}(v) \ge 2 d_S(v) && [\text{D.BT.0.8}] \\
d_S(v) \ge 2 &\implies n_{E_{\mathcal{R}}}(v) \ge 4 \implies D_\tau(n_{E_{\mathcal{R}}}(v)) \ge 32 > 16 \implies O(n_{E_{\mathcal{R}}}(v)) > 0 && [\text{T.BT.3.2}] \quad \blacksquare
\end{aligned}\]
D.QB.1.1 [g_{\mu\nu},\Upsilon,\mathfrak{h}]
Type: \mathfrak{h} \in \mathbb{R}_{>0} \wedge X_{(+)} \in \mathcal{E}_{++} \wedge X_{(-)} \in \mathcal{E}_{+-} \wedge \bar{g}_{\mu\nu}, g_{\mu\nu}, \Omega, \Upsilon, G_N, \kappa \in \mathbb{R} \wedge \theta_{\mathrm{P4}} \in \mathbb{R}^8
Sema: [\mathfrak{h}] := -\tfrac{1}{2} \wedge (c = \hbar = k_B = 1) \wedge G_N := \frac{\mathfrak{h}^2}{4\ln 2} \wedge \kappa^2 := 8\pi G_N \wedge \theta_{\mathrm{P4}} := (g, g', h_0, c_W, \Lambda, \varkappa, \beta, \alpha_\Omega) \wedge X_{(+)} := a_{00} E_0 + q_{ij} E^{ij} \wedge q_{ij} = q_{ji} \wedge X_{(-)} := w_i W_i \wedge \Sigma_{\mathrm{tr}} := \delta^{ij} q_{ij} \wedge \hat{h}_{ij} := q_{ij} - \tfrac{1}{3}\delta_{ij}\Sigma_{\mathrm{tr}} \wedge h := \tfrac{1}{3}\Sigma_{\mathrm{tr}} \wedge N_i := \beta w_i \wedge \Omega := e^{\alpha_\Omega a_{00}} \wedge \bar{g}_{00} := -1 \wedge \bar{g}_{0i} := \varkappa N_i \wedge \bar{g}_{ij} := \delta_{ij} + \varkappa(\hat{h}_{ij} + \tfrac{1}{3}\delta_{ij}\Sigma_{\mathrm{tr}}) \wedge g_{\mu\nu} := \Omega^2 \bar{g}_{\mu\nu} \wedge \Upsilon := \ln \Omega \wedge \Upsilon_\mu := \bar{\nabla}_\mu \Upsilon

D.QB.1.2 [\delta h,J^\pm,\mathfrak{C}(\mathcal{R})]
Type: s,t : E_{\mathcal{R}} \to \mathcal{Q} \wedge \delta h : \mathcal{P}(E_{\mathcal{R}}) \to \tau \wedge J^+, J^- \subseteq \mathcal{D}_1(\mathcal{H}_{pq})^2 \wedge \mathfrak{C}(\mathcal{R}) : \mathbf{Set} \wedge \mathcal{B}_J \subseteq \mathfrak{C}(\mathcal{R}) \wedge x^0 : \tau \to \mathbb{R} \wedge \mathrm{dom}_\tau : \mathcal{Q} \to \mathcal{P}(\mathcal{Q} \cup E_{\mathcal{R}})
Sema: s(p,q) := p \wedge t(p,q) := q \wedge \delta h(\gamma) := |\{ e \in \gamma : e \in E_{\mathcal{R}} \}| \wedge \bigl( (\rho, \rho') \in J^+ :\iff (p,q) \notin \mathcal{R}(\rho) \wedge (p,q) \in \mathcal{R}(\rho') \bigr) \wedge \bigl( (\rho, \rho') \in J^- :\iff (p,q) \in \mathcal{R}(\rho) \wedge (p,q) \notin \mathcal{R}(\rho') \bigr) \wedge \mathfrak{C}(\mathcal{R}) := \{ (E_C, \sigma_C, J_C, \tau_C) : E_C \subseteq E_{\mathcal{R}} \wedge |E_C| < \aleph_0 \wedge \sigma_C : E_C \to \{\pm 1\} \wedge J_C : E_C \to \{+1, -1\} \wedge \tau_C : V(E_C) \to \tau^2 \} \wedge \bigl( C \in \mathcal{B}_J :\iff |J_C^{-1}(+1)| = |J_C^{-1}(-1)| \bigr) \wedge x^0(\tau_n) := \sum_{k < n} \delta\tau_k \wedge \mathrm{dom}_\tau(v) \subseteq \{ v \} \cup \{ e \in E_{\mathcal{R}} : v \in \{s(e), t(e)\} \}

D.QB.1.3 [\mathcal{P}_{\mathcal{R}},ds^2,\mathrm{Hol}]
Type: \mathcal{P}_{\mathcal{R}} : \mathbf{Set} \wedge \partial : \mathcal{P}_{\mathcal{R}} \to \mathbb{Z}[\mathcal{Q}] \wedge \mathcal{P}_\circ, \mathcal{P}_\to, \mathcal{T}_0, \Gamma_\gamma, \Gamma_g \subseteq \mathcal{P}_{\mathcal{R}} \wedge ds^2, \widehat{ds}^{\,2} : E_{\mathcal{R}} \to \mathbb{R} \wedge \Theta, \Phi_{\mathrm{sp}} : \mathcal{P}_{\mathcal{R}} \to \mathbb{R} \wedge \mathrm{Hol} : \mathcal{P}_{\mathcal{R}} \to \mathrm{U}(1)
Sema: \mathcal{P}_{\mathcal{R}} := \Bigl\{ (e_1, \dots, e_k) \in E_{\mathcal{R}}^k : k \in \tau_+ \wedge \forall j < k : t(e_j) = s(e_{j+1}) \Bigr\} \wedge s(e_1, \dots, e_k) := s(e_1) \wedge t(e_1, \dots, e_k) := t(e_k) \wedge \partial c := t(c) - s(c) \wedge \mathcal{P}_\circ := \{ c \in \mathcal{P}_{\mathcal{R}} : \partial c = 0 \wedge c \in \mathcal{B}_J \} \wedge \mathcal{P}_\to := \mathcal{P}_{\mathcal{R}} \setminus \mathcal{P}_\circ \wedge \Delta S := \mathsf{E}_\circ + \mathsf{E}_\to \wedge ds^2(e) := g_{\mu\nu}(e)\,\Delta x^\mu_e\,\Delta x^\nu_e \wedge \widehat{ds}^{\,2}(e) := \frac{ds^2(e)}{\mathfrak{h}^2} \wedge \Delta x^{\mu}_{(q,p)} = -\Delta x^{\mu}_{(p,q)} \wedge \Theta(\gamma) := \sum_{e \in \gamma} \widehat{ds}^{\,2}(e) \wedge \Phi_{\mathrm{sp}}(\gamma) := \sum_{e \in \gamma} \alpha_e\,\widehat{ds}^{\,2}(e) \wedge \mathrm{Hol}(\gamma) := e^{i\Phi_{\mathrm{sp}}(\gamma)} \wedge \mathcal{T}_0 := \{ \gamma \in \mathcal{P}_{\mathcal{R}} : \forall e \in \gamma : \widehat{ds}^{\,2}(e) = 0 \} \wedge \Gamma_\gamma := \{ c \in \mathcal{T}_0 : V(c) \subseteq V_2 \} \wedge \Gamma_g := \{ c \in \mathcal{T}_0 : V(c) \cap V_3 \neq \emptyset \}

D.QB.1.4 [f_v,\aleph,q_{\mathrm{EM}},G,\mathcal{J}]
Type: f_v : V_{(1,1)} \to \{-1,0,+1\} \wedge \aleph : \{\pm 1\}^{E_C} \times \mathfrak{C}(\mathcal{R}) \to \tau \wedge q_{\mathrm{EM}} : \mathcal{P}_{\mathcal{R}} \to \{-1,0,+1\} \wedge G^{(n)} : E_{\mathcal{R}} \to \mathrm{U}(1) \wedge \mathcal{J} : \mathfrak{C}(\mathcal{R}) \to \mathbb{C}
Sema: f_v := \frac{\sigma_{\rightarrow}(v) - \sigma_{\leftarrow}(v)}{2} \wedge \aleph_v := |f_v| \wedge \aleph(\sigma, C) := \sum_{v \in C} \aleph_v \wedge q_{\mathrm{EM}}(c) := \frac{\sigma_{s(c)} - \sigma_{t(c)}}{2} \wedge G^{(n)}(e) := \sigma_e \exp\bigl(i\alpha_e \widehat{ds}^{\,2}(e)\bigr) \wedge \mathcal{J}(C) := \prod_{e \in J_C^{-1}(+1)} (+1) \cdot \prod_{e \in J_C^{-1}(-1)} (+1)^*

D.QB.1.5 [\mathbf{F},\mathcal{K}_n,\mathcal{P}_M^{(n)}]
Type: \mathfrak{I}_{\mathbf{F}} : \mathbf{Set} \wedge \mathcal{K}_A : \mathbf{Set} \wedge \mathbf{F} : \mathcal{K}_A \to \mathcal{K}_A \wedge \iota_n : \mathfrak{u}(n) \to \mathcal{K}_A\ (n \in \{1,2,3\}) \wedge \mathcal{A} : \tau \to \mathcal{P}(\mathfrak{I}_{\mathbf{F}}) \wedge \mathcal{K}_n \subseteq \mathcal{K}_A \wedge \mathcal{P}_M^{(n)} \in \mathrm{End}(\mathcal{K}_A)
Sema: \mathfrak{I}_{\mathbf{F}} := \{ J^+, J^-, G, W, H, D^+, \mathrm{EM}, \mathrm{S}, D^- \} \wedge \mathcal{K}_A := \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} \mathcal{K}^{(A)} \wedge \mathbf{F} := \mathbf{F}_{(+,\mathcal{R})} \oplus \mathbf{F}_{(-,\mathcal{R})} \oplus \mathbf{F}_{(+,\mathcal{V})} \oplus \mathbf{F}_{(-,\mathcal{V})} \oplus \mathbf{F}_{\mathrm{v}} \wedge \mathbf{F}_{(+,\mathcal{R})} := F_G \oplus F_H \oplus F_{D^+} \wedge \mathbf{F}_{(-,\mathcal{R})} := F_{W^+} \oplus F_{W^-} \oplus F_Z \wedge \mathbf{F}_{(+,\mathcal{V})} := F_{J^+} \wedge \mathbf{F}_{(-,\mathcal{V})} := F_{J^-} \wedge \mathbf{F}_{\mathrm{v}} := F_{\mathrm{EM}} \oplus F_{\mathrm{S}} \oplus F_{D^-} \wedge F_{D^+} := \Lambda\,\mathbb{I} \wedge F_{D^-} := \bigoplus_{n \ge 4} F_n \wedge \iota_2(Z(\mathfrak{u}(2))) := \mathcal{K}^{(\mathrm{EM})} \wedge \iota_3(\mathfrak{su}(3)) := \mathcal{K}^{(\mathrm{S})} \wedge \mathcal{K}_n := \bigoplus_{A \in \mathcal{A}(n)} \mathcal{K}^{(A)} \wedge (\mathcal{P}_M^{(n)})^2 = \mathcal{P}_M^{(n)} = (\mathcal{P}_M^{(n)})^\dagger \wedge \operatorname{im}(\mathcal{P}_M^{(n)}) = \mathcal{K}_n \wedge \mathbf{F}_M^{(n)} := \mathcal{P}_M^{(n)} \mathbf{F} \mathcal{P}_M^{(n)}

D.QB.1.6 [w,Z,\mathfrak{U}_\star]
Type: w : \mathfrak{C}(\mathcal{R}) \to \mathbb{C} \wedge Z : \mathcal{P}(\mathcal{Q}^2) \to \mathbb{C} \wedge Z_n : \mathcal{P}(\mathcal{Q}^2) \to \mathbb{C} \wedge \mathfrak{U}_\star \subseteq \mathfrak{C}(\mathcal{R})
Sema: w(C) := \mathcal{J}(C) \Bigl( \prod_{e \in E_C} G(e) \Bigr) (-1)^{\aleph(\sigma, C)} \wedge Z(\mathcal{R}) := \sum_{C \in \mathfrak{C}(\mathcal{R})} \sum_{\sigma} w(C) \wedge Z_n(\mathcal{R}) := \lim_{\varepsilon \to 0^+} \langle \psi_1 | \bigl((1 + i\varepsilon)I - \mathbf{F}_M^{(n)}\bigr)^{-1} | \psi_0 \rangle \wedge \bigl( \mathrm{pole}(Z_n(\mathcal{R})) = k^2 \implies m^2 := k^2 \bigr) \wedge \mathfrak{U}_\star := \bigl\{ C \in \mathfrak{C}(\mathcal{R}) : \partial C = 0 \wedge C \in \mathcal{B}_J \wedge C \in \operatorname{im}(\mathcal{P}_M) \bigr\}

D.QB.1.7 [W^\pm,Z,A,B,M,\Pi_{\mathcal{C}}]
Type: W^\pm \in \mathfrak{su}(2)_{\mathbb{C}} \wedge Z, A \in \mathcal{K}_A \wedge \theta_W \in \mathbb{R} \wedge q^i \in \mathcal{H}_{\mathfrak{s}}^{(3)} \wedge r_i \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \wedge B, M \in \mathbb{C} \wedge \Pi_{\mathcal{C}}(\Sigma; C) \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(\Sigma)})
Sema: W^\pm := \frac{1}{\sqrt{2}}(W_1 \mp i W_2) \wedge Z := \cos\theta_W\, W_3 - \sin\theta_W\, Y \wedge A := \sin\theta_W\, W_3 + \cos\theta_W\, Y \wedge B := \varepsilon_{ijk} q^i q^j q^k \wedge M := \delta^i{}_j q^j r_i \wedge \partial\Sigma := \{ e \in E_{\mathcal{R}} : |\{s(e),t(e)\} \cap \Sigma| = 1 \} \wedge \mathcal{M}(\Sigma) := \{ C|_\Sigma : C \in \mathfrak{U}_\star \} \wedge \partial_{\mathrm{c}}(\Sigma; C) := \{ v \in \mathcal{Q}_{\mathrm{c}}(\Sigma) : \pi_C(v) \not\subseteq \Sigma \} \wedge \mathcal{C}(\Sigma; C) := \mathbf{1}_{\{\emptyset\}}(\partial_{\mathrm{c}}(\Sigma; C)) \wedge \Pi_{\mathcal{C}}(\Sigma; C) := \mathcal{C}(\Sigma; C)\,\mathbb{I}_\Sigma^{(\mathrm{S})}

D.QB.1.8 [\omega,\Theta_{\mathfrak{L}},\mathfrak{M}]
Type: \omega, \Theta_{\mathfrak{L}} : \mathfrak{C}(\mathcal{R}) \to \mathfrak{C}(\mathcal{R}) \wedge \mathfrak{M} \in \mathrm{End}(V_0 \oplus V_1) \wedge \operatorname{Str} : \mathrm{End}(V_0 \oplus V_1) \to \mathbb{C} \wedge [\cdot,\cdot\} : \mathrm{End}(V_0 \oplus V_1)^2 \to \mathrm{End}(V_0 \oplus V_1)
Sema: \omega : \bigl( (p,q) \mapsto (q,p) \wedge q_{\mathrm{EM}} \mapsto -q_{\mathrm{EM}} \wedge W^+ \leftrightarrow W^- \bigr) \wedge \Theta_{\mathfrak{L}} : \bigl( (t_0,\dots,t_k) \mapsto (t_k,\dots,t_0) \wedge J^+ \leftrightarrow J^- \wedge G(e) \mapsto G(e)^* \wedge \mathcal{J}(C) \mapsto \mathcal{J}(C)^* \bigr) \wedge \mathfrak{M} = \begin{pmatrix} B & Q \\ R & F \end{pmatrix} \wedge \bigl( \mathfrak{M}^\dagger = \mathfrak{M} \iff B^\dagger = B \wedge F^\dagger = F \wedge R = Q^\dagger \bigr) \wedge \operatorname{Str}(\mathfrak{M}) := \mathfrak{T}(B) - \mathfrak{T}(F) \wedge [X, Y\} := XY - (-1)^{|X||Y|} YX

T.QB.1.1 [J^\pm]
Stmt: \bigl( J^+ \implies (\Delta n_{\mathcal{R}}, \delta h, \delta\tau) = (+1, +1, +1) \bigr) \wedge \bigl( J^- \implies (\Delta n_{\mathcal{R}}, \delta h, \delta\tau) = (-1, -1, -1) \bigr)
Proof:
\[\begin{aligned}
(\rho, \rho') \in J^\pm &\implies \exists!\, (p,q) : \Delta \mathbf{1}_{\mathcal{R}}(p,q) = \pm 1 \implies \Delta n_{\mathcal{R}} = \pm 1 && [\text{D.QB.0.4}, \text{D.QB.1.2}] \\
\Delta |E_{\mathcal{R}}| = \Delta n_{\mathcal{R}} &\implies \delta h = \pm 1 && [\text{D.QB.1.2}] \\
\mathrm{dom}_\tau(v) \subseteq \{v\} \cup \{e \ni v\} &\implies \delta\tau = \pm 1 && [\text{D.BT.0.7}, \text{D.QB.1.2}] \quad \blacksquare
\end{aligned}\]

T.QB.1.2 [\delta h,\delta\tau]
Stmt: \forall \gamma = (e_1, \dots, e_{\delta h}) \in \mathcal{P}_\to : \Bigl[ \bigl( \forall j \neq k : e_j \neq e_k \bigr) \implies \mathsf{E}(\gamma) = \delta h(\gamma)\ln 2 \wedge \delta h(\gamma) \le 4\,\delta\tau(\gamma) \wedge \mathsf{E}(\gamma) \le \min\bigl(\delta h(\gamma), 4\,\delta\tau(\gamma)\bigr)\ln 2 \Bigr]
Proof:
\[\begin{aligned}
\forall j : \sigma_{e_j} \in \{+1,-1\} &\implies |\Phi^{\delta h}| = 2^{\delta h} \implies \mathsf{E}(\gamma) = \ln(2^{\delta h}) = \delta h(\gamma)\ln 2 && [\text{T.QB.0.13}, \text{D.QB.1.2}] \\
C_{\mathfrak{q}} = 16 &\implies \log_2 C_{\mathfrak{q}} = 4 \implies \delta\tau(\gamma) \cdot \log_2 C_{\mathfrak{q}} = 4\,\delta\tau(\gamma) && [\text{T.BT.3.2}] \\
2^5 = 32 > 16 = C_{\mathfrak{q}} &\implies \delta h(\gamma) \le 4\,\delta\tau(\gamma) \implies \mathsf{E}(\gamma) \le \min\bigl(\delta h(\gamma), 4\,\delta\tau(\gamma)\bigr)\ln 2 && [\text{T.BT.3.2}] \quad \blacksquare
\end{aligned}\]

T.QB.1.3 [P,\pi]
Stmt: \Bigl( P(C) := \prod_{e \in E_C} \sigma_e \wedge \pi(C) := (-1)^{\aleph(\sigma, C)} \Bigr) \implies \Bigl( \exists C_1, C_2 : \bigl[ \pi(C_1) = \pi(C_2) \wedge P(C_1) \neq P(C_2) \bigr] \wedge \exists C_3, C_4 : \bigl[ P(C_3) = P(C_4) \wedge \pi(C_3) \neq \pi(C_4) \bigr] \wedge \forall L \ge 4 : (P, \pi)(\{\pm 1\}^L) = \{\pm 1\}^2 \Bigr)
Proof:
\[\begin{aligned}
\sigma^{(1)} := (+,-,+) &\implies \aleph = 2 \wedge \pi = +1 \wedge P = -1 && [\text{D.QB.1.4}] \\
\sigma^{(2)} := (-,+,-) &\implies \aleph = 2 \wedge \pi = +1 \wedge P = +1 && [\text{D.QB.1.4}] \\
\sigma^{(3)} := (+,+,+,+) &\implies \aleph = 0 \wedge \pi = +1 \wedge P = +1 && [\text{D.QB.1.4}] \\
\sigma^{(4)} := (+,+,-,-) &\implies \aleph = 1 \wedge \pi = -1 \wedge P = +1 && [\text{D.QB.1.4}] \\
\sigma^{(5)} := (+,+,+,-) &\implies \aleph = 1 \wedge \pi = -1 \wedge P = -1 && [\text{D.QB.1.4}] \\
\{ (P, \pi)(\sigma^{(k)}) \}_{k \in \{2,1,4,5\}} &= \{(+,+), (-,+), (+,-), (-,-)\} = \{\pm 1\}^2 && [\text{D.QB.1.4}] \quad \blacksquare
\end{aligned}\]

T.QB.1.4 [C_{\mathfrak{q}},\mathbf{F}]
Stmt: \bigl( \mathbf{F}_{(+,\mathcal{R})}, \mathbf{F}_{(-,\mathcal{R})}, \mathbf{F}_{(+,\mathcal{V})}, \mathbf{F}_{(-,\mathcal{V})} \bigr) = \bigl( \mathcal{E}_{++}, \mathcal{E}_{+-}, \mathcal{E}_{-+}, \mathcal{E}_{--} \bigr) \wedge \bigl( \dim_{\mathbb{R}} F_{J^+}, \dim_{\mathbb{R}} F_{J^-}, \dim_{\mathbb{R}} F_G, \dim_{\mathbb{R}} F_W, \dim_{\mathbb{R}} F_H, \dim_{\mathbb{R}} F_{D^+} \bigr) = (3,3,5,3,1,1) \wedge 3 + 3 + 5 + 3 + 1 + 1 = 16 = C_{\mathfrak{q}}
Proof:
\[\begin{aligned}
\dim_{\mathbb{R}}(\mathcal{E}_{-+}, \mathcal{E}_{--}, \operatorname{span}\{\hat{E}^{ij}\}, \mathcal{E}_{+-}, \operatorname{span}\{\Sigma\}, \operatorname{span}\{E_0\}) &= (3,3,5,3,1,1) && [\text{T.QB.0.2}, \text{T.QB.0.3}, \text{D.QB.1.5}] \\
3 + 3 + 5 + 3 + 1 + 1 &= 16 = C_{\mathfrak{q}} && [\text{T.BT.3.2}] \quad \blacksquare
\end{aligned}\]

T.QB.1.5 [\mathcal{A}(n),\mathcal{K}_n]
Stmt: \mathcal{A}(0) = \{ J^+, J^- \} \wedge \mathcal{A}(1) = \{ J^+, J^-, G, W, H, D^+ \} \wedge \mathcal{A}(2) = \mathcal{A}(1) \cup \{ \mathrm{EM} \} \wedge \mathcal{A}(3) = \mathcal{A}(2) \cup \{ \mathrm{S} \} \wedge \forall n \ge 4 : \mathcal{A}(n) = \mathcal{A}(3) \cup \{ D^- \} \wedge \mathcal{K}_0 \subset \mathcal{K}_1 \subset \mathcal{K}_2 \subset \mathcal{K}_3 \subset \mathcal{K}_{n \ge 4} \wedge \bigl( \dim\mathcal{K}_0, \dim\mathcal{K}_1, \dim\mathcal{K}_2, \dim\mathcal{K}_3 \bigr) = (6,16,17,25) \wedge \forall n \in \tau : \mathfrak{T}(\mathcal{P}_M^{(n)}) = \dim \mathcal{K}_n
Proof:
\[\begin{aligned}
v \in V_0 &\implies \forall e \ni v : e \in \mathcal{V} \implies \mathcal{A}(0) = \{ J^+, J^- \} \wedge \dim \mathcal{K}_0 = 3 + 3 = 6 && [\text{T.QB.0.4}, \text{T.QB.1.4}] \\
v \in V_1 &\implies \vee^2 \neq \{0\} \implies \mathcal{A}(1) = \{ J^+, J^-, G, W, H, D^+ \} \wedge \dim \mathcal{K}_1 = 6 + 5 + 3 + 1 + 1 = 16 && [\text{T.QB.0.4}, \text{T.QB.1.4}] \\
\mathfrak{u}(n) = \mathfrak{su}(n) \oplus \mathfrak{u}(1) &\implies \bigl( n = 2 : \dim Z(\mathfrak{u}(2)) = 1 \wedge \iota_2(\mathfrak{su}(2)) \cong \operatorname{span}\{W_i\} \implies \dim \mathcal{K}_2 = 17 \bigr) && [\text{D.QB.1.5}, \text{T.QB.0.5}, \text{LA}] \\
n = 3 &\implies \dim \mathfrak{su}(3) = 3^2 - 1 = 8 \implies \dim \mathcal{K}_3 = 17 + 8 = 25 && [\text{D.QB.1.5}, \text{LA}] \\
n \ge 4 &\implies O(n) > 0 \implies D^- \in \mathcal{A}(n) && [\text{T.QB.0.15}, \text{D.QB.1.5}] \\
(\mathcal{P}_M^{(n)})^2 = \mathcal{P}_M^{(n)} = (\mathcal{P}_M^{(n)})^\dagger &\implies \mathfrak{T}(\mathcal{P}_M^{(n)}) = \dim \operatorname{im}(\mathcal{P}_M^{(n)}) = \dim \mathcal{K}_n && [\text{D.QB.1.5}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.1.6 [\omega,\Theta_{\mathfrak{L}}]
Stmt: \bigl( S = \mathrm{Ad}_{\mathbb{S}} \bigr) \wedge \bigl( \exists X,Y \in \mathfrak{H}(\mathbb{C}^4) : T(XY) \neq T(X)T(Y) \bigr) \wedge \langle S, T \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 \wedge \bigl( \omega^2 = \mathrm{id} \wedge \Theta_{\mathfrak{L}}^2 = \mathrm{id} \wedge [\omega, \Theta_{\mathfrak{L}}] = 0 \wedge \langle \omega, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 \bigr) \wedge \Bigl( |V| \ge 3 \wedge E = (V \times V) \setminus \Delta_V \implies \neg \exists p \in \mathrm{Sym}(V) : \forall (a,b) \in E : (p(a) = b \wedge p(b) = a) \Bigr)
Proof:
\[\begin{aligned}
S(X) = \mathbb{S} X \mathbb{S} = \mathrm{Ad}_{\mathbb{S}}(X) \wedge S^2 = T^2 = \mathbb{1} \wedge [S, T] = 0 &\implies \langle S, T \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 && [\text{T.BT.3.3}, \text{T.QB.0.4}] \\
T((\sigma_0 \otimes \sigma_1)(\sigma_0 \otimes \sigma_2)) &= T(\sigma_0 \otimes \sigma_2) T(\sigma_0 \otimes \sigma_1) = -i(\sigma_0 \otimes \sigma_3) \neq i(\sigma_0 \otimes \sigma_3) = T(\sigma_0 \otimes \sigma_1) T(\sigma_0 \otimes \sigma_2) && [\text{T.BT.3.3}] \\
\forall (p,q) : \omega^2(p,q) = (p,q) \wedge \forall z \in \mathbb{C} : (z^*)^* = z &\implies \omega^2 = \mathrm{id} \wedge \Theta_{\mathfrak{L}}^2 = \mathrm{id} && [\text{T.BT.2.3}, \text{D.QB.1.8}] \\
\omega \circ \Theta_{\mathfrak{L}} = \Theta_{\mathfrak{L}} \circ \omega &\implies \langle \omega, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 && [\text{D.QB.1.8}] \\
|\{a,b,c\}| = 3 \wedge p(a) = b \wedge p(a) = c &\implies b = c \implies \bot && [\text{ZFC}] \quad \blacksquare
\end{aligned}\]

T.QB.1.7 [\mathcal{U}_\odot]
Stmt: \mathcal{U}_\odot \in \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) \wedge \Bigl[ \mathcal{U}_\odot \notin \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathcal{U}_\odot = \mathfrak{L}_\odot \wedge \mathcal{U}_\odot \in \mathfrak{S}(\mathfrak{L}) &\implies \mathcal{U}_\odot \in \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) && [\text{A.6}, \text{D.QB.1.6}] \\
\mathcal{U}_\odot \notin \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) &\implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) && [\text{A.6}, \text{D.QB.0.4}, \text{D.QB.1.6}] \quad \blacksquare
\end{aligned}\]
D.QB.1.1 [g_{\mu\nu},\Upsilon,\mathfrak{h}]
Type: \mathfrak{h} \in \mathbb{R}_{>0} \wedge X_{(+)} \in \mathcal{E}_{++} \wedge X_{(-)} \in \mathcal{E}_{+-} \wedge \bar{g}_{\mu\nu}, g_{\mu\nu}, \Omega, \Upsilon, G_N, \kappa \in \mathbb{R} \wedge \theta_{\mathrm{P4}} \in \mathbb{R}^8
Sema: [\mathfrak{h}] := -\tfrac{1}{2} \wedge (c = \hbar = k_B = 1) \wedge G_N := \frac{\mathfrak{h}^2}{4\ln 2} \wedge \kappa^2 := 8\pi G_N \wedge \theta_{\mathrm{P4}} := (g, g', h_0, c_W, \Lambda, \varkappa, \beta, \alpha_\Omega) \wedge X_{(+)} := a_{00} E_0 + q_{ij} E^{ij} \wedge q_{ij} = q_{ji} \wedge X_{(-)} := w_i W_i \wedge \Sigma_{\mathrm{tr}} := \delta^{ij} q_{ij} \wedge \hat{h}_{ij} := q_{ij} - \tfrac{1}{3}\delta_{ij}\Sigma_{\mathrm{tr}} \wedge h := \tfrac{1}{3}\Sigma_{\mathrm{tr}} \wedge N_i := \beta w_i \wedge \Omega := e^{\alpha_\Omega a_{00}} \wedge \bar{g}_{00} := -1 \wedge \bar{g}_{0i} := \varkappa N_i \wedge \bar{g}_{ij} := \delta_{ij} + \varkappa(\hat{h}_{ij} + \tfrac{1}{3}\delta_{ij}\Sigma_{\mathrm{tr}}) \wedge g_{\mu\nu} := \Omega^2 \bar{g}_{\mu\nu} \wedge \Upsilon := \ln \Omega \wedge \Upsilon_\mu := \bar{\nabla}_\mu \Upsilon

D.QB.1.2 [\delta h,J^\pm,\mathfrak{C}(\mathcal{R})]
Type: s,t : E_{\mathcal{R}} \to \mathcal{Q} \wedge \delta h : \mathcal{P}(E_{\mathcal{R}}) \to \tau \wedge J^+, J^- \subseteq \mathcal{D}_1(\mathcal{H}_{pq})^2 \wedge \mathfrak{C}(\mathcal{R}) : \mathbf{Set} \wedge \mathcal{B}_J \subseteq \mathfrak{C}(\mathcal{R}) \wedge x^0 : \tau \to \mathbb{R} \wedge \mathrm{dom}_\tau : \mathcal{Q} \to \mathcal{P}(\mathcal{Q} \cup E_{\mathcal{R}})
Sema: s(p,q) := p \wedge t(p,q) := q \wedge \delta h(\gamma) := |\{ e \in \gamma : e \in E_{\mathcal{R}} \}| \wedge \bigl( (\rho, \rho') \in J^+ :\iff (p,q) \notin \mathcal{R}(\rho) \wedge (p,q) \in \mathcal{R}(\rho') \bigr) \wedge \bigl( (\rho, \rho') \in J^- :\iff (p,q) \in \mathcal{R}(\rho) \wedge (p,q) \notin \mathcal{R}(\rho') \bigr) \wedge \mathfrak{C}(\mathcal{R}) := \{ (E_C, \sigma_C, J_C, \tau_C) : E_C \subseteq E_{\mathcal{R}} \wedge |E_C| < \aleph_0 \wedge \sigma_C : E_C \to \{\pm 1\} \wedge J_C : E_C \to \{+1, -1\} \wedge \tau_C : V(E_C) \to \tau^2 \} \wedge \bigl( C \in \mathcal{B}_J :\iff |J_C^{-1}(+1)| = |J_C^{-1}(-1)| \bigr) \wedge x^0(\tau_n) := \sum_{k < n} \delta\tau_k \wedge \mathrm{dom}_\tau(v) \subseteq \{ v \} \cup \{ e \in E_{\mathcal{R}} : v \in \{s(e), t(e)\} \}

D.QB.1.3 [\mathcal{P}_{\mathcal{R}},ds^2,\mathrm{Hol}]
Type: \mathcal{P}_{\mathcal{R}} : \mathbf{Set} \wedge \partial : \mathcal{P}_{\mathcal{R}} \to \mathbb{Z}[\mathcal{Q}] \wedge \mathcal{P}_\circ, \mathcal{P}_\to, \mathcal{T}_0, \Gamma_\gamma, \Gamma_g \subseteq \mathcal{P}_{\mathcal{R}} \wedge ds^2, \widehat{ds}^{\,2} : E_{\mathcal{R}} \to \mathbb{R} \wedge \Theta, \Phi_{\mathrm{sp}} : \mathcal{P}_{\mathcal{R}} \to \mathbb{R} \wedge \mathrm{Hol} : \mathcal{P}_{\mathcal{R}} \to \mathrm{U}(1)
Sema: \mathcal{P}_{\mathcal{R}} := \Bigl\{ (e_1, \dots, e_k) \in E_{\mathcal{R}}^k : k \in \tau_+ \wedge \forall j < k : t(e_j) = s(e_{j+1}) \Bigr\} \wedge s(e_1, \dots, e_k) := s(e_1) \wedge t(e_1, \dots, e_k) := t(e_k) \wedge \partial c := t(c) - s(c) \wedge \mathcal{P}_\circ := \{ c \in \mathcal{P}_{\mathcal{R}} : \partial c = 0 \wedge c \in \mathcal{B}_J \} \wedge \mathcal{P}_\to := \mathcal{P}_{\mathcal{R}} \setminus \mathcal{P}_\circ \wedge \Delta S := \mathsf{E}_\circ + \mathsf{E}_\to \wedge ds^2(e) := g_{\mu\nu}(e)\,\Delta x^\mu_e\,\Delta x^\nu_e \wedge \widehat{ds}^{\,2}(e) := \frac{ds^2(e)}{\mathfrak{h}^2} \wedge \Delta x^{\mu}_{(q,p)} = -\Delta x^{\mu}_{(p,q)} \wedge \Theta(\gamma) := \sum_{e \in \gamma} \widehat{ds}^{\,2}(e) \wedge \Phi_{\mathrm{sp}}(\gamma) := \sum_{e \in \gamma} \alpha_e\,\widehat{ds}^{\,2}(e) \wedge \mathrm{Hol}(\gamma) := e^{i\Phi_{\mathrm{sp}}(\gamma)} \wedge \mathcal{T}_0 := \{ \gamma \in \mathcal{P}_{\mathcal{R}} : \forall e \in \gamma : \widehat{ds}^{\,2}(e) = 0 \} \wedge \Gamma_\gamma := \{ c \in \mathcal{T}_0 : V(c) \subseteq V_2 \} \wedge \Gamma_g := \{ c \in \mathcal{T}_0 : V(c) \cap V_3 \neq \emptyset \}

D.QB.1.4 [f_v,\aleph,q_{\mathrm{EM}},G,\mathcal{J}]
Type: f_v : V_{(1,1)} \to \{-1,0,+1\} \wedge \aleph : \{\pm 1\}^{E_C} \times \mathfrak{C}(\mathcal{R}) \to \tau \wedge q_{\mathrm{EM}} : \mathcal{P}_{\mathcal{R}} \to \{-1,0,+1\} \wedge G^{(n)} : E_{\mathcal{R}} \to \mathrm{U}(1) \wedge \mathcal{J} : \mathfrak{C}(\mathcal{R}) \to \mathbb{C}
Sema: f_v := \frac{\sigma_{\rightarrow}(v) - \sigma_{\leftarrow}(v)}{2} \wedge \aleph_v := |f_v| \wedge \aleph(\sigma, C) := \sum_{v \in C} \aleph_v \wedge q_{\mathrm{EM}}(c) := \frac{\sigma_{s(c)} - \sigma_{t(c)}}{2} \wedge G^{(n)}(e) := \sigma_e \exp\bigl(i\alpha_e \widehat{ds}^{\,2}(e)\bigr) \wedge \mathcal{J}(C) := \prod_{e \in J_C^{-1}(+1)} (+1) \cdot \prod_{e \in J_C^{-1}(-1)} (+1)^*

D.QB.1.5 [\mathbf{F},\mathcal{K}_n,\mathcal{P}_M^{(n)}]
Type: \mathfrak{I}_{\mathbf{F}} : \mathbf{Set} \wedge \mathcal{K}_A : \mathbf{Set} \wedge \mathbf{F} : \mathcal{K}_A \to \mathcal{K}_A \wedge \iota_n : \mathfrak{u}(n) \to \mathcal{K}_A\ (n \in \{1,2,3\}) \wedge \mathcal{A} : \tau \to \mathcal{P}(\mathfrak{I}_{\mathbf{F}}) \wedge \mathcal{K}_n \subseteq \mathcal{K}_A \wedge \mathcal{P}_M^{(n)} \in \mathrm{End}(\mathcal{K}_A)
Sema: \mathfrak{I}_{\mathbf{F}} := \{ J^+, J^-, G, W, H, D^+, \mathrm{EM}, \mathrm{S}, D^- \} \wedge \mathcal{K}_A := \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} \mathcal{K}^{(A)} \wedge \mathbf{F} := \mathbf{F}_{(+,\mathcal{R})} \oplus \mathbf{F}_{(-,\mathcal{R})} \oplus \mathbf{F}_{(+,\mathcal{V})} \oplus \mathbf{F}_{(-,\mathcal{V})} \oplus \mathbf{F}_{\mathrm{v}} \wedge \mathbf{F}_{(+,\mathcal{R})} := F_G \oplus F_H \oplus F_{D^+} \wedge \mathbf{F}_{(-,\mathcal{R})} := F_{W^+} \oplus F_{W^-} \oplus F_Z \wedge \mathbf{F}_{(+,\mathcal{V})} := F_{J^+} \wedge \mathbf{F}_{(-,\mathcal{V})} := F_{J^-} \wedge \mathbf{F}_{\mathrm{v}} := F_{\mathrm{EM}} \oplus F_{\mathrm{S}} \oplus F_{D^-} \wedge F_{D^+} := \Lambda\,\mathbb{I} \wedge F_{D^-} := \bigoplus_{n \ge 4} F_n \wedge \iota_2(Z(\mathfrak{u}(2))) := \mathcal{K}^{(\mathrm{EM})} \wedge \iota_3(\mathfrak{su}(3)) := \mathcal{K}^{(\mathrm{S})} \wedge \mathcal{K}_n := \bigoplus_{A \in \mathcal{A}(n)} \mathcal{K}^{(A)} \wedge (\mathcal{P}_M^{(n)})^2 = \mathcal{P}_M^{(n)} = (\mathcal{P}_M^{(n)})^\dagger \wedge \operatorname{im}(\mathcal{P}_M^{(n)}) = \mathcal{K}_n \wedge \mathbf{F}_M^{(n)} := \mathcal{P}_M^{(n)} \mathbf{F} \mathcal{P}_M^{(n)}

D.QB.1.6 [w,Z,\mathfrak{U}_\star]
Type: w : \mathfrak{C}(\mathcal{R}) \to \mathbb{C} \wedge Z : \mathcal{P}(\mathcal{Q}^2) \to \mathbb{C} \wedge Z_n : \mathcal{P}(\mathcal{Q}^2) \to \mathbb{C} \wedge \mathfrak{U}_\star \subseteq \mathfrak{C}(\mathcal{R})
Sema: w(C) := \mathcal{J}(C) \Bigl( \prod_{e \in E_C} G(e) \Bigr) (-1)^{\aleph(\sigma, C)} \wedge Z(\mathcal{R}) := \sum_{C \in \mathfrak{C}(\mathcal{R})} \sum_{\sigma} w(C) \wedge Z_n(\mathcal{R}) := \lim_{\varepsilon \to 0^+} \langle \psi_1 | \bigl((1 + i\varepsilon)I - \mathbf{F}_M^{(n)}\bigr)^{-1} | \psi_0 \rangle \wedge \bigl( \mathrm{pole}(Z_n(\mathcal{R})) = k^2 \implies m^2 := k^2 \bigr) \wedge \mathfrak{U}_\star := \bigl\{ C \in \mathfrak{C}(\mathcal{R}) : \partial C = 0 \wedge C \in \mathcal{B}_J \wedge C \in \operatorname{im}(\mathcal{P}_M) \bigr\}

D.QB.1.7 [W^\pm,Z,A,B,M,\Pi_{\mathcal{C}}]
Type: W^\pm \in \mathfrak{su}(2)_{\mathbb{C}} \wedge Z, A \in \mathcal{K}_A \wedge \theta_W \in \mathbb{R} \wedge q^i \in \mathcal{H}_{\mathfrak{s}}^{(3)} \wedge r_i \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \wedge B, M \in \mathbb{C} \wedge \Pi_{\mathcal{C}}(\Sigma; C) \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(\Sigma)})
Sema: W^\pm := \frac{1}{\sqrt{2}}(W_1 \mp i W_2) \wedge Z := \cos\theta_W\, W_3 - \sin\theta_W\, Y \wedge A := \sin\theta_W\, W_3 + \cos\theta_W\, Y \wedge B := \varepsilon_{ijk} q^i q^j q^k \wedge M := \delta^i{}_j q^j r_i \wedge \partial\Sigma := \{ e \in E_{\mathcal{R}} : |\{s(e),t(e)\} \cap \Sigma| = 1 \} \wedge \mathcal{M}(\Sigma) := \{ C|_\Sigma : C \in \mathfrak{U}_\star \} \wedge \partial_{\mathrm{c}}(\Sigma; C) := \{ v \in \mathcal{Q}_{\mathrm{c}}(\Sigma) : \pi_C(v) \not\subseteq \Sigma \} \wedge \mathcal{C}(\Sigma; C) := \mathbf{1}_{\{\emptyset\}}(\partial_{\mathrm{c}}(\Sigma; C)) \wedge \Pi_{\mathcal{C}}(\Sigma; C) := \mathcal{C}(\Sigma; C)\,\mathbb{I}_\Sigma^{(\mathrm{S})}

D.QB.1.8 [\omega,\Theta_{\mathfrak{L}},\mathfrak{M}]
Type: \omega, \Theta_{\mathfrak{L}} : \mathfrak{C}(\mathcal{R}) \to \mathfrak{C}(\mathcal{R}) \wedge \mathfrak{M} \in \mathrm{End}(V_0 \oplus V_1) \wedge \operatorname{Str} : \mathrm{End}(V_0 \oplus V_1) \to \mathbb{C} \wedge [\cdot,\cdot\} : \mathrm{End}(V_0 \oplus V_1)^2 \to \mathrm{End}(V_0 \oplus V_1)
Sema: \omega : \bigl( (p,q) \mapsto (q,p) \wedge q_{\mathrm{EM}} \mapsto -q_{\mathrm{EM}} \wedge W^+ \leftrightarrow W^- \bigr) \wedge \Theta_{\mathfrak{L}} : \bigl( (t_0,\dots,t_k) \mapsto (t_k,\dots,t_0) \wedge J^+ \leftrightarrow J^- \wedge G(e) \mapsto G(e)^* \wedge \mathcal{J}(C) \mapsto \mathcal{J}(C)^* \bigr) \wedge \mathfrak{M} = \begin{pmatrix} B & Q \\ R & F \end{pmatrix} \wedge \bigl( \mathfrak{M}^\dagger = \mathfrak{M} \iff B^\dagger = B \wedge F^\dagger = F \wedge R = Q^\dagger \bigr) \wedge \operatorname{Str}(\mathfrak{M}) := \mathfrak{T}(B) - \mathfrak{T}(F) \wedge [X, Y\} := XY - (-1)^{|X||Y|} YX

T.QB.1.1 [J^\pm]
Stmt: \bigl( J^+ \implies (\Delta n_{\mathcal{R}}, \delta h, \delta\tau) = (+1, +1, +1) \bigr) \wedge \bigl( J^- \implies (\Delta n_{\mathcal{R}}, \delta h, \delta\tau) = (-1, -1, -1) \bigr)
Proof:
\[\begin{aligned}
(\rho, \rho') \in J^\pm &\implies \exists!\, (p,q) : \Delta \mathbf{1}_{\mathcal{R}}(p,q) = \pm 1 \implies \Delta n_{\mathcal{R}} = \pm 1 && [\text{D.QB.0.4}, \text{D.QB.1.2}] \\
\Delta |E_{\mathcal{R}}| = \Delta n_{\mathcal{R}} &\implies \delta h = \pm 1 && [\text{D.QB.1.2}] \\
\mathrm{dom}_\tau(v) \subseteq \{v\} \cup \{e \ni v\} &\implies \delta\tau = \pm 1 && [\text{D.BT.0.7}, \text{D.QB.1.2}] \quad \blacksquare
\end{aligned}\]

T.QB.1.2 [\delta h,\delta\tau]
Stmt: \forall \gamma = (e_1, \dots, e_{\delta h}) \in \mathcal{P}_\to : \Bigl[ \bigl( \forall j \neq k : e_j \neq e_k \bigr) \implies \mathsf{E}(\gamma) = \delta h(\gamma)\ln 2 \wedge \delta h(\gamma) \le 4\,\delta\tau(\gamma) \wedge \mathsf{E}(\gamma) \le \min\bigl(\delta h(\gamma), 4\,\delta\tau(\gamma)\bigr)\ln 2 \Bigr]
Proof:
\[\begin{aligned}
\forall j : \sigma_{e_j} \in \{+1,-1\} &\implies |\Phi^{\delta h}| = 2^{\delta h} \implies \mathsf{E}(\gamma) = \ln(2^{\delta h}) = \delta h(\gamma)\ln 2 && [\text{T.QB.0.13}, \text{D.QB.1.2}] \\
C_{\mathfrak{q}} = 16 &\implies \log_2 C_{\mathfrak{q}} = 4 \implies \delta\tau(\gamma) \cdot \log_2 C_{\mathfrak{q}} = 4\,\delta\tau(\gamma) && [\text{T.BT.3.2}] \\
2^5 = 32 > 16 = C_{\mathfrak{q}} &\implies \delta h(\gamma) \le 4\,\delta\tau(\gamma) \implies \mathsf{E}(\gamma) \le \min\bigl(\delta h(\gamma), 4\,\delta\tau(\gamma)\bigr)\ln 2 && [\text{T.BT.3.2}] \quad \blacksquare
\end{aligned}\]

T.QB.1.3 [P,\pi]
Stmt: \Bigl( P(C) := \prod_{e \in E_C} \sigma_e \wedge \pi(C) := (-1)^{\aleph(\sigma, C)} \Bigr) \implies \Bigl( \exists C_1, C_2 : \bigl[ \pi(C_1) = \pi(C_2) \wedge P(C_1) \neq P(C_2) \bigr] \wedge \exists C_3, C_4 : \bigl[ P(C_3) = P(C_4) \wedge \pi(C_3) \neq \pi(C_4) \bigr] \wedge \forall L \ge 4 : (P, \pi)(\{\pm 1\}^L) = \{\pm 1\}^2 \Bigr)
Proof:
\[\begin{aligned}
\sigma^{(1)} := (+,-,+) &\implies \aleph = 2 \wedge \pi = +1 \wedge P = -1 && [\text{D.QB.1.4}] \\
\sigma^{(2)} := (-,+,-) &\implies \aleph = 2 \wedge \pi = +1 \wedge P = +1 && [\text{D.QB.1.4}] \\
\sigma^{(3)} := (+,+,+,+) &\implies \aleph = 0 \wedge \pi = +1 \wedge P = +1 && [\text{D.QB.1.4}] \\
\sigma^{(4)} := (+,+,-,-) &\implies \aleph = 1 \wedge \pi = -1 \wedge P = +1 && [\text{D.QB.1.4}] \\
\sigma^{(5)} := (+,+,+,-) &\implies \aleph = 1 \wedge \pi = -1 \wedge P = -1 && [\text{D.QB.1.4}] \\
\{ (P, \pi)(\sigma^{(k)}) \}_{k \in \{2,1,4,5\}} &= \{(+,+), (-,+), (+,-), (-,-)\} = \{\pm 1\}^2 && [\text{D.QB.1.4}] \quad \blacksquare
\end{aligned}\]

T.QB.1.4 [C_{\mathfrak{q}},\mathbf{F}]
Stmt: \bigl( \mathbf{F}_{(+,\mathcal{R})}, \mathbf{F}_{(-,\mathcal{R})}, \mathbf{F}_{(+,\mathcal{V})}, \mathbf{F}_{(-,\mathcal{V})} \bigr) = \bigl( \mathcal{E}_{++}, \mathcal{E}_{+-}, \mathcal{E}_{-+}, \mathcal{E}_{--} \bigr) \wedge \bigl( \dim_{\mathbb{R}} F_{J^+}, \dim_{\mathbb{R}} F_{J^-}, \dim_{\mathbb{R}} F_G, \dim_{\mathbb{R}} F_W, \dim_{\mathbb{R}} F_H, \dim_{\mathbb{R}} F_{D^+} \bigr) = (3,3,5,3,1,1) \wedge 3 + 3 + 5 + 3 + 1 + 1 = 16 = C_{\mathfrak{q}}
Proof:
\[\begin{aligned}
\dim_{\mathbb{R}}(\mathcal{E}_{-+}, \mathcal{E}_{--}, \operatorname{span}\{\hat{E}^{ij}\}, \mathcal{E}_{+-}, \operatorname{span}\{\Sigma\}, \operatorname{span}\{E_0\}) &= (3,3,5,3,1,1) && [\text{T.QB.0.2}, \text{T.QB.0.3}, \text{D.QB.1.5}] \\
3 + 3 + 5 + 3 + 1 + 1 &= 16 = C_{\mathfrak{q}} && [\text{T.BT.3.2}] \quad \blacksquare
\end{aligned}\]

T.QB.1.5 [\mathcal{A}(n),\mathcal{K}_n]
Stmt: \mathcal{A}(0) = \{ J^+, J^- \} \wedge \mathcal{A}(1) = \{ J^+, J^-, G, W, H, D^+ \} \wedge \mathcal{A}(2) = \mathcal{A}(1) \cup \{ \mathrm{EM} \} \wedge \mathcal{A}(3) = \mathcal{A}(2) \cup \{ \mathrm{S} \} \wedge \forall n \ge 4 : \mathcal{A}(n) = \mathcal{A}(3) \cup \{ D^- \} \wedge \mathcal{K}_0 \subset \mathcal{K}_1 \subset \mathcal{K}_2 \subset \mathcal{K}_3 \subset \mathcal{K}_{n \ge 4} \wedge \bigl( \dim\mathcal{K}_0, \dim\mathcal{K}_1, \dim\mathcal{K}_2, \dim\mathcal{K}_3 \bigr) = (6,16,17,25) \wedge \forall n \in \tau : \mathfrak{T}(\mathcal{P}_M^{(n)}) = \dim \mathcal{K}_n
Proof:
\[\begin{aligned}
v \in V_0 &\implies \forall e \ni v : e \in \mathcal{V} \implies \mathcal{A}(0) = \{ J^+, J^- \} \wedge \dim \mathcal{K}_0 = 3 + 3 = 6 && [\text{T.QB.0.4}, \text{T.QB.1.4}] \\
v \in V_1 &\implies \vee^2 \neq \{0\} \implies \mathcal{A}(1) = \{ J^+, J^-, G, W, H, D^+ \} \wedge \dim \mathcal{K}_1 = 6 + 5 + 3 + 1 + 1 = 16 && [\text{T.QB.0.4}, \text{T.QB.1.4}] \\
\mathfrak{u}(n) = \mathfrak{su}(n) \oplus \mathfrak{u}(1) &\implies \bigl( n = 2 : \dim Z(\mathfrak{u}(2)) = 1 \wedge \iota_2(\mathfrak{su}(2)) \cong \operatorname{span}\{W_i\} \implies \dim \mathcal{K}_2 = 17 \bigr) && [\text{D.QB.1.5}, \text{T.QB.0.5}, \text{LA}] \\
n = 3 &\implies \dim \mathfrak{su}(3) = 3^2 - 1 = 8 \implies \dim \mathcal{K}_3 = 17 + 8 = 25 && [\text{D.QB.1.5}, \text{LA}] \\
n \ge 4 &\implies O(n) > 0 \implies D^- \in \mathcal{A}(n) && [\text{T.QB.0.15}, \text{D.QB.1.5}] \\
(\mathcal{P}_M^{(n)})^2 = \mathcal{P}_M^{(n)} = (\mathcal{P}_M^{(n)})^\dagger &\implies \mathfrak{T}(\mathcal{P}_M^{(n)}) = \dim \operatorname{im}(\mathcal{P}_M^{(n)}) = \dim \mathcal{K}_n && [\text{D.QB.1.5}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.QB.1.6 [\omega,\Theta_{\mathfrak{L}}]
Stmt: \bigl( S = \mathrm{Ad}_{\mathbb{S}} \bigr) \wedge \bigl( \exists X,Y \in \mathfrak{H}(\mathbb{C}^4) : T(XY) \neq T(X)T(Y) \bigr) \wedge \langle S, T \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 \wedge \bigl( \omega^2 = \mathrm{id} \wedge \Theta_{\mathfrak{L}}^2 = \mathrm{id} \wedge [\omega, \Theta_{\mathfrak{L}}] = 0 \wedge \langle \omega, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 \bigr) \wedge \Bigl( |V| \ge 3 \wedge E = (V \times V) \setminus \Delta_V \implies \neg \exists p \in \mathrm{Sym}(V) : \forall (a,b) \in E : (p(a) = b \wedge p(b) = a) \Bigr)
Proof:
\[\begin{aligned}
S(X) = \mathbb{S} X \mathbb{S} = \mathrm{Ad}_{\mathbb{S}}(X) \wedge S^2 = T^2 = \mathbb{1} \wedge [S, T] = 0 &\implies \langle S, T \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 && [\text{T.BT.3.3}, \text{T.QB.0.4}] \\
T((\sigma_0 \otimes \sigma_1)(\sigma_0 \otimes \sigma_2)) &= T(\sigma_0 \otimes \sigma_2) T(\sigma_0 \otimes \sigma_1) = -i(\sigma_0 \otimes \sigma_3) \neq i(\sigma_0 \otimes \sigma_3) = T(\sigma_0 \otimes \sigma_1) T(\sigma_0 \otimes \sigma_2) && [\text{T.BT.3.3}] \\
\forall (p,q) : \omega^2(p,q) = (p,q) \wedge \forall z \in \mathbb{C} : (z^*)^* = z &\implies \omega^2 = \mathrm{id} \wedge \Theta_{\mathfrak{L}}^2 = \mathrm{id} && [\text{T.BT.2.3}, \text{D.QB.1.8}] \\
\omega \circ \Theta_{\mathfrak{L}} = \Theta_{\mathfrak{L}} \circ \omega &\implies \langle \omega, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 && [\text{D.QB.1.8}] \\
|\{a,b,c\}| = 3 \wedge p(a) = b \wedge p(a) = c &\implies b = c \implies \bot && [\text{ZFC}] \quad \blacksquare
\end{aligned}\]

T.QB.1.7 [\mathcal{U}_\odot]
Stmt: \mathcal{U}_\odot \in \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) \wedge \Bigl[ \mathcal{U}_\odot \notin \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathcal{U}_\odot = \mathfrak{L}_\odot \wedge \mathcal{U}_\odot \in \mathfrak{S}(\mathfrak{L}) &\implies \mathcal{U}_\odot \in \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) && [\text{A.6}, \text{D.QB.1.6}] \\
\mathcal{U}_\odot \notin \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) &\implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) && [\text{A.6}, \text{D.QB.0.4}, \text{D.QB.1.6}] \quad \blacksquare
\end{aligned}\]

D.QB.2.1 [S_0,K,\tilde{\mathcal{T}}_\gamma,V]
Type: S_0 : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathbb{R}_{\ge 0} \wedge K, \tilde{K} : \mathcal{D}_1^+(\mathcal{H}_{pq}) \to \mathfrak{H}(\mathcal{H}_{pq}) \wedge \gamma \in \mathbb{R} \wedge \tilde{\mathcal{T}}_\gamma : \mathfrak{H}(\mathcal{H}_{pq}) \rightharpoonup \mathfrak{H}(\mathcal{H}_{pq}) \wedge \mathbb{V}_\rho, V : \mathfrak{H}(\mathcal{H}_{pq}) \to \mathbb{R}_{\ge 0}
Sema: S_0(\rho) := -\mathfrak{T}(\rho \ln \rho) \wedge K(\rho) := -\ln \rho \wedge \gamma := 1 - 4\varepsilon_q \wedge Z_\gamma(X) := \mathfrak{T}(X e^{-\gamma X}) \wedge \bigl( Z_\gamma(X) \neq 0 \implies \tilde{\mathcal{T}}_\gamma(X) := \frac{X e^{-\gamma X}}{Z_\gamma(X)} \bigr) \wedge \mathbb{V}_\rho(X) := \mathfrak{T}(\rho X^2) - (\mathfrak{T}(\rho X))^2 \wedge \tilde{K}(\rho) := K(\rho) - \mathfrak{T}(K(\rho)\rho) I_4 \wedge V(X) := \mathfrak{T}(X^2)

D.QB.2.2 [\delta\rho,S(\cdot\|\cdot),\Delta S_2,\Delta S,V_\Sigma,\phi_\gamma]
Type: \delta\rho : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathfrak{H}(\mathbb{C}^4) \wedge S(\cdot\|\cdot) : \mathcal{D}_1^+(\mathcal{H}_{pq})^2 \to \mathbb{R}_{\ge 0} \wedge \Delta S_2 : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathbb{R}_{\ge 0} \wedge \Delta S, V_\Sigma, m_i^2 : \mathcal{Q} \to \mathbb{R}_{\ge 0} \wedge \phi_\gamma : (-\tfrac{1}{4}, \infty) \to \mathbb{R}
Sema: \delta\rho := \rho - \rho_\circ \wedge |\delta\rho|^2 := \mathfrak{T}(\delta\rho^2) \wedge S(\rho\|\sigma) := \mathfrak{T}\bigl(\rho(\ln\rho - \ln\sigma)\bigr) \wedge \Delta S_2(\rho) := 2|\delta\rho|^2 \wedge n_{\mathcal{V}}(q) := n_{E_{\mathcal{R}} \cup \mathcal{V}}(q) - n_{\mathcal{R}}(q) \wedge \Delta S(q) := \sum_{(q,p) \in \mathcal{V}} S(\rho_{qp} \| \rho_\circ) \wedge \langle \Delta S_2 \rangle_q := \frac{1}{n_{\mathcal{V}}(q)} \sum_{(q,p) \in \mathcal{V}} \Delta S_2(\rho_{qp}) \wedge \langle |\delta\rho|^2 \rangle_q := \frac{1}{n_{\mathcal{V}}(q)} \sum_{(q,p) \in \mathcal{V}} |\delta\rho_{qp}|^2 \wedge V_\Sigma(q) := \sum_{(q,p) \in \mathcal{V}} V(\tilde{K}(\rho_{qp})) \wedge m_i^2(q) := \Delta S(q) \wedge \phi_\gamma(x) := 2x\ln(1 + 4x) - \gamma x^2

T.QB.2.1 [\rho_\circ,S_0]
Stmt: n_{\mathcal{R}} = 0 \implies \Bigl( \forall (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : \bigl[ (p,q) \in \mathcal{V} \wedge \rho_{pq} = \rho_\circ = \tfrac{1}{4} I_4 \bigr] \wedge S_0(\rho_\circ) = \ln 4 = \max_{\rho \in \mathcal{D}_1(\mathbb{C}^4)} S_0(\rho) \wedge \arg\max_{\rho \in \mathcal{D}_1(\mathbb{C}^4)} S_0(\rho) = \{ \tfrac{1}{4} I_4 \} \Bigr)
Proof:
\[\begin{aligned}
n_{\mathcal{R}} = 0 &\implies \mathcal{R} = \emptyset \implies \forall (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : (p,q) \in \mathcal{V} && [\text{D.QB.0.4}, \text{T.QB.0.11}] \\
(p,q) \in \mathcal{V} &\implies \rho_{pq} = \rho_\circ = \tfrac{1}{4} I_4 && [\text{T.BT.3.4}] \\
S_0(\tfrac{1}{4} I_4) &= -\mathfrak{T}(\tfrac{1}{4} I_4 \ln \tfrac{1}{4} I_4) = -4 \cdot \tfrac{1}{4} \ln \tfrac{1}{4} = \ln 4 && [\text{D.QB.2.1}] \\
\forall \rho \in \mathcal{D}_1(\mathbb{C}^4) &: S_0(\rho) \le \ln 4 \wedge (S_0(\rho) = \ln 4 \iff \rho = \tfrac{1}{4} I_4) && [\text{T.BT.3.1}, \text{GB}] \quad \blacksquare
\end{aligned}\]

T.QB.2.2 [V,\phi_\gamma]
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1], \forall U \in \mathrm{SU}(2) : \Bigl[ \bigl( \mu := \operatorname{spec}(\delta\rho) \subset (-\tfrac{1}{4}, \tfrac{3}{4}) \wedge \sum_{i=1}^{4} \mu_i = 0 \wedge \rho' := \tilde{\mathcal{T}}_\gamma(\rho) \bigr) \implies \bigl( V(\tilde{K}(\rho)) = 0 \iff \rho = \rho_\circ \bigr) \wedge V(\tilde{K}(\mathcal{T}_U(\rho))) = V(\tilde{K}(\rho)) \wedge \bigl( V(\tilde{K}(\rho')) - V(\tilde{K}(\rho)) = -\gamma \sum_{i=1}^{4} \phi_\gamma(\mu_i) + O(\delta\rho^4) \bigr) \wedge \Bigl( \forall x \in \bigl[\tfrac{1-2\sqrt{2}}{4}, \tfrac{1+2\sqrt{2}}{4}\bigr] : \phi_\gamma''(x) = \frac{14 + 16x - 32x^2}{(1 + 4x)^2} + 2(1 - \gamma) \ge 0 \Bigr) \wedge \bigl( V(\tilde{K}(\rho')) \le V(\tilde{K}(\rho)) \wedge (V(\tilde{K}(\rho')) = V(\tilde{K}(\rho)) \iff \rho = \rho_\circ) \bigr) \Bigr]
Proof:
\[\begin{aligned}
V(\tilde{K}(\rho)) = \mathfrak{T}(\tilde{K}(\rho)^2) = 0 &\iff \tilde{K}(\rho) = 0 \iff K(\rho) = c I_4 \iff \rho = \tfrac{1}{4} I_4 = \rho_\circ && [\text{D.QB.2.1}, \text{LA}] \\
\tilde{K}(U \rho U^\dagger) = U \tilde{K}(\rho) U^\dagger &\implies V(\tilde{K}(\mathcal{T}_U(\rho))) = \mathfrak{T}(U \tilde{K}(\rho)^2 U^\dagger) = V(\tilde{K}(\rho)) && [\text{D.BT.3.3}, \text{D.QB.2.1}, \text{LA}] \\
\lambda_i = \tfrac{1}{4} + \mu_i \wedge \lambda_i' = \frac{\lambda_i e^{-\gamma \lambda_i}}{Z_\gamma(\rho)} &\implies V(\tilde{K}(\rho')) - V(\tilde{K}(\rho)) = -\gamma \sum_{i=1}^{4} \phi_\gamma(\mu_i) + O(\delta\rho^4) && [\text{D.QB.2.1}, \text{D.QB.2.2}, \text{AN}] \\
\phi_\gamma'(x) = 2\ln(1+4x) + \frac{8x}{1+4x} - 2\gamma x &\implies \phi_\gamma''(x) = \frac{8}{1+4x} + \frac{8}{(1+4x)^2} - 2\gamma = \frac{14 + 16x - 32x^2}{(1+4x)^2} + 2(1-\gamma) && [\text{D.QB.2.2}, \text{AN}] \\
16x^2 - 8x - 7 = 0 &\iff x = \frac{1 \pm 2\sqrt{2}}{4} \wedge \bigl[-\tfrac{1}{4}, \tfrac{3}{4}\bigr] \subset \Bigl[\tfrac{1-2\sqrt{2}}{4}, \tfrac{1+2\sqrt{2}}{4}\Bigr] \wedge \gamma \in (0,1] \implies \phi_\gamma'' \ge 0 && [\text{T.BT.2.2}, \text{AN}] \\
\sum_{i=1}^{4} \mu_i = 0 &\implies \tfrac{1}{4}\sum_{i=1}^{4} \phi_\gamma(\mu_i) \ge \phi_\gamma\Bigl(\tfrac{1}{4}\sum_{i=1}^{4}\mu_i\Bigr) = \phi_\gamma(0) = 0 && [\text{JN}] \\
&\implies V(\tilde{K}(\rho')) \le V(\tilde{K}(\rho)) \wedge \bigl( V(\tilde{K}(\rho')) = V(\tilde{K}(\rho)) \iff \rho = \rho_\circ \bigr) && [\text{JN}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.QB.2.3 [V']
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1] : \Bigl[ V(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho))) - V(\tilde{K}(\rho)) = -\frac{\gamma(8 - \gamma)}{16}\, V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge V(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho))) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^2 V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge \mu' = \Bigl(1 - \frac{\gamma}{4}\Bigr)\mu + O(\mu^2) \wedge \Bigl( \gamma = 1 \implies V(\tilde{K}(\tilde{\mathcal{T}}_1(\rho))) = \tfrac{9}{16} V(\tilde{K}(\rho)) + O(\delta\rho^3) \Bigr) \Bigr]
Proof:
\[\begin{aligned}
K(\rho) = -\ln(\tfrac{1}{4} I_4 + \delta\rho) = (\ln 4) I_4 - 4\delta\rho + O(\delta\rho^2) &\implies \tilde{K}(\rho) = -4\delta\rho + O(\delta\rho^2) \implies V(\tilde{K}(\rho)) = 16\sum_{i=1}^{4}\mu_i^2 + O(\delta\rho^3) && [\text{D.QB.2.1}, \text{D.QB.2.2}, \text{AN}] \\
\phi_\gamma(x) = 2x(4x + O(x^2)) - \gamma x^2 &= (8 - \gamma)x^2 + O(x^3) && [\text{D.QB.2.2}, \text{AN}] \\
V(\tilde{K}(\rho')) - V(\tilde{K}(\rho)) &= -\gamma(8 - \gamma)\sum_{i=1}^{4}\mu_i^2 + O(\delta\rho^3) = -\frac{\gamma(8 - \gamma)}{16} V(\tilde{K}(\rho)) + O(\delta\rho^3) && [\text{T.QB.2.2}] \\
1 - \frac{\gamma(8 - \gamma)}{16} = \Bigl(1 - \frac{\gamma}{4}\Bigr)^2 &\implies V(\tilde{K}(\rho')) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^2 V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge \mu' = \Bigl(1 - \frac{\gamma}{4}\Bigr)\mu + O(\mu^2) && [\text{T.BT.1.1}, \text{AN}] \\
\gamma = 1 &\implies \Bigl(1 - \frac{1}{4}\Bigr)^2 = \tfrac{9}{16} && [\text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.QB.2.4 [K',Z_\gamma,\mathfrak{L}]
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1], \forall t \in \tau, \forall U_1, \dots, U_k \in \mathrm{SU}(2) : \Bigl[ K(\tilde{\mathcal{T}}_\gamma(\rho)) = K(\rho) + \gamma\rho + (\ln Z_\gamma(\rho)) I_4 \wedge Z_\gamma(\rho) \in (0, e^{-\gamma/4}] \wedge \mathfrak{T}\bigl(K(\tilde{\mathcal{T}}_\gamma(\rho)) - K(\rho)\bigr) = \gamma + 4\ln Z_\gamma(\rho) \le 0 \wedge \bigl( \gamma + 4\ln Z_\gamma(\rho) = 0 \iff \rho = \rho_\circ \bigr) \wedge \Bigl( k := |\mathfrak{L}(t)| = \sum_{j < t} \nu_{\mathcal{R}}(j) \implies V\Bigl(\tilde{K}\bigl((\tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_{U_k} \circ \cdots \circ \tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_{U_1})(\rho)\bigr)\Bigr) = V\bigl(\tilde{K}(\tilde{\mathcal{T}}_\gamma^k(\rho))\bigr) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^{2k} V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge \mu_k = \Bigl(1 - \frac{\gamma}{4}\Bigr)^k \mu_0 + O(\mu_0^2) \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\lambda_i' = \frac{\lambda_i e^{-\gamma \lambda_i}}{Z_\gamma(\rho)} &\implies -\ln \lambda_i' = -\ln \lambda_i + \gamma \lambda_i + \ln Z_\gamma(\rho) \implies K(\tilde{\mathcal{T}}_\gamma(\rho)) = K(\rho) + \gamma\rho + (\ln Z_\gamma(\rho)) I_4 && [\text{D.QB.2.1}, \text{LA}] \\
g(p) := p e^{-\gamma p} &\implies \forall p \in [0,1] : g''(p) = (\gamma^2 p - 2\gamma) e^{-\gamma p} \le 0 && [\text{AN}] \\
Z_\gamma(\rho) = \sum_{i=1}^{4} g(\lambda_i) &\le 4 g(\tfrac{1}{4}) = e^{-\gamma/4} \wedge (Z_\gamma(\rho) = e^{-\gamma/4} \iff \rho = \rho_\circ) && [\text{JN}] \\
\mathfrak{T}\bigl(K(\tilde{\mathcal{T}}_\gamma(\rho)) - K(\rho)\bigr) &= \gamma \mathfrak{T}(\rho) + 4\ln Z_\gamma(\rho) = \gamma + 4\ln Z_\gamma(\rho) \le \gamma + 4(-\tfrac{\gamma}{4}) = 0 && [\text{D.BT.3.1}, \text{AN}] \\
k = |\mathfrak{L}(t)| = \sum_{j < t} \nu_{\mathcal{R}}(j) &\wedge \forall U \in \mathrm{SU}(2) : \tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_U = \mathcal{T}_U \circ \tilde{\mathcal{T}}_\gamma \wedge V \circ \tilde{K} \circ \mathcal{T}_U = V \circ \tilde{K} && [\text{T.BT.0.2}, \text{T.QB.2.2}] \\
&\implies V\bigl(\tilde{K}((\tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_{U_k} \circ \cdots \circ \mathcal{T}_{U_1})(\rho))\bigr) = V\bigl(\tilde{K}(\tilde{\mathcal{T}}_\gamma^k(\rho))\bigr) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^{2k} V(\tilde{K}(\rho)) + O(\delta\rho^3) && [\text{T.QB.2.3}, \text{A.3}] \\
\mu' = \Bigl(1 - \frac{\gamma}{4}\Bigr)\mu + O(\mu^2) &\implies \mu_k = \Bigl(1 - \frac{\gamma}{4}\Bigr)^k \mu_0 + O(\mu_0^2) && [\text{T.QB.2.3}, \text{A.3}] \quad \blacksquare
\end{aligned}\]

T.QB.2.5 [\Delta S_2]
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1] : \Bigl[ \Bigl( \delta\rho = \tfrac{1}{4}\sum_{a=1}^{15} r_a G_a \wedge \{G_a\}_{a=1}^{15} = \mathfrak{P}_4 \wedge r \in \mathbb{R}^{15} \Bigr) \implies \Delta S_2(\rho) = 2|\delta\rho|^2 = \tfrac{1}{2}|r|^2 \wedge S(\rho \| \rho_\circ) = \Delta S_2(\rho) + O(\delta\rho^3) \wedge V(\tilde{K}(\rho)) = 8\,\Delta S_2(\rho) + O(\delta\rho^3) \wedge V(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho))) - V(\tilde{K}(\rho)) = -\frac{\gamma(8 - \gamma)}{2}\,\Delta S_2(\rho) + O(\delta\rho^3) \wedge \Bigl( \gamma = 1 \implies V(\tilde{K}(\tilde{\mathcal{T}}_1(\rho))) - V(\tilde{K}(\rho)) = -\tfrac{7}{2}\,\Delta S_2(\rho) + O(\delta\rho^3) \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathfrak{T}(G_a G_b) = 4\delta_{ab} &\implies |\delta\rho|^2 = \tfrac{1}{16}\sum_{a,b=1}^{15} r_a r_b (4\delta_{ab}) = \tfrac{1}{4}|r|^2 \implies \Delta S_2(\rho) = 2|\delta\rho|^2 = \tfrac{1}{2}|r|^2 && [\text{D.QB.0.3}, \text{D.QB.2.2}, \text{LA}] \\
S(\rho \| \rho_\circ) &= \sum_{i=1}^{4}(\tfrac{1}{4} + \mu_i)\ln(1 + 4\mu_i) = 2\sum_{i=1}^{4}\mu_i^2 + O(\mu^3) = \Delta S_2(\rho) + O(\delta\rho^3) && [\text{D.QB.2.2}, \text{AN}] \\
V(\tilde{K}(\rho)) &= 16|\delta\rho|^2 + O(\delta\rho^3) = 8\,\Delta S_2(\rho) + O(\delta\rho^3) && [\text{T.QB.2.3}, \text{D.QB.2.2}] \\
V(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho))) - V(\tilde{K}(\rho)) &= -\frac{\gamma(8-\gamma)}{16}\bigl(8\,\Delta S_2(\rho)\bigr) + O(\delta\rho^3) = -\frac{\gamma(8-\gamma)}{2}\,\Delta S_2(\rho) + O(\delta\rho^3) && [\text{T.QB.2.3}] \\
\gamma = 1 &\implies -\frac{1 \cdot (8 - 1)}{2} = -\tfrac{7}{2} && [\text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.QB.2.6 [\Delta S(q),V_\Sigma]
Stmt: \forall q \in \mathcal{Q}, \forall \gamma \in (0,1] : \Bigl[ \Bigl( n_{E_{\mathcal{R}} \cup \mathcal{V}}(q) < \aleph_0 \wedge V_\Sigma'(q) := \sum_{(q,p) \in \mathcal{V}} V\bigl(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho_{qp}))\bigr) \Bigr) \implies \Delta S(q) = \sum_{(q,p) \in \mathcal{V}} \Delta S_2(\rho_{qp}) + O(\delta\rho^3) \wedge \Bigl( n_{\mathcal{V}}(q) \ge 1 \implies \Delta S(q) = n_{\mathcal{V}}(q)\langle \Delta S_2 \rangle_q + O(\delta\rho^3) = 2 n_{\mathcal{V}}(q)\langle |\delta\rho|^2 \rangle_q + O(\delta\rho^3) \Bigr) \wedge \bigl( n_{\mathcal{V}}(q) = 0 \implies \Delta S(q) = 0 \bigr) \wedge V_\Sigma(q) = 8\,\Delta S(q) + O(\delta\rho^3) \wedge V_\Sigma'(q) - V_\Sigma(q) = -\frac{\gamma(8-\gamma)}{2}\,\Delta S(q) + O(\delta\rho^3) \wedge m_i^2(q) = 2 n_{\mathcal{V}}(q)\langle |\delta\rho|^2 \rangle_q + O(\delta\rho^3) \Bigr]
Proof:
\[\begin{aligned}
\Delta S(q) &= \sum_{(q,p) \in \mathcal{V}} S(\rho_{qp} \| \rho_\circ) = \sum_{(q,p) \in \mathcal{V}} \Delta S_2(\rho_{qp}) + O(\delta\rho^3) && [\text{D.QB.2.2}, \text{T.QB.2.5}] \\
n_{\mathcal{V}}(q) \ge 1 &\implies \Delta S(q) = n_{\mathcal{V}}(q)\Bigl(\frac{1}{n_{\mathcal{V}}(q)}\sum_{(q,p) \in \mathcal{V}} \Delta S_2(\rho_{qp})\Bigr) + O(\delta\rho^3) = 2 n_{\mathcal{V}}(q)\langle |\delta\rho|^2 \rangle_q + O(\delta\rho^3) && [\text{D.QB.2.2}, \text{T.QB.2.5}] \\
n_{\mathcal{V}}(q) = 0 &\implies \{ p : (q,p) \in \mathcal{V} \} = \emptyset \implies \Delta S(q) = 0 && [\text{D.QB.2.2}] \\
V_\Sigma(q) &= \sum_{(q,p) \in \mathcal{V}} V(\tilde{K}(\rho_{qp})) = 8\sum_{(q,p) \in \mathcal{V}} \Delta S_2(\rho_{qp}) + O(\delta\rho^3) = 8\,\Delta S(q) + O(\delta\rho^3) && [\text{D.QB.2.2}, \text{T.QB.2.5}] \\
V_\Sigma'(q) - V_\Sigma(q) &= \sum_{(q,p) \in \mathcal{V}} \Bigl(-\frac{\gamma(8-\gamma)}{2}\,\Delta S_2(\rho_{qp})\Bigr) + O(\delta\rho^3) = -\frac{\gamma(8-\gamma)}{2}\,\Delta S(q) + O(\delta\rho^3) && [\text{T.QB.2.5}] \\
m_i^2(q) &= \Delta S(q) = 2 n_{\mathcal{V}}(q)\langle |\delta\rho|^2 \rangle_q + O(\delta\rho^3) && [\text{D.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.QB.2.7 [\delta\rho',\mathcal{E}_{++}]
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1] : \Bigl[ \Bigl( c := 1 - \frac{\gamma}{4} \wedge d := \frac{\gamma(8-\gamma)}{8} \wedge \delta\rho' := \tilde{\mathcal{T}}_\gamma(\rho) - \rho_\circ \Bigr) \implies \delta\rho' = c\,\delta\rho - d\bigl( \delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0 \bigr) + O(\delta\rho^3) \wedge \mathfrak{T}\bigl(\delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0\bigr) = 0 \wedge \delta\rho^2 \succeq 0 \wedge \Bigl( \forall s,t \in \{+,-\} : \delta\rho \in \mathcal{E}_{st} \implies \delta\rho^2 \in \mathcal{E}_{++} \wedge \delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0 \in \operatorname{span}_{\mathbb{R}}\{\Sigma, \hat{E}^{ij}\} \Bigr) \wedge \ln Z_\gamma(\rho) = -\frac{\gamma}{4} - \frac{\gamma(8-\gamma)}{16}\,\Delta S_2(\rho) + O(\delta\rho^3) \wedge \mathfrak{T}\bigl(K(\tilde{\mathcal{T}}_\gamma(\rho)) - K(\rho)\bigr) = -\frac{\gamma(8-\gamma)}{4}\,\Delta S_2(\rho) + O(\delta\rho^3) \wedge \Bigl( \gamma = 1 \implies (c, d, 1 - c^2, \tfrac{d}{2}, 2d) = (\tfrac{3}{4}, \tfrac{7}{8}, \tfrac{7}{16}, \tfrac{7}{16}, \tfrac{7}{2}) \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\rho e^{-\gamma \rho} &= e^{-\gamma/4}(\tfrac{1}{4} E_0 + \delta\rho) e^{-\gamma \delta\rho} = e^{-\gamma/4}\bigl( \tfrac{1}{4} E_0 + c\,\delta\rho - d\,\delta\rho^2 + O(\delta\rho^3) \bigr) && [\text{D.QB.2.1}, \text{AN}] \\
Z_\gamma(\rho) &= e^{-\gamma/4}\bigl( 1 - d|\delta\rho|^2 + O(\delta\rho^3) \bigr) \implies \delta\rho' = c\,\delta\rho - d\bigl(\delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0\bigr) + O(\delta\rho^3) && [\text{D.QB.2.1}, \text{AN}] \\
\mathfrak{T}\bigl(\delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0\bigr) &= |\delta\rho|^2 - \tfrac{1}{4}|\delta\rho|^2(4) = 0 \wedge (\delta\rho^\dagger = \delta\rho \implies \delta\rho^2 \succeq 0) && [\text{D.QB.0.2}, \text{D.QB.2.2}, \text{LA}] \\
\delta\rho \in \mathcal{E}_{st} &\implies S(\delta\rho^2) = S(\delta\rho)^2 = s^2 \delta\rho^2 = \delta\rho^2 \wedge T(\delta\rho^2) = T(\delta\rho)^2 = t^2 \delta\rho^2 = \delta\rho^2 && [\text{T.BT.3.3}, \text{D.QB.0.1}] \\
&\implies \delta\rho^2 \in \mathcal{E}_{++} \wedge \delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0 \in \mathcal{E}_{++} \cap \ker\mathfrak{T} = \operatorname{span}_{\mathbb{R}}\{\Sigma, \hat{E}^{ij}\} && [\text{T.QB.0.9}, \text{LA}] \\
\ln Z_\gamma(\rho) &= -\frac{\gamma}{4} - d|\delta\rho|^2 + O(\delta\rho^3) = -\frac{\gamma}{4} - \frac{\gamma(8-\gamma)}{16}\,\Delta S_2(\rho) + O(\delta\rho^3) && [\text{T.QB.2.5}, \text{AN}] \\
\mathfrak{T}\bigl(K(\tilde{\mathcal{T}}_\gamma(\rho)) - K(\rho)\bigr) &= \gamma + 4\ln Z_\gamma(\rho) = -4d|\delta\rho|^2 + O(\delta\rho^3) = -\frac{\gamma(8-\gamma)}{4}\,\Delta S_2(\rho) + O(\delta\rho^3) && [\text{T.QB.2.4}, \text{T.QB.2.5}] \\
\gamma = 1 &\implies (c, d, 1 - c^2, \tfrac{d}{2}, 2d) = (\tfrac{3}{4}, \tfrac{7}{8}, \tfrac{7}{16}, \tfrac{7}{16}, \tfrac{7}{2}) && [\text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]
D.BO.0.1 [\Gamma,R,G]
Type: \Gamma^\lambda{}_{\mu\nu}, \bar{\Gamma}^\lambda{}_{\mu\nu}, C^\lambda{}_{\mu\nu}, R^\rho{}_{\sigma\mu\nu}, R_{\mu\nu}, G_{\mu\nu} \in \mathcal{T}(M) \wedge R, \bar{R} \in C^\infty(M)
Sema: \Gamma^\lambda{}_{\mu\nu} := \tfrac{1}{2} g^{\lambda\rho}(\partial_\mu g_{\rho\nu} + \partial_\nu g_{\rho\mu} - \partial_\rho g_{\mu\nu}) \wedge C^\lambda{}_{\mu\nu} := \Gamma^\lambda{}_{\mu\nu} - \bar{\Gamma}^\lambda{}_{\mu\nu} \wedge R^\rho{}_{\sigma\mu\nu} := \partial_\mu \Gamma^\rho{}_{\nu\sigma} - \partial_\nu \Gamma^\rho{}_{\mu\sigma} + \Gamma^\rho{}_{\mu\lambda}\Gamma^\lambda{}_{\nu\sigma} - \Gamma^\rho{}_{\nu\lambda}\Gamma^\lambda{}_{\mu\sigma} \wedge R_{\sigma\nu} := R^\mu{}_{\sigma\mu\nu} \wedge R := g^{\mu\nu} R_{\mu\nu} \wedge G_{\mu\nu} := R_{\mu\nu} - \tfrac{1}{2} g_{\mu\nu} R \wedge \bar{\Box}\Upsilon := \bar{g}^{\mu\nu}\bar{\nabla}_\mu\bar{\nabla}_\nu\Upsilon \wedge |\bar{\nabla}\Upsilon|^2 := \bar{g}^{\mu\nu}\Upsilon_\mu\Upsilon_\nu

D.BO.0.2 [\bar{G}^{(1)}]
Type: \hat{h}^{(4)}_{\mu\nu} \in \mathcal{T}^0_2(M) \wedge \bar{G}^{(1)} : \mathcal{T}^0_2(M) \to \mathcal{T}^0_2(M)
Sema: \eta^{\mu\nu}\hat{h}^{(4)}_{\mu\nu} = 0 \wedge \Box := \eta^{\alpha\beta}\partial_\alpha\partial_\beta \wedge \bar{G}^{(1)}[h]_{\mu\nu} := \tfrac{1}{2}\Bigl( -\Box h_{\mu\nu} - \partial_\mu\partial_\nu h^\lambda{}_\lambda + \partial_\mu\partial^\lambda h_{\nu\lambda} + \partial_\nu\partial^\lambda h_{\mu\lambda} + \eta_{\mu\nu}\bigl(\Box h^\lambda{}_\lambda - \partial^\lambda\partial^\sigma h_{\lambda\sigma}\bigr) \Bigr)

D.BO.0.3 [S_{\mathrm{eff}},T_{\mu\nu}]
Type: S_{\mathrm{eff}}, S_{\mathrm{g}}, S_{\mathbf{F}} : \mathcal{M}_g \to \mathbb{R} \wedge T_{\mu\nu}, T^{\circ}_{\mu\nu}, T^{\to}_{\mu\nu} \in \mathcal{T}^0_2(M)
Sema: Z[g] := \sum_{C : g(C) = g} \sum_\sigma w(C) \wedge S_{\mathrm{eff}}[g] := -i\ln Z[g] \wedge S_{\mathbf{F}}[g] := -i\ln Z_{\mathbf{F}}[g] \wedge T_{\mu\nu} := -\frac{2}{\sqrt{-g}}\frac{\delta S_{\mathbf{F}}}{\delta g^{\mu\nu}} \wedge S_{\mathrm{eff}} := S_{\mathrm{g}} + S_{\mathbf{F}}

D.BO.0.4 [\mathcal{H}_{\mathfrak{L}},|\Psi\rangle]
Type: \langle \cdot | \cdot \rangle : \mathbb{C}[\mathfrak{C}(\mathcal{R})]^2 \to \mathbb{C} \wedge \mathcal{H}_{\mathfrak{L}} : \mathbf{Set} \wedge A : \mathfrak{C}(\mathcal{R}) \to \mathbb{C} \wedge |\Psi\rangle \in \mathcal{H}_{\mathfrak{L}}
Sema: \langle A_1 | A_2 \rangle := Z[\Theta_{\mathfrak{L}} A_1 \cup A_2] \wedge \mathcal{N}_M := \{ A : \langle A | A \rangle = 0 \} \wedge \mathcal{H}_{\mathfrak{L}} := \overline{\mathbb{C}[\mathfrak{C}(\mathcal{R})] / \mathcal{N}_M} \wedge A(C) := \sum_\sigma w(C) \wedge |\Psi\rangle := \sum_{C \in \mathfrak{C}(\mathcal{R})} A(C)\,|g(C)\rangle

D.BO.0.5 [\mathcal{P},\Theta_{\mathcal{P}},\bar{\kappa}]
Type: \mathcal{P} : \mathcal{P}(E_{\mathcal{R}}) \to \mathcal{P}(E_{\mathcal{R}}) \wedge \Theta_{\mathcal{P}} : \mathcal{P}_{\mathcal{R}} \to \mathbb{R} \wedge \bar{\kappa} : \mathcal{P}_\circ \to \mathbb{Q}_{>0}
Sema: \forall X \subseteq E_{\mathcal{R}} : \mathcal{P}(X) := \{ e \in X : \alpha_e = \pi \} \wedge \Theta_{\mathcal{P}}(c) := \sum_{e \in \mathcal{P}(c)} \widehat{ds}^{\,2}(e) \wedge \kappa_e := \widehat{ds}^{\,2}(e) \wedge \bar{\kappa}(c) := \frac{\Theta(c)}{\delta h(c)} \wedge A_\circ(c) := \Theta(c)\,\mathfrak{h}^2

T.BO.0.1 [g_{\mu\nu}]
Stmt: \delta^{ij}\hat{h}_{ij} = 0 \wedge \bigl( \forall a_{00} \in \mathbb{R} : \Omega > 0 \bigr) \wedge \bigl( \bar{g}_{ij} \succ 0 \iff \forall a \in \{1,2,3\} : 1 + \varkappa\lambda_a(q) > 0 \bigr) \wedge \bigl( \bar{g}_{ij} \succ 0 \implies \operatorname{sig}(\bar{g}_{\mu\nu}) = \operatorname{sig}(g_{\mu\nu}) = (-,+,+,+) \bigr) \wedge \dim_{\mathbb{R}}(\mathcal{E}_{++} \oplus \mathcal{E}_{+-}) = 10 = \tfrac{4 \cdot 5}{2}
Proof:
\[\begin{aligned}
\delta^{ij}\hat{h}_{ij} &= \delta^{ij}q_{ij} - \tfrac{1}{3}\delta^{ij}\delta_{ij}\Sigma_{\mathrm{tr}} = \Sigma_{\mathrm{tr}} - \Sigma_{\mathrm{tr}} = 0 && [\text{D.QB.1.1}] \\
a_{00} \in \mathbb{R} &\implies \Omega = e^{\alpha_\Omega a_{00}} > 0 \implies \Omega^2 > 0 && [\text{D.QB.1.1}, \text{AN}] \\
\bar{g}_{ij} = \delta_{ij} + \varkappa q_{ij} &\implies \operatorname{spec}(\bar{g}_{ij}) = \{ 1 + \varkappa\lambda_a(q) \}_{a=1}^{3} \implies \bigl( \bar{g}_{ij} \succ 0 \iff \forall a : 1 + \varkappa\lambda_a(q) > 0 \bigr) && [\text{D.QB.1.1}, \text{LA}] \\
\det \bar{g} &= \det(\bar{g}_{ij})\bigl( -1 - \varkappa^2 N_i (\bar{g}^{-1})^{ij} N_j \bigr) && [\text{D.QB.1.1}, \text{LA}] \\
\bar{g}_{ij} \succ 0 &\implies \det(\bar{g}_{ij}) > 0 \wedge (\bar{g}^{-1})^{ij} \succ 0 \implies \det\bar{g} < 0 \implies \operatorname{sig}(\bar{g}) = \operatorname{sig}(\Omega^2\bar{g}) = (-,+,+,+) && [\text{LA}] \\
\dim(\mathcal{E}_{++} \oplus \mathcal{E}_{+-}) &= 7 + 3 = 10 = \tfrac{4 \cdot 5}{2} && [\text{T.QB.0.2}] \quad \blacksquare
\end{aligned}\]

T.BO.0.2 [\Gamma,R^\rho{}_{\sigma\mu\nu}]
Stmt: g^{\mu\nu} = \Omega^{-2}\bar{g}^{\mu\nu} \wedge C^\lambda{}_{\mu\nu} = \delta^\lambda{}_\mu\Upsilon_\nu + \delta^\lambda{}_\nu\Upsilon_\mu - \bar{g}_{\mu\nu}\bar{g}^{\lambda\rho}\Upsilon_\rho \wedge R^\rho{}_{\sigma\mu\nu} = \bar{R}^\rho{}_{\sigma\mu\nu} + 2\bar{\nabla}_{[\mu}C^\rho{}_{\nu]\sigma} + 2 C^\rho{}_{[\mu|\lambda|}C^\lambda{}_{\nu]\sigma}
Proof:
\[\begin{aligned}
g^{\mu\alpha}g_{\alpha\nu} = \delta^\mu{}_\nu &\implies g^{\mu\nu} = \Omega^{-2}\bar{g}^{\mu\nu} && [\text{D.QB.1.1}, \text{LA}] \\
\partial_\rho g_{\mu\nu} &= \Omega^2(2\Upsilon_\rho\bar{g}_{\mu\nu} + \partial_\rho\bar{g}_{\mu\nu}) \implies C^\lambda{}_{\mu\nu} = \delta^\lambda{}_\mu\Upsilon_\nu + \delta^\lambda{}_\nu\Upsilon_\mu - \bar{g}_{\mu\nu}\bar{g}^{\lambda\rho}\Upsilon_\rho && [\text{D.QB.1.1}, \text{D.BO.0.1}] \\
\Gamma = \bar{\Gamma} + C &\implies R^\rho{}_{\sigma\mu\nu} = \bar{R}^\rho{}_{\sigma\mu\nu} + 2\bar{\nabla}_{[\mu}C^\rho{}_{\nu]\sigma} + 2 C^\rho{}_{[\mu|\lambda|}C^\lambda{}_{\nu]\sigma} && [\text{D.BO.0.1}, \text{DG}] \quad \blacksquare
\end{aligned}\]

T.BO.0.3 [R_{\mu\nu},R,G_{\mu\nu}]
Stmt: \forall D \in \mathbb{N}_{\ge 2} : \Bigl[ R_{\mu\nu} = \bar{R}_{\mu\nu} - (D - 2)\bar{\nabla}_\mu\bar{\nabla}_\nu\Upsilon - \bar{g}_{\mu\nu}\bar{\Box}\Upsilon + (D - 2)(\Upsilon_\mu\Upsilon_\nu - \bar{g}_{\mu\nu}|\bar{\nabla}\Upsilon|^2) \wedge R = \Omega^{-2}\bigl(\bar{R} - 2(D - 1)\bar{\Box}\Upsilon - (D - 1)(D - 2)|\bar{\nabla}\Upsilon|^2\bigr) \Bigr] \wedge \Bigl[ D = 4 \implies R = \Omega^{-2}\bigl(\bar{R} - 6\bar{\Box}\Upsilon - 6|\bar{\nabla}\Upsilon|^2\bigr) \wedge G_{\mu\nu} = \bar{G}_{\mu\nu} - 2\bar{\nabla}_\mu\bar{\nabla}_\nu\Upsilon + 2\bar{g}_{\mu\nu}\bar{\Box}\Upsilon + 2\Upsilon_\mu\Upsilon_\nu + \bar{g}_{\mu\nu}|\bar{\nabla}\Upsilon|^2 \Bigr]
Proof:
\[\begin{aligned}
C^\mu{}_{\mu\sigma} &= D\Upsilon_\sigma \wedge \bar{\nabla}_\mu C^\mu{}_{\nu\sigma} - \bar{\nabla}_\nu C^\mu{}_{\mu\sigma} = -(D - 2)\bar{\nabla}_\nu\bar{\nabla}_\sigma\Upsilon - \bar{g}_{\nu\sigma}\bar{\Box}\Upsilon && [\text{T.BO.0.2}, \text{DG}] \\
C^\mu{}_{\mu\lambda}C^\lambda{}_{\nu\sigma} - C^\mu{}_{\nu\lambda}C^\lambda{}_{\mu\sigma} &= D(2\Upsilon_\nu\Upsilon_\sigma - \bar{g}_{\nu\sigma}|\bar{\nabla}\Upsilon|^2) - \bigl((D+2)\Upsilon_\nu\Upsilon_\sigma - 2\bar{g}_{\nu\sigma}|\bar{\nabla}\Upsilon|^2\bigr) = (D - 2)(\Upsilon_\nu\Upsilon_\sigma - \bar{g}_{\nu\sigma}|\bar{\nabla}\Upsilon|^2) && [\text{T.BO.0.2}] \\
R &= \Omega^{-2}\bar{g}^{\mu\nu}R_{\mu\nu} = \Omega^{-2}\bigl(\bar{R} - 2(D-1)\bar{\Box}\Upsilon - (D-1)(D-2)|\bar{\nabla}\Upsilon|^2\bigr) && [\text{T.BO.0.2}, \text{D.BO.0.1}] \\
D = 4 &\implies G_{\mu\nu} = R_{\mu\nu} - \tfrac{1}{2}\bar{g}_{\mu\nu}(\bar{R} - 6\bar{\Box}\Upsilon - 6|\bar{\nabla}\Upsilon|^2) = \bar{G}_{\mu\nu} - 2\bar{\nabla}_\mu\bar{\nabla}_\nu\Upsilon + 2\bar{g}_{\mu\nu}\bar{\Box}\Upsilon + 2\Upsilon_\mu\Upsilon_\nu + \bar{g}_{\mu\nu}|\bar{\nabla}\Upsilon|^2 && [\text{D.BO.0.1}] \quad \blacksquare
\end{aligned}\]

T.BO.0.4 [\bar{G}^{(1)}]
Stmt: \bigl( \bar{g}_{\mu\nu} = \eta_{\mu\nu} + \varkappa\hat{h}^{(4)}_{\mu\nu} \wedge \Upsilon = N_i = \Sigma_{\mathrm{tr}} = 0 \bigr) \implies \bar{G}_{\mu\nu} = \varkappa\,\bar{G}^{(1)}[\hat{h}^{(4)}]_{\mu\nu} + O(\varkappa^2) \wedge \Bigl( \forall \xi \in \mathcal{T}^0_1(M) : \bar{G}^{(1)}[h + \partial_\mu\xi_\nu + \partial_\nu\xi_\mu] = \bar{G}^{(1)}[h] \Bigr) \wedge \Bigl( \partial^\lambda\hat{h}^{(4)}_{\lambda\nu} = 0 \implies \bar{G}^{(1)}[\hat{h}^{(4)}]_{\mu\nu} = -\tfrac{1}{2}\Box\hat{h}^{(4)}_{\mu\nu} \Bigr)
Proof:
\[\begin{aligned}
\bar{\Gamma}^\lambda{}_{\mu\nu} &= \tfrac{\varkappa}{2}(\partial_\mu\hat{h}^{(4)\lambda}{}_\nu + \partial_\nu\hat{h}^{(4)\lambda}{}_\mu - \partial^\lambda\hat{h}^{(4)}_{\mu\nu}) + O(\varkappa^2) && [\text{D.BO.0.1}, \text{D.BO.0.2}] \\
\bar{R}_{\mu\nu} &= \tfrac{\varkappa}{2}(\partial_\mu\partial^\lambda\hat{h}^{(4)}_{\lambda\nu} + \partial_\nu\partial^\lambda\hat{h}^{(4)}_{\lambda\mu} - \Box\hat{h}^{(4)}_{\mu\nu}) + O(\varkappa^2) \wedge \bar{R} = \varkappa\,\partial^\lambda\partial^\sigma\hat{h}^{(4)}_{\lambda\sigma} + O(\varkappa^2) && [\text{D.BO.0.1}, \text{D.BO.0.2}] \\
&\implies \bar{G}_{\mu\nu} = \varkappa\,\bar{G}^{(1)}[\hat{h}^{(4)}]_{\mu\nu} + O(\varkappa^2) && [\text{D.BO.0.1}, \text{D.BO.0.2}] \\
\bar{G}^{(1)}[\partial_\mu\xi_\nu + \partial_\nu\xi_\mu] &= 0 \wedge \bigl(\partial^\lambda\hat{h}^{(4)}_{\lambda\nu} = 0 \implies \bar{G}^{(1)}[\hat{h}^{(4)}]_{\mu\nu} = -\tfrac{1}{2}\Box\hat{h}^{(4)}_{\mu\nu}\bigr) && [\text{D.BO.0.2}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.BO.0.5 [\mathbf{F}_M^{(n)},Z_n]
Stmt: \forall n \in \tau : \Bigl[ \mathbf{F}_M^{(n)}\big|_{\mathcal{K}_n^\perp} = 0 \wedge \mathbf{F}_M^{(n)}(\mathcal{K}_A) \subseteq \mathcal{K}_n \wedge \bigl(\mathbf{F}^\dagger = \mathbf{F} \implies (\mathbf{F}_M^{(n)})^\dagger = \mathbf{F}_M^{(n)}\bigr) \wedge \mathbf{F}_M^{(n)} = \bigoplus_{A \in \mathcal{A}(n)} F_A\big|_{\mathcal{K}^{(A)}} \wedge \Bigl( \mathbf{F}_M^{(n)} = \sum_a \lambda_a P_a \implies Z_n(\mathcal{R}) = \lim_{\varepsilon \to 0^+} \sum_a \frac{\langle \psi_1 | P_a | \psi_0 \rangle}{1 + i\varepsilon - \lambda_a} \wedge \operatorname{Res}_{\lambda_a \to 1} Z_n(\mathcal{R}) = -\langle \psi_1 | P_a | \psi_0 \rangle \Bigr) \Bigr]
Proof:
\[\begin{aligned}
x \in \mathcal{K}_n^\perp &\implies \mathcal{P}_M^{(n)} x = 0 \implies \mathbf{F}_M^{(n)} x = 0 \wedge \mathbf{F}_M^{(n)}(\mathcal{K}_A) \subseteq \operatorname{im}(\mathcal{P}_M^{(n)}) = \mathcal{K}_n && [\text{D.QB.1.5}] \\
(\mathcal{P}_M^{(n)}\mathbf{F}\mathcal{P}_M^{(n)})^\dagger &= \mathcal{P}_M^{(n)}\mathbf{F}^\dagger\mathcal{P}_M^{(n)} = \mathbf{F}_M^{(n)} \wedge \mathbf{F} = \bigoplus_{A} F_A \implies \mathbf{F}_M^{(n)} = \bigoplus_{A \in \mathcal{A}(n)} F_A\big|_{\mathcal{K}^{(A)}} && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
\dim\mathcal{K}_n < \aleph_0 \wedge (\mathbf{F}_M^{(n)})^\dagger = \mathbf{F}_M^{(n)} &\implies \bigl((1+i\varepsilon)I - \mathbf{F}_M^{(n)}\bigr)^{-1} = \sum_a \frac{P_a}{1 + i\varepsilon - \lambda_a} \implies \operatorname{Res}_{\lambda_a \to 1} Z_n(\mathcal{R}) = -\langle \psi_1 | P_a | \psi_0 \rangle && [\text{D.QB.1.6}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.BO.0.6 [\mathcal{H}_{\mathfrak{L}},\operatorname{Str}]
Stmt: \Bigl( \forall C \in \mathfrak{C}(\mathcal{R}) : w(\Theta_{\mathfrak{L}} C) = w(C)^* \wedge w(C) = w(C_{\mathrm{L}}) w(C_{\mathrm{R}}) \Bigr) \wedge \Bigl( \forall A_1 \in \mathbb{C}[\mathfrak{C}(\mathcal{R})] : \langle A_1 | A_1 \rangle = \sum_C |w(C)|^2 \ge 0 \wedge \bigl(\langle A_1 | A_1 \rangle = 0 \iff A_1 \in \ker \mathcal{P}_M\bigr) \Bigr) \wedge \Bigl( \forall X,Y \in \mathrm{End}(V_0 \oplus V_1) : \operatorname{Str}(XY) = (-1)^{|X||Y|}\operatorname{Str}(YX) \wedge \operatorname{Str}[X,Y\} = 0 \Bigr)
Proof:
\[\begin{aligned}
\mathcal{J}(\Theta_{\mathfrak{L}} C) = \mathcal{J}(C)^* \wedge G(\Theta_{\mathfrak{L}} e) = G(e)^* \wedge \aleph(\Theta_{\mathfrak{L}} C) = \aleph(C) &\implies w(\Theta_{\mathfrak{L}} C) = w(C)^* && [\text{D.QB.1.4}, \text{D.QB.1.6}, \text{D.QB.1.8}] \\
E_C = E_{\mathrm{L}} \sqcup E_{\mathrm{R}} \wedge \aleph = \sum_v \aleph_v &\implies w(C) = w(C_{\mathrm{L}}) w(C_{\mathrm{R}}) && [\text{D.QB.1.2}, \text{D.QB.1.6}] \\
\langle A_1 | A_1 \rangle = \sum_C w(\Theta_{\mathfrak{L}} C) w(C) = \sum_C |w(C)|^2 \ge 0 &\wedge \bigl( |G(e)| = 1 \wedge \mathcal{J} \neq 0 \implies (\langle A_1 | A_1 \rangle = 0 \iff A_1 \in \ker\mathcal{P}_M) \bigr) && [\text{D.BO.0.4}, \text{D.QB.1.4}] \\
(|X|=|Y|=0 \implies \operatorname{Str}(XY)=\operatorname{Str}(YX)) &\wedge (|X|\neq|Y| \implies \operatorname{Str}(XY)=0) && [\text{D.QB.1.8}, \text{LA}] \\
|X|=|Y|=1 \implies \operatorname{Str}(XY) = \mathfrak{T}(X_1 Y_2) - \mathfrak{T}(X_2 Y_1) = -\operatorname{Str}(YX) &\implies \operatorname{Str}[X,Y\} = 0 && [\text{D.QB.1.8}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.BO.0.7 [M,\int g]
Stmt: \Bigl( U \in \mathfrak{U}_\star \wedge \lim_{\mathfrak{h} \to 0} |E_{\mathcal{R}}(\mathrm{cell})| = \infty \wedge \operatorname{Var}_{\mathrm{adj}}(a_{00}, q_{ij}, w_i) < \infty \wedge \varkappa\|q\|_{\mathrm{op}} < 1 \Bigr) \implies \Bigl[ \dim M = 4 \wedge g_{\mu\nu} \in C^\infty(M) \wedge \Bigl( L := \mathfrak{h}\, n_{\mathcal{R}}(\gamma) \implies \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) \Bigr) \wedge \bigl( \widehat{ds}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\Delta x_e^\mu \Delta x_e^\nu = 0 \bigr) \Bigr]
Proof:
\[\begin{aligned}
\chi([v]) := (\tau_n, h_1, h_2, h_3) \in \mathbb{R}^4 \wedge \varkappa\|q\|_{\mathrm{op}} < 1 &\implies \dim M = 4 \wedge \operatorname{sig}(g_{\mu\nu}) = (-,+,+,+) && [\text{D.QB.1.2}, \text{T.BO.0.1}, \text{DG}] \\
\Delta x_e^\mu = \mathfrak{h}\,\dot{x}^\mu(\lambda_e) + O(\mathfrak{h}^2) &\implies \sum_{e \in \gamma} ds^2(e) = \mathfrak{h} \sum_{e \in \gamma} \mathfrak{h}\, g_{\mu\nu}(x_e)\dot{x}_e^\mu\dot{x}_e^\nu + O(\mathfrak{h}^2 L) && [\text{D.QB.1.3}, \text{AN}] \\
&\implies \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) && [\text{AN}] \\
\widehat{ds}^{\,2}(e) = \frac{ds^2(e)}{\mathfrak{h}^2} &\implies \bigl( \widehat{ds}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\Delta x_e^\mu \Delta x_e^\nu = 0 \bigr) && [\text{D.QB.1.3}] \quad \blacksquare
\end{aligned}\]

T.BO.0.8 [S_{\mathrm{g}},G_{\mu\nu}]
Stmt: \mathrm{Hyp}(\text{T.BO.0.7}) \implies \Bigl[ S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda) \wedge T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} \wedge T^\circ_{\mu\nu} = (\rho + p) u_\mu u_\nu + p\,g_{\mu\nu} \wedge T^\to_{\mu\nu} = \sum_a \bigl( F^{(a)}_{\mu\rho} F^{(a)\,\rho}{}_\nu - \tfrac{1}{4} g_{\mu\nu} F^{(a)}_{\alpha\beta} F^{(a)\alpha\beta} \bigr) \wedge \Bigl( \frac{\delta S_{\mathrm{eff}}}{\delta g^{\mu\nu}} = 0 \iff G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\operatorname{ord}(\mathrm{dom}_\tau) \le 2 \wedge \dim M = 4 \wedge F_{D^+} = \Lambda\,\mathbb{I} &\implies S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda) && [\text{D.QB.1.2}, \text{D.QB.1.5}, \text{T.BO.0.7}, \text{DG}] \\
\Delta S = \mathsf{E}_\circ + \mathsf{E}_\to \wedge S_a = -\tfrac{1}{4}\int d^4x\,\sqrt{-g}\, F^{(a)}_{\mu\nu} F^{(a)\mu\nu} &\implies T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} && [\text{D.QB.1.3}, \text{D.BO.0.3}, \text{AN}] \\
\delta S_{\mathrm{g}} = \frac{1}{2\kappa^2} \int d^4x\,\sqrt{-g}\,(G_{\mu\nu} + \Lambda g_{\mu\nu})\,\delta g^{\mu\nu} &\wedge \delta S_{\mathbf{F}} = -\tfrac{1}{2}\int d^4x\,\sqrt{-g}\, T_{\mu\nu}\,\delta g^{\mu\nu} && [\text{D.BO.0.3}, \text{DG}, \text{AN}] \\
\delta(S_{\mathrm{g}} + S_{\mathbf{F}}) = 0 &\iff G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} && [\text{D.BO.0.3}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.BO.0.9 [\nabla^\mu T_{\mu\nu},w_{D^+}]
Stmt: \Bigl( \Lambda \in \mathbb{R} \wedge \kappa^2 \neq 0 \wedge G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} \implies \nabla^\mu T_{\mu\nu} = 0 \Bigr) \wedge \Bigl( \forall \xi \in C_c^\infty(TM) : \delta_\xi Z = 0 \implies \nabla_\mu T^{\mu\nu} = 0 \Bigr) \wedge \Bigl( T^{(D^+)}_{\mu\nu} = -\frac{\Lambda}{\kappa^2} g_{\mu\nu} \wedge \rho_{D^+} = \frac{\Lambda}{\kappa^2} \wedge p_{D^+} = -\rho_{D^+} \wedge w_{D^+} := \frac{p_{D^+}}{\rho_{D^+}} = -1 \Bigr)
Proof:
\[\begin{aligned}
\nabla^\mu G_{\mu\nu} = 0 \wedge \nabla^\mu(\Lambda g_{\mu\nu}) = 0 &\implies \kappa^2 \nabla^\mu T_{\mu\nu} = 0 \implies \nabla^\mu T_{\mu\nu} = 0 && [\text{T.BO.0.8}, \text{DG}] \\
0 = \delta_\xi \ln Z = \tfrac{1}{2}\int d^4x\,\sqrt{-g}\,T^{\mu\nu}(\nabla_\mu\xi_\nu + \nabla_\nu\xi_\mu) &= -\int d^4x\,\sqrt{-g}\,(\nabla_\mu T^{\mu\nu})\xi_\nu \implies \nabla_\mu T^{\mu\nu} = 0 && [\text{D.BO.0.3}, \text{DG}, \text{AN}] \\
T^{(D^+)}_{\mu\nu} = -\frac{2}{\sqrt{-g}}\frac{\delta}{\delta g^{\mu\nu}}\Bigl(-\frac{\Lambda}{\kappa^2}\int d^4x\,\sqrt{-g}\Bigr) &= -\frac{\Lambda}{\kappa^2} g_{\mu\nu} \implies \rho_{D^+} = \frac{\Lambda}{\kappa^2} \wedge p_{D^+} = -\rho_{D^+} \wedge w_{D^+} = -1 && [\text{D.BO.0.3}, \text{T.BO.0.8}, \text{DG}] \quad \blacksquare
\end{aligned}\]

T.BO.0.10 [|\Psi\rangle,\kappa_{\mathrm{ind}}]
Stmt: \bigl( \langle g(C) | g(C') \rangle = \delta_{CC'} \implies Z_B = \langle B | \Psi \rangle \wedge \langle \Psi | \Psi \rangle = \sum_C |A(C)|^2 \ge 0 \bigr) \wedge \bigl( \forall v \in \mathcal{Q}, \forall \mathfrak{h} > 0 : n_{E_{\mathcal{R}}}(v) \le 3 \implies \kappa_{\mathrm{ind}}(v) \le f(C_{\mathfrak{q}}, \mathfrak{h}) = f(16, \mathfrak{h}) < \infty \bigr)
Proof:
\[\begin{aligned}
Z(\mathcal{R}) = \sum_C A(C) \wedge \langle g(C) | g(C') \rangle = \delta_{CC'} &\implies \langle \Psi | \Psi \rangle = \sum_C |A(C)|^2 \ge 0 && [\text{D.BO.0.4}, \text{T.BO.0.6}] \\
n_{E_{\mathcal{R}}}(v) \le 3 \iff D_\tau(n_{E_{\mathcal{R}}}(v)) \le 16 = C_{\mathfrak{q}} &\implies \kappa_{\mathrm{ind}}(v) \le f(16, \mathfrak{h}) < \infty && [\text{T.BT.3.2}, \text{T.QB.0.15}] \quad \blacksquare
\end{aligned}\]

T.BO.0.11 [S_{\partial\mathcal{B}},G_N,\kappa]
Stmt: \Bigl( A := n_{\mathcal{R}}(\partial\mathcal{B})\,\mathfrak{h}^2 \implies \Omega_{\partial\mathcal{B}} = 2^{n_{\mathcal{R}}(\partial\mathcal{B})} \wedge S_{\partial\mathcal{B}} = n_{\mathcal{R}}(\partial\mathcal{B})\ln 2 = \frac{A}{\mathfrak{h}^2}\ln 2 \Bigr) \wedge \Bigl( S_{\partial\mathcal{B}} = \frac{A}{4 G_N} \iff \mathfrak{h}^2 = 4 G_N \ln 2 \iff G_N = \frac{\mathfrak{h}^2}{4\ln 2} \wedge \kappa^2 = 8\pi G_N = \frac{2\pi\mathfrak{h}^2}{\ln 2} \Bigr) \wedge \bigl( [L] = -\tfrac{1}{2} \wedge [A] = -1 \wedge [E] = +\tfrac{1}{2} \wedge [T_{\mu\nu}] = +2 \wedge [G_{\mu\nu}] = [\Lambda] = +1 \wedge [G_N] = [\kappa^2] = -1 \wedge [S_{\mathrm{g}}] = 0 \bigr)
Proof:
\[\begin{aligned}
|\Phi| = 2 &\implies \Omega_{\partial\mathcal{B}} = 2^{n_{\mathcal{R}}(\partial\mathcal{B})} \implies S_{\partial\mathcal{B}} = \ln \Omega_{\partial\mathcal{B}} = n_{\mathcal{R}}(\partial\mathcal{B})\ln 2 = \frac{A}{\mathfrak{h}^2}\ln 2 && [\text{T.QB.0.13}, \text{D.BT.2.3}] \\
\frac{A\ln 2}{\mathfrak{h}^2} = \frac{A}{4 G_N} &\iff \mathfrak{h}^2 = 4 G_N \ln 2 \iff G_N = \frac{\mathfrak{h}^2}{4\ln 2} \implies \kappa^2 = 8\pi G_N = \frac{2\pi\mathfrak{h}^2}{\ln 2} && [\text{D.QB.1.1}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \wedge c = \hbar = k_B = 1 &\implies [L] = -\tfrac{1}{2} \wedge [A] = -1 \wedge [E] = +\tfrac{1}{2} \wedge [G_{\mu\nu}] = +1 \wedge [T_{\mu\nu}] = +2 \wedge [\kappa^2] = -1 \wedge [S_{\mathrm{g}}] = 0 && [\text{D.QB.1.1}, \text{T.BO.0.8}] \quad \blacksquare
\end{aligned}\]

T.BO.0.12 [\Theta_{\mathcal{P}},\bar{\kappa}]
Stmt: \Bigl( \forall c \in \mathcal{P}_\circ : \mathrm{Hol}(c) = 1 \implies \exists k \in \mathbb{Z} : \Phi_{\mathrm{sp}}(c) = \pi\Theta_{\mathcal{P}}(c) = 2\pi k \wedge \Theta_{\mathcal{P}}(c) = 2k \in 2\mathbb{Z} \Bigr) \wedge \Bigl( \forall (p,q), (q,p) \in E_{\mathcal{R}} : \widehat{ds}^{\,2}(p,q) = \widehat{ds}^{\,2}(q,p) \Bigr) \wedge \Bigl( c = ((p,q),(q,p)) \wedge \mathrm{Hol}(c) = 1 \wedge m := |\mathcal{P}(c)| \ge 1 \implies \kappa := \widehat{ds}^{\,2}(p,q) \in \tfrac{2}{m}\mathbb{Z} \wedge (m = 2 \implies \kappa \in \mathbb{Z} \wedge ds^2(p,q) = 4\kappa G_N \ln 2) \Bigr) \wedge \Bigl( \forall c \in \mathcal{P}_\circ : (\forall e \in c : \kappa_e \in \mathbb{Z}_{\ge 1}) \implies \frac{\delta h(c)\ln 2}{A_\circ(c)} = \frac{\ln 2}{\mathfrak{h}^2}\frac{1}{\bar{\kappa}(c)} \wedge \bar{\kappa}(c) \ge 1 \wedge (\bar{\kappa}(c) = 1 \iff \forall e \in c : \kappa_e = 1) \Bigr)
Proof:
\[\begin{aligned}
\forall e \in E_{\mathcal{R}} : \alpha_e \in \{0, \pi\} &\implies \Phi_{\mathrm{sp}}(c) = \sum_{e \in c} \alpha_e \widehat{ds}^{\,2}(e) = \pi \Theta_{\mathcal{P}}(c) && [\text{D.QB.0.4}, \text{D.QB.1.3}, \text{D.BO.0.5}] \\
e^{i\Phi_{\mathrm{sp}}(c)} = 1 &\iff \exists k \in \mathbb{Z} : \pi\Theta_{\mathcal{P}}(c) = 2\pi k \iff \Theta_{\mathcal{P}}(c) = 2k \in 2\mathbb{Z} && [\text{D.QB.1.3}] \\
\Delta x_{(q,p)}^\mu = -\Delta x_{(p,q)}^\mu \wedge S(g_{\mu\nu}) = g_{\mu\nu} &\implies ds^2(q,p) = g_{\mu\nu}(-\Delta x^\mu)(-\Delta x^\nu) = ds^2(p,q) && [\text{D.QB.1.1}, \text{D.QB.1.3}, \text{T.BO.0.1}] \\
c = ((p,q),(q,p)) &\implies \Theta_{\mathcal{P}}(c) = m\kappa \in 2\mathbb{Z} \implies (m = 2 \implies \kappa \in \mathbb{Z} \wedge ds^2 = \kappa\mathfrak{h}^2 = 4\kappa G_N \ln 2) && [\text{D.QB.1.3}, \text{T.BO.0.11}] \\
\forall e \in c : \kappa_e \ge 1 &\implies \Theta(c) = \sum_{e \in c} \kappa_e \ge \delta h(c) \implies \bar{\kappa}(c) = \frac{\Theta(c)}{\delta h(c)} \ge 1 \wedge \frac{\delta h(c)\ln 2}{\Theta(c)\mathfrak{h}^2} = \frac{\ln 2}{\mathfrak{h}^2}\frac{1}{\bar{\kappa}(c)} && [\text{D.BO.0.5}] \quad \blacksquare
\end{aligned}\]
D.BO.1.1 [S_3,U(3),\mathfrak{u}(3),\mathfrak{su}(3)]
Type: S_3, U(3), SU(3) \subset \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(3)}) \wedge \mathfrak{u}(3), \mathfrak{su}(3) \subset M_3(\mathbb{C}) \wedge P_\pi \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(3)})
Sema: S_3 := \mathrm{Sym}(\{1,2,3\}) \wedge \forall \pi \in S_3, \forall i \in \{1,2,3\} : P_\pi |i\rangle := |\pi(i)\rangle \wedge U(3) := \{ L \in M_3(\mathbb{C}) : L^\dagger L = I_3 \} \wedge SU(3) := \{ U \in U(3) : \det U = 1 \} \wedge \mathfrak{u}(3) := \{ X \in M_3(\mathbb{C}) : X^\dagger = X \} \wedge \mathfrak{su}(3) := \{ X \in \mathfrak{u}(3) : \mathfrak{T}(X) = 0 \}

D.BO.1.2 [\lambda_a,T_a,f_{abc}]
Type: \lambda_a, T_a \in \mathfrak{su}(3) \wedge f_{abc} \in \mathbb{R}\ (a,b,c \in \{1,\dots,8\})
Sema: \lambda_1 := \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \wedge \lambda_2 := \begin{pmatrix} 0 & -i & 0 \\ i & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \wedge \lambda_3 := \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix} \wedge \lambda_4 := \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 0 \end{pmatrix} \wedge \lambda_5 := \begin{pmatrix} 0 & 0 & -i \\ 0 & 0 & 0 \\ i & 0 & 0 \end{pmatrix} \wedge \lambda_6 := \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} \wedge \lambda_7 := \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & -i \\ 0 & i & 0 \end{pmatrix} \wedge \lambda_8 := \tfrac{1}{\sqrt{3}}\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -2 \end{pmatrix} \wedge T_a := \tfrac{1}{2}\lambda_a \wedge f_{abc} := -2i\,\mathfrak{T}([T_a, T_b] T_c)

D.BO.1.3 [g(N),F_{\mathrm{S}}^\Sigma]
Type: g : \tau_+ \to \tau \wedge F_{\mathrm{S}}^\Sigma(C) \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(\Sigma)})
Sema: g(N) := \sum_{\substack{a,b \in \tau \\ 2a + 3b = N}} \frac{N!}{a!\, b!\, 2^a\, 6^b} \wedge F_{\mathrm{S}}^\Sigma(C) := \Pi_{\mathcal{C}}(\Sigma; C)\, F_{\mathrm{S}}\big|_\Sigma\, \Pi_{\mathcal{C}}(\Sigma; C)

T.BO.1.1 [S_3,U(3),\mathfrak{u}(3)]
Stmt: |S_3| = 6 \wedge \bigl( \forall \pi, \rho \in S_3 : P_\pi \in U(3) \wedge P_\pi P_\rho = P_{\pi \circ \rho} \wedge (P_\pi = I_3 \iff \pi = \mathrm{id}) \bigr) \wedge \bigl( \forall L \in M_3(\mathbb{C}) : (\forall \psi,\phi \in \mathcal{H}_{\mathfrak{s}}^{(3)} : \langle L\psi | L\phi \rangle = \langle \psi | \phi \rangle) \iff L \in U(3) \bigr) \wedge \mathfrak{u}(3) = \mathfrak{su}(3) \oplus \operatorname{span}_{\mathbb{R}}\{I_3\} \wedge [\mathfrak{su}(3), \operatorname{span}_{\mathbb{R}}\{I_3\}] = \{0\} \wedge \dim_{\mathbb{R}} \mathfrak{u}(3) = 9 \wedge \dim_{\mathbb{R}} \mathfrak{su}(3) = 8
Proof:
\[\begin{aligned}
|S_3| = 3! = 6 &\wedge \langle P_\pi i | P_\pi j \rangle = \delta_{\pi(i)\pi(j)} = \delta_{ij} \implies P_\pi^\dagger P_\pi = I_3 \implies P_\pi \in U(3) && [\text{D.BO.1.1}, \text{LA}] \\
P_\pi P_\rho |i\rangle = |\pi(\rho(i))\rangle = P_{\pi\circ\rho}|i\rangle &\wedge (P_\pi = I_3 \iff \forall i : \pi(i) = i \iff \pi = \mathrm{id}) && [\text{D.BO.1.1}] \\
\forall \psi, \phi : \psi^\dagger L^\dagger L \phi = \psi^\dagger \phi &\iff L^\dagger L = I_3 \iff L \in U(3) && [\text{D.BO.1.1}, \text{LA}] \\
\forall X \in \mathfrak{u}(3) : X = \bigl(X - \tfrac{\mathfrak{T}(X)}{3} I_3\bigr) + \tfrac{\mathfrak{T}(X)}{3} I_3 &\implies \mathfrak{u}(3) = \mathfrak{su}(3) \oplus \operatorname{span}_{\mathbb{R}}\{I_3\} \wedge [\mathfrak{su}(3), I_3] = \{0\} && [\text{D.BO.1.1}, \text{LA}] \\
\dim_{\mathbb{R}} \mathfrak{u}(3) = 3 + 2\binom{3}{2} = 9 &\wedge \mathfrak{T}(I_3) = 3 \neq 0 \implies \dim_{\mathbb{R}} \mathfrak{su}(3) = 9 - 1 = 8 && [\text{D.BO.1.1}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.BO.1.2 [T_a,f_{abc}]
Stmt: \Bigl( \forall a,b \in \{1,\dots,8\} : T_a^\dagger = T_a \wedge \mathfrak{T}(T_a) = 0 \wedge \mathfrak{T}(T_a T_b) = \tfrac{1}{2}\delta_{ab} \wedge [T_a, T_b] = i\, f_{abc} T_c \Bigr) \wedge \mathfrak{su}(3) = \operatorname{span}_{\mathbb{R}}\{T_a\}_{a=1}^{8} \wedge \Bigl( \forall \pi \in S_3 : f_{\pi(a)\pi(b)\pi(c)} = \operatorname{sgn}(\pi)\, f_{abc} \Bigr) \wedge f_{123} = 1 \wedge f_{147} = f_{246} = f_{257} = f_{345} = \tfrac{1}{2} \wedge f_{156} = f_{367} = -\tfrac{1}{2} \wedge f_{458} = f_{678} = \tfrac{\sqrt{3}}{2}
Proof:
\[\begin{aligned}
\forall a : \lambda_a^\dagger = \lambda_a \wedge \mathfrak{T}(\lambda_a) = 0 &\wedge \mathfrak{T}(\lambda_a \lambda_b) = 2\delta_{ab} \implies \mathfrak{T}(T_a T_b) = \tfrac{1}{2}\delta_{ab} \wedge \mathfrak{su}(3) = \operatorname{span}_{\mathbb{R}}\{T_a\}_{a=1}^{8} && [\text{D.BO.1.2}, \text{T.BO.1.1}, \text{LA}] \\
[T_a, T_b] = i f_{abd} T_d &\implies \mathfrak{T}([T_a, T_b] T_c) = \tfrac{i}{2} f_{abc} \implies f_{abc} = -2i\,\mathfrak{T}([T_a, T_b] T_c) && [\text{D.QB.0.1}, \text{D.BO.1.2}] \\
\mathfrak{T}([T_a, T_b] T_c) = \mathfrak{T}(T_a [T_b, T_c]) &\implies f_{abc} = -f_{bac} = -f_{acb} && [\text{LA}] \\
[T_1, T_2] = i T_3 \wedge [T_4, T_5] = \tfrac{i}{2}(T_3 + \sqrt{3} T_8) &\implies f_{123} = 1 \wedge f_{345} = \tfrac{1}{2} \wedge f_{458} = \tfrac{\sqrt{3}}{2} && [\text{D.BO.1.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.BO.1.3 [\mathfrak{su}(3),\mathrm{Ad}]
Stmt: \Bigl( \pi_{\mathfrak{s}}(X) := X - \tfrac{\mathfrak{T}(X)}{3} I_3 \implies \mathfrak{u}(3)/\operatorname{span}_{\mathbb{R}}\{I_3\} \cong \mathfrak{su}(3) \Bigr) \wedge \Bigl( \forall f \in \mathbb{R}^8, \forall c \in \mathbb{R} : \sum_{a=1}^{8} f_a T_a = c I_3 \iff c = 0 \wedge f = 0 \Bigr) \wedge \Bigl( U_2 := i\lambda_2 + I_3 - \lambda_2^2 \wedge U_5 := i\lambda_5 + I_3 - \lambda_5^2 \implies U_2, U_5 \in SU(3) \wedge \forall a \in \{1,\dots,8\}, \exists U \in \{U_2, U_5\} : U T_a U^\dagger \notin \operatorname{span}_{\mathbb{R}}\{T_a\} \Bigr)
Proof:
\[\begin{aligned}
\ker \pi_{\mathfrak{s}} = \operatorname{span}_{\mathbb{R}}\{I_3\} \wedge \operatorname{im} \pi_{\mathfrak{s}} = \mathfrak{su}(3) &\implies \mathfrak{u}(3)/\operatorname{span}_{\mathbb{R}}\{I_3\} \cong \mathfrak{su}(3) && [\text{T.BO.1.1}, \text{LA}] \\
\sum_{a=1}^{8} f_a T_a = c I_3 &\implies 3c = \mathfrak{T}\Bigl(\sum_{a=1}^{8} f_a T_a\Bigr) = 0 \implies c = 0 \implies f = 0 && [\text{T.BO.1.2}, \text{LA}] \\
U_2^\dagger U_2 = U_5^\dagger U_5 = I_3 \wedge \det U_2 = \det U_5 = 1 &\wedge U_5 T_1 U_5^\dagger = -T_6 \notin \operatorname{span}_{\mathbb{R}}\{T_1\} && [\text{D.BO.1.2}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.BO.1.4 [B,M,g(N)]
Stmt: \forall U \in SU(3), \forall q \in \mathcal{H}_{\mathfrak{s}}^{(3)}, \forall r \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^* : \Bigl[ \bigl( q'^i := U^i{}_a q^a \wedge r'_i := r_b (U^{-1})^b{}_i \bigr) \implies \varepsilon_{ijk} q'^i q'^j q'^k = \varepsilon_{abc} q^a q^b q^c \wedge \delta^i{}_j q'^j r'_i = \delta^a{}_b q^b r_a \wedge \varepsilon^{ijk} r'_i r'_j r'_k = \varepsilon^{abc} r_a r_b r_c \Bigr] \wedge \Bigl( U = I_3 + i\theta^a T_a + O(\theta^2) \implies \det U = 1 + O(\theta^2) \Bigr) \wedge \bigl( g(1) = 0 \wedge g(2) = 1 \wedge g(3) = 1 \wedge g(4) = 3 \wedge g(5) = 10 \wedge g(6) = 25 \wedge g(7) = 105 \bigr)
Proof:
\[\begin{aligned}
\varepsilon_{ijk} U^i{}_a U^j{}_b U^k{}_c = \det(U)\,\varepsilon_{abc} = \varepsilon_{abc} &\implies \varepsilon_{ijk} q'^i q'^j q'^k = B && [\text{D.QB.1.7}, \text{D.BO.1.1}, \text{LA}] \\
U^i{}_a (U^{-1})^b{}_i = \delta^b{}_a \wedge \det((U^{-1})^{\mathrm{T}}) = 1 &\implies \delta^i{}_j q'^j r'_i = M \wedge \varepsilon^{ijk} r'_i r'_j r'_k = \varepsilon^{abc} r_a r_b r_c && [\text{D.QB.1.7}, \text{LA}] \\
\det U = \exp\mathfrak{T}(\ln U) = \exp\bigl(i\theta^a \mathfrak{T}(T_a) + O(\theta^2)\bigr) &= 1 + O(\theta^2) && [\text{T.BO.1.2}, \text{AN}] \\
(a,b) \in \tau^2 \wedge 2a + 3b = N &\implies g(1..7) = (0, 1, 1, 3, 10, 25, 105) && [\text{D.BO.1.3}, \text{CM}] \quad \blacksquare
\end{aligned}\]

T.BO.1.5 [\Pi_{\mathcal{C}},F_{\mathrm{S}}^\Sigma]
Stmt: \Bigl( |\mathcal{Q}_{\mathrm{c}}(\Sigma)| = 1 \implies \mathcal{C}(\Sigma; C) = 0 \Bigr) \wedge \Bigl( \mathcal{C}(\Sigma; C) = 0 \implies F_{\mathrm{S}}^\Sigma(C) = 0 \Bigr) \wedge \Bigl( \mathcal{C}(\Sigma; C) = 1 \implies F_{\mathrm{S}}^\Sigma(C) = F_{\mathrm{S}}\big|_\Sigma \wedge \bigl( F_{\mathrm{S}}\big|_\Sigma \neq 0 \iff f \neq 0 \wedge \mathcal{Q}_{\mathrm{c}}(\Sigma) \neq \emptyset \bigr) \Bigr) \wedge \Bigl( \forall |\psi_0\rangle \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes k} : (\forall U \in SU(3) : U^{\otimes k}|\psi_0\rangle = |\psi_0\rangle) \implies \forall a : T_a|\psi_0\rangle = 0 \wedge \langle \psi_0 | F_{\mathrm{S}} | \psi_0 \rangle = 0 \Bigr) \wedge \Bigl( \forall C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) : \langle C | C \rangle = 0 \Bigr)
Proof:
\[\begin{aligned}
|\mathcal{Q}_{\mathrm{c}}(\Sigma)| = 1 \wedge (p \neq q) &\implies \pi_C(v) \not\subseteq \Sigma \implies \partial_{\mathrm{c}}(\Sigma; C) \neq \emptyset \implies \mathcal{C}(\Sigma; C) = 0 && [\text{A.1}, \text{D.QB.1.7}] \\
\mathcal{C}(\Sigma; C) \in \{0,1\} &\implies \Pi_{\mathcal{C}}(\Sigma; C)^2 = \mathcal{C}(\Sigma; C)\,\mathbb{I}_\Sigma^{(\mathrm{S})} \implies F_{\mathrm{S}}^\Sigma(C) = \mathcal{C}(\Sigma; C)\, F_{\mathrm{S}}\big|_\Sigma && [\text{D.QB.1.7}, \text{D.BO.1.3}] \\
\mathcal{C} = 1 &\implies \bigl( F_{\mathrm{S}}^\Sigma = 0 \iff \sum_{a=1}^{8} f_a T_a\big|_\Sigma = 0 \iff f = 0 \vee \mathcal{Q}_{\mathrm{c}}(\Sigma) = \emptyset \bigr) && [\text{T.BO.1.3}] \\
U^{\otimes k}|\psi_0\rangle = |\psi_0\rangle\ (\forall U \in SU(3)) &\implies \forall a : T_a|\psi_0\rangle = 0 \implies \langle \psi_0 | F_{\mathrm{S}} | \psi_0 \rangle = 0 && [\text{T.BO.1.4}, \text{GT}] \\
C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) &\implies C \in \ker \mathcal{P}_M^{(3)} \implies \langle C | C \rangle = 0 && [\text{T.BO.0.6}] \quad \blacksquare
\end{aligned}\]
D.BO.2.1 [Y,\alpha_{\mathrm{EM}}^{(n)}]
Type: Y_{\mathrm{A}} \in \mathrm{End}(\mathcal{K}_A) \wedge Y_{\mathrm{c}} \in \mathfrak{H}(\mathcal{H}_q) \wedge \alpha_{\mathrm{EM}}^{(n)} \in \mathbb{R}\ (n \ge 2)
Sema: Y_{\mathrm{A}} := \mathcal{P}^{(\mathrm{EM})} \wedge Y_{\mathrm{c}} := \tfrac{1}{2}\sigma_0 \wedge \mathbf{F}_M^{(n)}\big|_{\mathcal{K}^{(\mathrm{EM})}} =: \alpha_{\mathrm{EM}}^{(n)}\,\mathrm{id}_{\mathcal{K}^{(\mathrm{EM})}}

D.BO.2.2 [q_{\mathrm{core}},Q_{\mathrm{EM}}]
Type: q_{\mathrm{core}} : \mathcal{P}_\circ \times \mathcal{Q} \to \{-1,0,+1\} \wedge Q_{\mathrm{EM}} : \mathfrak{U}_\star \to \mathbb{Z}
Sema: \forall c = (e_1, \dots, e_k) \in \mathcal{P}_\circ : \bigl( s(e_1) = t(e_k) = v \implies q_{\mathrm{core}}(c; v) := \tfrac{1}{2}(\sigma_{e_1} - \sigma_{e_k}) \bigr) \wedge Q_{\mathrm{EM}}(U) := \sum_{c \in U} q_{\mathrm{EM}}(c)

D.BO.2.3 [A_\mu,F_{\mu\nu},S_{\mathrm{EM}}]
Type: A_\mu \in \mathcal{T}^0_1(M) \wedge F_{\mu\nu} \in \mathcal{T}^0_2(M) \wedge S_{\mathrm{EM}} : \mathcal{T}^0_1(M) \times \mathcal{M}_g \to \mathbb{R} \wedge T^{(\mathrm{EM})}_{\mu\nu} \in \mathcal{T}^0_2(M)
Sema: F_{\mu\nu} := \nabla_\mu A_\nu - \nabla_\nu A_\mu \wedge S_{\mathrm{EM}}[A, g] := -\tfrac{1}{4}\int_M d^4x\,\sqrt{-g}\, F_{\mu\nu} F^{\mu\nu} \wedge T^{(\mathrm{EM})}_{\mu\nu} := -\frac{2}{\sqrt{-g}}\frac{\delta S_{\mathrm{EM}}}{\delta g^{\mu\nu}}

D.BO.2.4 [M_\Sigma,C_{\mathrm{op}},P_{\mathrm{op}},\mathrm{CPT}]
Type: M_\Sigma : E_{\mathcal{R}}(\Sigma) \xrightarrow{\sim} E_{\mathcal{R}}(\Sigma) \wedge C_{\mathrm{op}}, P_{\mathrm{op}}, \mathrm{CPT} : \mathfrak{C}(\mathcal{R}) \to \mathfrak{C}(\mathcal{R})
Sema: E_{\mathcal{R}}(\Sigma) := \{ e \in E_{\mathcal{R}} : \{s(e), t(e)\} \cap \Sigma \neq \emptyset \} \wedge M_\Sigma(\mathcal{P}(\Sigma)) := \{ M_\Sigma(e) : e \in \mathcal{P}(\Sigma) \} \wedge C_{\mathrm{op}} : (\sigma_e \mapsto -\sigma_e) \wedge P_{\mathrm{op}} : (\alpha_e \mapsto \pi - \alpha_e) \wedge \mathrm{CPT} := C_{\mathrm{op}} \circ P_{\mathrm{op}} \circ \Theta_{\mathfrak{L}}

T.BO.2.1 [Y_{\mathrm{A}},\alpha_{\mathrm{EM}}^{(n)}]
Stmt: \bigl( \mathrm{EM} \in \mathcal{A}(2) \wedge \mathrm{EM} \notin \mathcal{A}(0) \cup \mathcal{A}(1) \bigr) \wedge \bigl( \operatorname{rk}(Y_{\mathrm{A}}) = \mathfrak{T}(Y_{\mathrm{A}}) = 1 \wedge [Y_{\mathrm{A}}, \mathbf{F}_M^{(n)}] = 0 \wedge [Y_{\mathrm{c}}, \tfrac{1}{2}\sigma_i] = 0 \wedge (\operatorname{span}_{\mathbb{R}}\{Y_{\mathrm{A}}\}, [\cdot,\cdot]) \cong \mathfrak{u}(1) \bigr) \wedge \Bigl( \forall n \ge 2 : \alpha_{\mathrm{EM}}^{(n)} = \mathfrak{T}\bigl(Y_{\mathrm{A}}\mathbf{F}_M^{(n)}Y_{\mathrm{A}}\bigr) = \alpha_{\mathrm{EM}}^{(2)} \Bigr)
Proof:
\[\begin{aligned}
\mathcal{A}(0) = \{J^\pm\} \wedge \mathcal{A}(1) = \{J^\pm, G, W, H, D^+\} \wedge \mathcal{A}(2) = \mathcal{A}(1) \cup \{\mathrm{EM}\} &\implies \mathrm{EM} \in \mathcal{A}(2) \setminus (\mathcal{A}(0) \cup \mathcal{A}(1)) && [\text{T.QB.1.5}] \\
\dim \mathcal{K}^{(\mathrm{EM})} = 1 &\implies \operatorname{rk}(Y_{\mathrm{A}}) = \mathfrak{T}(Y_{\mathrm{A}}) = 1 \wedge [Y_{\mathrm{A}}, \mathbf{F}_M^{(n)}] = 0 && [\text{D.BO.2.1}, \text{T.QB.1.5}, \text{T.BO.0.5}] \\
\alpha_{\mathrm{EM}}^{(n)} &= \alpha_{\mathrm{EM}}^{(n)} \mathfrak{T}(Y_{\mathrm{A}}) = \mathfrak{T}(Y_{\mathrm{A}} \mathbf{F}_M^{(n)} Y_{\mathrm{A}}) && [\text{D.BO.2.1}, \text{T.BO.0.5}] \\
\mathcal{K}^{(\mathrm{S})} \perp \mathcal{K}^{(\mathrm{EM})} \wedge \mathcal{K}^{(D^-)} \perp \mathcal{K}^{(\mathrm{EM})} \wedge \mathfrak{T}(T_a) = 0 &\implies Y_{\mathrm{A}} F_{\mathrm{S}} Y_{\mathrm{A}} = Y_{\mathrm{A}} F_{D^-} Y_{\mathrm{A}} = 0 \implies \forall n \ge 2 : \alpha_{\mathrm{EM}}^{(n)} = \alpha_{\mathrm{EM}}^{(2)} && [\text{T.QB.1.5}, \text{T.BO.1.2}] \quad \blacksquare
\end{aligned}\]

T.BO.2.2 [\Gamma_\gamma,\Gamma_g,\mathsf{E}_\to]
Stmt: \Bigl( \forall \gamma \in \mathcal{T}_0 : \Theta(\gamma) = 0 \wedge \Phi_{\mathrm{sp}}(\gamma) = 0 \wedge \mathrm{Hol}(\gamma) = 1 \Bigr) \wedge \bigl( V_2 \cap V_3 = \emptyset \wedge \Gamma_\gamma \cap \Gamma_g = \emptyset \bigr) \wedge \Bigl( \forall \gamma \in \Gamma_\gamma : \mathsf{E}_\to(\gamma) = \delta h(\gamma)\ln 2 \wedge \mathsf{E}_\circ(\gamma) = 0 \Bigr)
Proof:
\[\begin{aligned}
\gamma \in \mathcal{T}_0 &\implies \forall e \in \gamma : \widehat{ds}^{\,2}(e) = 0 \implies \Theta(\gamma) = 0 \wedge \Phi_{\mathrm{sp}}(\gamma) = 0 \wedge \mathrm{Hol}(\gamma) = e^0 = 1 && [\text{D.QB.1.3}] \\
V_2 = \{v : n(v) = 2\} \wedge V_3 = \{v : n(v) = 3\} &\implies V_2 \cap V_3 = \emptyset \implies \Gamma_\gamma \cap \Gamma_g = \emptyset && [\text{D.QB.0.5}, \text{D.QB.1.3}] \\
\gamma \in \Gamma_\gamma \subseteq \mathcal{P}_\to &\implies \mathsf{E}_\to(\gamma) = \delta h(\gamma)\ln 2 \wedge \mathsf{E}_\circ(\gamma) = 0 && [\text{D.QB.1.3}, \text{T.QB.1.2}] \quad \blacksquare
\end{aligned}\]

T.BO.2.3 [q_{\mathrm{EM}},q_{\mathrm{core}},Q_{\mathrm{EM}}]
Stmt: \Bigl( \forall c \in \mathcal{P}_{\mathcal{R}} : q_{\mathrm{EM}}(c) \in \{-1, 0, +1\} \subset \mathbb{Z} \wedge q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) = \{-1, 0, +1\} \Bigr) \wedge \Bigl( \forall c = (e_1, \dots, e_k) \in \mathcal{P}_{\mathcal{R}} : \bigl( \forall j < k : \tau_V(t(e_j)) = (1,1) \bigr) \implies \sum_{j=1}^{k-1} f_{t(e_j)} = -q_{\mathrm{EM}}(c) \wedge \sum_{j=1}^{k-1} \aleph_{t(e_j)} = |\{ j < k : \sigma_{e_{j+1}} \neq \sigma_{e_j} \}| \Bigr) \wedge \Bigl( \forall c \in \mathcal{P}_\circ : q_{\mathrm{core}}(\omega c; v) = -q_{\mathrm{core}}(c; v) \Bigr) \wedge \Bigl( \forall U \in \mathfrak{U}_\star : Q_{\mathrm{EM}}(U) = 0 \Bigr)
Proof:
\[\begin{aligned}
\sigma_s, \sigma_t \in \{+1, -1\} &\implies \sigma_s - \sigma_t \in \{-2, 0, +2\} \implies q_{\mathrm{EM}}(c) = \tfrac{1}{2}(\sigma_s - \sigma_t) \in \{-1, 0, +1\} && [\text{T.QB.0.13}, \text{D.QB.1.4}] \\
\sum_{j=1}^{k-1} f_{t(e_j)} &= \tfrac{1}{2}\sum_{j=1}^{k-1}(\sigma_{e_{j+1}} - \sigma_{e_j}) = \tfrac{1}{2}(\sigma_{e_k} - \sigma_{e_1}) = -q_{\mathrm{EM}}(c) && [\text{D.QB.1.4}] \\
q_{\mathrm{core}}(\omega c; v) &= \tfrac{1}{2}(\sigma_{e_k} - \sigma_{e_1}) = -q_{\mathrm{core}}(c; v) && [\text{D.QB.1.8}, \text{D.BO.2.2}] \\
U \in \mathfrak{U}_\star &\implies \partial U = 0 \wedge U \in \mathcal{B}_J \implies Q_{\mathrm{EM}}(U) = \tfrac{1}{2}\sum_{s} \sigma - \tfrac{1}{2}\sum_{t} \sigma = 0 && [\text{D.QB.1.6}, \text{D.BO.2.2}] \quad \blacksquare
\end{aligned}\]

T.BO.2.4 [F_{\mu\nu},T^{(\mathrm{EM})}_{\mu\nu}]
Stmt: \bigl( \aleph(\sigma, C) = 0 \iff \forall v \in C : \sigma_{\leftarrow}(v) = \sigma_{\rightarrow}(v) \bigr) \wedge \Bigl( \forall \chi \in C^\infty(M) : A_\mu' := A_\mu + \nabla_\mu\chi \implies F'_{\mu\nu} = F_{\mu\nu} \Bigr) \wedge \Bigl( T^{(\mathrm{EM})}_{\mu\nu} = F_{\mu\rho} F_\nu{}^\rho - \tfrac{1}{4} g_{\mu\nu} F_{\alpha\beta} F^{\alpha\beta} \wedge \bigl( D = 4 \implies g^{\mu\nu} T^{(\mathrm{EM})}_{\mu\nu} = 0 \bigr) \Bigr)
Proof:
\[\begin{aligned}
\aleph(\sigma, C) = \sum_v |f_v| = 0 &\iff \forall v : f_v = 0 \iff \forall v : \sigma_{\leftarrow}(v) = \sigma_{\rightarrow}(v) && [\text{D.QB.1.4}] \\
F'_{\mu\nu} &= F_{\mu\nu} + \nabla_\mu\nabla_\nu\chi - \nabla_\nu\nabla_\mu\chi = F_{\mu\nu} && [\text{D.BO.2.3}, \text{DG}] \\
\delta S_{\mathrm{EM}} = -\tfrac{1}{4}\int d^4x\,\sqrt{-g}\,(2 F_{\mu\rho} F_\nu{}^\rho - \tfrac{1}{2} g_{\mu\nu} F^2)\,\delta g^{\mu\nu} &\implies T^{(\mathrm{EM})}_{\mu\nu} = F_{\mu\rho} F_\nu{}^\rho - \tfrac{1}{4} g_{\mu\nu} F^2 && [\text{D.BO.2.3}, \text{AN}] \\
D = 4 &\implies g^{\mu\nu} T^{(\mathrm{EM})}_{\mu\nu} = F^2 - \tfrac{4}{4} F^2 = 0 && [\text{LA}] \quad \blacksquare
\end{aligned}\]

T.BO.2.5 [\alpha_e,\mathcal{P},\mathrm{CPT}]
Stmt: \Bigl( \forall e \in E_{\mathcal{R}} : \alpha_e = \frac{1}{i}\frac{\partial}{\partial \widehat{ds}^{\,2}(e)}\ln(\sigma_e^{-1} G(e)) \in \Phi_0 \wedge [\alpha_e] = 0 \Bigr) \wedge \Bigl( M_\Sigma(\mathcal{P}(\Sigma)) = \mathcal{P}(\Sigma) \wedge M_\Sigma(\mathcal{P}(\Sigma)) = E_{\mathcal{R}}(\Sigma) \setminus \mathcal{P}(\Sigma) \iff E_{\mathcal{R}}(\Sigma) = \emptyset \Bigr) \wedge \bigl( |\{ \mathcal{P}(\Sigma) \}| = 2^{|E_{\mathcal{R}}(\Sigma)|} \bigr) \wedge \Bigl( C_{\mathrm{op}}^2 = P_{\mathrm{op}}^2 = \Theta_{\mathfrak{L}}^2 = \mathrm{id} \wedge \forall C \in \mathfrak{C}(\mathcal{R}) : w(\mathrm{CPT}\, C) = (-1)^{|E_C|} e^{i\pi\Theta(C)} w(C) \wedge |w(\mathrm{CPT}\, C)|^2 = |w(C)|^2 \wedge \bigl[ (\forall e \in E_C : \widehat{ds}^{\,2}(e) \in \mathbb{Z}) \wedge (|E_C| + \Theta(C) \in 2\mathbb{Z}) \implies w(\mathrm{CPT}\, C) = w(C)^* \bigr] \Bigr)
Proof:
\[\begin{aligned}
\sigma_e^{-1} G(e) = \exp(i\alpha_e \widehat{ds}^{\,2}(e)) &\implies \frac{1}{i}\frac{\partial}{\partial \widehat{ds}^{\,2}(e)}\ln(\sigma_e^{-1} G(e)) = \alpha_e \in \Phi_0 \wedge [\alpha_e] = 0 && [\text{D.QB.0.4}, \text{D.QB.1.4}, \text{T.BO.0.11}] \\
\mathcal{P}(\Sigma) = E_{\mathcal{R}}(\Sigma) \setminus \mathcal{P}(\Sigma) &\iff E_{\mathcal{R}}(\Sigma) = \emptyset \wedge |2^{E_{\mathcal{R}}(\Sigma)}| = 2^{|E_{\mathcal{R}}(\Sigma)|} && [\text{D.BO.0.5}, \text{D.BO.2.4}, \text{CM}] \\
w(\Theta_{\mathfrak{L}} C) = w(C)^* &\implies w(P_{\mathrm{op}} \Theta_{\mathfrak{L}} C) = \mathcal{J}(C)\Bigl(\prod_{e \in E_C} \sigma_e e^{i(\pi + \alpha_e)\widehat{ds}^{\,2}(e)}\Bigr)(-1)^{\aleph} = e^{i\pi\Theta(C)} w(C) && [\text{D.BO.2.4}, \text{T.BO.0.6}] \\
C_{\mathrm{op}}(\sigma_e) = -\sigma_e \wedge \aleph(C_{\mathrm{op}} C) = \aleph(C) &\implies w(\mathrm{CPT}\, C) = (-1)^{|E_C|} e^{i\pi\Theta(C)} w(C) \implies |w(\mathrm{CPT}\, C)|^2 = |w(C)|^2 && [\text{D.BO.2.4}, \text{D.QB.1.4}] \\
\widehat{ds}^{\,2}(e) \in \mathbb{Z} \wedge |E_C| + \Theta(C) \in 2\mathbb{Z} &\implies w(C) \in \mathbb{R} \wedge (-1)^{|E_C|} e^{i\pi\Theta(C)} = 1 \implies w(\mathrm{CPT}\, C) = w(C) = w(C)^* && [\text{T.BT.2.3}] \quad \blacksquare
\end{aligned}\]
D.BO.3.1 [\mathfrak{g}_{\mathrm{EW}},H]
Type: \mathfrak{g}_{\mathrm{EW}} \subset \mathrm{End}(\mathcal{K}_A) \wedge H \in \mathcal{E}_{++} \wedge \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(X) \subseteq \mathfrak{g}_{\mathrm{EW}}
Sema: \mathfrak{g}_{\mathrm{EW}} := \operatorname{span}_{\mathbb{R}}\{ W_1, W_2, W_3, Y_{\mathrm{A}} \} \wedge H := h\,\Sigma \wedge \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(X) := \{ L \in \mathfrak{g}_{\mathrm{EW}} : [X, L] = 0 \}

D.BO.3.2 [\mathsf{v},\mathcal{G},M^2]
Type: \mathcal{H}_{\mathsf{v}} : \mathbf{Set} \wedge \mathsf{v} \in \mathcal{H}_{\mathsf{v}} \wedge \mathcal{G}_A \in \mathfrak{H}(\mathcal{H}_{\mathsf{v}}) \wedge M^2 \in M_4(\mathbb{R}) \wedge \mu_\star, \theta_W, e \in \mathbb{R}_{>0} \wedge Q \in \mathfrak{H}(\mathcal{H}_{\mathsf{v}})
Sema: \mathcal{H}_{\mathsf{v}} := \mathcal{H}_q \cong \mathbb{C}^2 \wedge \|\mathsf{v}\| = 1 \wedge \mathcal{G} := (g\,\tfrac{1}{2}\sigma_1, g\,\tfrac{1}{2}\sigma_2, g\,\tfrac{1}{2}\sigma_3, g'\,Y_{\mathrm{c}}) \wedge \forall a \in \{1,\dots,8\} : T_a \mathsf{v} := 0 \wedge \mu_\star^2 := c_W \varkappa^2 \beta^2 h_0^2 \wedge M^2_{AB} := \mu_\star^2 \operatorname{Re}\langle \mathcal{G}_A \mathsf{v} | \mathcal{G}_B \mathsf{v} \rangle \wedge Q := W_3|_{\mathcal{H}_{\mathsf{v}}} + Y_{\mathrm{c}} \wedge s_g := \sqrt{g^2 + g'^2} \wedge \cos\theta_W := \frac{g}{s_g} \wedge \sin\theta_W := \frac{g'}{s_g} \wedge e := \frac{g g'}{s_g}

T.BO.3.1 [\mathrm{Ad}_{\mathbb{S}},H]
Stmt: \Bigl( \forall i,j \in \{1,2,3\} : [K_j, [\Sigma, J_i]] = 4\varepsilon_{ijk} W_k \wedge [J_j, [\Sigma, K_i]] = -4\varepsilon_{ijk} W_k \wedge [J_j, K_i] \notin \operatorname{span}_{\mathbb{R}}\{W_k\} \Bigr) \wedge \Bigl( \Sigma^2 = 3 E_0 - 2\Sigma \wedge \bigl\{ \lambda \in \{\pm 1\}^5 : \mathrm{Inv}(\text{T.QB.0.4–0.7}, \Sigma^2 = 3E_0 - 2\Sigma) \bigr\} = \{ (1,1,1,1,1), (-1,-1,1,1,1) \} \cong \mathbb{Z}_2 \Bigr) \wedge \Bigl( \mathfrak{g}_{\mathrm{EW}} \cong \mathfrak{su}(2) \oplus \mathfrak{u}(1) \wedge \dim_{\mathbb{R}} \mathfrak{g}_{\mathrm{EW}} = 4 \wedge \forall h_0 \in \mathbb{R} : \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(h_0 \Sigma) = \mathfrak{g}_{\mathrm{EW}} \Bigr)
Proof:
\[\begin{aligned}
[K_j, [\Sigma, J_i]] &= 4i [K_j, K_i] = -4\varepsilon_{jik} W_k = 4\varepsilon_{ijk} W_k \wedge [J_j, [\Sigma, K_i]] = -4i [J_j, J_i] = -4\varepsilon_{ijk} W_k && [\text{T.QB.0.6}, \text{T.QB.0.7}] \\
(\lambda_\Sigma \Sigma)^2 = 3 E_0 - 2\lambda_\Sigma \Sigma &\implies \lambda_\Sigma = 1 \wedge \lambda_J = \lambda_K \wedge \lambda_E = 1 \wedge \lambda_W = 1 \implies \lambda \in \{(1,1,1,1,1), (-1,-1,1,1,1)\} && [\text{T.QB.0.4–0.7}, \text{LA}] \\
[W_i, Y_{\mathrm{A}}] = 0 \wedge \operatorname{span}\{W_i\} \cap \operatorname{span}\{Y_{\mathrm{A}}\} = \{0\} &\implies \mathfrak{g}_{\mathrm{EW}} \cong \mathfrak{su}(2) \oplus \mathfrak{u}(1) \wedge \dim \mathfrak{g}_{\mathrm{EW}} = 4 && [\text{T.QB.0.5}, \text{T.BO.2.1}, \text{D.BO.3.1}] \\
[\Sigma, W_i] = 0 \wedge [\Sigma, Y_{\mathrm{A}}] = 0 &\implies \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(h_0 \Sigma) = \mathfrak{g}_{\mathrm{EW}} && [\text{T.QB.0.6}, \text{T.BO.2.1}, \text{D.BO.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.3.2 [\mathsf{v},M^2]
Stmt: \Bigl( \mathcal{G}_A^{(0)} \in \{\tfrac{1}{2}\sigma_1, \tfrac{1}{2}\sigma_2, \tfrac{1}{2}\sigma_3, Y_{\mathrm{c}}\} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} \Bigr) \wedge \Bigl( M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \ker M^2 = \Bigl\{ c \in \mathbb{R}^4 : \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr\} \wedge (h_0 = 0 \implies M^2 = 0) \Bigr) \wedge \Bigl( \exists U \in \mathrm{SU}(2) : \sigma_3 (U\mathsf{v}) = -(U\mathsf{v}) \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_j) = \tfrac{1}{2}\delta_{ij} \wedge \mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_0) = 0 &\wedge \mathfrak{T}((\tfrac{1}{2}\sigma_0)^2) = \tfrac{1}{2} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} && [\text{D.BO.2.1}, \text{D.BO.3.2}, \text{LA}] \\
c^{\mathrm{T}} M^2 c = \mu_\star^2 \Bigl\| \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} \Bigr\|^2 \ge 0 &\implies M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \Bigl( c \in \ker M^2 \iff \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr) && [\text{D.BO.3.2}, \text{LA}] \\
\mathsf{v} \in \mathbb{C}^2 \wedge \|\mathsf{v}\| = 1 &\implies \exists U \in \mathrm{SU}(2) : U\mathsf{v} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} \implies \sigma_3(U\mathsf{v}) = -(U\mathsf{v}) && [\text{D.BO.3.2}, \text{GT}] \quad \blacksquare
\end{aligned}\]

T.BO.3.3 [m_W,m_Z,\theta_W,m_A,m_g]
Stmt: \Bigl( \sigma_3 \mathsf{v} = -\mathsf{v} \wedge \mu_\star^2 > 0 \Bigr) \implies M^2 = \frac{\mu_\star^2}{4}\begin{pmatrix} g^2 & 0 & 0 & 0 \\ 0 & g^2 & 0 & 0 \\ 0 & 0 & g^2 & -g g' \\ 0 & 0 & -g g' & g'^2 \end{pmatrix} \wedge m_{W^+}^2 = m_{W^-}^2 = m_W^2 = \frac{\mu_\star^2 g^2}{4} > 0 \wedge m_Z^2 = \frac{\mu_\star^2 (g^2 + g'^2)}{4} > 0 \wedge M^2 A = 0 \wedge M^2 Z = m_Z^2 Z \wedge m_A^2 = 0 \wedge \Bigl( \forall a \in \{1,\dots,8\}, \forall B : M^2_{aB} = M^2_{ab} = 0 \wedge m_g^2 = 0 \Bigr)
Proof:
\[\begin{aligned}
\mathsf{v} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} &\implies \mathcal{G}_1 \mathsf{v} = \tfrac{g}{2}\begin{pmatrix} 1 \\ 0 \end{pmatrix} \wedge \mathcal{G}_2 \mathsf{v} = \tfrac{-ig}{2}\begin{pmatrix} 1 \\ 0 \end{pmatrix} \wedge \mathcal{G}_3 \mathsf{v} = -\tfrac{g}{2}\mathsf{v} \wedge \mathcal{G}_4 \mathsf{v} = +\tfrac{g'}{2}\mathsf{v} && [\text{D.BO.3.2}, \text{LA}] \\
M^2_{AB} = \mu_\star^2 \operatorname{Re}\langle \mathcal{G}_A \mathsf{v} | \mathcal{G}_B \mathsf{v} \rangle &\implies M^2 = \frac{\mu_\star^2}{4}\operatorname{diag}\Bigl(g^2, g^2, \begin{pmatrix} g^2 & -gg' \\ -gg' & g'^2 \end{pmatrix}\Bigr) && [\text{D.BO.3.2}, \text{LA}] \\
M^2|_{W^\pm} = \frac{\mu_\star^2 g^2}{4} I_2 &\implies m_{W^+}^2 = m_{W^-}^2 = m_W^2 = \frac{\mu_\star^2 g^2}{4} && [\text{D.QB.1.7}, \text{LA}] \\
\det M^2_{\mathrm{neut}} = 0 \wedge \mathfrak{T}(M^2_{\mathrm{neut}}) = \frac{\mu_\star^2(g^2 + g'^2)}{4} &\implies M^2 A = 0 \wedge M^2 Z = m_Z^2 Z \wedge m_A^2 = 0 && [\text{D.QB.1.7}, \text{D.BO.3.2}, \text{LA}] \\
\forall a : T_a \mathsf{v} = 0 &\implies M^2_{aB} = \mu_\star^2 \operatorname{Re}\langle 0 | \mathcal{G}_B \mathsf{v} \rangle = 0 \wedge M^2_{ab} = 0 \implies m_g^2 = 0 && [\text{D.BO.3.2}] \quad \blacksquare
\end{aligned}\]

T.BO.3.4 [\rho,e,Q,N_{\mathrm{pol}},m_H]
Stmt: \Bigl( \rho := \frac{m_W^2}{m_Z^2 \cos^2\theta_W} = 1 \wedge m_W = m_Z \cos\theta_W \Bigr) \wedge \Bigl( \forall j \in \tfrac{1}{2}\mathbb{N}_+ : \frac{\|W_1 |j,-j\rangle\|^2}{\|W_3 |j,-j\rangle\|^2} = \frac{1}{2j} = 1 \iff j = \tfrac{1}{2} \Bigr) \wedge \Bigl( e = g\sin\theta_W = g'\cos\theta_W \wedge \frac{1}{e^2} = \frac{1}{g^2} + \frac{1}{g'^2} \Bigr) \wedge \Bigl( Q = \operatorname{diag}(1,0) \wedge Q\mathsf{v} = 0 \wedge \operatorname{spec}(Q) \cup \operatorname{spec}(-Q) = \{-1,0,+1\} = q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) \Bigr) \wedge \Bigl( k^\mu \neq 0 \wedge k^\mu k_\mu = 0 \implies N_{\mathrm{pol}} := \dim(k^\perp / \operatorname{span}\{k\}) = 2 \Bigr) \wedge \Bigl( \frac{\delta S_{\mathrm{eff}}}{\delta h}\Big|_{h_0} = 0 \wedge \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{h_0} > 0 \implies m_H^2 := \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{h_0} > 0 \Bigr)
Proof:
\[\begin{aligned}
\frac{m_W^2}{m_Z^2} &= \frac{g^2}{g^2 + g'^2} = \cos^2\theta_W \implies \rho = 1 \wedge m_W = m_Z \cos\theta_W && [\text{D.BO.3.2}, \text{T.BO.3.3}] \\
\|W_1 |j,-j\rangle\|^2 = \tfrac{j}{2} \wedge \|W_3 |j,-j\rangle\|^2 = j^2 &\implies \frac{\|W_1 |j,-j\rangle\|^2}{\|W_3 |j,-j\rangle\|^2} = \frac{1}{2j} = 1 \iff j = \tfrac{1}{2} && [\text{GT}] \\
g\sin\theta_W W_3 + g'\cos\theta_W Y_{\mathrm{c}} = \frac{gg'}{s_g}(W_3 + Y_{\mathrm{c}}) = e\,Q &\implies e = g\sin\theta_W = g'\cos\theta_W \wedge \frac{1}{e^2} = \frac{1}{g^2} + \frac{1}{g'^2} && [\text{D.BO.3.2}] \\
Q = \tfrac{1}{2}(\sigma_3 + \sigma_0) = \operatorname{diag}(1,0) &\implies Q\mathsf{v} = 0 \wedge \operatorname{spec}(Q) \cup \operatorname{spec}(-Q) = \{-1,0,+1\} = q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) && [\text{D.BO.3.2}, \text{T.BO.2.3}] \\
\dim M = 4 \wedge k^\mu k_\mu = 0 \wedge k \neq 0 &\implies \dim k^\perp = 3 \wedge k \in k^\perp \implies \dim(k^\perp / \operatorname{span}\{k\}) = 3 - 1 = 2 && [\text{T.BO.0.7}, \text{T.BO.2.4}, \text{LA}] \\
\frac{\delta S_{\mathrm{eff}}}{\delta h}\Big|_{h_0} = 0 \wedge \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{h_0} > 0 &\implies m_H^2 := \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{h_0} > 0 && [\text{D.BO.0.3}, \text{T.BO.0.5}, \text{AN}] \quad \blacksquare
\end{aligned}\]
D.BO.4.1 [f_{\mathrm{adm}},\langle\rho_{D^-}\rangle_\Gamma]
Type: f_{\mathrm{adm}} : \tau \times [0,1] \to [0,1] \wedge \langle \rho_{D^-} \rangle_\Gamma : [0,1] \to \mathbb{R}_{\ge 0}
Sema: f_{\mathrm{adm}}(n, p) := \sum_{k=0}^{\min(3,n)} \binom{n}{k} p^k (1 - p)^{n - k} \wedge \langle \rho_{D^-} \rangle_\Gamma(p) := \sum_{v \in V_\Gamma} O(n_v)\bigl(1 - f_{\mathrm{adm}}(n_v, p)\bigr)

D.BO.4.2 [\mathbf{F}_\oplus,M_\oplus]
Type: \mathbf{F}_\oplus, M_\oplus \in \mathrm{End}(\mathcal{K}_A)
Sema: \mathbf{F}_\oplus := \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge M_\oplus := \bigoplus_{n=0}^{3} \mathcal{P}_M^{(n)}

T.BO.4.1 [F_{D^-},\iota_n]
Stmt: \Bigl( \forall n \ge 4 : O(n) = 2^{n+1} - 16 > 0 \wedge O(4) = 16 = C_{\mathfrak{q}} \Bigr) \wedge \Bigl( \forall d \ge 2 : O(2d) = 2^{2d+1} - 16 \wedge \bigl(O(4), O(6), O(8), O(10), O(12)\bigr) = (16, 112, 496, 2032, 8176) \Bigr) \wedge \Bigl( \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \Bigr) \wedge \Bigl( \forall n \ge 4, \forall A \in \mathfrak{I}_{\mathbf{F}}, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}(\mathfrak{su}(n), \mathcal{K}^{(A)}) : \varphi = 0 \Bigr)
Proof:
\[\begin{aligned}
n \ge 4 \implies D_\tau(n) = 2^{n+1} \ge 32 > 16 &\implies O(n) = 2^{n+1} - 16 > 0 \wedge O(2d)_{d=2..6} = (16, 112, 496, 2032, 8176) && [\text{T.BT.3.2}, \text{T.QB.0.15}] \\
\forall n \le 3 : D^- \notin \mathcal{A}(n) \wedge \mathcal{K}^{(D^-)} \perp \mathcal{K}_n &\implies \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
n \ge 4 \implies \mathfrak{su}(n)\ \mathrm{simple} \wedge \dim\mathfrak{su}(n) = n^2 - 1 \ge 15 &\wedge \max_{A \in \mathfrak{I}_{\mathbf{F}}} \dim\mathcal{K}^{(A)} = 8 < 15 \implies \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}(\mathfrak{su}(n), \mathcal{K}^{(A)}) : \varphi = 0 && [\text{T.QB.1.4}, \text{T.BO.1.1}, \text{GT}] \quad \blacksquare
\end{aligned}\]

T.BO.4.2 [T^{(D^-)},w_{D^-},\langle\rho_{D^-}\rangle]
Stmt: \Bigl( T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge p_{D^-} = 0 \wedge w_{D^-} = 0 \wedge (\rho_{D^-} = 0 \iff \neg\exists v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \ge 4) \Bigr) \wedge \Bigl( \bigl( \forall e \in E_\Gamma : \mathbb{P}(e \in E_{\mathcal{R}}) = p \ \text{i.i.d.} \bigr) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] \wedge \langle \rho_{D^-} \rangle_\Gamma(0) = 0 \wedge \langle \rho_{D^-} \rangle_\Gamma(1) = \sum_{v \in V_\Gamma} O(n_v) \wedge \langle \rho_{D^-} \rangle_{P_m}(p) = 16 m p^4\ (m \ge 3) \wedge \bigl(\langle \rho_{D^-} \rangle_{\mathrm{Plat}}(1) = (448, 896, 2976, 2240, 24384)\bigr) \wedge \bigl(\langle \rho_{D^-} \rangle_{\mathrm{Plat}}(\tfrac{1}{2}) = (154, 308, \tfrac{15159}{8}, 770, 20193)\bigr) \wedge w_{\mathrm{eff}}(p) = 0 \Bigr)
Proof:
\[\begin{aligned}
\forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 &\implies T^{\to(D^-)}_{\mu\nu} = 0 \wedge p_{D^-} = 0 \implies T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge w_{D^-} = 0 && [\text{T.BO.0.8}, \text{T.BO.4.1}] \\
k_v \sim \mathrm{Bin}(n_v, p) &\implies \mathbb{P}(k_v \ge 4) = 1 - f_{\mathrm{adm}}(n_v, p) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] && [\text{D.BO.4.1}, \text{PR}] \\
n_v = 2d \wedge (V, d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\} &\implies \langle \rho_{D^-} \rangle_{\mathrm{Plat}}(1) = (448, 896, 2976, 2240, 24384) \wedge \langle \rho_{D^-} \rangle_{\mathrm{Plat}}(\tfrac{1}{2}) = (154, 308, \tfrac{15159}{8}, 770, 20193) && [\text{T.BO.4.1}, \text{D.BO.4.1}] \\
p_{\mathrm{eff}}(p) &= \sum_C \mu_p(C)\, p_{D^-}(C) = 0 \implies w_{\mathrm{eff}}(p) = 0 && [\text{PR}] \quad \blacksquare
\end{aligned}\]

T.BO.4.3 [S_0,S_{\mathfrak{L}},S_{\mathrm{acc}}]
Stmt: \bigl( w_{D^+} = -1 \neq 0 = w_{D^-} \implies D^+ \neq D^- \bigr) \wedge \Bigl( \bigl\{ (S_0(\rho), S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} \Bigr) \wedge \Bigl( \forall S \subseteq \Gamma : n_{\mathcal{R}}(S) = 0 \implies S_{\mathfrak{L}}(S) = 0 \wedge \Delta S_0(S) = 0 \wedge \rho_{D^-}(S) = 0 \Bigr) \wedge \Bigl( \forall v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \le 3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 \Bigr) \wedge \Bigl( S_{\mathrm{acc}}(\mathcal{B}) \le \frac{A(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A(\partial\mathcal{B})}{4 G_N} \Bigr)
Proof:
\[\begin{aligned}
w_{D^+} = -1 \wedge w_{D^-} = 0 &\implies D^+ \neq D^- && [\text{T.BO.0.9}, \text{T.BO.4.2}] \\
\mathcal{E}_{++} = \mathbf{1}_{E_0} \oplus \mathbf{5}_{\hat{E}} \oplus \mathbf{1}_\Sigma \wedge m_H^2 > 0 &\implies \bigl\{ (S_0, S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} && [\text{T.QB.0.9}, \text{T.QB.2.1}, \text{T.BO.3.4}] \\
n_{\mathcal{R}}(S) = 0 &\implies S_{\mathfrak{L}}(S) = 0 \wedge \rho_{pq} = \rho_\circ \wedge \rho_{D^-}(S) = 0 && [\text{T.QB.2.1}, \text{T.BO.0.11}, \text{T.BO.4.2}] \\
n_{E_{\mathcal{R}}}(v) \le 3 &\implies |\Phi^{n(v)}| \le 2^3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 && [\text{T.QB.0.13}, \text{T.QB.0.15}] \\
\mathrm{dom}_\tau\ \text{local} \wedge \mathcal{P}_M^{(n \le 3)} F_{D^-} \mathcal{P}_M^{(n \le 3)} = 0 &\implies S_{\mathrm{acc}}(\mathcal{B}) \le S_{\partial\mathcal{B}} = \frac{A(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A(\partial\mathcal{B})}{4 G_N} && [\text{D.QB.1.2}, \text{T.BO.0.11}, \text{T.BO.4.1}] \quad \blacksquare
\end{aligned}\]

T.BO.4.4 [\mathfrak{S},\mathfrak{h}]
Stmt: \bigl( \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset \bigr) \wedge \Bigl( \forall \lambda \in \mathbb{R}_{>0} : \bigl( \mathfrak{h} \mapsto \lambda \mathfrak{h} \implies Q \mapsto \lambda^{k_Q} Q \wedge \forall q \in \{ C_{\mathfrak{q}}, n_{\max}, N_{\mathrm{c}}, N_{\mathrm{g}}, N_{\mathrm{pol}}, \rho, w_{D^+}, w_{D^-} \} : q \mapsto q \bigr) \Bigr) \wedge \Bigl( \Bigl[ (N_{\mathrm{c}} \neq 3) \vee (N_{\mathrm{g}} \neq 8) \vee (\exists q \notin \{-1,0,+1\}) \vee (m_A \neq 0) \vee (N_{\mathrm{pol}} \neq 2) \vee (\rho \neq 1) \vee (e \neq g\sin\theta_W) \vee (w_{D^+} \neq -1) \vee (w_{D^-} \neq 0) \vee \Bigl(S_{\partial\mathcal{B}} \neq \frac{A}{\mathfrak{h}^2}\ln 2\Bigr) \vee (\nabla^\mu T_{\mu\nu} \neq 0) \vee \Bigl(S_{\mathrm{acc}}(\mathcal{B}) > \frac{A}{\mathfrak{h}^2}\ln 2\Bigr) \Bigr] \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
(n_{\mathcal{R}} = 0 \wedge \forall (p,q) : \rho_{pq} = \rho_\circ) &\implies \rho_\circ \in \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \implies \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset && [\text{D.BO.4.2}, \text{T.QB.2.1}, \text{T.BO.0.6}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \wedge [q] = 0 &\implies (\mathfrak{h} \mapsto \lambda\mathfrak{h} \implies Q \mapsto \lambda^{k_Q} Q \wedge q \mapsto q) && [\text{T.BO.0.11}] \\
\bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} &\implies (N_{\mathrm{c}}=3 \wedge N_{\mathrm{g}}=8 \wedge q \in \{-1,0,+1\} \wedge m_A=0 \wedge N_{\mathrm{pol}}=2 \wedge \rho=1 \wedge e=g\sin\theta_W \wedge w_{D^+}=-1 \wedge w_{D^-}=0 \wedge S_{\partial\mathcal{B}}=\tfrac{A}{\mathfrak{h}^2}\ln 2 \wedge \nabla^\mu T_{\mu\nu}=0 \wedge S_{\mathrm{acc}} \le \tfrac{A}{\mathfrak{h}^2}\ln 2) && [\text{T.BO.0.9–4.3}] \\
&\implies \text{contrapositive} && [\text{T.QB.1.7}] \quad \blacksquare
\end{aligned}\]


D.BO.0.6 [\mathfrak{H}_M,\Theta_{\mathcal{P}}^\circ,\mathcal{W}_\circ]
Type: \mathfrak{H}_M : \mathbf{Prop} \wedge \Theta_{\mathcal{P}}^\circ : \mathcal{P}(\mathcal{Q}) \to \mathbb{R} \wedge \mathrm{Hol}^\circ : \mathcal{P}(\mathcal{Q}) \to \mathrm{U}(1) \wedge \mathcal{W}_\circ \subseteq \mathcal{P}_\circ
Sema: \mathfrak{H}_M := \Bigl( U_\star \in \mathfrak{U}_\star \wedge \bigl( \forall U \in \mathcal{U}_M : \lim_{\mathfrak{h} \to 0} |E_{\mathcal{R}}(U)| = \infty \bigr) \wedge \Bigl( \sup_{(U, U') \in \mathcal{E}(\mathcal{U}_M)} \| (a_{00}, q_{ij}, w_i)(U) - (a_{00}, q_{ij}, w_i)(U') \| < \infty \Bigr) \wedge \varkappa \|q\|_{\mathrm{op}} < 1 \Bigr) \wedge \Theta_{\mathcal{P}}^\circ(\Sigma) := \sum_{e \in \mathcal{P}(E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma)} \widehat{ds}^{\,2}(e) \wedge \mathrm{Hol}^\circ(\Sigma) := e^{i\pi \Theta_{\mathcal{P}}^\circ(\Sigma)} \wedge \mathcal{W}_\circ := \bigl\{ c \in \mathcal{P}_\circ : \exists v \in V(c) : \partial_c^{\leftarrow}(v) + \partial_c^{\rightarrow}(v) \ge 3 \bigr\}

T.BO.0.7 [M,\int g]
Stmt: \mathfrak{H}_M \implies \Bigl[ \dim M = 4 \wedge g_{\mu\nu} \in C^\infty(M) \wedge \Bigl( L := \mathfrak{h}\, n_{\mathcal{R}}(\gamma) \implies \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) \Bigr) \wedge \bigl( \widehat{ds}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\Delta x_e^\mu \Delta x_e^\nu = 0 \bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathfrak{H}_M \wedge \chi([v]) := (\tau_n, h_1, h_2, h_3) \in \mathbb{R}^4 &\implies \dim M = 4 \wedge g_{\mu\nu} \in C^\infty(M) \wedge \operatorname{sig}(g_{\mu\nu}) = (-,+,+,+) && [\text{D.QB.1.2}, \text{D.BO.0.6}, \text{T.BO.0.1}, \text{DG}] \\
\Delta x_e^\mu = \mathfrak{h}\,\dot{x}^\mu(\lambda_e) + O(\mathfrak{h}^2) &\implies \sum_{e \in \gamma} ds^2(e) = \mathfrak{h} \sum_{e \in \gamma} \mathfrak{h}\, g_{\mu\nu}(x_e)\dot{x}_e^\mu\dot{x}_e^\nu + O(\mathfrak{h}^2 L) && [\text{D.QB.1.3}, \text{AN}] \\
&\implies \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) && [\text{AN}] \\
\widehat{ds}^{\,2}(e) = \frac{ds^2(e)}{\mathfrak{h}^2} &\implies \bigl( \widehat{ds}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\Delta x_e^\mu \Delta x_e^\nu = 0 \bigr) && [\text{D.QB.1.3}] \quad \blacksquare
\end{aligned}\]

T.BO.0.8 [S_{\mathrm{g}},G_{\mu\nu}]
Stmt: \mathfrak{H}_M \implies \Bigl[ S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda) \wedge \Bigl( \mathcal{G} := R^2 - 4 R_{\mu\nu}R^{\mu\nu} + R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma} \implies \delta \int_M d^4x\,\sqrt{-g}\,\mathcal{G} = 0 \Bigr) \wedge T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} \wedge T^\circ_{\mu\nu} = (\rho + p) u_\mu u_\nu + p\,g_{\mu\nu} \wedge T^\to_{\mu\nu} = \sum_a \bigl( F^{(a)}_{\mu\rho} F^{(a)\,\rho}{}_\nu - \tfrac{1}{4} g_{\mu\nu} F^{(a)}_{\alpha\beta} F^{(a)\alpha\beta} \bigr) \wedge \Bigl( \frac{\delta S_{\mathrm{eff}}}{\delta g^{\mu\nu}} = 0 \iff G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\operatorname{ord}(\mathrm{dom}_\tau) \le 2 \wedge \dim M = 4 \wedge F_{D^+} = \Lambda\,\mathbb{I} &\implies \delta \int_M d^4x\,\sqrt{-g}\,\mathcal{G} = 0 \wedge S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda) && [\text{D.QB.1.2}, \text{D.QB.1.5}, \text{T.BO.0.7}, \text{DG}] \\
\Delta S = \mathsf{E}_\circ + \mathsf{E}_\to \wedge S_a = -\tfrac{1}{4}\int d^4x\,\sqrt{-g}\, F^{(a)}_{\mu\nu} F^{(a)\mu\nu} &\implies T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} && [\text{D.QB.1.3}, \text{D.BO.0.3}, \text{AN}] \\
\delta S_{\mathrm{g}} = \frac{1}{2\kappa^2} \int d^4x\,\sqrt{-g}\,(G_{\mu\nu} + \Lambda g_{\mu\nu})\,\delta g^{\mu\nu} &\wedge \delta S_{\mathbf{F}} = -\tfrac{1}{2}\int d^4x\,\sqrt{-g}\, T_{\mu\nu}\,\delta g^{\mu\nu} && [\text{D.BO.0.3}, \text{DG}, \text{AN}] \\
\delta(S_{\mathrm{g}} + S_{\mathbf{F}}) = 0 &\iff G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} && [\text{D.BO.0.3}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.BO.0.12 [\Theta_{\mathcal{P}},\mathrm{Hol}^\circ,\bar{\kappa}]
Stmt: \Bigl( \forall c \in \mathcal{P}_\circ : \mathrm{Hol}(c) = 1 \implies \exists k \in \mathbb{Z} : \Phi_{\mathrm{sp}}(c) = \pi\Theta_{\mathcal{P}}(c) = 2\pi k \wedge \Theta_{\mathcal{P}}(c) = 2k \in 2\mathbb{Z} \Bigr) \wedge \Bigl( \forall (p,q), (q,p) \in E_{\mathcal{R}} : \widehat{ds}^{\,2}(p,q) = \widehat{ds}^{\,2}(q,p) \Bigr) \wedge \Bigl( c = ((p,q),(q,p)) \wedge \mathrm{Hol}(c) = 1 \wedge m := |\mathcal{P}(c)| \ge 1 \implies \kappa := \widehat{ds}^{\,2}(p,q) \in \tfrac{2}{m}\mathbb{Z} \wedge (m = 2 \implies \kappa \in \mathbb{Z} \wedge ds^2(p,q) = 4\kappa G_N \ln 2) \Bigr) \wedge \Bigl( E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma = \bigsqcup_{j=1}^{r} E(c_j) \wedge \forall j : (c_j \in \mathcal{P}_\circ \wedge \mathrm{Hol}(c_j) = 1) \implies \Theta_{\mathcal{P}}^\circ(\Sigma) = \sum_{j=1}^{r} \Theta_{\mathcal{P}}(c_j) \in 2\mathbb{Z} \wedge \mathrm{Hol}^\circ(\Sigma) = +1 \Bigr) \wedge \Bigl( \exists e \in \mathcal{P}(E_{\mathcal{R}}) : \kappa_e = 1 \implies e^{i\pi\kappa_e} = -1 \Bigr) \wedge \Bigl( \forall c \in \mathcal{P}_\circ : (\forall e \in c : \kappa_e \in \mathbb{Z}_{\ge 1}) \implies \frac{\delta h(c)\ln 2}{A_\circ(c)} = \frac{\ln 2}{\mathfrak{h}^2}\frac{1}{\bar{\kappa}(c)} \wedge \bar{\kappa}(c) \ge 1 \wedge (\bar{\kappa}(c) = 1 \iff \forall e \in c : \kappa_e = 1) \Bigr)
Proof:
\[\begin{aligned}
\forall e \in E_{\mathcal{R}} : \alpha_e \in \{0, \pi\} &\implies \Phi_{\mathrm{sp}}(c) = \sum_{e \in c} \alpha_e \widehat{ds}^{\,2}(e) = \pi \Theta_{\mathcal{P}}(c) && [\text{D.QB.0.4}, \text{D.QB.1.3}, \text{D.BO.0.5}] \\
e^{i\Phi_{\mathrm{sp}}(c)} = 1 &\iff \exists k \in \mathbb{Z} : \pi\Theta_{\mathcal{P}}(c) = 2\pi k \iff \Theta_{\mathcal{P}}(c) = 2k \in 2\mathbb{Z} && [\text{D.QB.1.3}] \\
\Delta x_{(q,p)}^\mu = -\Delta x_{(p,q)}^\mu \wedge S(g_{\mu\nu}) = g_{\mu\nu} &\implies ds^2(q,p) = g_{\mu\nu}(-\Delta x^\mu)(-\Delta x^\nu) = ds^2(p,q) && [\text{D.QB.1.1}, \text{D.QB.1.3}, \text{T.BO.0.1}] \\
c = ((p,q),(q,p)) &\implies \Theta_{\mathcal{P}}(c) = m\kappa \in 2\mathbb{Z} \implies (m = 2 \implies \kappa \in \mathbb{Z} \wedge ds^2 = \kappa\mathfrak{h}^2 = 4\kappa G_N \ln 2) && [\text{D.QB.1.3}, \text{T.BO.0.11}] \\
E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma = \bigsqcup_{j=1}^{r} E(c_j) &\implies \Theta_{\mathcal{P}}^\circ(\Sigma) = \sum_{j=1}^{r} \Theta_{\mathcal{P}}(c_j) \in 2\mathbb{Z} \implies \mathrm{Hol}^\circ(\Sigma) = e^{i\pi \Theta_{\mathcal{P}}^\circ(\Sigma)} = +1 && [\text{D.BO.0.6}] \\
e \in \mathcal{P}(E_{\mathcal{R}}) \wedge \kappa_e = 1 &\implies e^{i\pi \kappa_e} = e^{i\pi} = -1 && [\text{T.BT.2.3}] \\
\forall e \in c : \kappa_e \ge 1 &\implies \Theta(c) = \sum_{e \in c} \kappa_e \ge \delta h(c) \implies \bar{\kappa}(c) = \frac{\Theta(c)}{\delta h(c)} \ge 1 \wedge \frac{\delta h(c)\ln 2}{\Theta(c)\mathfrak{h}^2} = \frac{\ln 2}{\mathfrak{h}^2}\frac{1}{\bar{\kappa}(c)} && [\text{D.BO.0.5}] \quad \blacksquare
\end{aligned}\]

T.BO.3.2 [\mathcal{W}_\circ,\mathsf{v},M^2]
Stmt: \Bigl( \forall c \in \mathcal{W}_\circ : \exists v \in V(c) : n_{E_{\mathcal{R}}}(v) \ge 3 \Bigr) \wedge \Bigl( \max\bigl\{ n \in \tau : D_\tau(n) \le C_{\mathfrak{q}} \wedge \exists c \in \mathcal{W}_\circ, \exists v \in V(c) \cap V_n \bigr\} = 3 \Bigr) \wedge \Bigl( \mathcal{G}_A^{(0)} \in \{\tfrac{1}{2}\sigma_1, \tfrac{1}{2}\sigma_2, \tfrac{1}{2}\sigma_3, Y_{\mathrm{c}}\} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} \Bigr) \wedge \Bigl( M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \ker M^2 = \Bigl\{ c \in \mathbb{R}^4 : \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr\} \wedge (h_0 = 0 \implies M^2 = 0) \Bigr) \wedge \Bigl( \exists U \in \mathrm{SU}(2) : \sigma_3 (U\mathsf{v}) = -(U\mathsf{v}) \Bigr)
Proof:
\[\begin{aligned}
c \in \mathcal{W}_\circ &\implies \exists v \in V(c) : n_{E_{\mathcal{R}}}(v) \ge \partial_c^{\leftarrow}(v) + \partial_c^{\rightarrow}(v) \ge 3 && [\text{D.BT.0.8}, \text{D.BO.0.6}] \\
n_{E_{\mathcal{R}}}(v) \ge 3 \wedge (D_\tau(n) \le C_{\mathfrak{q}} \iff n \le 3) &\implies n_{E_{\mathcal{R}}}(v) = 3 && [\text{T.QB.0.15}] \\
\mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_j) = \tfrac{1}{2}\delta_{ij} \wedge \mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_0) = 0 &\wedge \mathfrak{T}((\tfrac{1}{2}\sigma_0)^2) = \tfrac{1}{2} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} && [\text{D.BO.2.1}, \text{D.BO.3.2}, \text{LA}] \\
c^{\mathrm{T}} M^2 c = \mu_\star^2 \Bigl\| \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} \Bigr\|^2 \ge 0 &\implies M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \Bigl( c \in \ker M^2 \iff \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr) && [\text{D.BO.3.2}, \text{LA}] \\
\mathsf{v} \in \mathbb{C}^2 \wedge \|\mathsf{v}\| = 1 &\implies \exists U \in \mathrm{SU}(2) : U\mathsf{v} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} \implies \sigma_3(U\mathsf{v}) = -(U\mathsf{v}) && [\text{D.BO.3.2}, \text{GT}] \quad \blacksquare
\end{aligned}\]

D.BO.4.2 [\mathbf{F}_\oplus,M_\oplus,N_{\mathrm{c}},N_{\mathrm{g}}]
Type: \mathbf{F}_\oplus, M_\oplus \in \mathrm{End}(\mathcal{K}_A) \wedge N_{\mathrm{c}}, N_{\mathrm{g}} \in \tau_+
Sema: \mathbf{F}_\oplus := \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge M_\oplus := \bigoplus_{n=0}^{3} \mathcal{P}_M^{(n)} \wedge N_{\mathrm{c}} := \max_{n \le 3} \dim_{\mathbb{C}} \mathcal{H}_{\mathfrak{s}}^{(n)} \wedge N_{\mathrm{g}} := \dim_{\mathbb{R}} \mathfrak{su}(3)

T.BO.4.1 [F_{D^-},\iota_n,w]
Stmt: \Bigl( \forall n \ge 4 : O(n) = 2^{n+1} - 16 > 0 \wedge O(4) = 16 = C_{\mathfrak{q}} \Bigr) \wedge \Bigl( \forall d \ge 2 : O(2d) = 2^{2d+1} - 16 \wedge \bigl(O(4), O(6), O(8), O(10), O(12)\bigr) = (16, 112, 496, 2032, 8176) \Bigr) \wedge \Bigl( \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \Bigr) \wedge \Bigl( \bigl( O(n_{E_{\mathcal{R}}}(v)) > 0 \implies \Delta n_{\mathcal{R}} = 0 \bigr) \wedge \forall C \in \mathfrak{C}(\mathcal{R}) : \bigl( C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) \implies \langle C | C \rangle_{\le 3} = 0 \bigr) \wedge \bigl( (\forall e \in E_C : |G(e)| = 1) \wedge \mathcal{J}(C) \neq 0 \implies w(C) \neq 0 \bigr) \Bigr) \wedge \Bigl( \forall n \ge 4, \forall A \in \mathfrak{I}_{\mathbf{F}}, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}(\mathfrak{su}(n), \mathcal{K}^{(A)}) : \varphi = 0 \Bigr)
Proof:
\[\begin{aligned}
n \ge 4 \implies D_\tau(n) = 2^{n+1} \ge 32 > 16 &\implies O(n) = 2^{n+1} - 16 > 0 \wedge O(2d)_{d=2..6} = (16, 112, 496, 2032, 8176) && [\text{T.BT.3.2}, \text{T.QB.0.15}] \\
\forall n \le 3 : D^- \notin \mathcal{A}(n) \wedge \mathcal{K}^{(D^-)} \perp \mathcal{K}_n &\implies \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
(\rho, \rho') \notin J^+ \cup J^- &\implies \Delta n_{\mathcal{R}} = 0 && [\text{T.QB.1.1}] \\
C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) \implies \langle C | C \rangle_{\le 3} = 0 &\wedge |w(C)| = |\mathcal{J}(C)| \prod_{e \in E_C} |G(e)| \cdot |(-1)^{\aleph}| = |\mathcal{J}(C)| \neq 0 \implies w(C) \neq 0 && [\text{D.QB.1.6}, \text{T.BO.0.6}] \\
n \ge 4 \implies \forall I \triangleleft \mathfrak{su}(n) : (I = \{0\} \vee I = \mathfrak{su}(n)) &\wedge \dim\mathfrak{su}(n) = n^2 - 1 \ge 15 > 8 = \max_{A \in \mathfrak{I}_{\mathbf{F}}} \dim\mathcal{K}^{(A)} \implies \ker\varphi = \mathfrak{su}(n) \implies \varphi = 0 && [\text{T.QB.1.4}, \text{T.BO.1.1}, \text{GT}] \quad \blacksquare
\end{aligned}\]

T.BO.4.2 [T^{(D^-)},w_{D^-},\langle\rho_{D^-}\rangle]
Stmt: \Bigl( T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge p_{D^-} = 0 \wedge w_{D^-} = 0 \wedge (\rho_{D^-} = 0 \iff \neg\exists v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \ge 4) \Bigr) \wedge \Bigl( \Bigl( \forall S \subseteq E_\Gamma : \mathbb{P}\Bigl( \bigcap_{e \in S} (e \in E_{\mathcal{R}}) \Bigr) = p^{|S|} \Bigr) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] \wedge \langle \rho_{D^-} \rangle_\Gamma(0) = 0 \wedge \langle \rho_{D^-} \rangle_\Gamma(1) = \sum_{v \in V_\Gamma} O(n_v) \wedge \langle \rho_{D^-} \rangle_{P_m}(p) = 16 m p^4\ (m \ge 3) \wedge \Bigl( \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(1)\bigr)_{(V,d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\}} = (448, 896, 2976, 2240, 24384) \Bigr) \wedge \Bigl( \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(\tfrac{1}{2})\bigr)_{(V,d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\}} = (154, 308, \tfrac{15159}{8}, 770, 20193) \Bigr) \wedge w_{\mathrm{eff}}(p) = 0 \Bigr)
Proof:
\[\begin{aligned}
\forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 &\implies T^{\to(D^-)}_{\mu\nu} = 0 \wedge p_{D^-} = 0 \implies T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge w_{D^-} = 0 && [\text{T.BO.0.8}, \text{T.BO.4.1}] \\
\forall S \subseteq E_\Gamma : \mathbb{P}\Bigl(\bigcap_{e \in S}(e \in E_{\mathcal{R}})\Bigr) = p^{|S|} &\implies k_v \sim \mathrm{Bin}(n_v, p) \implies \mathbb{P}(k_v \ge 4) = 1 - f_{\mathrm{adm}}(n_v, p) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] && [\text{D.BO.4.1}, \text{PR}] \\
n_v = 2d \wedge (V, d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\} &\implies \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(1)\bigr) = (448, 896, 2976, 2240, 24384) \wedge \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(\tfrac{1}{2})\bigr) = (154, 308, \tfrac{15159}{8}, 770, 20193) && [\text{T.BO.4.1}, \text{D.BO.4.1}] \\
p_{\mathrm{eff}}(p) &= \sum_C \mu_p(C)\, p_{D^-}(C) = 0 \implies w_{\mathrm{eff}}(p) = 0 && [\text{PR}] \quad \blacksquare
\end{aligned}\]

T.BO.4.3 [S_0,S_{\mathfrak{L}},S_{\mathrm{acc}}]
Stmt: \bigl( w_{D^+} = -1 \neq 0 = w_{D^-} \implies D^+ \neq D^- \bigr) \wedge \Bigl( \bigl\{ (S_0(\rho), S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} \Bigr) \wedge \Bigl( \forall S \subseteq \Gamma : n_{\mathcal{R}}(S) = 0 \implies S_{\mathfrak{L}}(S) = 0 \wedge \Delta S_0(S) = 0 \wedge \rho_{D^-}(S) = 0 \Bigr) \wedge \Bigl( \forall v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \le 3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 \Bigr) \wedge \Bigl( S_{\mathrm{acc}}(\mathcal{B}) \le \frac{A(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A(\partial\mathcal{B})}{4 G_N} \Bigr)
Proof:
\[\begin{aligned}
w_{D^+} = -1 \wedge w_{D^-} = 0 &\implies D^+ \neq D^- && [\text{T.BO.0.9}, \text{T.BO.4.2}] \\
\mathcal{E}_{++} = \mathbf{1}_{E_0} \oplus \mathbf{5}_{\hat{E}} \oplus \mathbf{1}_\Sigma \wedge m_H^2 > 0 &\implies \bigl\{ (S_0, S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} && [\text{T.QB.0.9}, \text{T.QB.2.1}, \text{T.BO.3.4}] \\
n_{\mathcal{R}}(S) = 0 &\implies S_{\mathfrak{L}}(S) = 0 \wedge \rho_{pq} = \rho_\circ \wedge \rho_{D^-}(S) = 0 && [\text{T.QB.2.1}, \text{T.BO.0.11}, \text{T.BO.4.2}] \\
n_{E_{\mathcal{R}}}(v) \le 3 &\implies |\Phi^{n(v)}| \le 2^3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 && [\text{T.QB.0.13}, \text{T.QB.0.15}] \\
\forall v \in \mathcal{Q} : \mathrm{dom}_\tau(v) \subseteq \{v\} \cup \{e \in E_{\mathcal{R}} : v \in \{s(e), t(e)\}\} &\wedge \mathcal{P}_M^{(n \le 3)} F_{D^-} \mathcal{P}_M^{(n \le 3)} = 0 \implies S_{\mathrm{acc}}(\mathcal{B}) \le S_{\partial\mathcal{B}} = \frac{A(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A(\partial\mathcal{B})}{4 G_N} && [\text{D.QB.1.2}, \text{T.BO.0.11}, \text{T.BO.4.1}] \quad \blacksquare
\end{aligned}\]

T.BO.4.4 [\mathfrak{S},\mathfrak{h}]
Stmt: \bigl( \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset \bigr) \wedge \Bigl( \forall \lambda \in \mathbb{R}_{>0} : \bigl( \mathfrak{h} \mapsto \lambda \mathfrak{h} \implies Q \mapsto \lambda^{k_Q} Q \wedge \forall q \in \{ C_{\mathfrak{q}}, n_{\max}, N_{\mathrm{c}}, N_{\mathrm{g}}, N_{\mathrm{pol}}, \rho, w_{D^+}, w_{D^-} \} : q \mapsto q \bigr) \Bigr) \wedge \Bigl( \Bigl[ (N_{\mathrm{c}} \neq 3) \vee (N_{\mathrm{g}} \neq 8) \vee \bigl( \exists C \in \mathfrak{C}(\mathcal{R}) : \mathcal{C}(U; C) = 0 \wedge \langle C | C \rangle \neq 0 \bigr) \vee \bigl( \exists c \in \mathcal{P}_{\mathcal{R}} : q_{\mathrm{EM}}(c) \notin \{-1,0,+1\} \bigr) \vee (m_A \neq 0) \vee (N_{\mathrm{pol}} \neq 2) \vee (\rho \neq 1) \vee (e \neq g\sin\theta_W) \vee (w_{D^+} \neq -1) \vee (w_{D^-} \neq 0) \vee \Bigl( S_{\partial\mathcal{B}} \neq \frac{A}{\mathfrak{h}^2}\ln 2 \Bigr) \vee \Bigl( \delta S_{\mathrm{g}} \neq \delta\Bigl(\frac{1}{2\kappa^2}\int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda)\Bigr) \Bigr) \vee (\nabla^\mu T_{\mu\nu} \neq 0) \vee \bigl( \exists v \in \mathcal{Q}, \exists \mathfrak{h} > 0 : n_{E_{\mathcal{R}}}(v) \le 3 \wedge \kappa_{\mathrm{ind}}(v) = \infty \bigr) \vee \Bigl( S_{\mathrm{acc}}(\mathcal{B}) > \frac{A}{\mathfrak{h}^2}\ln 2 \Bigr) \Bigr] \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
(n_{\mathcal{R}} = 0 \wedge \forall (p,q) : \rho_{pq} = \rho_\circ) &\implies \rho_\circ \in \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \implies \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset && [\text{D.BO.4.2}, \text{T.QB.2.1}, \text{T.BO.0.6}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \wedge [q] = 0 &\implies (\mathfrak{h} \mapsto \lambda\mathfrak{h} \implies Q \mapsto \lambda^{k_Q} Q \wedge q \mapsto q) && [\text{T.BO.0.11}] \\
\Psi &:= \Bigl( N_{\mathrm{c}} = 3 \wedge N_{\mathrm{g}} = 8 \wedge (\forall C : \mathcal{C}(U; C) = 0 \implies \langle C | C \rangle = 0) \wedge (\forall c : q_{\mathrm{EM}}(c) \in \{-1,0,+1\}) \wedge m_A = 0 \wedge N_{\mathrm{pol}} = 2 \wedge \rho = 1 \wedge e = g\sin\theta_W \wedge w_{D^+} = -1 \wedge w_{D^-} = 0 \wedge S_{\partial\mathcal{B}} = \tfrac{A}{\mathfrak{h}^2}\ln 2 \wedge \delta S_{\mathrm{g}} = \delta\bigl(\tfrac{1}{2\kappa^2}\int \sqrt{-g}(R - 2\Lambda)\bigr) \wedge \nabla^\mu T_{\mu\nu} = 0 \wedge (\forall v : n_{E_{\mathcal{R}}}(v) \le 3 \implies \kappa_{\mathrm{ind}}(v) < \infty) \wedge S_{\mathrm{acc}}(\mathcal{B}) \le \tfrac{A}{\mathfrak{h}^2}\ln 2 \Bigr) && [\text{T.QB.0.15}, \text{T.BO.0.8–4.3}] \\
\Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \implies \Psi \Bigr) &\implies \Bigl( \neg \Psi \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr) && [\text{T.QB.1.7}, \text{PL}] \quad \blacksquare
\end{aligned}\]


D.BO.0.6 [\mathfrak{H}_M,\Theta_{\mathcal{P}}^\circ,\mathcal{W}_\circ]
Type: \mathfrak{H}_M : \mathbf{Prop} \wedge \Theta_{\mathcal{P}}^\circ : \mathcal{P}(\mathcal{Q}) \to \mathbb{R} \wedge \mathrm{Hol}^\circ : \mathcal{P}(\mathcal{Q}) \to \mathrm{U}(1) \wedge \mathcal{W}_\circ \subseteq \mathcal{P}_\circ
Sema: \mathfrak{H}_M := \Bigl( U_\star \in \mathfrak{U}_\star \wedge \bigl( \forall U \in \mathcal{U}_M : \lim_{\mathfrak{h} \to 0} |E_{\mathcal{R}}(U)| = \infty \bigr) \wedge \Bigl( \sup_{(U, U') \in \mathcal{E}(\mathcal{U}_M)} \| (a_{00}, q_{ij}, w_i)(U) - (a_{00}, q_{ij}, w_i)(U') \| < \infty \Bigr) \wedge \varkappa \|q\|_{\mathrm{op}} < 1 \Bigr) \wedge \Theta_{\mathcal{P}}^\circ(\Sigma) := \sum_{e \in \mathcal{P}(E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma)} \widehat{ds}^{\,2}(e) \wedge \mathrm{Hol}^\circ(\Sigma) := e^{i\pi \Theta_{\mathcal{P}}^\circ(\Sigma)} \wedge \mathcal{W}_\circ := \bigl\{ c \in \mathcal{P}_\circ : \exists v \in V(c) : \partial_c^{\leftarrow}(v) + \partial_c^{\rightarrow}(v) \ge 3 \bigr\}

T.BO.0.7 [M,\int g]
Stmt: \mathfrak{H}_M \implies \Bigl[ \dim M = 4 \wedge g_{\mu\nu} \in C^\infty(M) \wedge \Bigl( L := \mathfrak{h}\, n_{\mathcal{R}}(\gamma) \implies \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) \Bigr) \wedge \bigl( \widehat{ds}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\Delta x_e^\mu \Delta x_e^\nu = 0 \bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathfrak{H}_M \wedge \chi([v]) := (\tau_n, h_1, h_2, h_3) \in \mathbb{R}^4 &\implies \dim M = 4 \wedge g_{\mu\nu} \in C^\infty(M) \wedge \operatorname{sig}(g_{\mu\nu}) = (-,+,+,+) && [\text{D.QB.1.2}, \text{D.BO.0.6}, \text{T.BO.0.1}, \text{DG}] \\
\Delta x_e^\mu = \mathfrak{h}\,\dot{x}^\mu(\lambda_e) + O(\mathfrak{h}^2) &\implies \sum_{e \in \gamma} ds^2(e) = \mathfrak{h} \sum_{e \in \gamma} \mathfrak{h}\, g_{\mu\nu}(x_e)\dot{x}_e^\mu\dot{x}_e^\nu + O(\mathfrak{h}^2 L) && [\text{D.QB.1.3}, \text{AN}] \\
&\implies \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) && [\text{AN}] \\
\widehat{ds}^{\,2}(e) = \frac{ds^2(e)}{\mathfrak{h}^2} &\implies \bigl( \widehat{ds}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\Delta x_e^\mu \Delta x_e^\nu = 0 \bigr) && [\text{D.QB.1.3}] \quad \blacksquare
\end{aligned}\]

T.BO.0.8 [S_{\mathrm{g}},G_{\mu\nu}]
Stmt: \mathfrak{H}_M \implies \Bigl[ S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda) \wedge \Bigl( \mathcal{G} := R^2 - 4 R_{\mu\nu}R^{\mu\nu} + R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma} \implies \delta \int_M d^4x\,\sqrt{-g}\,\mathcal{G} = 0 \Bigr) \wedge T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} \wedge T^\circ_{\mu\nu} = (\rho + p) u_\mu u_\nu + p\,g_{\mu\nu} \wedge T^\to_{\mu\nu} = \sum_a \bigl( F^{(a)}_{\mu\rho} F^{(a)\,\rho}{}_\nu - \tfrac{1}{4} g_{\mu\nu} F^{(a)}_{\alpha\beta} F^{(a)\alpha\beta} \bigr) \wedge \Bigl( \frac{\delta S_{\mathrm{eff}}}{\delta g^{\mu\nu}} = 0 \iff G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\operatorname{ord}(\mathrm{dom}_\tau) \le 2 \wedge \dim M = 4 \wedge F_{D^+} = \Lambda\,\mathbb{I} &\implies \delta \int_M d^4x\,\sqrt{-g}\,\mathcal{G} = 0 \wedge S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda) && [\text{D.QB.1.2}, \text{D.QB.1.5}, \text{T.BO.0.7}, \text{DG}] \\
\Delta S = \mathsf{E}_\circ + \mathsf{E}_\to \wedge S_a = -\tfrac{1}{4}\int d^4x\,\sqrt{-g}\, F^{(a)}_{\mu\nu} F^{(a)\mu\nu} &\implies T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} && [\text{D.QB.1.3}, \text{D.BO.0.3}, \text{AN}] \\
\delta S_{\mathrm{g}} = \frac{1}{2\kappa^2} \int d^4x\,\sqrt{-g}\,(G_{\mu\nu} + \Lambda g_{\mu\nu})\,\delta g^{\mu\nu} &\wedge \delta S_{\mathbf{F}} = -\tfrac{1}{2}\int d^4x\,\sqrt{-g}\, T_{\mu\nu}\,\delta g^{\mu\nu} && [\text{D.BO.0.3}, \text{DG}, \text{AN}] \\
\delta(S_{\mathrm{g}} + S_{\mathbf{F}}) = 0 &\iff G_{\mu\nu} + \Lambda g_{\mu\nu} = \kappa^2 T_{\mu\nu} && [\text{D.BO.0.3}, \text{AN}] \quad \blacksquare
\end{aligned}\]

T.BO.0.12 [\Theta_{\mathcal{P}},\mathrm{Hol}^\circ,\bar{\kappa}]
Stmt: \Bigl( \forall c \in \mathcal{P}_\circ : \mathrm{Hol}(c) = 1 \implies \exists k \in \mathbb{Z} : \Phi_{\mathrm{sp}}(c) = \pi\Theta_{\mathcal{P}}(c) = 2\pi k \wedge \Theta_{\mathcal{P}}(c) = 2k \in 2\mathbb{Z} \Bigr) \wedge \Bigl( \forall (p,q), (q,p) \in E_{\mathcal{R}} : \widehat{ds}^{\,2}(p,q) = \widehat{ds}^{\,2}(q,p) \Bigr) \wedge \Bigl( c = ((p,q),(q,p)) \wedge \mathrm{Hol}(c) = 1 \wedge m := |\mathcal{P}(c)| \ge 1 \implies \kappa := \widehat{ds}^{\,2}(p,q) \in \tfrac{2}{m}\mathbb{Z} \wedge (m = 2 \implies \kappa \in \mathbb{Z} \wedge ds^2(p,q) = 4\kappa G_N \ln 2) \Bigr) \wedge \Bigl( E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma = \bigsqcup_{j=1}^{r} E(c_j) \wedge \forall j : (c_j \in \mathcal{P}_\circ \wedge \mathrm{Hol}(c_j) = 1) \implies \Theta_{\mathcal{P}}^\circ(\Sigma) = \sum_{j=1}^{r} \Theta_{\mathcal{P}}(c_j) \in 2\mathbb{Z} \wedge \mathrm{Hol}^\circ(\Sigma) = +1 \Bigr) \wedge \Bigl( \exists e \in \mathcal{P}(E_{\mathcal{R}}) : \kappa_e = 1 \implies e^{i\pi\kappa_e} = -1 \Bigr) \wedge \Bigl( \forall c \in \mathcal{P}_\circ : (\forall e \in c : \kappa_e \in \mathbb{Z}_{\ge 1}) \implies \frac{\delta h(c)\ln 2}{A_\circ(c)} = \frac{\ln 2}{\mathfrak{h}^2}\frac{1}{\bar{\kappa}(c)} \wedge \bar{\kappa}(c) \ge 1 \wedge (\bar{\kappa}(c) = 1 \iff \forall e \in c : \kappa_e = 1) \Bigr)
Proof:
\[\begin{aligned}
\forall e \in E_{\mathcal{R}} : \alpha_e \in \{0, \pi\} &\implies \Phi_{\mathrm{sp}}(c) = \sum_{e \in c} \alpha_e \widehat{ds}^{\,2}(e) = \pi \Theta_{\mathcal{P}}(c) && [\text{D.QB.0.4}, \text{D.QB.1.3}, \text{D.BO.0.5}] \\
e^{i\Phi_{\mathrm{sp}}(c)} = 1 &\iff \exists k \in \mathbb{Z} : \pi\Theta_{\mathcal{P}}(c) = 2\pi k \iff \Theta_{\mathcal{P}}(c) = 2k \in 2\mathbb{Z} && [\text{D.QB.1.3}] \\
\Delta x_{(q,p)}^\mu = -\Delta x_{(p,q)}^\mu \wedge S(g_{\mu\nu}) = g_{\mu\nu} &\implies ds^2(q,p) = g_{\mu\nu}(-\Delta x^\mu)(-\Delta x^\nu) = ds^2(p,q) && [\text{D.QB.1.1}, \text{D.QB.1.3}, \text{T.BO.0.1}] \\
c = ((p,q),(q,p)) &\implies \Theta_{\mathcal{P}}(c) = m\kappa \in 2\mathbb{Z} \implies (m = 2 \implies \kappa \in \mathbb{Z} \wedge ds^2 = \kappa\mathfrak{h}^2 = 4\kappa G_N \ln 2) && [\text{D.QB.1.3}, \text{T.BO.0.11}] \\
E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma = \bigsqcup_{j=1}^{r} E(c_j) &\implies \Theta_{\mathcal{P}}^\circ(\Sigma) = \sum_{j=1}^{r} \Theta_{\mathcal{P}}(c_j) \in 2\mathbb{Z} \implies \mathrm{Hol}^\circ(\Sigma) = e^{i\pi \Theta_{\mathcal{P}}^\circ(\Sigma)} = +1 && [\text{D.BO.0.6}] \\
e \in \mathcal{P}(E_{\mathcal{R}}) \wedge \kappa_e = 1 &\implies e^{i\pi \kappa_e} = e^{i\pi} = -1 && [\text{T.BT.2.3}] \\
\forall e \in c : \kappa_e \ge 1 &\implies \Theta(c) = \sum_{e \in c} \kappa_e \ge \delta h(c) \implies \bar{\kappa}(c) = \frac{\Theta(c)}{\delta h(c)} \ge 1 \wedge \frac{\delta h(c)\ln 2}{\Theta(c)\mathfrak{h}^2} = \frac{\ln 2}{\mathfrak{h}^2}\frac{1}{\bar{\kappa}(c)} && [\text{D.BO.0.5}] \quad \blacksquare
\end{aligned}\]

T.BO.3.2 [\mathcal{W}_\circ,\mathsf{v},M^2]
Stmt: \Bigl( \forall c \in \mathcal{W}_\circ : \exists v \in V(c) : n_{E_{\mathcal{R}}}(v) \ge 3 \Bigr) \wedge \Bigl( \max\bigl\{ n \in \tau : D_\tau(n) \le C_{\mathfrak{q}} \wedge \exists c \in \mathcal{W}_\circ, \exists v \in V(c) \cap V_n \bigr\} = 3 \Bigr) \wedge \Bigl( \mathcal{G}_A^{(0)} \in \{\tfrac{1}{2}\sigma_1, \tfrac{1}{2}\sigma_2, \tfrac{1}{2}\sigma_3, Y_{\mathrm{c}}\} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} \Bigr) \wedge \Bigl( M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \ker M^2 = \Bigl\{ c \in \mathbb{R}^4 : \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr\} \wedge (h_0 = 0 \implies M^2 = 0) \Bigr) \wedge \Bigl( \exists U \in \mathrm{SU}(2) : \sigma_3 (U\mathsf{v}) = -(U\mathsf{v}) \Bigr)
Proof:
\[\begin{aligned}
c \in \mathcal{W}_\circ &\implies \exists v \in V(c) : n_{E_{\mathcal{R}}}(v) \ge \partial_c^{\leftarrow}(v) + \partial_c^{\rightarrow}(v) \ge 3 && [\text{D.BT.0.8}, \text{D.BO.0.6}] \\
n_{E_{\mathcal{R}}}(v) \ge 3 \wedge (D_\tau(n) \le C_{\mathfrak{q}} \iff n \le 3) &\implies n_{E_{\mathcal{R}}}(v) = 3 && [\text{T.QB.0.15}] \\
\mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_j) = \tfrac{1}{2}\delta_{ij} \wedge \mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_0) = 0 &\wedge \mathfrak{T}((\tfrac{1}{2}\sigma_0)^2) = \tfrac{1}{2} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} && [\text{D.BO.2.1}, \text{D.BO.3.2}, \text{LA}] \\
c^{\mathrm{T}} M^2 c = \mu_\star^2 \Bigl\| \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} \Bigr\|^2 \ge 0 &\implies M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \Bigl( c \in \ker M^2 \iff \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr) && [\text{D.BO.3.2}, \text{LA}] \\
\mathsf{v} \in \mathbb{C}^2 \wedge \|\mathsf{v}\| = 1 &\implies \exists U \in \mathrm{SU}(2) : U\mathsf{v} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} \implies \sigma_3(U\mathsf{v}) = -(U\mathsf{v}) && [\text{D.BO.3.2}, \text{GT}] \quad \blacksquare
\end{aligned}\]

D.BO.4.2 [\mathbf{F}_\oplus,M_\oplus,N_{\mathrm{c}},N_{\mathrm{g}}]
Type: \mathbf{F}_\oplus, M_\oplus \in \mathrm{End}(\mathcal{K}_A) \wedge N_{\mathrm{c}}, N_{\mathrm{g}} \in \tau_+
Sema: \mathbf{F}_\oplus := \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge M_\oplus := \bigoplus_{n=0}^{3} \mathcal{P}_M^{(n)} \wedge N_{\mathrm{c}} := \max_{n \le 3} \dim_{\mathbb{C}} \mathcal{H}_{\mathfrak{s}}^{(n)} \wedge N_{\mathrm{g}} := \dim_{\mathbb{R}} \mathfrak{su}(3)

T.BO.4.1 [F_{D^-},\iota_n,w]
Stmt: \Bigl( \forall n \ge 4 : O(n) = 2^{n+1} - 16 > 0 \wedge O(4) = 16 = C_{\mathfrak{q}} \Bigr) \wedge \Bigl( \forall d \ge 2 : O(2d) = 2^{2d+1} - 16 \wedge \bigl(O(4), O(6), O(8), O(10), O(12)\bigr) = (16, 112, 496, 2032, 8176) \Bigr) \wedge \Bigl( \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \Bigr) \wedge \Bigl( \bigl( O(n_{E_{\mathcal{R}}}(v)) > 0 \implies \Delta n_{\mathcal{R}} = 0 \bigr) \wedge \forall C \in \mathfrak{C}(\mathcal{R}) : \bigl( C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) \implies \langle C | C \rangle_{\le 3} = 0 \bigr) \wedge \bigl( (\forall e \in E_C : |G(e)| = 1) \wedge \mathcal{J}(C) \neq 0 \implies w(C) \neq 0 \bigr) \Bigr) \wedge \Bigl( \forall n \ge 4, \forall A \in \mathfrak{I}_{\mathbf{F}}, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}(\mathfrak{su}(n), \mathcal{K}^{(A)}) : \varphi = 0 \Bigr)
Proof:
\[\begin{aligned}
n \ge 4 \implies D_\tau(n) = 2^{n+1} \ge 32 > 16 &\implies O(n) = 2^{n+1} - 16 > 0 \wedge O(2d)_{d=2..6} = (16, 112, 496, 2032, 8176) && [\text{T.BT.3.2}, \text{T.QB.0.15}] \\
\forall n \le 3 : D^- \notin \mathcal{A}(n) \wedge \mathcal{K}^{(D^-)} \perp \mathcal{K}_n &\implies \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
(\rho, \rho') \notin J^+ \cup J^- &\implies \Delta n_{\mathcal{R}} = 0 && [\text{T.QB.1.1}] \\
C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) \implies \langle C | C \rangle_{\le 3} = 0 &\wedge |w(C)| = |\mathcal{J}(C)| \prod_{e \in E_C} |G(e)| \cdot |(-1)^{\aleph}| = |\mathcal{J}(C)| \neq 0 \implies w(C) \neq 0 && [\text{D.QB.1.6}, \text{T.BO.0.6}] \\
n \ge 4 \implies \forall I \triangleleft \mathfrak{su}(n) : (I = \{0\} \vee I = \mathfrak{su}(n)) &\wedge \dim\mathfrak{su}(n) = n^2 - 1 \ge 15 > 8 = \max_{A \in \mathfrak{I}_{\mathbf{F}}} \dim\mathcal{K}^{(A)} \implies \ker\varphi = \mathfrak{su}(n) \implies \varphi = 0 && [\text{T.QB.1.4}, \text{T.BO.1.1}, \text{GT}] \quad \blacksquare
\end{aligned}\]

T.BO.4.2 [T^{(D^-)},w_{D^-},\langle\rho_{D^-}\rangle]
Stmt: \Bigl( T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge p_{D^-} = 0 \wedge w_{D^-} = 0 \wedge (\rho_{D^-} = 0 \iff \neg\exists v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \ge 4) \Bigr) \wedge \Bigl( \Bigl( \forall S \subseteq E_\Gamma : \mathbb{P}\Bigl( \bigcap_{e \in S} (e \in E_{\mathcal{R}}) \Bigr) = p^{|S|} \Bigr) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] \wedge \langle \rho_{D^-} \rangle_\Gamma(0) = 0 \wedge \langle \rho_{D^-} \rangle_\Gamma(1) = \sum_{v \in V_\Gamma} O(n_v) \wedge \langle \rho_{D^-} \rangle_{P_m}(p) = 16 m p^4\ (m \ge 3) \wedge \Bigl( \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(1)\bigr)_{(V,d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\}} = (448, 896, 2976, 2240, 24384) \Bigr) \wedge \Bigl( \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(\tfrac{1}{2})\bigr)_{(V,d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\}} = (154, 308, \tfrac{15159}{8}, 770, 20193) \Bigr) \wedge w_{\mathrm{eff}}(p) = 0 \Bigr)
Proof:
\[\begin{aligned}
\forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 &\implies T^{\to(D^-)}_{\mu\nu} = 0 \wedge p_{D^-} = 0 \implies T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge w_{D^-} = 0 && [\text{T.BO.0.8}, \text{T.BO.4.1}] \\
\forall S \subseteq E_\Gamma : \mathbb{P}\Bigl(\bigcap_{e \in S}(e \in E_{\mathcal{R}})\Bigr) = p^{|S|} &\implies k_v \sim \mathrm{Bin}(n_v, p) \implies \mathbb{P}(k_v \ge 4) = 1 - f_{\mathrm{adm}}(n_v, p) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] && [\text{D.BO.4.1}, \text{PR}] \\
n_v = 2d \wedge (V, d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\} &\implies \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(1)\bigr) = (448, 896, 2976, 2240, 24384) \wedge \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(\tfrac{1}{2})\bigr) = (154, 308, \tfrac{15159}{8}, 770, 20193) && [\text{T.BO.4.1}, \text{D.BO.4.1}] \\
p_{\mathrm{eff}}(p) &= \sum_C \mu_p(C)\, p_{D^-}(C) = 0 \implies w_{\mathrm{eff}}(p) = 0 && [\text{PR}] \quad \blacksquare
\end{aligned}\]

T.BO.4.3 [S_0,S_{\mathfrak{L}},S_{\mathrm{acc}}]
Stmt: \bigl( w_{D^+} = -1 \neq 0 = w_{D^-} \implies D^+ \neq D^- \bigr) \wedge \Bigl( \bigl\{ (S_0(\rho), S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} \Bigr) \wedge \Bigl( \forall S \subseteq \Gamma : n_{\mathcal{R}}(S) = 0 \implies S_{\mathfrak{L}}(S) = 0 \wedge \Delta S_0(S) = 0 \wedge \rho_{D^-}(S) = 0 \Bigr) \wedge \Bigl( \forall v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \le 3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 \Bigr) \wedge \Bigl( S_{\mathrm{acc}}(\mathcal{B}) \le \frac{A(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A(\partial\mathcal{B})}{4 G_N} \Bigr)
Proof:
\[\begin{aligned}
w_{D^+} = -1 \wedge w_{D^-} = 0 &\implies D^+ \neq D^- && [\text{T.BO.0.9}, \text{T.BO.4.2}] \\
\mathcal{E}_{++} = \mathbf{1}_{E_0} \oplus \mathbf{5}_{\hat{E}} \oplus \mathbf{1}_\Sigma \wedge m_H^2 > 0 &\implies \bigl\{ (S_0, S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} && [\text{T.QB.0.9}, \text{T.QB.2.1}, \text{T.BO.3.4}] \\
n_{\mathcal{R}}(S) = 0 &\implies S_{\mathfrak{L}}(S) = 0 \wedge \rho_{pq} = \rho_\circ \wedge \rho_{D^-}(S) = 0 && [\text{T.QB.2.1}, \text{T.BO.0.11}, \text{T.BO.4.2}] \\
n_{E_{\mathcal{R}}}(v) \le 3 &\implies |\Phi^{n(v)}| \le 2^3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 && [\text{T.QB.0.13}, \text{T.QB.0.15}] \\
\forall v \in \mathcal{Q} : \mathrm{dom}_\tau(v) \subseteq \{v\} \cup \{e \in E_{\mathcal{R}} : v \in \{s(e), t(e)\}\} &\wedge \mathcal{P}_M^{(n \le 3)} F_{D^-} \mathcal{P}_M^{(n \le 3)} = 0 \implies S_{\mathrm{acc}}(\mathcal{B}) \le S_{\partial\mathcal{B}} = \frac{A(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A(\partial\mathcal{B})}{4 G_N} && [\text{D.QB.1.2}, \text{T.BO.0.11}, \text{T.BO.4.1}] \quad \blacksquare
\end{aligned}\]

T.BO.4.4 [\mathfrak{S},\mathfrak{h}]
Stmt: \bigl( \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset \bigr) \wedge \Bigl( \forall \lambda \in \mathbb{R}_{>0} : \bigl( \mathfrak{h} \mapsto \lambda \mathfrak{h} \implies Q \mapsto \lambda^{k_Q} Q \wedge \forall q \in \{ C_{\mathfrak{q}}, n_{\max}, N_{\mathrm{c}}, N_{\mathrm{g}}, N_{\mathrm{pol}}, \rho, w_{D^+}, w_{D^-} \} : q \mapsto q \bigr) \Bigr) \wedge \Bigl( \Bigl[ (N_{\mathrm{c}} \neq 3) \vee (N_{\mathrm{g}} \neq 8) \vee \bigl( \exists C \in \mathfrak{C}(\mathcal{R}) : \mathcal{C}(U; C) = 0 \wedge \langle C | C \rangle \neq 0 \bigr) \vee \bigl( \exists c \in \mathcal{P}_{\mathcal{R}} : q_{\mathrm{EM}}(c) \notin \{-1,0,+1\} \bigr) \vee (m_A \neq 0) \vee (N_{\mathrm{pol}} \neq 2) \vee (\rho \neq 1) \vee (e \neq g\sin\theta_W) \vee (w_{D^+} \neq -1) \vee (w_{D^-} \neq 0) \vee \Bigl( S_{\partial\mathcal{B}} \neq \frac{A}{\mathfrak{h}^2}\ln 2 \Bigr) \vee \Bigl( \delta S_{\mathrm{g}} \neq \delta\Bigl(\frac{1}{2\kappa^2}\int_M d^4x\,\sqrt{-g}\,(R - 2\Lambda)\Bigr) \Bigr) \vee (\nabla^\mu T_{\mu\nu} \neq 0) \vee \bigl( \exists v \in \mathcal{Q}, \exists \mathfrak{h} > 0 : n_{E_{\mathcal{R}}}(v) \le 3 \wedge \kappa_{\mathrm{ind}}(v) = \infty \bigr) \vee \Bigl( S_{\mathrm{acc}}(\mathcal{B}) > \frac{A}{\mathfrak{h}^2}\ln 2 \Bigr) \Bigr] \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
(n_{\mathcal{R}} = 0 \wedge \forall (p,q) : \rho_{pq} = \rho_\circ) &\implies \rho_\circ \in \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \implies \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset && [\text{D.BO.4.2}, \text{T.QB.2.1}, \text{T.BO.0.6}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \wedge [q] = 0 &\implies (\mathfrak{h} \mapsto \lambda\mathfrak{h} \implies Q \mapsto \lambda^{k_Q} Q \wedge q \mapsto q) && [\text{T.BO.0.11}] \\
\Psi &:= \Bigl( N_{\mathrm{c}} = 3 \wedge N_{\mathrm{g}} = 8 \wedge (\forall C : \mathcal{C}(U; C) = 0 \implies \langle C | C \rangle = 0) \wedge (\forall c : q_{\mathrm{EM}}(c) \in \{-1,0,+1\}) \wedge m_A = 0 \wedge N_{\mathrm{pol}} = 2 \wedge \rho = 1 \wedge e = g\sin\theta_W \wedge w_{D^+} = -1 \wedge w_{D^-} = 0 \wedge S_{\partial\mathcal{B}} = \tfrac{A}{\mathfrak{h}^2}\ln 2 \wedge \delta S_{\mathrm{g}} = \delta\bigl(\tfrac{1}{2\kappa^2}\int \sqrt{-g}(R - 2\Lambda)\bigr) \wedge \nabla^\mu T_{\mu\nu} = 0 \wedge (\forall v : n_{E_{\mathcal{R}}}(v) \le 3 \implies \kappa_{\mathrm{ind}}(v) < \infty) \wedge S_{\mathrm{acc}}(\mathcal{B}) \le \tfrac{A}{\mathfrak{h}^2}\ln 2 \Bigr) && [\text{T.QB.0.15}, \text{T.BO.0.8–4.3}] \\
\Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \implies \Psi \Bigr) &\implies \Bigl( \neg \Psi \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr) && [\text{T.QB.1.7}, \text{PL}] \quad \blacksquare
\end{aligned}\]

D.FR.1.1 [\tilde{\omega},\mathcal{U}^{\mathrm{spin}},m_{\mathrm{pole}}^2]
Type: e_a \in \mathcal{T}^1_0(M) \wedge \omega_\mu{}^{ab} \in \mathcal{T}^0_1(M) \wedge \mathcal{U}_c^{\mathrm{spin}} \in \mathrm{SU}(2) \wedge \Theta_R : \mathcal{P}_\circ \to \mathbb{R} \wedge \hat{\mu}, \hat{\mu}' \in \mathbb{R}_{>0} \wedge m_{\mathrm{pole}}^2 : \mathcal{P}_\circ \to \mathbb{R}_{\ge 0}
Sema: g_{\mu\nu} e_a^\mu e_b^\nu = \delta_{ab} \wedge \omega_\mu{}^{ab} := e^a{}_\lambda \nabla_\mu e^{b\lambda} \wedge \tilde{\omega}_\mu := \tfrac{1}{4}\omega_\mu{}^{ab} \varepsilon_{abc} \sigma_c \wedge \mathcal{U}_c^{\mathrm{spin}} := \mathrm{P}\exp\Bigl( i \oint_c \tilde{\omega}_\mu\, dx^\mu \Bigr) \wedge \operatorname{tr}(\mathcal{U}_c^{\mathrm{spin}}) = 2\cos\Bigl(\frac{\Theta_R(c)}{2}\Bigr) \wedge \Lambda_c := \sum_{e \in c} \sqrt{\kappa_e} \wedge \ell_c := \mathfrak{h}\,\Lambda_c \wedge m_{\mathrm{pole}}^2(c) := \hat{\mu}'^2 \cdot 4\sin^2\Bigl(\frac{\Theta_R(c)}{4}\Bigr)

D.FR.1.2 [\Psi,\mathcal{U}^{(k)}]
Type: \Psi : \{ c \in \mathcal{P}_\circ : k(c) \in \tau \} \to \mathbf{Set} \wedge W_i^{(k)} \in \mathfrak{H}(\mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}})) \wedge \mathcal{U}_c^{(k)} \in \mathrm{End}(\mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}}))
Sema: k(c) := \frac{\Theta_{\mathcal{P}}(c)}{2} \wedge \Psi(c) := \mathrm{Sym}^{k(c)}(\mathcal{H}_{\mathsf{v}}) \subseteq \mathcal{H}_{\mathsf{v}}^{\otimes k(c)} \wedge \mathcal{U}_c^{(k)} := (\mathcal{U}_c^{\mathrm{spin}})^{\otimes k(c)}\big|_{\mathrm{Sym}^{k(c)}(\mathcal{H}_{\mathsf{v}})} \wedge W_i^{(k)} := \sum_{r=1}^{k} I_2^{\otimes (r-1)} \otimes \tfrac{1}{2}\sigma_i \otimes I_2^{\otimes (k-r)}\big|_{\mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}})}

D.FR.1.3 [Q_\gamma,\operatorname{ind}_B,\operatorname{nul},P_\gamma]
Type: Q_\gamma : \Gamma(N_\gamma)^2 \to \mathbb{R} \wedge \operatorname{ind}_B, \operatorname{nul} : \mathcal{P}_\circ \to \tau \wedge P_\gamma \in \mathrm{Sp}(2(n-1), \mathbb{R})
Sema: Q_\gamma(V, V) := \int_0^L \Bigl( |\nabla_{\dot{\gamma}} V|^2 - \langle R(V, \dot{\gamma})\dot{\gamma},\, V \rangle \Bigr) dt \wedge \operatorname{ind}_B(\gamma) := \max\{ \dim W : \forall V \in W \setminus \{0\} : Q_\gamma(V, V) < 0 \} \wedge \operatorname{nul}(\gamma) := \dim \ker Q_\gamma

T.FR.1.1 [\Gamma,d_{12},\kappa_0]
Stmt: \Bigl( \Gamma = c_1 \sqcup P \sqcup c_2 \sqcup \bar{P} \in \mathcal{P}_\circ \wedge \mathrm{Hol}(\Gamma) = \mathrm{Hol}(c_1) = \mathrm{Hol}(c_2) = 1 \wedge \mathcal{P}(\Gamma) = \Gamma \implies d_{12} := \Theta(P) \in \mathbb{Z} \wedge k(\Gamma) = k(c_1) + k(c_2) + d_{12} \Bigr) \wedge \Bigl( \forall e \in P : \kappa_e \in \mathbb{Z}_{\ge 1} \wedge |P| = m \implies \ell(P)^2 \le m\, d_{12}\, \mathfrak{h}^2 \wedge \bigl( \ell(P)^2 = m\, d_{12}\, \mathfrak{h}^2 \iff \forall e, e' \in P : \kappa_e = \kappa_{e'} \bigr) \Bigr) \wedge \Bigl( \nabla_{\dot{x}}\dot{x} = 0 \implies \frac{d}{d\lambda}(g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu) = 0 \wedge \exists \kappa_0 \in \mathbb{Z} : \forall e \in \gamma : \kappa_e = \kappa_0 \Bigr)
Proof:
\[\begin{aligned}
\Theta(\Gamma) = 2k(c_1) + 2k(c_2) + 2\Theta(P) \in 2\mathbb{Z} &\implies \Theta(P) \in \mathbb{Z} \wedge k(\Gamma) = \frac{\Theta(\Gamma)}{2} = k(c_1) + k(c_2) + d_{12} && [\text{T.BO.0.12}] \\
\Bigl( \sum_{e \in P} \sqrt{\kappa_e} \Bigr)^2 \le m \sum_{e \in P} \kappa_e = m\, d_{12} &\implies \ell(P)^2 \le m\, d_{12}\, \mathfrak{h}^2 && [\text{D.FR.1.1}, \text{AN}] \\
\frac{d}{d\lambda}(g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu) = 2 g_{\mu\nu}\dot{x}^\mu (\nabla_{\dot{x}}\dot{x})^\nu = 0 &\implies \exists \kappa_0 \in \mathbb{R} : \kappa_e = \kappa_0 + O(\mathfrak{h}) \implies \kappa_e = \kappa_0 \in \mathbb{Z} && [\text{T.BO.0.7}, \text{DG}] \quad \blacksquare
\end{aligned}\]

T.FR.1.2 [m_{\mathrm{pole}}^2,\mathbb{Q}(\sqrt{2},\sqrt{3},\cos\tfrac{\pi}{10})]
Stmt: \Bigl( \forall U = \cos\phi\, I_2 + i\sin\phi\,(\hat{n}\cdot\vec{\sigma}) \in \mathrm{SU}(2), \forall v \in \mathbb{C}^2 : \|v\| = 1 \implies \|(U - I_2)v\|^2 = 2 - 2\cos\phi = 4\sin^2\Bigl(\frac{\phi}{2}\Bigr) \Bigr) \wedge \Bigl( U = e^{iX} \wedge X = \vec{x}\cdot\vec{\sigma} \implies \|(U - I_2)v\|^2 = \|Xv\|^2 + O(|x|^4) \Bigr) \wedge \Bigl( m_{\mathrm{pole}}^2 = \hat{\mu}^2 \ell_c^2 G(c) \wedge m_{\mathrm{hid}} = \frac{L\ln 2}{\mathfrak{h}} \implies \frac{m_{\mathrm{pole}}^2}{m_{\mathrm{hid}}^2} = \frac{\hat{\mu}^2 \mathfrak{h}^4 G(c)}{(\ln 2)^2}\Bigl(\frac{\Lambda_c}{L}\Bigr)^2 \le \frac{\hat{\mu}^2 \mathfrak{h}^4 G(c)}{(\ln 2)^2}\bar{\kappa}(c) \Bigr) \wedge \Bigl( \bigl[ \mathbb{Q}\bigl(\sqrt{2}, \sqrt{3}, \cos\tfrac{\pi}{10}\bigr) : \mathbb{Q} \bigr] = 16 \Bigr)
Proof:
\[\begin{aligned}
(U - I_2)^\dagger (U - I_2) = 2I_2 - (U + U^\dagger) = (2 - 2\cos\phi) I_2 &\implies \|(U - I_2)v\|^2 = 2 - 2\cos\phi = 4\sin^2\Bigl(\frac{\phi}{2}\Bigr) && [\text{LA}, \text{AN}] \\
X^2 = |x|^2 I_2 \implies 2 - 2\cos|x| = |x|^2 + O(|x|^4) &= \|Xv\|^2 + O(|x|^4) && [\text{LA}, \text{AN}] \\
\frac{\hat{\mu}^2 (\mathfrak{h}\Lambda_c)^2 G(c)}{(L\ln 2/\mathfrak{h})^2} = \frac{\hat{\mu}^2 \mathfrak{h}^4 G(c)}{(\ln 2)^2}\Bigl(\frac{\Lambda_c}{L}\Bigr)^2 &\wedge \Lambda_c^2 \le L\,\Theta(c) \implies \Bigl(\frac{\Lambda_c}{L}\Bigr)^2 \le \bar{\kappa}(c) && [\text{D.FR.1.1}, \text{D.BO.0.5}, \text{AN}] \\
y := 2\cos\tfrac{\pi}{10} \implies y^4 - 5y^2 + 5 = 0 \wedge \sqrt{5} \notin \mathbb{Q}(\sqrt{2}, \sqrt{3}) &\implies \bigl[\mathbb{Q}(\sqrt{2}, \sqrt{3}, y) : \mathbb{Q}\bigr] = 4 \cdot 4 = 16 && [\text{AL}] \quad \blacksquare
\end{aligned}\]

T.FR.1.3 [\Psi,W_i^{(k)},m_{\mathrm{pole}}^2(m)]
Stmt: \Bigl( \bigl( R : \mathbb{Z} \to \tfrac{1}{2}\mathbb{Z} \wedge \forall a,b : R(a + b) = R(a) + R(b) \wedge R(1) = \tfrac{1}{2} \bigr) \iff \forall k \in \mathbb{Z} : R(k) = \frac{k}{2} \Bigr) \wedge \Bigl( \bigl[ k(c) \bigr] = +1 \neq 0 = \bigl[ \Theta_R(c) \bigr] \Bigr) \wedge \Bigl( \forall k \in \tau : \dim_{\mathbb{C}} \mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}}) = k + 1 \wedge \sum_{i=1}^{3} \bigl(W_i^{(k)}\bigr)^2 = \frac{k}{2}\Bigl(\frac{k}{2} + 1\Bigr) I_{k+1} \Bigr) \wedge \Bigl( \operatorname{spec}\bigl(\mathcal{U}_c^{(k)}\bigr) = \bigl\{ e^{i m \Theta_R(c) / 2} : m \in \{k, k-2, \dots, -k\} \bigr\} \wedge \forall m : \bigl\|(\mathcal{U}_c^{(k)} - I_{k+1})\psi_m\bigr\|^2 = 4\sin^2\Bigl(\frac{m\,\Theta_R(c)}{4}\Bigr) \Bigr) \wedge \Bigl( \mathrm{Sym}^{k_1}(\mathcal{H}_{\mathsf{v}}) \otimes \mathrm{Sym}^{k_2}(\mathcal{H}_{\mathsf{v}}) \cong \bigoplus_{j = |k_1 - k_2|/2}^{(k_1 + k_2)/2} \mathrm{Sym}^{2j}(\mathcal{H}_{\mathsf{v}}) \Bigr)
Proof:
\[\begin{aligned}
R(a + b) = R(a) + R(b) \wedge R(1) = \tfrac{1}{2} &\iff \forall k \in \mathbb{Z} : R(k) = k R(1) = \frac{k}{2} && [\text{AL}] \\
k(c) = \frac{1}{2\mathfrak{h}^2}\oint_c ds^2 \implies [k(c)] = -2[\mathfrak{h}] = +1 &\wedge [\Theta_R(c)] = 0 && [\text{T.BO.0.11}, \text{D.FR.1.1}] \\
\sum_{i=1}^{3} \bigl(W_i^{(k)}\bigr)^2 = \frac{k}{2}\Bigl(\frac{k}{2} + 1\Bigr) I_{k+1} &\wedge \operatorname{spec}\bigl(\mathcal{U}_c^{(k)}\bigr) = \{ e^{i m \Theta_R / 2} \} && [\text{D.FR.1.2}, \text{GT}] \\
|e^{i m \Theta_R / 2} - 1|^2 = 2 - 2\cos\Bigl(\frac{m\Theta_R}{2}\Bigr) &= 4\sin^2\Bigl(\frac{m\Theta_R}{4}\Bigr) && [\text{T.FR.1.2}, \text{AN}] \\
\mathrm{Sym}^{k_1}(\mathbb{C}^2) \otimes \mathrm{Sym}^{k_2}(\mathbb{C}^2) &\cong \bigoplus_{j = |k_1 - k_2|/2}^{(k_1 + k_2)/2} \mathrm{Sym}^{2j}(\mathbb{C}^2) && [\text{GT}] \quad \blacksquare
\end{aligned}\]

T.FR.1.4 [\iota_\Sigma^{\mathrm{cor}},\iota_\Sigma^{\mathrm{sep}}]
Stmt: \Bigl( \forall N \ge 4, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}\bigl(\mathfrak{su}(N),\, \mathcal{K}_{\mathrm{pair}}^{\mathrm{obs}} \oplus \mathcal{K}_{\mathrm{stack}}^{\mathrm{obs}}\bigr) : \varphi = 0 \Bigr) \wedge \Bigl( \forall w \in \mathcal{Q} : n_{E_{\mathcal{R}}}(w) = 3 \implies \iota_3\bigl(\tfrac{1}{2}(\lambda_1 + i\lambda_2)\bigr) = E_{12} \Bigr) \wedge \Bigl( \dim_{\mathbb{R}} \mathcal{K}^{(\mathrm{EM})} = 1 \implies \dim_{\mathbb{R}} \operatorname{im}(\iota_\Sigma^{\mathrm{sep}}) = 1 \Bigr)
Proof:
\[\begin{aligned}
\dim\mathcal{K}_{\mathrm{pair}}^{\mathrm{obs}} = 5 + 1 + 3 = 9 \wedge \dim\mathcal{K}_{\mathrm{stack}}^{\mathrm{obs}} = 1 + 8 = 9 &\wedge [\mathcal{K}_{\mathrm{pair}}^{\mathrm{obs}}, \mathcal{K}_{\mathrm{stack}}^{\mathrm{obs}}] = \{0\} && [\text{T.QB.1.4}, \text{T.FR.0.4}] \\
N \ge 4 \implies \dim\mathfrak{su}(N) = N^2 - 1 \ge 15 > 9 &\wedge \forall I \triangleleft \mathfrak{su}(N) : (I = \{0\} \vee I = \mathfrak{su}(N)) \implies \varphi = 0 && [\text{GT}, \text{T.BO.4.1}] \\
\tfrac{1}{2}(\lambda_1 + i\lambda_2) = \tfrac{1}{2}\bigl((E_{12} + E_{21}) + (E_{12} - E_{21})\bigr) = E_{12} &\wedge \dim\mathcal{K}^{(\mathrm{EM})} = 1 \implies \dim\operatorname{im}(\iota_\Sigma^{\mathrm{sep}}) = 1 && [\text{D.BO.1.2}, \text{T.BO.2.1}] \quad \blacksquare
\end{aligned}\]

T.FR.1.5 [\operatorname{ind}_B,P_\gamma]
Stmt: \Bigl( M_0 := S^2(R) \times S^1(2R) \wedge \gamma_A(t) := (\cos\tfrac{t}{R}, \sin\tfrac{t}{R}, 0, 0)\ (t \in [0, 4\pi R]) \wedge \gamma_B(t) := (0, 0, 1, \tfrac{t}{2R})\ (t \in [0, 4\pi R]) \implies \ell(\gamma_A) = \ell(\gamma_B) = 4\pi R \wedge \operatorname{ind}_B(\gamma_A) = 3 \neq 0 = \operatorname{ind}_B(\gamma_B) \wedge \operatorname{nul}(\gamma_A) = 4 \wedge \operatorname{nul}(\gamma_B) = 3 \wedge P_{\gamma_A} = I_2 \wedge P_{\gamma_B} = \begin{pmatrix} 1 & 4\pi R \\ 0 & 1 \end{pmatrix} \wedge \bigl( \mathfrak{h} = \tfrac{2\pi R}{N} \implies w(\gamma_A) = w(\gamma_B) = +1 \bigr) \Bigr) \wedge \Bigl( M \cong S^2 \wedge K \ge 0 \wedge K \not\equiv 0 \implies \forall \gamma \in \mathcal{P}_\circ(M) : (\nabla_{\dot{\gamma}}\dot{\gamma} = 0 \implies \operatorname{ind}_B(\gamma) \ge 1) \Bigr)
Proof:
\[\begin{aligned}
\ell(\gamma_A) = 2(2\pi R) = 4\pi R = \ell(\gamma_B) &\wedge \lambda_n(\gamma_A) = \Bigl(\frac{n^2}{4} - 1\Bigr)\frac{1}{R^2} \implies \operatorname{ind}_B(\gamma_A) = |\{ n \in \mathbb{Z} : |n| < 2 \}| = 3 && [\text{D.FR.1.3}, \text{DG}] \\
R(\cdot, \dot{\gamma}_B)\dot{\gamma}_B = 0 &\implies Q_{\gamma_B}(V, V) = \int_0^{4\pi R} |V'|^2 dt \ge 0 \implies \operatorname{ind}_B(\gamma_B) = 0 \wedge P_{\gamma_B} = \begin{pmatrix} 1 & 4\pi R \\ 0 & 1 \end{pmatrix} && [\text{D.FR.1.3}, \text{DG}] \\
\mathfrak{h} = \frac{2\pi R}{N} \implies \delta h = \Theta = 2N \in 2\mathbb{Z} \wedge \sigma \equiv +1 &\implies w(\gamma_A) = (-1)^{2N} = +1 = w(\gamma_B) && [\text{D.QB.1.6}, \text{T.BO.0.12}] \\
M \cong S^2 \wedge K \ge 0 \wedge K \not\equiv 0 &\implies \forall \gamma : (\nabla_{\dot{\gamma}}\dot{\gamma} = 0 \implies \operatorname{ind}_B(\gamma) \ge 1) && [\text{DG}] \quad \blacksquare
\end{aligned}\]
D.FR.2.1 [\Gamma_S,Z_\Gamma,B_\Gamma,F_\Gamma,p^*_\Gamma]
Type: E_{\mathrm{dir}}(\Gamma) \subseteq \mathbb{V}^2 \setminus \Delta_{\mathbb{V}} \wedge \operatorname{cov}_R : E_{\mathrm{dir}}(\Gamma) \to \{0,1,2\} \wedge Z_\Gamma \in \mathbb{Z} \wedge B_\Gamma, F_\Gamma, L_\Gamma : [0,1] \to [0,1] \wedge p^*_\Gamma \in (0,1)
Sema: \mathcal{C}_R := \{ v \in V_\Gamma : \tau_R(v) = (1,1) \} \wedge \operatorname{cov}_R(e) := |\{ s(e), t(e) \} \cap \mathcal{C}_R| \wedge Z_\Gamma := \sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} \sum_{\sigma \in \{\pm 1\}^R} (-1)^{|R|} \Bigl( \prod_{e \in R} \sigma_e \Bigr) (-1)^{\aleph(\sigma, R)} \wedge B_\Gamma(p) := \sum_{R : \forall v : k_v(R) \le 3} p^{|R|} (1 - p)^{|E_{\mathrm{dir}}(\Gamma)| - |R|} \wedge F_\Gamma(p) := p^{|E_{\mathrm{dir}}(\Gamma)|} \wedge L_\Gamma(p) := 1 - B_\Gamma(p) \wedge B_\Gamma(p^*_\Gamma) := F_\Gamma(p^*_\Gamma)

D.FR.2.2 [Z_\Gamma^{E1},Z_\Gamma^{E2},\Omega_{\mathcal{O}},m_A,m_B]
Type: N_{E1}, N_{E2} : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \tau \wedge Z_\Gamma^{E1}, Z_\Gamma^{E2} \in \mathbb{Z} \wedge \Omega_{\mathcal{O}} \in \tau_+ \wedge m_A, m_B \in \mathbb{R}
Sema: N_{E1}(R) := \bigl|\{ D : R = \bigsqcup_{c \in D} E(c) \wedge \forall c \in D : (|E(c)| = 2 \wedge s(c) \neq t(c)) \}\bigr| \wedge R_{\mathrm{hh}} := \{ e \in R : \{s(e), t(e)\} \cap \mathcal{C}_R = \emptyset \} \wedge N_{E2}(R) := N_{E1}(R_{\mathrm{hh}}) \cdot \mathbf{1}_{\forall e \in R : \operatorname{cov}_R(e) \le 1} \cdot \mathbf{1}_{\forall v \in \mathcal{C}_R : s(e_\leftarrow(v)) \neq t(e_\rightarrow(v))} \wedge Z_\Gamma^{E1} := \sum_R N_{E1}(R)\, 2^{|R|} \wedge Z_\Gamma^{E2} := \sum_R N_{E2}(R)\, 2^{|R|} \wedge \Omega_{\mathcal{O}} := |\operatorname{Aut}(\Gamma) \cdot R| \wedge m_A(\mathcal{O}) := \frac{|R| \ln 2}{\mathfrak{h}} \wedge m_B(\mathcal{O}) := \frac{(|R| - \alpha \ln \Omega_{\mathcal{O}})\ln 2}{\mathfrak{h}}

T.FR.2.1 [\Sigma_{P_n},\bar{K}A]
Stmt: \Bigl( \forall n \ge 3 : m_{\mathrm{hid}}(\Sigma_{P_n}) = \frac{2n\ln 2}{\mathfrak{h}} \wedge \beta_1(\Sigma_{P_n}) = n + 1 \Bigr) \wedge \Bigl( \sum_{i=1}^{n} \alpha_i = (n - 2)\pi + \bar{K} A \wedge (\forall i : \alpha_i < \pi) \implies \bar{K} A < 2\pi \Bigr) \wedge \Bigl( \forall n \in \tau_+ : f_{\mathrm{adm}}(n + 1, p) = f_{\mathrm{adm}}(n, p) - \binom{n}{3} p^4 (1 - p)^{n - 3} \Bigr)
Proof:
\[\begin{aligned}
|E_{\mathrm{dir}}(P_n)| = 2n \wedge |V(P_n)| = n &\implies m_{\mathrm{hid}}(\Sigma_{P_n}) = \frac{2n\ln 2}{\mathfrak{h}} \wedge \beta_1(\Sigma_{P_n}) = 2n - n + 1 = n + 1 && [\text{T.FR.0.2}, \text{GT}] \\
\sum_{i=1}^{n} (\pi - \alpha_i) + \bar{K} A = 2\pi &\implies \sum_{i=1}^{n} \alpha_i = (n - 2)\pi + \bar{K} A < n\pi \implies \bar{K} A < 2\pi && [\text{DG}] \\
\mathbb{P}(\mathrm{Bin}(n+1, p) \le 3) &= \mathbb{P}(\mathrm{Bin}(n, p) \le 3) - p\,\mathbb{P}(\mathrm{Bin}(n, p) = 3) = f_{\mathrm{adm}}(n, p) - \binom{n}{3} p^4 (1 - p)^{n - 3} && [\text{D.BO.4.1}, \text{PR}] \quad \blacksquare
\end{aligned}\]

T.FR.2.2 [Z_\Gamma,\operatorname{cov}_R]
Stmt: \Bigl( \forall v \in \mathcal{C}_R : (-1)^{\aleph_v} = \sigma_{e_\leftarrow(v)} \sigma_{e_\rightarrow(v)} \Bigr) \wedge \Bigl( \sum_{\sigma \in \{\pm 1\}^R} (-1)^{|R|} \Bigl(\prod_{e \in R} \sigma_e\Bigr) (-1)^{\aleph(\sigma, R)} = \begin{cases} 4^{|\mathcal{C}_R|} & \forall e \in R : \operatorname{cov}_R(e) = 1 \\ 0 & \exists e \in R : \operatorname{cov}_R(e) \in \{0, 2\} \end{cases} \Bigr) \wedge \Bigl( Z_{\mathrm{byp}}^{\pm}(v, n_{\mathrm{in}}, n_{\mathrm{out}}) = 1 + 4 n_{\mathrm{in}} n_{\mathrm{out}} \wedge Z_{\mathrm{lock}}^{\pm}(v) = 0 \Bigr) \wedge \Bigl( Z_{\mathrm{byp}}^{\pm}(K_4) = 1057 \wedge Z_{\mathrm{lock}}^{\pm}(K_4) = 448 \wedge Z_{\mathrm{byp}}^{\pm}(Q_3) = 1109313 \wedge Z_{\mathrm{lock}}^{\pm}(Q_3) = 1150848 \Bigr)
Proof:
\[\begin{aligned}
\sigma_\leftarrow, \sigma_\rightarrow \in \{\pm 1\} &\implies (-1)^{|\sigma_\rightarrow - \sigma_\leftarrow|/2} = \sigma_\leftarrow \sigma_\rightarrow && [\text{D.QB.1.4}, \text{T.QB.0.13}] \\
w(R, \sigma) = (-1)^{|R|} \prod_{e \in R} \sigma_e^{1 + \operatorname{cov}_R(e)} &\implies \Bigl( \exists e : \operatorname{cov}_R(e) \in \{0,2\} \implies \sum_\sigma w = 0 \Bigr) \wedge \Bigl( \forall e : \operatorname{cov}_R(e) = 1 \implies |R| = 2|\mathcal{C}_R| \wedge \sum_\sigma w = 2^{2|\mathcal{C}_R|} = 4^{|\mathcal{C}_R|} \Bigr) && [\text{D.FR.2.1}, \text{CM}] \\
\mathcal{Z}_{K_4}(y) = 1 + 24y + 72y^2 + 4y^3 &\implies Z_{\mathrm{byp}}^{\pm}(K_4) = 1 + 96 + 960 = 1057 \wedge Z_{\mathrm{lock}}^{\pm}(K_4) = 192 + 256 = 448 && [\text{D.FR.2.1}, \text{CM}] \quad \blacksquare
\end{aligned}\]

T.FR.2.3 [p^*_\Gamma,p^*_\infty]
Stmt: \Bigl( \max_{v \in V_\Gamma} n(v) \ge 4 \implies \exists!\, p^*_\Gamma \in (0, 1) : B_\Gamma(p^*_\Gamma) = F_\Gamma(p^*_\Gamma) \Bigr) \wedge \Bigl( T(t)_{s, s'} := t^{|s'|} \mathbf{1}_{|s| + |s'| \le 3} \implies \det(x I_4 - T(t)) = x^2\bigl(x^2 - (1 + 2t)x - t^2(1 + 2t)\bigr) \wedge \lim_{n \to \infty} p^*_{P_n} = \sqrt{\frac{2}{3}} \Bigr)
Proof:
\[\begin{aligned}
B_\Gamma(0) - F_\Gamma(0) = 1 > 0 \wedge B_\Gamma(1) - F_\Gamma(1) = -1 < 0 &\wedge B_\Gamma'\big|_{(0,1)} < 0 < F_\Gamma'\big|_{(0,1)} \implies \exists!\, p^*_\Gamma \in (0, 1) && [\text{D.FR.2.1}, \text{AN}] \\
\lambda_{\max}(s) = s^2 \wedge s^2 - 4s - 2 = 0 &\implies s = 2 + \sqrt{6} \implies p^*_\infty = \frac{s}{1 + s} = \frac{2 + \sqrt{6}}{3 + \sqrt{6}} = \sqrt{\frac{2}{3}} && [\text{LA}, \text{AL}] \quad \blacksquare
\end{aligned}\]

T.FR.2.4 [\partial_2,Z_1,\mathrm{Cut}]
Stmt: \Bigl( \partial_2 : \mathbb{F}_2^F \to \mathbb{F}_2^E \implies \operatorname{im}(\partial_2) = Z_1 = \ker(\partial_1) \wedge \ker(\partial_2) = \Bigl\{ 0, \sum_{f} f \Bigr\} \wedge \forall z \in Z_1 : |\partial_2^{-1}(z)| = 2 \Bigr) \wedge \Bigl( q := 1 - 2p \wedge j := \dim_{\mathbb{F}_2}(Z_1 \cap \mathrm{Cut}) \implies \mathbb{P}_p(R \in Z_1) = 2^{-(V-1)} \sum_{c \in \mathrm{Cut}} q^{|c|} \wedge \mathbb{P}_p(R \in Z_1 + \mathrm{Cut}) = 2^{-j} \sum_{u \in Z_1 \cap \mathrm{Cut}} q^{|u|} \Bigr)
Proof:
\[\begin{aligned}
\dim\operatorname{im}(\partial_2) = F - 1 = \beta_1 = \dim Z_1 \wedge \operatorname{im}(\partial_2) \subseteq Z_1 &\implies \operatorname{im}(\partial_2) = Z_1 \wedge |\ker(\partial_2)| = 2 && [\text{LA}, \text{GT}] \\
Z_1 = \mathrm{Cut}^\perp \wedge (Z_1 + \mathrm{Cut})^\perp = Z_1 \cap \mathrm{Cut} &\implies \mathbb{P}_p(R \in C^\perp) = \frac{1}{|C|} \sum_{c \in C} (1 - 2p)^{|c|} && [\text{CM}, \text{LA}] \quad \blacksquare
\end{aligned}\]

T.FR.2.5 [N_{E1},N_{E2}]
Stmt: \Bigl( \forall R \subseteq E_{\mathrm{dir}}(\Gamma) : N_{E2}(R) \le N_{E1}(R) \Bigr) \wedge \Bigl( \mathcal{C}_R = \emptyset \implies N_{E2}(R) = N_{E1}(R) \Bigr) \wedge \Bigl( N_{E1}(\Sigma_{P_L}\ \text{floor}) = \begin{cases} 4 & L \in 2\mathbb{Z} \\ 0 & L \in 2\mathbb{Z} + 1 \end{cases} \Bigr) \wedge \Bigl( \sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} 2^{|R|} = 3^{|E_{\mathrm{dir}}(\Gamma)|} \Bigr)
Proof:
\[\begin{aligned}
M \mapsto \bigl\{ \{e_\leftarrow(v), e_\rightarrow(v)\} : v \in \mathcal{C}_R \bigr\} \sqcup D_{R_{\mathrm{hh}}} &\implies N_{E2}(R) \le N_{E1}(R) \wedge (\mathcal{C}_R = \emptyset \implies R_{\mathrm{hh}} = R \implies N_{E2}(R) = N_{E1}(R)) && [\text{D.FR.2.2}, \text{CM}] \\
\forall v \in V(P_L) : \tau(v) = (2,2) \wedge \mathrm{FF} + \mathrm{BB} &\implies L = 2\,\#\mathrm{FF} \implies \bigl( L \in 2\mathbb{Z} \implies N = 2 \cdot 2 = 4 \bigr) \wedge \bigl( L \in 2\mathbb{Z} + 1 \implies N = 0 \bigr) && [\text{D.FR.2.2}, \text{CM}] \\
\sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} 2^{|R|} &= \sum_{k=0}^{|E_{\mathrm{dir}}|} \binom{|E_{\mathrm{dir}}|}{k} 2^k = (1 + 2)^{|E_{\mathrm{dir}}|} = 3^{|E_{\mathrm{dir}}(\Gamma)|} && [\text{CM}] \quad \blacksquare
\end{aligned}\]

T.FR.2.6 [m_A,|\mathcal{C}_R|]
Stmt: \Bigl( \forall R \subseteq E_{\mathrm{dir}}(\Gamma) : (\forall e \in R : \operatorname{cov}_R(e) = 1) \implies |R| = 2|\mathcal{C}_R| \wedge |\mathcal{C}_R| \le |V_\Gamma| \wedge \Bigl( \forall v : k_v(R) \le 3 \implies |\mathcal{C}_R| \le \frac{3|V_\Gamma|}{4} \Bigr) \Bigr) \wedge \Bigl( \forall \mathcal{O}_1, \mathcal{O}_2 : \frac{m_A(\mathcal{O}_2)}{m_A(\mathcal{O}_1)} \le |V_\Gamma| \Bigr)
Proof:
\[\begin{aligned}
2|R| = \sum_{v \in V_\Gamma} k_v(R) \le 3|V_\Gamma| \wedge |R| = 2|\mathcal{C}_R| &\implies |\mathcal{C}_R| \le \frac{3|V_\Gamma|}{4} \wedge |\mathcal{C}_R| \le |V_\Gamma| && [\text{D.FR.2.1}, \text{T.FR.2.2}] \\
|\mathcal{C}_R| \ge 1 &\implies \frac{m_A(\mathcal{O}_2)}{m_A(\mathcal{O}_1)} = \frac{|\mathcal{C}_{R_2}|}{|\mathcal{C}_{R_1}|} \le |V_\Gamma| && [\text{D.FR.2.2}] \quad \blacksquare
\end{aligned}\]

D.FR.3.1 [D_{\mathrm{pl}},\Theta_{\mathrm{pl}}]
Type: \delta_{\mathrm{pl}} : \mathbf{Sol} \to \mathbb{R}_{>0} \wedge \Theta_{\mathrm{pl}} : \mathbf{Sol} \times \tau_+ \to \mathbb{R}_{\ge 0} \wedge D_{\mathrm{pl}} : \mathbf{Sol} \times \tau_+ \to \mathbb{R}_{\ge 0}
Sema: \mathbf{Sol} := \{ \mathrm{tet}, \mathrm{cub}, \mathrm{oct}, \mathrm{dod}, \mathrm{ico} \} \wedge \delta_{\mathrm{pl}}(\mathrm{tet}) := \tfrac{4\pi}{3} \wedge \delta_{\mathrm{pl}}(\mathrm{cub}) := \tfrac{2\pi}{3} \wedge \delta_{\mathrm{pl}}(\mathrm{oct}) := \tfrac{2\pi}{3} \wedge \delta_{\mathrm{pl}}(\mathrm{dod}) := \tfrac{\pi}{5} \wedge \delta_{\mathrm{pl}}(\mathrm{ico}) := \tfrac{\pi}{5} \wedge \Theta_{\mathrm{pl}}(S, m) := m\,\delta_{\mathrm{pl}}(S) \wedge D_{\mathrm{pl}}(S, m) := 4\sin^2\Bigl(\frac{\Theta_{\mathrm{pl}}(S, m)}{4}\Bigr)

D.FR.3.2 [\mathbf{SM}_{\mathrm{aud}},\Delta_{\mathrm{SM}}]
Type: \mathbf{SM}_{\mathrm{aud}} : \mathbf{Set} \wedge \Delta_{\mathrm{SM}} : \mathbb{R}_{>0}^3 \times \mathbb{R}_{>0}^3 \to \mathbb{R}_{\ge 1}
Sema: \Delta_{\mathrm{SM}}\bigl((r_1, r_2, r_3), (s_1, s_2, s_3)\bigr) := \max\Bigl( \frac{r_2}{s_2},\, \frac{r_3}{s_3} \Bigr)
D.FR.3.1 [D_{\mathrm{pl}},\Theta_{\mathrm{pl}}]
Type: \delta_{\mathrm{pl}} : \mathbf{Sol} \to \mathbb{R}_{>0} \wedge \Theta_{\mathrm{pl}} : \mathbf{Sol} \times \tau_+ \to \mathbb{R}_{\ge 0} \wedge D_{\mathrm{pl}} : \mathbf{Sol} \times \tau_+ \to \mathbb{R}_{\ge 0}
Sema: \mathbf{Sol} := \{ \mathrm{tet}, \mathrm{cub}, \mathrm{oct}, \mathrm{dod}, \mathrm{ico} \} \wedge \delta_{\mathrm{pl}}(\mathrm{tet}) := \tfrac{4\pi}{3} \wedge \delta_{\mathrm{pl}}(\mathrm{cub}) := \tfrac{2\pi}{3} \wedge \delta_{\mathrm{pl}}(\mathrm{oct}) := \tfrac{2\pi}{3} \wedge \delta_{\mathrm{pl}}(\mathrm{dod}) := \tfrac{\pi}{5} \wedge \delta_{\mathrm{pl}}(\mathrm{ico}) := \tfrac{\pi}{5} \wedge \Theta_{\mathrm{pl}}(S, m) := m\,\delta_{\mathrm{pl}}(S) \wedge D_{\mathrm{pl}}(S, m) := 4\sin^2\Bigl(\frac{\Theta_{\mathrm{pl}}(S, m)}{4}\Bigr)

D.FR.3.2 [\mathbf{SM}_{\mathrm{aud}},\Delta_{\mathrm{SM}}]
Type: \mathbf{SM}_{\mathrm{aud}} : \mathbf{Set} \wedge \Delta_{\mathrm{SM}} : \mathbb{R}_{>0}^3 \times \mathbb{R}_{>0}^3 \to \mathbb{R}_{\ge 1}
Sema: \Delta_{\mathrm{SM}}\bigl((r_1, r_2, r_3), (s_1, s_2, s_3)\bigr) := \max\Bigl( \frac{r_2}{s_2},\, \frac{r_3}{s_3} \Bigr)
D.FR.4.1 [\mathfrak{C}_{\mathrm{fam}},\mathfrak{C}_{\nu}]
Type: \mathfrak{C}_{\mathrm{fam}}, \mathfrak{C}_{\nu} \in \mathfrak{H}(\mathcal{H}_{\mathfrak{s}}^{(3)}) \wedge \mu_{\mathrm{fam}}, \mu_{\nu} \in \mathbb{R}_{>0}
Sema: \mathfrak{C}_{\mathrm{fam}} := \mu_{\mathrm{fam}}\operatorname{diag}(1, \omega, \omega^2) \wedge \omega^3 = 1 \wedge \omega \neq 1 \wedge \mathfrak{C}_{\nu} := \mu_{\nu}\operatorname{diag}(1, \lambda_\nu, \lambda_\nu^2)
D.FR.4.1 [\mathfrak{C}_{\mathrm{fam}},\mathfrak{C}_{\nu}]
Type: \mathfrak{C}_{\mathrm{fam}}, \mathfrak{C}_{\nu} \in \mathfrak{H}(\mathcal{H}_{\mathfrak{s}}^{(3)}) \wedge \mu_{\mathrm{fam}}, \mu_{\nu} \in \mathbb{R}_{>0}
Sema: \mathfrak{C}_{\mathrm{fam}} := \mu_{\mathrm{fam}}\operatorname{diag}(1, \omega, \omega^2) \wedge \omega^3 = 1 \wedge \omega \neq 1 \wedge \mathfrak{C}_{\nu} := \mu_{\nu}\operatorname{diag}(1, \lambda_\nu, \lambda_\nu^2)
