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

M.BT.0.1 [\mathrm{PA}]
Stmt: \forall X, \forall a \in X, \forall f : X \to X : \exists!\, g : \tau \to X : \bigl( g(\tau_0) = a \wedge \forall t \in \tau : g({}^+t) = f(g(t)) \bigr)
Proof: \[\begin{aligned} \forall P \subseteq \tau : \bigl( \tau_0 \in P \wedge \forall t \in \tau : (t \in P \implies {}^+t \in P) \bigr) &\implies P = \tau && [\text{A.3}] \\ g_1(\tau_0) = g_2(\tau_0) = a \wedge \forall t \in \tau : \bigl( g_1(t) = g_2(t) \implies g_1({}^+t) = f(g_1(t)) = f(g_2(t)) = g_2({}^+t) \bigr) &\implies \{ t \in \tau : g_1(t) = g_2(t) \} = \tau && [\text{A.3}] \\ g(\tau_0) = a \wedge \forall t \in \tau : g({}^+t) = f(g(t)) &\implies \exists!\, g : \tau \to X && [\text{M.BT.0.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1017/cbo9781139237314

D.BT.0.1 [\leftrightarrow]
Type: (\leftrightarrow) : \mathfrak{E} \times \mathfrak{E} \to \mathfrak{E}
Sema:
a \leftrightarrow b := \mathcal{K} \Delta (a \Delta b)
Basis: \text{A.1}

D.BT.0.2 [\neg]
Type: (\neg) : \mathfrak{E} \to \mathfrak{E}
Sema:
\neg a := \mathcal{K} \Delta a
Basis: \text{A.1}

D.BT.0.3 [\wedge]
Type: (\wedge) : \mathfrak{E} \times \mathfrak{E} \to \mathfrak{E}
Sema:
a \wedge b := a \cap b
Basis: \text{A.1}

D.BT.0.4 [\subseteq,\cup]
Type: (\subseteq), (\subset) \subseteq \mathfrak{E} \times \mathfrak{E} \wedge (\cup) : \mathfrak{E} \times \mathfrak{E} \to \mathfrak{E}
Sema:
(a \subseteq b :\iff a \cap b = a) \wedge (a \subset b :\iff a \subseteq b \wedge a \neq b) \wedge (a \cup b := a \Delta b \Delta (a \cap b))
Basis: \text{A.1}, \text{D.BT.0.3}

D.BT.0.5 [+,\cdot,\le,\tau_+]
Type: (+), (\cdot) : \tau \times \tau \to \tau \wedge (\le), (<) \subseteq \tau \times \tau \wedge \tau_+ \subset \tau
Sema:
\forall t,s \in \tau : \bigl( t + \tau_0 := t \wedge t + {}^+s := {}^+(t + s) \wedge t \cdot \tau_0 := \tau_0 \wedge t \cdot {}^+s := (t \cdot s) + t \wedge (t \le s :\iff \exists u \in \tau : t + u = s) \wedge (t < s :\iff t \le s \wedge t \neq s) \bigr) \wedge \tau_+ := \tau \setminus \{\tau_0\}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}

D.BT.0.6 [|\cdot|]
Type: |\cdot| : \mathfrak{E}_{<\omega} \to \tau
Sema:
|\emptyset| := \tau_0 \wedge \Bigl[ \bigl( a = e_1 \Delta e_2 \Delta \cdots \Delta e_k \wedge \forall j : e_j \in \mathbb{E} \wedge \forall r \neq s : e_r \neq e_s \bigr) \implies |a| := k \Bigr]
Basis: \text{A.1}, \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}

D.BT.0.7 [\Gamma,\nu_{\mathcal{R}}]
Type: \Gamma : \tau \to \mathbf{Set} \times \mathbf{Set} \wedge \nu_{\mathcal{R}} : \tau \to \tau
Sema:
\forall t \in \tau : \Bigl( E(t) := \{ \pi(e) : e \in \mathbb{E} \wedge e \subseteq \mathfrak{L}(t) \} \wedge \Gamma(t) := (\mathbb{V}, E(t)) \wedge \nu_{\mathcal{R}}(t) := |\mathcal{R}(t) \cap \neg \mathfrak{L}(t)| \Bigr)
Basis: \text{A.3}, \text{D.BT.0.2}, \text{D.BT.0.3}, \text{D.BT.0.4}

D.BT.0.8 [\Xi_k]
Type: \partial_E^{\leftarrow}, \partial_E^{\rightarrow}, n_E : \mathbb{V} \to \tau \wedge \tau_V : \mathbb{V} \to \tau \times \tau \wedge \Xi : \tau \to \mathbf{Set}
Sema:
\forall E \subseteq (\mathbb{V} \times \mathbb{V}) \setminus \Delta_{\mathbb{V}}, \forall v \in \mathbb{V} : \Bigl( \partial_E^{\leftarrow}(v) := |\{ u \in \mathbb{V} : (u,v) \in E \}| \wedge \partial_E^{\rightarrow}(v) := |\{ u \in \mathbb{V} : (v,u) \in E \}| \wedge \tau_V(v) := (\partial_E^{\leftarrow}(v), \partial_E^{\rightarrow}(v)) \wedge n_E(v) := \partial_E^{\leftarrow}(v) + \partial_E^{\rightarrow}(v) \Bigr) \wedge \Xi_k := \{ (a,b) \in \tau^2 : a + b = k \}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}

D.BT.0.9 [S_\Xi]
Type: S_\Xi : \tau_+ \to \tau_+
Sema:
\forall n \in \tau_+ : S_\Xi(n) := \sum_{k=1}^{n} |\Xi_k| \cdot |\Phi_0|^k
Basis: \text{A.2}, \text{A.3}, \text{D.BT.0.5}, \text{D.BT.0.6}, \text{D.BT.0.8}

T.BT.0.1 [\mathfrak{E}]
Stmt: \bigl( \forall a,b \in \mathfrak{E} : \emptyset \Delta a = a \wedge a \Delta b = b \Delta a \wedge a \cap b = b \cap a \wedge a \cap \emptyset = \emptyset \bigr) \wedge \bigl( \forall t \in \tau : \mathfrak{L}({}^+t) = \mathfrak{L}(t) \cup \mathcal{R}(t) \wedge \mathfrak{L}(t) \subseteq \mathfrak{L}({}^+t) \wedge |\mathfrak{L}({}^+t)| = |\mathfrak{L}(t)| + \nu_{\mathcal{R}}(t) \bigr) \wedge \bigl( \forall a \in \mathfrak{E} : a \subseteq \mathfrak{L} \implies a \cap \infty_{\mathfrak{E}} = \emptyset \bigr) \wedge \bigl( \mathfrak{L} \cup \infty_{\mathfrak{E}} = \mathcal{K} \bigr)
Proof: \[\begin{aligned} \emptyset \Delta a &= (a \Delta a) \Delta a = a \Delta (a \Delta a) = a \Delta \emptyset = a && [\text{A.1}] \\ (a \Delta b) \Delta (a \Delta b) &= \emptyset \implies a \Delta ((a \Delta b) \Delta (a \Delta b)) = a \implies b \Delta (a \Delta b) = a && [\text{A.1}] \\ &\implies b \Delta (b \Delta (a \Delta b)) = b \Delta a \implies a \Delta b = b \Delta a && [\text{A.1}] \\ a \Delta b &= (a \Delta b) \cap (a \Delta b) = (a \Delta b) \Delta (b \cap a) \Delta (a \cap b) \implies a \cap b = b \cap a && [\text{A.1}] \\ a \cap \emptyset &= a \cap (a \Delta a) = (a \cap a) \Delta (a \cap a) = \emptyset && [\text{A.1}] \\ \mathfrak{L}({}^+t) &= \mathfrak{L}(t) \Delta (\mathcal{R}(t) \cap (\mathcal{K} \Delta \mathfrak{L}(t))) = \mathfrak{L}(t) \Delta \mathcal{R}(t) \Delta (\mathcal{R}(t) \cap \mathfrak{L}(t)) = \mathfrak{L}(t) \cup \mathcal{R}(t) && [\text{A.3}, \text{D.BT.0.4}] \\ \mathfrak{L}(t) \cap \mathfrak{L}({}^+t) &= \mathfrak{L}(t) \Delta (\mathfrak{L}(t) \cap \mathcal{R}(t)) \Delta (\mathfrak{L}(t) \cap \mathcal{R}(t)) = \mathfrak{L}(t) \implies \mathfrak{L}(t) \subseteq \mathfrak{L}({}^+t) && [\text{A.1}, \text{D.BT.0.4}] \\ \mathfrak{L}(t) \cap (\mathcal{R}(t) \cap \neg \mathfrak{L}(t)) &= \emptyset \implies \vert{}\mathfrak{L}({}^+t)\vert{} = \vert{}\mathfrak{L}(t)\vert{} + \vert{}\mathcal{R}(t) \cap \neg \mathfrak{L}(t)\vert{} = \vert{}\mathfrak{L}(t)\vert{} + \nu_{\mathcal{R}}(t) && [\text{D.BT.0.6}, \text{D.BT.0.7}] \\ \mathfrak{L} \cap \infty_{\mathfrak{E}} &= \mathfrak{L} \cap (\mathcal{K} \Delta \mathfrak{L}) = \mathfrak{L} \Delta \mathfrak{L} = \emptyset \implies (a \subseteq \mathfrak{L} \implies a \cap \infty_{\mathfrak{E}} = \emptyset) && [\text{A.5}, \text{D.BT.0.4}] \\ \mathfrak{L} \cup \infty_{\mathfrak{E}} &= \mathfrak{L} \Delta (\mathcal{K} \Delta \mathfrak{L}) \Delta \emptyset = \mathcal{K} && [\text{A.5}, \text{D.BT.0.4}] \quad \blacksquare \end{aligned}\]

T.BT.0.2 [\tau,\|\cdot\|]
Stmt: (\tau, \tau_0, {}^+, \le) \cong (\mathbb{N}, 0, +1, \le) \wedge \Bigl( \forall t \in \tau : |\mathfrak{L}(t)| = \sum_{k < t} \nu_{\mathcal{R}}(k) \Bigr) \wedge \Bigl( \forall x \in \mathfrak{E}_{<\omega} : x \subseteq \mathfrak{L} \implies \exists!\, t_x \in \tau : \|x\| = t_x \Bigr) \wedge \Bigl( \forall x \in \mathfrak{E}_{<\omega} : x \subseteq \mathfrak{L} \implies (\|x\| = \tau_0 \iff x = \emptyset) \Bigr) \wedge \Bigl( \forall x,y \in \mathfrak{E}_{<\omega} : x,y \subseteq \mathfrak{L} \implies \|x \cup y\| = \max(\|x\|, \|y\|) \Bigr)
Proof: \[\begin{aligned} \mathrm{A.3} &\implies (\tau, \tau_0, {}^+, \le) \cong (\mathbb{N}, 0, +1, \le) && [\text{M.BT.0.1}] \\ \vert{}\mathfrak{L}(\tau_0)\vert{} &= \vert{}\emptyset\vert{} = 0 \wedge \Bigl( \vert{}\mathfrak{L}(t)\vert{} = \sum_{k < t} \nu_{\mathcal{R}}(k) \implies \vert{}\mathfrak{L}({}^+t)\vert{} = \sum_{k < {}^+t} \nu_{\mathcal{R}}(k) \Bigr) && [\text{A.3}, \text{D.BT.0.6}, \text{T.BT.0.1}] \\ x \in \mathfrak{E}_{<\omega} \wedge x \subseteq \mathfrak{L} &\implies S_x := \{ t \in \tau : x \subseteq \mathfrak{L}(t) \} \neq \emptyset \implies \exists!\, t_x := \min S_x && [\text{A.3}, \text{M.BT.0.1}] \\ t_x = \tau_0 &\iff x \subseteq \mathfrak{L}(\tau_0) = \emptyset \iff x = \emptyset && [\text{A.3}, \text{A.4}] \\ t_x \neq \tau_0 &\implies \exists!\, t \in \tau : (t_x = {}^+t \wedge x \subseteq \mathfrak{L}({}^+t) \wedge \neg(x \subseteq \mathfrak{L}(t))) \implies \Vert{}x\Vert{} = {}^+t && [\text{A.4}, \text{T.BT.0.1}] \\ x \cup y \subseteq \mathfrak{L}(t) &\iff (x \subseteq \mathfrak{L}(t) \wedge y \subseteq \mathfrak{L}(t)) \iff (t \ge \Vert{}x\Vert{} \wedge t \ge \Vert{}y\Vert{}) \iff t \ge \max(\Vert{}x\Vert{}, \Vert{}y\Vert{}) && [\text{D.BT.0.4}, \text{T.BT.0.1}] \\ &\implies \Vert{}x \cup y\Vert{} = \max(\Vert{}x\Vert{}, \Vert{}y\Vert{}) && [\text{A.4}] \quad \blacksquare \end{aligned}\]

T.BT.0.3 [\Gamma_6]
Stmt: \forall q,a,b,c,d,e \in \mathbb{E} : \Bigl( |\{q,a,b,c,d,e\}| = 6 \implies \bigl[ (a \cap b \cap c = \emptyset) \wedge ((q \Delta a \Delta c) \cap (q \Delta a \Delta b) = q \Delta a) \wedge ((a \Delta c \Delta d) \cap (b \Delta c \Delta d) = c \Delta d) \wedge ((a \Delta c) \cap (b \Delta c) = c = (c \Delta d) \cap (c \Delta e)) \bigr] \Bigr)
Proof: \[\begin{aligned} \vert{}\{q,a,b,c,d,e\}\vert{} = 6 &\implies \forall u,v \in \{q,a,b,c,d,e\} : (u \neq v \implies u \cap v = \emptyset) && [\text{A.1}] \\ a \cap b \cap c &= \emptyset \cap c = \emptyset && [\text{A.1}, \text{T.BT.0.1}] \\ (q \Delta a \Delta c) \cap (q \Delta a \Delta b) &= (q \cap q) \Delta (a \cap a) \Delta \emptyset = q \Delta a && [\text{A.1}, \text{T.BT.0.1}] \\ (a \Delta c \Delta d) \cap (b \Delta c \Delta d) &= (c \cap c) \Delta (d \cap d) \Delta \emptyset = c \Delta d && [\text{A.1}, \text{T.BT.0.1}] \\ (a \Delta c) \cap (b \Delta c) &= c \cap c = c = (c \Delta d) \cap (c \Delta e) && [\text{A.1}, \text{T.BT.0.1}] \quad \blacksquare \end{aligned}\]

T.BT.0.4 [S_\Xi]
Stmt: \forall n \in \tau_+ : S_\Xi(n) = \sum_{k=1}^{n} (k+1) 2^k = n \cdot 2^{n+1}
Proof: \[\begin{aligned} \vert{}\Xi_k\vert{} &= \vert{}\{(a,b) \in \tau^2 : a + b = k\}\vert{} = k + 1 \wedge \vert{}\Phi_0\vert{} = 2 && [\text{A.2}, \text{D.BT.0.8}, \text{T.BT.0.2}] \\ S_\Xi(1) &= (1 + 1) \cdot 2^1 = 4 = 1 \cdot 2^{1+1} && [\text{D.BT.0.9}] \\ S_\Xi(n) = n \cdot 2^{n+1} &\implies S_\Xi({}^+n) = n \cdot 2^{n+1} + (n + 2) \cdot 2^{n+1} = (2n + 2) \cdot 2^{n+1} = (n + 1) \cdot 2^{n+2} && [\text{D.BT.0.9}] \\ &\implies \forall n \in \tau_+ : S_\Xi(n) = n \cdot 2^{n+1} && [\text{A.3}] \quad \blacksquare \end{aligned}\]

T.BT.0.5 [\tau_0,+]
Stmt: \forall t, s \in \tau : \bigl( \tau_0 + t = t \bigr) \wedge \bigl( {}^+t + s = {}^+(t + s) \bigr)
Proof:
\[\begin{aligned}
\tau_0 + \tau_0 = \tau_0 \wedge \bigl( \tau_0 + t = t \implies \tau_0 + {}^+t = {}^+(\tau_0 + t) = {}^+t \bigr) &\implies \forall t \in \tau : \tau_0 + t = t && [\text{D.BT.0.5}, \text{A.3}] \\
{}^+t + \tau_0 = {}^+t = {}^+(t + \tau_0) \wedge \bigl( {}^+t + s = {}^+(t + s) \implies {}^+t + {}^+s = {}^+({}^+t + s) = {}^+{}^+(t + s) = {}^+(t + {}^+s) \bigr) && [\text{D.BT.0.5}] \\
&\implies \forall s \in \tau : {}^+t + s = {}^+(t + s) && [\text{A.3}] \quad \blacksquare
\end{aligned}\]

T.BT.0.6 [\tau,+]
Stmt: \forall t, s \in \tau : t + s = s + t
Proof:
\[\begin{aligned}
t + \tau_0 = t = \tau_0 + t \wedge \bigl( t + s = s + t \implies t + {}^+s = {}^+(t + s) = {}^+(s + t) = {}^+s + t \bigr) && [\text{D.BT.0.5}, \text{T.BT.0.5}] \\
&\implies \forall s \in \tau : t + s = s + t && [\text{A.3}] \quad \blacksquare
\end{aligned}\]

M.BT.1.1 [\mathrm{ZFC}]
Stmt: \forall X, \forall \varphi : \exists Y : \forall z : \bigl( z \in Y \iff (z \in X \wedge \varphi(z)) \bigr)
Proof: \[\begin{aligned} Y := \{ z \in X : \varphi(z) \} &\implies \forall z : \bigl( z \in Y \iff (z \in X \wedge \varphi(z)) \bigr) \wedge Y \subseteq X && [\text{M.BT.1.1}] \\ \forall z : \bigl( z \in Y_1 \iff z \in Y_2 \bigr) &\implies Y_1 = Y_2 && [\text{M.BT.1.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/bf01449999

D.BT.1.1 [\mathbb{Z},\mathbb{Q}]
Type: \mathbb{Z}, \mathbb{Q} : \mathbf{Set} \wedge \Delta_{m-1}(\mathbb{Q}) \subset \mathbb{Q}^m
Sema:
\bigl( (a,b) \sim_{\mathbb{Z}} (c,d) :\iff a + d = b + c \bigr) \wedge \mathbb{Z} := (\tau \times \tau) / {\sim_{\mathbb{Z}}} \wedge \bigl( (p,q) \sim_{\mathbb{Q}} (r,s) :\iff p \cdot s = q \cdot r \bigr) \wedge \mathbb{Q} := \bigl( \mathbb{Z} \times (\mathbb{Z} \setminus \{0\}) \bigr) / {\sim_{\mathbb{Q}}} \wedge \Delta_{m-1}(\mathbb{Q}) := \Bigl\{ s \in \mathbb{Q}_{\ge 0}^m : \sum_{j=1}^{m} s_j = 1 \Bigr\}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}

D.BT.1.2 [D_\tau]
Type: D_\tau : \tau_+ \to \mathbb{Q}_{>0}
Sema:
\forall n \in \tau_+ : D_\tau(n) := \frac{S_\Xi(n)}{n}
Basis: \text{A.3}, \text{D.BT.0.5}, \text{D.BT.0.9}, \text{D.BT.1.1}

D.BT.1.3 [\mathfrak{G}_{<\omega}]
Type: \mathfrak{G}_{<\omega} : \mathbf{Set}
Sema:
\mathfrak{G}_{<\omega} := \Bigl\{ (V_G, E_G) : V_G \subseteq \mathbb{V} \wedge |V_G| < \aleph_0 \wedge E_G \subseteq (V_G \times V_G) \setminus \Delta_{V_G} \wedge \neg \exists k \in \tau_+, \exists (v_0, \dots, v_k) \in V_G^{k+1} : \bigl( v_0 = v_k \wedge \forall j < k : (v_j, v_{j+1}) \in E_G \bigr) \Bigr\}
Basis: \text{A.3}, \text{D.BT.0.2}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}

D.BT.1.4 [\partial_s,\mathcal{F}]
Type: \partial_s : \mathfrak{G}_{<\omega} \to \mathbb{Q}[\mathbb{V}] \wedge \mathcal{F} \subseteq \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G}
Sema:
\partial_s G := \sum_{(u,v) \in E_G} s(u,v)(v - u) \wedge V_G^{\partial} := \{ v \in V_G : (\partial_s G)_v \neq 0 \} \wedge V_G^\circ := V_G \setminus V_G^{\partial} \wedge \bigl( \mathcal{F}(G,s) :\iff |V_G^{\partial}| \le 2 \bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.1.3}

D.BT.1.5 [\sim_\partial,\Delta|\mathfrak{L}|]
Type: (\sim_\partial) \subseteq \Bigl( \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G} \Bigr)^2 \wedge \Delta|\mathfrak{L}| : \mathfrak{G}_{<\omega}^2 \to \mathbb{Z}
Sema:
\bigl( (G_1, s_1) \sim_\partial (G_2, s_2) :\iff \mathcal{F}(G_1, s_1) \wedge \mathcal{F}(G_2, s_2) \wedge \partial_{s_1} G_1 = \partial_{s_2} G_2 \bigr) \wedge \Delta|\mathfrak{L}|(G_1, G_2) := |E_{G_1}| - |E_{G_2}|
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.1.1}, \text{D.BT.1.3}, \text{D.BT.1.4}

D.BT.1.6 [\Omega_N]
Type: \mathcal{C} : \tau \times \mathbb{Q}[\mathbb{V}] \to \mathbf{Set} \wedge \Omega : \tau \times \mathbb{Q}[\mathbb{V}] \to \tau
Sema:
\mathcal{C}_N(\beta) := \bigl\{ G \in \mathfrak{G}_{<\omega} : |E_G| \le N \wedge \exists s \in \mathbb{Q}_{>0}^{E_G} : (\mathcal{F}(G,s) \wedge \partial_s G = \beta) \bigr\} \wedge \Omega_N(\beta) := |\mathcal{C}_N(\beta)|
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.1.3}, \text{D.BT.1.4}

D.BT.1.7 [\circ,\Omega^\perp]
Type: (\circ) : \Bigl( \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G} \Bigr)^2 \rightharpoonup \sum_{G \in \mathfrak{G}_{<\omega}} \mathbb{Q}_{>0}^{E_G} \wedge \Omega_{N_1, N_2}^{\perp} : \mathbb{Q}[\mathbb{V}]^2 \to \tau
Sema:
\bigl( \partial_{s_1} G_1 = M - A \wedge \partial_{s_2} G_2 = B - M \wedge V_{G_1}^\circ \cap V_{G_2}^\circ = \emptyset \wedge E_{G_1} \cap E_{G_2} = \emptyset \bigr) \implies (G_2, s_2) \circ (G_1, s_1) := \bigl( (V_{G_1} \cup V_{G_2}, E_{G_1} \sqcup E_{G_2}),\, s_1 \sqcup s_2 \bigr) \wedge \Omega_{N_1, N_2}^{\perp}(\beta_1, \beta_2) := \bigl|\{ (G_1, G_2) \in \mathcal{C}_{N_1}(\beta_1) \times \mathcal{C}_{N_2}(\beta_2) : V_{G_1}^\circ \cap V_{G_2}^\circ = \emptyset \wedge E_{G_1} \cap E_{G_2} = \emptyset \}\bigr|
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.1.1}, \text{D.BT.1.3}

T.BT.1.1 [\mathbb{Q}]
Stmt: \tau \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} \wedge \forall x,y,z \in \mathbb{Q} : \bigl( (x \neq 0 \implies \exists!\, x^{-1} \in \mathbb{Q} : x \cdot x^{-1} = 1) \wedge (x \le y \implies x + z \le y + z) \wedge (0 \le x \wedge 0 \le y \implies 0 \le x \cdot y) \bigr)
Proof:
\[\begin{aligned}
(\tau, +, \cdot, \tau_0, {}^+\tau_0, \le) &\cong (\mathbb{N}, +, \cdot, 0, 1, \le) && [\text{D.BT.0.5}, \text{T.BT.0.2}] \\
\mathbb{Z} = (\tau \times \tau) / {\sim_{\mathbb{Z}}} &\implies \tau \hookrightarrow \mathbb{Z} && [\text{D.BT.1.1}, \text{M.BT.1.1}] \\
\mathbb{Q} = \bigl( \mathbb{Z} \times (\mathbb{Z} \setminus \{0\}) \bigr) / {\sim_{\mathbb{Q}}} &\implies \tau \hookrightarrow \mathbb{Z} \hookrightarrow \mathbb{Q} && [\text{D.BT.1.1}, \text{M.BT.1.1}] \quad \blacksquare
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

M.BT.2.1 [\mathrm{ST}]
Stmt: \forall \mathfrak{B} : \exists S, \exists \iota : \mathfrak{B} \hookrightarrow \mathcal{P}(S) : \bigl( \iota(a \Delta b) = \iota(a) \Delta \iota(b) \wedge \iota(a \cap b) = \iota(a) \cap \iota(b) \wedge \iota(\mathcal{K}) = S \bigr)
Proof: \[\begin{aligned} \mathfrak{U} \subseteq \mathcal{P}(\mathcal{P}(\mathfrak{B})) \wedge U_a := \{ \mathfrak{u} \in \mathfrak{U} : a \in \mathfrak{u} \} &\implies S := \mathfrak{U} \wedge \iota(a) := U_a \wedge \iota(\mathcal{K}) = S && [\text{M.BT.1.1}] \\ a \Delta b \in \mathfrak{u} \iff \bigl( (a \in \mathfrak{u} \wedge b \notin \mathfrak{u}) \vee (a \notin \mathfrak{u} \wedge b \in \mathfrak{u}) \bigr) \wedge \bigl( a \cap b \in \mathfrak{u} \iff (a \in \mathfrak{u} \wedge b \in \mathfrak{u}) \bigr) &\implies \iota(a \Delta b) = \iota(a) \Delta \iota(b) \wedge \iota(a \cap b) = \iota(a) \cap \iota(b) && [\text{M.BT.2.1}] \\ \iota(a) = \iota(b) \iff \forall \mathfrak{u} : \bigl( a \in \mathfrak{u} \iff b \in \mathfrak{u} \bigr) &\iff a = b && [\text{M.BT.2.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1090/s0002-9947-1936-1501865-8

M.BT.2.2 [\mathrm{FTA}]
Stmt: \forall P \in \mathbb{C}[X] : \bigl( \deg P \ge 1 \implies \exists z \in \mathbb{C} : P(z) = 0 \bigr)
Proof: \[\begin{aligned} \forall z : P(z) \neq 0 \wedge \deg P \ge 1 &\implies \bigl( |z| \to \infty \implies |P(z)| \to \infty \bigr) \implies \exists m > 0, \forall z : |P(z)| \ge m && [\text{M.BT.2.2}] \\ Q := P^{-1} \wedge Q \in C^\omega(\mathbb{C}) \wedge \partial_{\bar{z}} Q = -\bar{P}'/\bar{P}^2 = 0 &\implies \partial_z Q = 0 \implies \forall z : Q(z) = Q(0) && [\text{M.BT.2.2}] \\ Q \in C^\omega(\mathbb{C}) \wedge \forall z : Q(z) = Q(0) \wedge P Q = 1 &\implies \deg P = 0 \wedge \deg P \ge 1 \implies \bot && [\text{M.BT.2.2}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/978-1-4612-1928-6

D.BT.2.1 [\mathfrak{B}_\omega]
Type: \mathbb{E}_{\mathfrak{L}} \subseteq \mathbb{E} \wedge \mathfrak{B}_\omega(\mathfrak{L}) \subseteq \mathfrak{E}
Sema:
\mathbb{E}_{\mathfrak{L}} := \{ e \in \mathbb{E} : e \subseteq \mathfrak{L} \} \wedge \mathfrak{B}_\omega(\mathfrak{L}) := \{ a \in \mathfrak{E} : a \subseteq \mathfrak{L} \wedge (a \in \mathfrak{E}_{<\omega} \vee (\mathfrak{L} \Delta a) \in \mathfrak{E}_{<\omega}) \}
Basis: \text{A.1}, \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}

D.BT.2.2 [\widehat{\mathfrak{L}}]
Type: \mathfrak{U} : \mathbf{Set} \to \mathbf{Set} \wedge \widehat{\mathfrak{L}} : \mathbf{Set} \wedge \mathcal{T}_{\mathrm{St}} \subseteq \mathcal{P}(\widehat{\mathfrak{L}})
Sema:
\mathfrak{U}(\mathfrak{B}) := \Bigl\{ \mathfrak{u} \subset \mathfrak{B} : \emptyset \notin \mathfrak{u} \wedge \forall a,b \in \mathfrak{B} : \bigl[ (a \in \mathfrak{u} \wedge b \in \mathfrak{u} \implies a \cap b \in \mathfrak{u}) \wedge (a \in \mathfrak{u} \wedge a \subseteq b \implies b \in \mathfrak{u}) \wedge (a \in \mathfrak{u} \vee (\mathfrak{L} \Delta a) \in \mathfrak{u}) \bigr] \Bigr\} \wedge \widehat{\mathfrak{L}} := \mathfrak{U}(\mathfrak{B}_\omega(\mathfrak{L})) \wedge \mathfrak{u}_e := \{ a \in \mathfrak{B}_\omega(\mathfrak{L}) : e \subseteq a \} \wedge \mathfrak{u}_\infty := \{ a \in \mathfrak{B}_\omega(\mathfrak{L}) : (\mathfrak{L} \Delta a) \in \mathfrak{E}_{<\omega} \} \wedge U_a := \{ \mathfrak{u} \in \widehat{\mathfrak{L}} : a \in \mathfrak{u} \} \wedge \mathcal{T}_{\mathrm{St}} := \langle \{ U_a : a \in \mathfrak{B}_\omega(\mathfrak{L}) \} \rangle
Basis: \text{A.1}, \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.2.1}

D.BT.2.3 [\mathbb{R},S_N]
Type: \mathbb{R} : \mathbf{Set} \wedge \Delta_{m-1}(\mathbb{R}) \subset \mathbb{R}^m \wedge S_N : \mathbb{Q}[\mathbb{V}] \to \mathbb{R}_{\ge 0}
Sema:
\mathbb{R} := \Bigl\{ L \subset \mathbb{Q} : L \neq \emptyset \wedge L \neq \mathbb{Q} \wedge \bigl( \forall x \in L, \forall y \in \mathbb{Q} : y < x \implies y \in L \bigr) \wedge \bigl( \forall x \in L, \exists z \in L : x < z \bigr) \Bigr\} \wedge \Delta_{m-1}(\mathbb{R}) := \Bigl\{ s \in \mathbb{R}_{\ge 0}^m : \sum_{j=1}^{m} s_j = 1 \Bigr\} \wedge S_N(\beta) := \ln \Omega_N(\beta)
Basis: \text{D.BT.0.3}, \text{D.BT.1.1}, \text{D.BT.1.6}

D.BT.2.4 [\mathbb{C}]
Type: \mathbb{C} : \mathbf{Set} \wedge i \in \mathbb{C} \wedge (\cdot)^* : \mathbb{C} \to \mathbb{C} \wedge |\cdot|^2 : \mathbb{C} \to \mathbb{R}_{\ge 0}
Sema:
\mathbb{C} := \mathbb{R}[X]/(X^2 + 1) \wedge i := [X] \wedge \arg(i) := +\tfrac{\pi}{2} \wedge \forall x,y \in \mathbb{R} : \bigl( (x + iy)^* := x - iy \wedge |x + iy|^2 := (x + iy)^*(x + iy) \bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.0.6}, \text{D.BT.2.3}

T.BT.2.1 [\widehat{\mathfrak{L}}]
Stmt: |\mathbb{E}_{\mathfrak{L}}| = \aleph_0 \implies \Bigl[ \widehat{\mathfrak{L}} = \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} \sqcup \{ \mathfrak{u}_\infty \} \wedge \mathfrak{u}_\infty \notin \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} \wedge \mathfrak{B}_\omega(\mathfrak{L}) \cong \{ U \subseteq \widehat{\mathfrak{L}} : U = \overline{U} = U^\circ \} \Bigr]
Proof:
\[\begin{aligned}
\forall a,b \in \mathfrak{B}_\omega(\mathfrak{L}) &: a \Delta b \in \mathfrak{B}_\omega(\mathfrak{L}) \wedge a \cap b \in \mathfrak{B}_\omega(\mathfrak{L}) && [\text{D.BT.2.1}, \text{T.BT.0.1}] \\
\mathfrak{u} \in \widehat{\mathfrak{L}} \wedge \mathfrak{u} \cap \mathfrak{E}_{<\omega} \neq \emptyset &\implies \exists!\, e \in \mathbb{E}_{\mathfrak{L}} : e \in \mathfrak{u} \implies \mathfrak{u} = \mathfrak{u}_e && [\text{A.1}, \text{D.BT.2.2}] \\
\mathfrak{u} \in \widehat{\mathfrak{L}} \wedge \mathfrak{u} \cap \mathfrak{E}_{<\omega} = \emptyset &\implies \forall a \in \mathfrak{E}_{<\omega} : (\mathfrak{L} \Delta a) \in \mathfrak{u} \implies \mathfrak{u} = \mathfrak{u}_\infty && [\text{D.BT.2.2}] \\
|\mathbb{E}_{\mathfrak{L}}| = \aleph_0 &\implies \emptyset \notin \mathfrak{u}_\infty \wedge \mathfrak{u}_\infty \notin \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} && [\text{D.BT.2.2}] \\
(a \mapsto U_a) &: \mathfrak{B}_\omega(\mathfrak{L}) \xrightarrow{\sim} \{ U \subseteq \widehat{\mathfrak{L}} : U = \overline{U} = U^\circ \} && [\text{D.BT.2.2}, \text{M.BT.2.1}] \quad \blacksquare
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
\mathbb{C} = \mathbb{R}[X]/(X^2 + 1) &\implies \forall P \in \mathbb{C}[X] : (\deg P \ge 1 \implies \exists z \in \mathbb{C} : P(z) = 0) && [\text{D.BT.2.4}, \text{T.BT.2.2}, \text{M.BT.2.2}] \\
X^2 + 1 = (X - i)(X + i) &\implies \mathrm{Gal}(\mathbb{C}/\mathbb{R}) = \{ \mathrm{id}, (\cdot)^* \} \cong \mathbb{Z}_2 && [\text{D.BT.2.4}] \\
e^{i \cdot 0} = +1 = \sigma(0) \wedge e^{i\pi} = -1 = \sigma(\pi) &\implies \forall \phi \in \Phi_0 : (e^{i\phi} = \sigma(\phi) \wedge (e^{i\phi})^* = e^{i\phi}) && [\text{A.2}, \text{D.BT.2.4}] \quad \blacksquare
\end{aligned}\]

M.BT.3.1 [\mathrm{LA}]
Stmt: \forall V, W, \forall T \in \mathrm{Hom}(V, W) : \bigl( \dim V < \aleph_0 \implies \dim \ker T + \dim \operatorname{im} T = \dim V \bigr)
Proof: \[\begin{aligned} \dim \ker T = k \wedge \forall j \le k : T e_j = 0 \wedge V = \operatorname{span}\{ e_1, \dots, e_k, f_1, \dots, f_r \} &\implies \dim V = k + r && [\text{M.BT.3.1}] \\ \sum_{j=1}^{r} c_j T f_j = 0 \iff T\Bigl( \sum_{j=1}^{r} c_j f_j \Bigr) = 0 \iff \sum_{j=1}^{r} c_j f_j \in \ker T &\implies \forall j : c_j = 0 \implies \dim \operatorname{im} T = r && [\text{M.BT.3.1}] \\ \dim \ker T + \dim \operatorname{im} T = k + r &\implies \dim \ker T + \dim \operatorname{im} T = \dim V && [\text{M.BT.3.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1017/cbo9781139020411

M.BT.3.2 [\mathrm{HR}]
Stmt: \forall G, \exists!\, \mu_\star : \mathcal{B}(G) \to [0, 1] : \bigl( \mu_\star(G) = 1 \wedge \forall g \in G, \forall A \in \mathcal{B}(G) : \mu_\star(gA) = \mu_\star(A) \bigr) \wedge \bigl( |G| = \aleph_0 \implies \forall x \in G : \mu_\star(\{x\}) = 0 \bigr)
Proof: \[\begin{aligned} \mu_1, \mu_2 : \mathcal{B}(G) \to [0,1] \wedge \mu_i(G) = 1 \wedge \forall g, \forall A : \mu_i(gA) = \mu_i(A) &\implies \mu_1 = \mu_2 && [\text{M.BT.3.2}] \\ |G| = \aleph_0 \wedge \mu_\star(\{x\}) = \mu_\star(\{gx\}) &\implies \forall n \in \tau_+ : n\,\mu_\star(\{x\}) = \mu_\star(G) = 1 \implies \mu_\star(\{x\}) = \tfrac{1}{n} \implies \mu_\star(\{x\}) = 0 && [\text{A.3}, \text{M.BT.3.2}] \\ \exists!\, \mu_\star : \mu_\star(G) = 1 \wedge \mu_\star(gA) = \mu_\star(A) &\implies \forall x \in G : \mu_\star(\{x\}) = 0 && [\text{M.BT.3.2}] \quad \blacksquare \end{aligned}\]
DOI: 10.2307/1968346

M.BT.3.3 [\mathrm{SC}]
Stmt: \forall V, \forall T \in \mathrm{End}(V) : \Bigl[ \bigl( \forall W : (U W \subseteq W \implies W \in \{0, V\}) \wedge \forall U \in \mathrm{Aut}(V) : [T, U] = 0 \bigr) \implies \exists \lambda \in \mathbb{C} : T = \lambda \mathrm{id}_V \Bigr]
Proof: \[\begin{aligned} \exists \lambda \in \mathbb{C} : W_\lambda := \ker(T - \lambda \mathrm{id}_V) \neq \{0\} \wedge \forall U \in \mathrm{Aut}(V) : [T, U] = 0 &\implies \forall U : U W_\lambda \subseteq W_\lambda && [\text{M.BT.2.2}, \text{M.BT.3.3}] \\ \forall W : \bigl( U W \subseteq W \implies W \in \{0, V\} \bigr) \wedge W_\lambda \neq \{0\} &\implies W_\lambda = V \implies T = \lambda \mathrm{id}_V && [\text{M.BT.3.3}] \\ \forall U \in \mathrm{Aut}(V) : [T, U] = 0 &\implies \exists \lambda \in \mathbb{C} : T = \lambda \mathrm{id}_V && [\text{M.BT.3.3}] \quad \blacksquare \end{aligned}\]
DOI: 10.1090/s0002-9947-1909-1500832-1

D.BT.3.1 [\mathcal{H}_q,\mathcal{D}_1]
Type: \mathcal{Q} : \mathbf{Set} \wedge \mathcal{H}_q, \mathcal{H}_{pq} : \mathbf{Set} \wedge \mathfrak{H}(\mathcal{H}_{pq}) \subset \mathrm{End}(\mathcal{H}_{pq}) \wedge \mathcal{D}_1^+(\mathcal{H}_{pq}) \subset \mathcal{D}_1(\mathcal{H}_{pq}) \subset \mathfrak{H}(\mathcal{H}_{pq})
Sema:
\mathcal{Q} := \mathbb{V} \wedge \mathcal{H}_q := \operatorname{span}_{\mathbb{C}}\{ |0\rangle, |\pi\rangle \} \wedge \forall x,y \in \Phi_0 : \langle x | y \rangle := \delta_{xy} \wedge \mathcal{H}_{pq} := \mathcal{H}_p \otimes \mathcal{H}_q \wedge \mathfrak{H}(\mathcal{H}_{pq}) := \{ A \in \mathrm{End}(\mathcal{H}_{pq}) : A^\dagger = A \} \wedge \mathcal{D}_1(\mathcal{H}_{pq}) := \{ \rho \in \mathfrak{H}(\mathcal{H}_{pq}) : \rho \succeq 0 \wedge \mathfrak{T}(\rho) = 1 \} \wedge \mathcal{D}_1^+(\mathcal{H}_{pq}) := \{ \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) : \rho \succ 0 \} \wedge \forall \Pi \in \mathfrak{H}(\mathcal{H}_{pq}) : (\Pi^2 = \Pi \implies |\Pi X| := \mathfrak{T}(\Pi X \Pi) = \mathfrak{T}(\Pi X))
Basis: \text{A.2}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}

D.BT.3.2 [\sigma_\mu,S,T]
Type: \sigma_\mu \in \mathfrak{H}(\mathcal{H}_q) \wedge \mathbb{S} \in \mathrm{End}(\mathcal{H}_{pq}) \wedge S, T \in \mathrm{End}(\mathfrak{H}(\mathcal{H}_{pq})) \wedge \vartheta \in \mathrm{End}(\mathfrak{H}(\mathcal{H}_q)) \wedge \eta \in \{\pm 1\}^4
Sema:
\sigma_0 := I_2 \wedge \sigma_1 := \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \wedge \sigma_2 := \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} \wedge \sigma_3 := \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \wedge \forall x,y \in \Phi_0 : \mathbb{S}(|x\rangle \otimes |y\rangle) := |y\rangle \otimes |x\rangle \wedge S(X) := \mathbb{S} X \mathbb{S} \wedge \omega_2(u,v) := u^{\mathrm{T}}(i\sigma_2)v \wedge \vartheta(A) := \sigma_2 A^{\mathrm{T}} \sigma_2 \wedge T := \vartheta \otimes \vartheta \wedge \eta := (-,+,+,+)
Basis: \text{A.2}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.3.1}

D.BT.3.3 [\mathrm{SU}(2),\mu_\star,\mathcal{T}]
Type: \mathrm{SU}(2) \subset \mathrm{End}(\mathcal{H}_q) \wedge \mu_\star : \mathcal{B}(\mathrm{SU}(2)) \to [0,1] \wedge \mathcal{T}_U : \mathcal{D}_1(\mathcal{H}_q) \to \mathcal{D}_1(\mathcal{H}_q)
Sema:
\mathrm{SU}(2) := \{ U \in \mathrm{End}(\mathcal{H}_q) : U^\dagger U = I_2 \wedge \det U = 1 \} \wedge \mu_\star := \mu_{\mathrm{H}}(\mathrm{SU}(2)) \wedge \bigl( U \sim \mu_\star \wedge U \notin \mathfrak{L} \implies \mathcal{T}_U(\rho) := U \rho U^\dagger \bigr)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.3.1}, \text{D.BT.3.2}

D.BT.3.4 [\Pi_{\mathcal{V}},p_{\mathcal{V}}]
Type: \Pi_{\mathcal{V}}, \Pi_{\mathcal{R}} \in \mathfrak{H}(\mathcal{H}_{pq}) \wedge p_{\mathcal{V}} : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathbb{R}
Sema:
\Pi_{\mathcal{V}} := \tfrac{1}{2}(I_4 - \mathbb{S}) \wedge \Pi_{\mathcal{R}} := \tfrac{1}{2}(I_4 + \mathbb{S}) \wedge p_{\mathcal{V}}(\rho) := |\Pi_{\mathcal{V}} \rho| = \mathfrak{T}(\Pi_{\mathcal{V}} \rho)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.1}, \text{D.BT.3.2}

D.BT.3.5 [C_{\mathfrak{q}},O]
Type: C_{\mathfrak{q}} \in \tau_+ \wedge O : \tau_+ \to \tau
Sema:
C_{\mathfrak{q}} := \dim_{\mathbb{R}} \mathfrak{H}(\mathcal{H}_{pq}) \wedge \forall n \in \tau_+ : O(n) := \max(0, D_\tau(n) - C_{\mathfrak{q}})
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.2}, \text{D.BT.2.3}

T.BT.3.1 [\mathcal{H}_q]
Stmt: \forall q \in \mathcal{Q} : \mathcal{H}_q \cong \mathbb{C}^2 \wedge \forall (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : \Bigl( \mathcal{H}_{pq} \cong \mathbb{C}^4 \wedge \mathcal{D}_1(\mathcal{H}_{pq}) \neq \emptyset \wedge \operatorname{diag}_{\Phi_0^2}\bigl( \mathcal{D}_1(\mathcal{H}_{pq}) \bigr) = \Delta_3(\mathbb{R}) = \overline{\Delta_3(\mathbb{Q})} \Bigr)
Proof:
\[\begin{aligned}
|\Phi_0| = 2 \wedge (0 \perp \pi) &\implies \mathcal{H}_q = \operatorname{span}_{\mathbb{C}}\{|0\rangle, |\pi\rangle\} \cong \mathbb{C}^2 \wedge \mathcal{H}_{pq} = \mathcal{H}_p \otimes \mathcal{H}_q \cong \mathbb{C}^4 && [\text{A.2}, \text{D.BT.3.1}, \text{T.BT.2.3}] \\
\forall s \in \Delta_3(\mathbb{R}) &: \rho_s := \sum_{x,y \in \Phi_0} s_{xy} |xy\rangle\langle xy| \in \mathcal{D}_1(\mathcal{H}_{pq}) \implies \mathcal{D}_1(\mathcal{H}_{pq}) \neq \emptyset && [\text{D.BT.3.1}, \text{M.BT.3.1}] \\
\operatorname{diag}_{\Phi_0^2}(\mathcal{D}_1(\mathcal{H}_{pq})) &= \Delta_3(\mathbb{R}) = \overline{\Delta_3(\mathbb{Q})} && [\text{T.BT.2.2}] \quad \blacksquare
\end{aligned}\]

T.BT.3.2 [C_{\mathfrak{q}},O]
Stmt: C_{\mathfrak{q}} = 16 \wedge \Bigl( \forall n \in \tau_+ : D_\tau(n) \le C_{\mathfrak{q}} \iff n \le 3 \Bigr) \wedge \Bigl( \forall n \in \{1,2,3\} : O(n) = 0 \Bigr) \wedge O(4) = 16
Proof:
\[\begin{aligned}
\mathcal{H}_{pq} \cong \mathbb{C}^4 &\implies C_{\mathfrak{q}} = \dim_{\mathbb{R}} \mathfrak{H}(\mathbb{C}^4) = 4^2 = 16 && [\text{D.BT.3.5}, \text{T.BT.3.1}, \text{M.BT.3.1}] \\
D_\tau(n) \le C_{\mathfrak{q}} &\iff 2^{n+1} \le 16 \iff n + 1 \le 4 \iff n \le 3 && [\text{T.BT.1.2}] \\
n \in \{1,2,3\} &\implies O(n) = \max(0, 2^{n+1} - 16) = 0 \wedge O(4) = \max(0, 2^5 - 16) = 16 && [\text{D.BT.3.5}, \text{T.BT.1.2}] \quad \blacksquare
\end{aligned}\]

T.BT.3.3 [S,T]
Stmt: \mathcal{H}_{pq} = \vee^2 \oplus \wedge^2 \wedge (\dim \vee^2, \dim \wedge^2) = (3,1) \wedge \Bigl( \forall \mu,\nu \in \{0,1,2,3\} : S(\sigma_\mu \otimes \sigma_\nu) = \sigma_\nu \otimes \sigma_\mu \wedge T(\sigma_\mu \otimes \sigma_\nu) = \eta^\mu \eta^\nu (\sigma_\mu \otimes \sigma_\nu) \Bigr) \wedge S^2 = \mathbb{1} \wedge T^2 = \mathbb{1} \wedge [S,T] = 0 \wedge \Bigl( \forall X,Y \in \mathrm{End}(\mathcal{H}_{pq}) : T(XY) = T(Y)T(X) \Bigr) \wedge \Bigl( \forall U \in \mathrm{SU}(2) : T \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T \Bigr) \wedge \Bigl( \mathfrak{o} = 0 \wedge \forall i \in \{1,2,3\} : \eta^0 = -\eta^i \Bigr)
Proof:
\[\begin{aligned}
\mathbb{S}^2 = I_4 \wedge \mathbb{S}^\dagger = \mathbb{S} &\implies \mathcal{H}_{pq} = \ker(\mathbb{S} - I_4) \oplus \ker(\mathbb{S} + I_4) = \vee^2 \oplus \wedge^2 \wedge (\dim \vee^2, \dim \wedge^2) = (3,1) && [\text{D.BT.3.2}, \text{M.BT.3.1}] \\
S(\sigma_\mu \otimes \sigma_\nu) &= \mathbb{S}(\sigma_\mu \otimes \sigma_\nu)\mathbb{S} = \sigma_\nu \otimes \sigma_\mu \implies S^2 = \mathbb{1} && [\text{D.BT.3.2}, \text{M.BT.3.1}] \\
\vartheta(AB) &= \sigma_2 (AB)^{\mathrm{T}} \sigma_2 = (\sigma_2 B^{\mathrm{T}} \sigma_2)(\sigma_2 A^{\mathrm{T}} \sigma_2) = \vartheta(B)\vartheta(A) \implies T(XY) = T(Y)T(X) && [\text{D.BT.3.2}, \text{M.BT.3.1}] \\
U \in \mathrm{SU}(2) &\implies \omega_2(Uu, Uv) = \det(U)\,\omega_2(u,v) = \omega_2(u,v) \iff \sigma_2 U^{\mathrm{T}} \sigma_2 = U^\dagger \iff \sigma_2 \bar{U} \sigma_2 = U && [\text{D.BT.3.2}, \text{D.BT.3.3}] \\
\vartheta(UAU^\dagger) &= (\sigma_2 \bar{U} \sigma_2)(\sigma_2 A^{\mathrm{T}} \sigma_2)(\sigma_2 U^{\mathrm{T}} \sigma_2) = U\,\vartheta(A)\,U^\dagger \implies T \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T && [\text{D.BT.3.2}] \\
\vartheta(\sigma_0) &= +\sigma_0 \wedge \forall i \in \{1,2,3\} : \vartheta(\sigma_i) = -\sigma_i && [\text{D.BT.3.2}, \text{M.BT.3.1}] \\
\eta = (-,+,+,+) &\implies \forall \mu,\nu : T(\sigma_\mu \otimes \sigma_\nu) = \eta^\mu \eta^\nu (\sigma_\mu \otimes \sigma_\nu) \wedge T^2 = \mathbb{1} \wedge [S,T] = 0 \wedge \mathfrak{o} = 0 && [\text{D.BT.3.2}] \quad \blacksquare
\end{aligned}\]

T.BT.3.4 [\rho_\circ,\mathcal{T}]
Stmt: \bigl( \exists!\, \mu_\star = \mu_{\mathrm{H}}(\mathrm{SU}(2)) \bigr) \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathcal{H}_q), \forall U \in \mathrm{SU}(2) : \mathcal{T}_U^{-1}(\rho) = U^\dagger \rho U \wedge \mathfrak{T}(\mathcal{T}_U(\rho)) = \mathfrak{T}(\rho) \Bigr) \wedge \mu_\star(\{ U \in \mathrm{SU}(2) : \mathcal{T}_U^2 \neq \mathbb{1} \}) = 1 \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) : \rho_\circ := \iint_{\mathrm{SU}(2)^2} (U \otimes V)\,\rho\,(U \otimes V)^\dagger \, d\mu_\star(U)\, d\mu_\star(V) = \tfrac{1}{4} I_4 \Bigr) \wedge (\neg \exists \tau^{-1} : \tau \to \tau : \forall t \in \tau : {}^+(\tau^{-1}(t)) = t)
Proof:
\[\begin{aligned}
\mathrm{SU}(2) \cong S^3 &\implies \exists!\, \mu_\star = \mu_{\mathrm{H}}(\mathrm{SU}(2)) && [\text{D.BT.3.3}, \text{M.BT.3.2}] \\
U^\dagger U = I_2 &\implies \mathcal{T}_U^{-1}(\mathcal{T}_U(\rho)) = U^\dagger U \rho U^\dagger U = \rho \wedge \mathfrak{T}(U \rho U^\dagger) = \mathfrak{T}(\rho) && [\text{D.BT.3.3}, \text{M.BT.3.1}] \\
\mathcal{T}_U^2 = \mathbb{1} &\iff U^2 \in \{\pm I_2\} \iff \mathfrak{T}(U) \in \{-2, 0, +2\} \implies \mu_\star(\{ U : \mathcal{T}_U^2 = \mathbb{1} \}) = 0 && [\text{M.BT.3.2}, \text{M.BT.3.1}] \\
\forall (W_1, W_2) \in \mathrm{SU}(2)^2 &: (W_1 \otimes W_2) \rho_\circ (W_1 \otimes W_2)^\dagger = \rho_\circ \implies \exists c \in \mathbb{C} : \rho_\circ = c I_4 && [\text{M.BT.3.2}, \text{M.BT.3.3}] \\
\mathfrak{T}(\rho_\circ) &= \iint \mathfrak{T}(\rho) \, d\mu_\star \, d\mu_\star = 1 \implies 4c = 1 \implies \rho_\circ = \tfrac{1}{4} I_4 && [\text{D.BT.3.1}, \text{M.BT.3.1}] \\
\neg \exists t \in \tau : {}^+t = \tau_0 &\implies \neg \exists \tau^{-1} : \forall t \in \tau : {}^+(\tau^{-1}(t)) = t && [\text{A.3}] \quad \blacksquare
\end{aligned}\]

T.BT.3.5 [p_{\mathcal{V}}]
Stmt: \{ M \in \mathrm{End}(\mathcal{H}_{pq}) : \forall U \in \mathrm{SU}(2) : [M, U \otimes U] = 0 \} = \operatorname{span}_{\mathbb{C}}\{ \Pi_{\mathcal{R}}, \Pi_{\mathcal{V}} \} \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) : p_{\mathcal{V}}(\rho) \in [0,1] \Bigr) \wedge p_{\mathcal{V}}(\rho_\circ) = \tfrac{1}{4} \wedge \Bigl( \exists \rho_0, \rho_\pi \in \mathcal{D}_1(\mathcal{H}_{pq}) : p_{\mathcal{V}}(\rho_0) = 0 \wedge p_{\mathcal{V}}(\rho_\pi) = 1 \Bigr)
Proof:
\[\begin{aligned}
\mathcal{H}_{pq} = \vee^2 \oplus \wedge^2 &\implies \{ M \in \mathrm{End}(\mathcal{H}_{pq}) : \forall U \in \mathrm{SU}(2) : [M, U \otimes U] = 0 \} = \operatorname{span}_{\mathbb{C}}\{ \Pi_{\mathcal{R}}, \Pi_{\mathcal{V}} \} && [\text{T.BT.3.3}, \text{M.BT.3.3}] \\
0 \preceq \Pi_{\mathcal{V}} \preceq I_4 \wedge \rho \in \mathcal{D}_1(\mathcal{H}_{pq}) &\implies 0 \le \mathfrak{T}(\Pi_{\mathcal{V}} \rho) \le \mathfrak{T}(\rho) = 1 \implies p_{\mathcal{V}}(\rho) \in [0,1] && [\text{D.BT.3.1}, \text{D.BT.3.4}, \text{M.BT.3.1}] \\
p_{\mathcal{V}}(\rho_\circ) &= \mathfrak{T}(\Pi_{\mathcal{V}} \cdot \tfrac{1}{4} I_4) = \tfrac{1}{4} \mathfrak{T}(\Pi_{\mathcal{V}}) = \tfrac{1}{4} \dim \wedge^2 = \tfrac{1}{4} && [\text{T.BT.3.3}, \text{T.BT.3.4}] \\
\rho_0 := \tfrac{1}{3} \Pi_{\mathcal{R}} \in \mathcal{D}_1(\mathcal{H}_{pq}) &\implies p_{\mathcal{V}}(\rho_0) = \tfrac{1}{3} \mathfrak{T}(\Pi_{\mathcal{V}} \Pi_{\mathcal{R}}) = 0 && [\text{D.BT.3.4}, \text{T.BT.3.3}] \\
\rho_\pi := \Pi_{\mathcal{V}} \in \mathcal{D}_1(\mathcal{H}_{pq}) &\implies p_{\mathcal{V}}(\rho_\pi) = \mathfrak{T}(\Pi_{\mathcal{V}}^2) = 1 && [\text{D.BT.3.4}, \text{T.BT.3.3}] \quad \blacksquare
\end{aligned}\]

M.QB.0.1 [\mathrm{SO3}]
Stmt: \forall U \in \mathrm{SU}(2) : \bigl( \mathrm{Ad}_U \in \mathrm{SO}(3) \wedge \det \mathrm{Ad}_U = 1 \bigr) \wedge \forall R \in \mathrm{SO}(3), \exists U \in \mathrm{SU}(2) : \bigl( R = \mathrm{Ad}_U \wedge ( \mathrm{Ad}_U = I_3 \iff U \in \{ \pm I_2 \} ) \bigr)
Proof: \[\begin{aligned} \mathrm{Ad}_U X := U X U^\dagger \wedge \mathrm{Ad}_U([X, Y]) = [\mathrm{Ad}_U X, \mathrm{Ad}_U Y] \wedge \dim_{\mathbb{R}} \mathfrak{su}(2) = 3 &\implies \mathrm{Ad}_U \in \mathrm{GL}(3, \mathbb{R}) \wedge \det \mathrm{Ad}_U = \pm 1 && [\text{M.BT.3.1}] \\ \theta \mapsto \det \mathrm{Ad}_{e^{i\theta(\hat{n} \cdot \sigma)}} \in \{\pm 1\} \wedge \det \mathrm{Ad}_{I_2} = 1 &\implies \det \mathrm{Ad}_U = 1 \implies \mathrm{Ad}_U \in \mathrm{SO}(3) && [\text{M.BT.3.1}] \\ \mathrm{Ad}_U = I_3 \iff \forall X \in \mathfrak{su}(2) : [U, X] = 0 &\iff U \in \{ \pm I_2 \} \wedge \forall R \in \mathrm{SO}(3), \exists U : R = \mathrm{Ad}_U && [\text{M.BT.3.3}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/bf01397326

D.QB.0.1 [\mathcal{E}_{st},f_{AB}{}^C]
Type: \mathcal{E}_{st} \subseteq \mathfrak{H}(\mathbb{C}^4) \wedge f_{AB}{}^C \in \mathbb{R}
Sema:
\forall s,t \in \{+,-\} : \mathcal{E}_{st} := \{ X \in \mathfrak{H}(\mathbb{C}^4) : S(X) = s X \wedge T(X) = t X \} \wedge \bigl( T_A^\dagger = T_A \implies [T_A, T_B] = i\, f_{AB}{}^C T_C \bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.2}

D.QB.0.2 [E_0,\Sigma,W_i,J_i,K_i,E^{ij}]
Type: E_0, \Sigma, W_i, J_i, K_i, E^{ij}, \hat{E}^{ij} \in \mathfrak{H}(\mathbb{C}^4)
Sema:
E_0 := \sigma_0 \otimes \sigma_0 \wedge \Sigma := \sum_{i=1}^{3} \sigma_i \otimes \sigma_i \wedge W_i := \tfrac{1}{2}(\sigma_0 \otimes \sigma_i + \sigma_i \otimes \sigma_0) \wedge J_i := \tfrac{1}{2}\sum_{a,b=1}^{3} \varepsilon_{iab}(\sigma_a \otimes \sigma_b) \wedge K_i := \tfrac{1}{2}(\sigma_0 \otimes \sigma_i - \sigma_i \otimes \sigma_0) \wedge E^{ij} := \tfrac{1}{2}(\sigma_i \otimes \sigma_j + \sigma_j \otimes \sigma_i) \wedge \hat{E}^{ij} := E^{ij} - \tfrac{1}{3}\delta^{ij}\Sigma
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}

D.QB.0.3 [\mathfrak{P}_4,\mathfrak{F}_4,\gamma_{\mathcal{F}}]
Type: \mathfrak{P}_4 \subset \mathfrak{H}(\mathbb{C}^4) \wedge \mathfrak{F}_4 \subset \mathcal{P}(\mathfrak{P}_4) \wedge \gamma_{\mathcal{F}}, P_\pm^{(\mathcal{F})} \in \mathfrak{H}(\mathbb{C}^4)
Sema:
\mathfrak{P}_4 := \{ \sigma_\mu \otimes \sigma_\nu : (\mu,\nu) \in \{0,1,2,3\}^2 \setminus \{(0,0)\} \} \wedge \mathfrak{F}_4 := \bigl\{ \{e_1,e_2,e_3,e_4\} \subseteq \mathfrak{P}_4 : \forall a \neq b : \{e_a, e_b\} = 0 \bigr\} \wedge \gamma_{\mathcal{F}} := e_1 e_2 e_3 e_4 \wedge P_\pm^{(\mathcal{F})} := \tfrac{1}{2}(I_4 \mp \gamma_{\mathcal{F}})
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.1.4}, \text{D.BT.2.4}, \text{D.BT.3.2}

D.QB.0.4 [\mathcal{R},\mathcal{V},\alpha]
Type: \varepsilon_q \in [0,1] \wedge \mathcal{R}, E_{\mathcal{R}}, \mathcal{V} \subseteq (\mathcal{Q} \times \mathcal{Q}) \setminus \Delta_{\mathcal{Q}} \wedge n_{\mathcal{R}} : \mathcal{Q} \to \tau \wedge \alpha : \mathcal{R} \to \Phi_0
Sema:
\bigl( (p,q) \in \mathcal{R} :\iff p_{\mathcal{V}}(\rho_{pq}) \le \varepsilon_q \vee p_{\mathcal{V}}(\rho_{pq}) \ge 1 - \varepsilon_q \bigr) \wedge E_{\mathcal{R}} := \mathcal{R} \wedge \mathcal{V} := ((\mathcal{Q} \times \mathcal{Q}) \setminus \Delta_{\mathcal{Q}}) \setminus \mathcal{R} \wedge n_{\mathcal{R}}(p) := |\{ q \in \mathcal{Q} : (p,q) \in \mathcal{R} \}| \wedge n_{\mathcal{R}} := \sum_{p \in \mathcal{Q}} n_{\mathcal{R}}(p) \wedge \alpha_{pq} := 0 \cdot \mathbf{1}_{[0, \varepsilon_q]}(p_{\mathcal{V}}(\rho_{pq})) + \pi \cdot \mathbf{1}_{[1 - \varepsilon_q, 1]}(p_{\mathcal{V}}(\rho_{pq}))
Basis: \text{A.2}, \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.3.4}

D.QB.0.5 [\Phi,\sigma_e,V_n,\mathcal{G}_n]
Type: \Phi \subset \mathbb{R} \wedge \phi : E_{\mathcal{R}} \to \Phi \wedge \sigma : E_{\mathcal{R}} \to \{+1,-1\} \wedge V, \mathcal{G} : \tau \to \mathcal{P}(\mathcal{Q}) \wedge \mathcal{R}_\to : \mathcal{Q} \to \mathcal{P}(E_{\mathcal{R}})
Sema:
\Phi := \Phi_0 \wedge \forall e \in E_{\mathcal{R}} : \sigma_e := e^{i\phi_e} = (-1)^{\phi_e/\pi} \wedge V_n := \{ v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) = n \} \wedge \mathcal{G}_n := V_n \wedge \mathcal{R}_\to(p) := \{ (p,q) \in E_{\mathcal{R}} : q \in \mathcal{Q} \}
Basis: \text{A.2}, \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.0.4}

D.QB.0.6 [\mathcal{H}_{\mathfrak{s}}^{(n)}]
Type: \mathcal{H}_{\mathfrak{s}}^{(n)} : \mathbf{Set}
Sema:
\forall n \in \tau_+ : \mathcal{H}_{\mathfrak{s}}^{(n)} := \operatorname{span}_{\mathbb{C}}\{ |1\rangle, \dots, |n\rangle \} \cong \mathbb{C}^n
Basis: \text{A.3}, \text{D.BT.0.5}, \text{D.BT.2.4}

T.QB.0.1 [\eta,\mathfrak{o}]
Stmt: \forall \eta' \in \{\pm 1\}^4 : \Bigl[ \bigl( \exists!\, \mathfrak{o} \in \{0,1,2,3\} : \forall \mu \neq \mathfrak{o} : \eta'^{\mathfrak{o}} = -\eta'^\mu \bigr) \wedge T_{\eta'}(\sigma_\mu \otimes \sigma_\nu) := \eta'^\mu \eta'^\nu (\sigma_\mu \otimes \sigma_\nu) \implies \bigl( T_{\eta'} = T_{-\eta'} \wedge [S, T_{\eta'}] = 0 \wedge (\forall k,l \in \{1,2,3\} : \exists U \in \mathrm{SU}(2) : \mathrm{Ad}_{U \otimes U} \circ T_{\eta^{(k)}} \circ \mathrm{Ad}_{U \otimes U}^{-1} = T_{\eta^{(l)}}) \wedge (\forall k \in \{1,2,3\}, \forall U \in \mathrm{SU}(2) : \mathrm{Ad}_{U \otimes U} \circ T_{\eta^{(0)}} \circ \mathrm{Ad}_{U \otimes U}^{-1} \neq T_{\eta^{(k)}}) \wedge (\forall U \in \mathrm{SU}(2) : T_{\eta'} \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T_{\eta'} \iff \mathfrak{o} = 0) \bigr) \Bigr]
Proof:
\[\begin{aligned}
(-\eta'^\mu)(-\eta'^\nu) = \eta'^\mu \eta'^\nu &\implies T_{\eta'} = T_{-\eta'} \wedge S T_{\eta'}(\sigma_\mu \otimes \sigma_\nu) = \eta'^\mu \eta'^\nu (\sigma_\nu \otimes \sigma_\mu) = T_{\eta'} S(\sigma_\mu \otimes \sigma_\nu) && [\text{T.BT.3.3}] \\
\zeta_i := \eta'^0 \eta'^i \wedge \mathsf{D}_\zeta(\sigma_\mu) := \zeta_\mu \sigma_\mu &\implies T_{\eta'} = \mathsf{D}_\zeta \otimes \mathsf{D}_\zeta \wedge \mathrm{Ad}_U \mathsf{D}_\zeta \mathrm{Ad}_U^{-1} = \mathsf{D}_{\zeta'} && [\text{M.QB.0.1}, \text{M.BT.3.1}] \\
\mathfrak{o} = 0 \implies \operatorname{spec}(\mathsf{D}_\zeta|_{\operatorname{span}\{\sigma_i\}}) = \{-1,-1,-1\} &\wedge \mathfrak{o} = k \ge 1 \implies \operatorname{spec}(\mathsf{D}_\zeta|_{\operatorname{span}\{\sigma_i\}}) = \{-1,+1,+1\} && [\text{M.BT.3.1}] \\
&\implies T_{\eta^{(1)}} \sim T_{\eta^{(2)}} \sim T_{\eta^{(3)}} \wedge T_{\eta^{(0)}} \not\sim T_{\eta^{(k)}} && [\text{M.QB.0.1}, \text{M.BT.3.1}] \\
\mathfrak{o} = 0 &\implies T_{\eta'} = T \implies \forall U \in \mathrm{SU}(2) : T_{\eta'} \circ \mathrm{Ad}_{U \otimes U} = \mathrm{Ad}_{U \otimes U} \circ T_{\eta'} && [\text{T.BT.3.3}] \\
U_c := \tfrac{1}{2}\bigl(I_2 - i(\sigma_1 + \sigma_2 + \sigma_3)\bigr) \in \mathrm{SU}(2) &\implies \forall i \in \{1,2,3\} : \mathrm{Ad}_{U_c}(\sigma_i) = \sigma_{(i \bmod 3) + 1} && [\text{M.BT.3.1}] \\
T_{\eta'} \circ \mathrm{Ad}_{U_c \otimes U_c}(\sigma_0 \otimes \sigma_i) = \mathrm{Ad}_{U_c \otimes U_c} \circ T_{\eta'}(\sigma_0 \otimes \sigma_i) &\implies \eta'^0 \eta'^{(i \bmod 3) + 1} = \eta'^0 \eta'^i \implies \eta'^1 = \eta'^2 = \eta'^3 \implies \mathfrak{o} = 0 && [\text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.0.2 [\mathcal{E}_{st}]
Stmt: \mathfrak{H}(\mathbb{C}^4) = \mathcal{E}_{++} \oplus \mathcal{E}_{+-} \oplus \mathcal{E}_{-+} \oplus \mathcal{E}_{--} \wedge (\dim \mathcal{E}_{++}, \dim \mathcal{E}_{+-}, \dim \mathcal{E}_{-+}, \dim \mathcal{E}_{--}) = (7,3,3,3)
Proof:
\[\begin{aligned}
S^2 = T^2 = \mathbb{1} \wedge [S,T] = 0 &\implies \mathfrak{H}(\mathbb{C}^4) = \bigoplus_{s,t \in \{+,-\}} \mathcal{E}_{st} && [\text{T.BT.3.3}, \text{D.QB.0.1}, \text{M.BT.3.1}] \\
\eta = (-,+,+,+) &\implies (\dim \mathcal{E}_{++}, \dim \mathcal{E}_{+-}, \dim \mathcal{E}_{-+}, \dim \mathcal{E}_{--}) = (4+3, 3, 3, 3) = (7,3,3,3) && [\text{T.BT.3.3}, \text{M.BT.3.1}] \quad \blacksquare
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
1 + 1 + 5 + 3 + 3 + 3 = 16 = \dim_{\mathbb{R}} \mathfrak{H}(\mathbb{C}^4) &\implies \mathfrak{H}(\mathbb{C}^4) = \operatorname{span}_{\mathbb{R}}\{ E_0, \Sigma, \hat{E}^{ij}, W_i, J_i, K_i \} && [\text{T.BT.3.2}, \text{T.QB.0.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.0.4 [\mathbb{S},\Pi_{\mathcal{R}},\Pi_{\mathcal{V}}]
Stmt: \mathbb{S} = \tfrac{1}{2}(E_0 + \Sigma) \wedge \Pi_{\mathcal{R}} = \tfrac{1}{4}(3E_0 + \Sigma) \wedge \Pi_{\mathcal{V}} = \tfrac{1}{4}(E_0 - \Sigma) \wedge \mathfrak{T}(\Pi_{\mathcal{R}}) = 3 \wedge \mathfrak{T}(\Pi_{\mathcal{V}}) = 1 \wedge \Bigl( \forall X \in \mathfrak{H}(\mathbb{C}^4) : \bigl[ (S(X) = X \iff [\mathbb{S}, X] = 0) \wedge (S(X) = -X \iff \{\mathbb{S}, X\} = 0) \bigr] \Bigr) \wedge \sum_{i=1}^{3} W_i^2 = \tfrac{3}{2}E_0 + \tfrac{1}{2}\Sigma = 2\Pi_{\mathcal{R}}
Proof:
\[\begin{aligned}
\forall a,b \in \Phi_0 &: \tfrac{1}{2}(E_0 + \Sigma)|ab\rangle = |ba\rangle = \mathbb{S}|ab\rangle \implies \mathbb{S} = \tfrac{1}{2}(E_0 + \Sigma) && [\text{D.BT.3.2}, \text{D.QB.0.2}, \text{M.BT.3.1}] \\
\Pi_{\mathcal{R}} &= \tfrac{1}{2}(E_0 + \mathbb{S}) = \tfrac{1}{4}(3E_0 + \Sigma) \wedge \Pi_{\mathcal{V}} = \tfrac{1}{2}(E_0 - \mathbb{S}) = \tfrac{1}{4}(E_0 - \Sigma) && [\text{D.BT.3.4}] \\
\mathfrak{T}(E_0) = 4 \wedge \mathfrak{T}(\Sigma) = 0 &\implies \mathfrak{T}(\Pi_{\mathcal{R}}) = 3 \wedge \mathfrak{T}(\Pi_{\mathcal{V}}) = 1 && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
S(X) = \pm X &\iff \mathbb{S}X\mathbb{S} = \pm X \iff \mathbb{S}X = \pm X\mathbb{S} && [\text{D.BT.3.2}, \text{T.BT.3.3}] \\
\sum_{i=1}^{3} W_i^2 &= \tfrac{1}{4}\sum_{i=1}^{3}(\sigma_0 \otimes \sigma_i + \sigma_i \otimes \sigma_0)^2 = \tfrac{1}{4}(6E_0 + 2\Sigma) = \tfrac{3}{2}E_0 + \tfrac{1}{2}\Sigma = 2\Pi_{\mathcal{R}} && [\text{D.QB.0.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.0.5 [E_0,W_i]
Stmt: \Bigl( \forall X \in \mathfrak{H}(\mathbb{C}^4) : [E_0, X] = 0 \Bigr) \wedge \Bigl( \forall i,j \in \{1,2,3\} : [W_i, W_j] = i\varepsilon_{ijk} W_k \Bigr) \wedge \bigl( \operatorname{span}_{\mathbb{R}}\{W_i\}, -i[\cdot,\cdot] \bigr) \cong \mathfrak{su}(2)
Proof:
\[\begin{aligned}
E_0 = I_2 \otimes I_2 = I_4 &\implies \forall X \in \mathfrak{H}(\mathbb{C}^4) : [E_0, X] = I_4 X - X I_4 = 0 && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
[W_i, W_j] &= \tfrac{1}{4}\bigl( \sigma_0 \otimes [\sigma_i, \sigma_j] + [\sigma_i, \sigma_j] \otimes \sigma_0 \bigr) = \tfrac{1}{4}\bigl( 2i\varepsilon_{ijk}(\sigma_0 \otimes \sigma_k + \sigma_k \otimes \sigma_0) \bigr) = i\varepsilon_{ijk} W_k && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
&\implies \bigl( \operatorname{span}_{\mathbb{R}}\{W_i\}, -i[\cdot,\cdot] \bigr) \cong \mathfrak{su}(2) && [\text{D.QB.0.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.0.6 [\Sigma]
Stmt: \forall i \in \{1,2,3\} : \bigl( [\Sigma, J_i] = 4i K_i \wedge [\Sigma, K_i] = -4i J_i \wedge [\Sigma, W_i] = 0 \bigr)
Proof:
\[\begin{aligned}
\sum_{a=1}^{3} [\sigma_a \otimes \sigma_a, J_i] &= 2i K_i + 2i K_i = 4i K_i && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
\sum_{a=1}^{3} [\sigma_a \otimes \sigma_a, K_i] &= -2i J_i - 2i J_i = -4i J_i && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
\Sigma = 2\mathbb{S} - E_0 \wedge [\mathbb{S}, W_i] = 0 \wedge [E_0, W_i] = 0 &\implies [\Sigma, W_i] = 2[\mathbb{S}, W_i] - [E_0, W_i] = 0 && [\text{T.QB.0.3}, \text{T.QB.0.4}, \text{T.QB.0.5}] \quad \blacksquare
\end{aligned}\]

T.QB.0.7 [J_i,K_j]
Stmt: \forall i,j \in \{1,2,3\} : \bigl( [J_i, J_j] = i\varepsilon_{ijk} W_k \wedge [K_i, K_j] = i\varepsilon_{ijk} W_k \wedge [J_i, K_j] = i(\delta_{ij}\Sigma - E^{ij}) \wedge [W_i, J_j] = i\varepsilon_{ijk} J_k \wedge [W_i, K_j] = i\varepsilon_{ijk} K_k \bigr)
Proof:
\[\begin{aligned}
[J_1, J_2] &= \tfrac{1}{4}[\sigma_2 \otimes \sigma_3 - \sigma_3 \otimes \sigma_2,\, \sigma_3 \otimes \sigma_1 - \sigma_1 \otimes \sigma_3] = \tfrac{1}{4}\bigl( -[\sigma_2, \sigma_1] \otimes I_2 - I_2 \otimes [\sigma_2, \sigma_1] \bigr) = i W_3 && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
[K_1, K_2] &= \tfrac{1}{4}\bigl( I_2 \otimes [\sigma_1, \sigma_2] + [\sigma_1, \sigma_2] \otimes I_2 \bigr) = i W_3 && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
[J_i, K_j] &= \tfrac{i}{2}\varepsilon_{iab}\bigl( \varepsilon_{bjm}(\sigma_a \otimes \sigma_m) - \varepsilon_{ajm}(\sigma_m \otimes \sigma_b) \bigr) = \tfrac{i}{2}\bigl( (\delta_{ij}\Sigma - \sigma_j \otimes \sigma_i) - (\sigma_i \otimes \sigma_j - \delta_{ij}\Sigma) \bigr) = i(\delta_{ij}\Sigma - E^{ij}) && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
[W_3, J_1] &= \tfrac{1}{4}\bigl( -\sigma_3 \otimes [\sigma_3, \sigma_2] + [\sigma_3, \sigma_2] \otimes \sigma_3 \bigr) = i J_2 \wedge [W_3, K_1] = \tfrac{1}{4}\bigl( I_2 \otimes [\sigma_3, \sigma_1] - [\sigma_3, \sigma_1] \otimes I_2 \bigr) = i K_2 && [\text{D.QB.0.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.0.8 [\mathfrak{u}(4)]
Stmt: \bigl( \mathfrak{H}(\mathbb{C}^4), (X,Y) \mapsto -i[X,Y] \bigr) \cong \mathfrak{u}(4) \wedge Z(\mathfrak{u}(4)) = \operatorname{span}_{\mathbb{R}}\{ E_0 \} \wedge \mathfrak{su}(4) = \operatorname{span}_{\mathbb{R}}\{ \Sigma, \hat{E}^{ij}, W_i, J_i, K_i \} \wedge \dim_{\mathbb{R}} \mathfrak{su}(4) = 15
Proof:
\[\begin{aligned}
\forall X,Y \in \mathfrak{H}(\mathbb{C}^4) : (-i[X,Y])^\dagger = -i[X,Y] &\wedge \dim_{\mathbb{R}} \mathfrak{H}(\mathbb{C}^4) = 16 \implies \bigl( \mathfrak{H}(\mathbb{C}^4), -i[\cdot,\cdot] \bigr) \cong \mathfrak{u}(4) && [\text{T.BT.3.2}, \text{D.QB.0.1}, \text{M.BT.3.1}] \\
\forall X \in \mathfrak{H}(\mathbb{C}^4) : [E_0, X] = 0 \wedge (\forall Y : [X, Y] = 0 \implies X \in \operatorname{span}_{\mathbb{R}}\{E_0\}) &\implies Z(\mathfrak{u}(4)) = \operatorname{span}_{\mathbb{R}}\{ E_0 \} && [\text{T.QB.0.5}, \text{M.BT.3.1}] \\
\mathfrak{T}(\sigma_\mu \otimes \sigma_\nu) = 4\delta_{\mu 0}\delta_{\nu 0} &\implies \ker\mathfrak{T} \cap \mathfrak{H}(\mathbb{C}^4) = \operatorname{span}_{\mathbb{R}}\{ \Sigma, \hat{E}^{ij}, W_i, J_i, K_i \} \wedge \dim_{\mathbb{R}} \mathfrak{su}(4) = 15 && [\text{T.QB.0.3}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.0.9 [\mathcal{E}_{++}]
Stmt: \mathcal{E}_{++} = \operatorname{span}_{\mathbb{R}}\{E_0\} \oplus \operatorname{span}_{\mathbb{R}}\{\hat{E}^{ij}\} \oplus \operatorname{span}_{\mathbb{R}}\{\Sigma\} \cong \mathbf{1} \oplus \mathbf{5} \oplus \mathbf{1} \wedge \Bigl( \forall a,i,j : [W_a, \hat{E}^{ij}] = i(\varepsilon_{aik}\hat{E}^{kj} + \varepsilon_{ajk}\hat{E}^{ik}) \Bigr) \wedge \Bigl( \forall c \in \mathbb{R} \setminus \{0\} : E_0 \neq c\Sigma \Bigr)
Proof:
\[\begin{aligned}
[W_a, E_0] = 0 \wedge [W_a, \Sigma] = 0 &\implies \operatorname{span}_{\mathbb{R}}\{E_0\} \cong \mathbf{1} \wedge \operatorname{span}_{\mathbb{R}}\{\Sigma\} \cong \mathbf{1} && [\text{T.QB.0.5}, \text{T.QB.0.6}] \\
[W_a, \hat{E}^{ij}] = [W_a, E^{ij}] - \tfrac{1}{3}\delta^{ij}[W_a, \Sigma] &= i(\varepsilon_{aik}\hat{E}^{kj} + \varepsilon_{ajk}\hat{E}^{ik}) \wedge \delta_{ij}\hat{E}^{ij} = 0 \implies \operatorname{span}_{\mathbb{R}}\{\hat{E}^{ij}\} \cong \mathbf{5} && [\text{D.QB.0.2}, \text{T.QB.0.6}, \text{M.QB.0.1}] \\
E_0 \in Z(\mathfrak{u}(4)) \wedge [\Sigma, J_1] = 4i K_1 \neq 0 &\implies \Sigma \notin Z(\mathfrak{u}(4)) \implies \forall c \in \mathbb{R} \setminus \{0\} : E_0 \neq c\Sigma && [\text{T.QB.0.5}, \text{T.QB.0.6}, \text{T.QB.0.8}] \quad \blacksquare
\end{aligned}\]

T.QB.0.10 [\mathfrak{F}_4]
Stmt: |\mathfrak{F}_4| = 30 \wedge \Bigl( \forall \mathcal{F} \in \mathfrak{F}_4 : \gamma_{\mathcal{F}}^\dagger = \gamma_{\mathcal{F}} \wedge \gamma_{\mathcal{F}}^2 = I_4 \wedge \mathfrak{T}(\gamma_{\mathcal{F}}) = 0 \wedge \forall e \in \mathcal{F} : \{\gamma_{\mathcal{F}}, e\} = 0 \wedge \langle \mathcal{F} \rangle_{\mathbb{R}} \cong Cl(4,0) \Bigr) \wedge \Bigl( \forall P \in \mathfrak{P}_4 : |\{\mathcal{F} \in \mathfrak{F}_4 : \gamma_{\mathcal{F}} = \pm P\}| = 2 \Bigr) \wedge \Bigl( \mathcal{F}_0 := (\sigma_1 \otimes \sigma_2, \sigma_2 \otimes \sigma_2, \sigma_3 \otimes \sigma_2, \sigma_0 \otimes \sigma_1) \in \mathfrak{F}_4 \implies \gamma_{\mathcal{F}_0} = \sigma_0 \otimes \sigma_3 \wedge \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{R}}) = 2 \wedge \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{V}}) = 1 \Bigr) \wedge \bigl( \{ M \in \mathrm{End}(\mathbb{C}^4) : \forall i : [M, W_i] = 0 \} = \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} \wedge \neg \exists M \in \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} : (M^2 = I_4 \wedge \mathfrak{T}(M) = 0) \bigr) \wedge \bigl( \{ M \in \mathrm{End}(\mathbb{C}^4) : \forall i : \{M, W_i\} = 0 \} = \mathbb{C}\,\Pi_{\mathcal{V}} \wedge \operatorname{rk}(\Pi_{\mathcal{V}}) = 1 \bigr) \wedge \bigl( \{ m \in \mathrm{End}(\mathbb{C}^2) : \forall i : [m, \sigma_i] = 0 \} = \mathbb{C}\,I_2 \wedge \{ m \in \mathrm{End}(\mathbb{C}^2) : \forall i : \{m, \sigma_i\} = 0 \} = \{0\} \bigr) \wedge \bigl( \forall i : W_i \Pi_{\mathcal{V}} = 0 \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im} \Pi_{\mathcal{V}} \bigr) \wedge \bigl( \forall \mathcal{F} \in \mathfrak{F}_4 : [\gamma_{\mathcal{F}}, \mathbb{S}] = 0 \iff \exists i \in \{1,2,3\} : \gamma_{\mathcal{F}} = \pm \sigma_i \otimes \sigma_i \bigr)
Proof:
\[\begin{aligned}
\gamma_{\mathcal{F}}^2 &= (-1)^{\binom{4}{2}} e_1^2 e_2^2 e_3^2 e_4^2 = I_4 \wedge \mathfrak{T}(\gamma_{\mathcal{F}}) = -\mathfrak{T}(e_2 e_3 e_4 e_1) = -\mathfrak{T}(\gamma_{\mathcal{F}}) \implies \mathfrak{T}(\gamma_{\mathcal{F}}) = 0 && [\text{D.QB.0.3}, \text{M.BT.3.1}] \\
|\mathfrak{F}_4| &= 30 \wedge \forall P \in \mathfrak{P}_4 : |\{\mathcal{F} \in \mathfrak{F}_4 : \gamma_{\mathcal{F}} = \pm P\}| = 2 \wedge \forall \mathcal{F} \in \mathfrak{F}_4 : \dim_{\mathbb{R}} \langle \mathcal{F} \rangle_{\mathbb{R}} = 16 \implies \langle \mathcal{F} \rangle_{\mathbb{R}} \cong Cl(4,0) && [\text{D.QB.0.3}, \text{M.BT.3.1}] \\
\gamma_{\mathcal{F}_0} &= (\sigma_1\sigma_2\sigma_3\sigma_0) \otimes (\sigma_2^3\sigma_1) = (i I_2) \otimes (-i\sigma_3) = \sigma_0 \otimes \sigma_3 \implies \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{R}}) = 2 \wedge \operatorname{rk}(P_\pm^{(\mathcal{F}_0)}\Pi_{\mathcal{V}}) = 1 && [\text{D.QB.0.3}, \text{T.QB.0.4}, \text{M.BT.3.1}] \\
[M, W_i] = 0\ (\forall i) &\iff M \in \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} && [\text{T.BT.3.5}, \text{T.QB.0.5}] \\
M = a\Pi_{\mathcal{R}} + b\Pi_{\mathcal{V}} \wedge M^2 = I_4 &\implies a^2 = b^2 = 1 \implies \mathfrak{T}(M) = 3a + b \in \{\pm 4, \pm 2\} \implies \mathfrak{T}(M) \neq 0 && [\text{T.QB.0.4}] \\
M \in \mathrm{GL}_4(\mathbb{C}) \wedge \{M, W_i\} = 0\ (\forall i) &\implies \mathrm{Ad}_M([W_1, W_2]) = [-W_1, -W_2] = i W_3 \neq -i W_3 = \mathrm{Ad}_M(i W_3) \implies \bot && [\text{T.QB.0.5}] \\
\sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} &\implies \forall i : W_i \Pi_{\mathcal{V}} = 0 \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im}\Pi_{\mathcal{V}} \wedge \{M : \{M, W_i\} = 0\} = \mathbb{C}\Pi_{\mathcal{V}} && [\text{T.QB.0.4}, \text{M.BT.3.1}] \\
\mathbb{C}^2 \wedge \neg\exists W : \bigl(0 \subsetneq W \subsetneq \mathbb{C}^2 \wedge \forall U \in \mathrm{SU}(2) : U W \subseteq W\bigr) &\implies \{m : \forall i : [m,\sigma_i] = 0\} = \mathbb{C}I_2 \wedge \{m : \forall i : \{m,\sigma_i\} = 0\} = \{0\} && [\text{M.BT.3.3}, \text{M.BT.3.1}] \\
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
\varepsilon_q = 0 \wedge \rho_{pq} \succeq 0 \wedge \Pi_{\mathcal{V}} \succeq 0 &\implies \bigl( \mathfrak{T}(\Pi_{\mathcal{V}} \rho_{pq}) = 0 \iff \Pi_{\mathcal{V}} \rho_{pq} \Pi_{\mathcal{V}} = 0 \iff \operatorname{supp}(\rho_{pq}) \subseteq \vee^2 \bigr) && [\text{D.BT.3.1}, \text{T.QB.0.4}, \text{M.BT.3.1}] \\
\varepsilon_q = 0 \wedge \operatorname{rk}(\Pi_{\mathcal{V}}) = 1 &\implies \bigl( \mathfrak{T}(\Pi_{\mathcal{V}} \rho_{pq}) = 1 \wedge \mathfrak{T}(\rho_{pq}) = 1 \iff \rho_{pq} = \Pi_{\mathcal{V}} \bigr) && [\text{D.BT.3.1}, \text{T.QB.0.4}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.0.13 [\Phi]
Stmt: \forall e \in E_{\mathcal{R}} : \Bigl( e^{i\phi_e} \in \mathrm{O}(\wedge^2_{\mathbb{R}}) \implies e^{i\phi_e} \in \{+1, -1\} = e^{i\Phi_0} \wedge \phi_e \in \Phi_0 \pmod{2\pi} \wedge \log_2 |\Phi_0| = 1 \Bigr)
Proof:
\[\begin{aligned}
\dim_{\mathbb{C}} \mathcal{H}_q = 2 &\implies \dim_{\mathbb{R}} \wedge^2_{\mathbb{R}} = \binom{2}{2} = 1 && [\text{T.BT.3.1}, \text{T.BT.3.3}, \text{M.BT.3.1}] \\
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

D.QB.1.1 [g_{\mu\nu},\Upsilon,\mathfrak{h},\Omega,N_i]
Type: \mathfrak{h} : E_{\mathcal{R}} \to \mathbb{R}_{>0} \wedge X_{(+)} \in \mathcal{E}_{++} \wedge X_{(-)} \in \mathcal{E}_{+-} \wedge \bar{g}_{\mu\nu}, g_{\mu\nu}, \Omega, \Upsilon, G_N, \kappa, g, g', c_W, \varTheta, \varkappa, \beta, \alpha_\Omega \in \mathbb{R}
Sema:
[\mathfrak{h}] := -\tfrac{1}{2} \wedge [\mathfrak{h}] = [\mathfrak{h}] \wedge (c = \hbar = k_B = 1) \wedge G_N := \frac{\mathfrak{h}^2}{4\ln 2} \wedge \kappa^2 := 8\pi G_N \wedge X_{(+)} := a_{00} E_0 + q_{ij} E^{ij} \wedge q_{ij} = q_{ji} \wedge X_{(-)} := w_i W_i \wedge \Sigma_{\mathrm{tr}} := \delta^{ij} q_{ij} \wedge \hat{h}_{ij} := q_{ij} - \tfrac{1}{3}\delta_{ij}\Sigma_{\mathrm{tr}} \wedge h := \tfrac{1}{3}\Sigma_{\mathrm{tr}} \wedge N_i := \beta w_i \wedge \Omega := e^{\alpha_\Omega a_{00}} \wedge \bar{g}_{00} := -1 \wedge \bar{g}_{0i} := \varkappa N_i \wedge \bar{g}_{ij} := \delta_{ij} + \varkappa(\hat{h}_{ij} + \tfrac{1}{3}\delta_{ij}\Sigma_{\mathrm{tr}}) \wedge g_{\mu\nu} := \Omega^2 \bar{g}_{\mu\nu} \wedge \Upsilon := \ln \Omega \wedge \mathfrak{h}(e) := \Omega(e)\,\mathfrak{h} = e^{\Upsilon(e)}\,\mathfrak{h} \wedge \mathfrak{h} = \mathfrak{h}(e)\big|_{\Omega(e) = 1} \wedge [\Omega] = [\Upsilon] = 0 \wedge \Upsilon_\mu := \bar{\nabla}_\mu \Upsilon
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.0.2}, \text{D.QB.0.4}

D.QB.1.2 [\delta h,J^\pm,\mathfrak{C}(\mathcal{R})]
Type: s,t : E_{\mathcal{R}} \to \mathcal{Q} \wedge \delta h : \mathcal{P}(E_{\mathcal{R}}) \to \tau \wedge J^+, J^- \subseteq \mathcal{D}_1(\mathcal{H}_{pq})^2 \wedge \mathfrak{C}(\mathcal{R}) : \mathbf{Set} \wedge \mathcal{B}_J \subseteq \mathfrak{C}(\mathcal{R}) \wedge x^0 : \tau \to \mathbb{R} \wedge \mathrm{dom}_\tau : \mathcal{Q} \to \mathcal{P}(\mathcal{Q} \cup E_{\mathcal{R}})
Sema:
s(p,q) := p \wedge t(p,q) := q \wedge \delta h(\gamma) := |\{ e \in \gamma : e \in E_{\mathcal{R}} \}| \wedge \bigl( (\rho, \rho') \in J^+ :\iff (p,q) \notin \mathcal{R}(\rho) \wedge (p,q) \in \mathcal{R}(\rho') \bigr) \wedge \bigl( (\rho, \rho') \in J^- :\iff (p,q) \in \mathcal{R}(\rho) \wedge (p,q) \notin \mathcal{R}(\rho') \bigr) \wedge \mathfrak{C}(\mathcal{R}) := \{ (E_C, \sigma_C, J_C, \tau_C) : E_C \subseteq E_{\mathcal{R}} \wedge |E_C| < \aleph_0 \wedge \sigma_C : E_C \to \{\pm 1\} \wedge J_C : E_C \to \{+1, -1\} \wedge \tau_C : V(E_C) \to \tau^2 \} \wedge \bigl( C \in \mathcal{B}_J :\iff |J_C^{-1}(+1)| = |J_C^{-1}(-1)| \bigr) \wedge x^0(\tau_n) := \sum_{k < n} \delta\tau_k \wedge \mathrm{dom}_\tau(v) \subseteq \{ v \} \cup \{ e \in E_{\mathcal{R}} : v \in \{s(e), t(e)\} \}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.1}, \text{D.QB.0.4}

D.QB.1.3 [\mathcal{P}_{\mathcal{R}},ds^2,\widehat{ds}^{\,2},\widehat{ds}_0^{\,2},\widehat{ds}_{\bar{g}}^{\,2},\mathrm{Hol}]
Type: \mathcal{P}_{\mathcal{R}} : \mathbf{Set} \wedge \partial : \mathcal{P}_{\mathcal{R}} \to \mathbb{Z}[\mathcal{Q}] \wedge \mathcal{P}_\circ, \mathcal{P}_\to, \mathcal{T}_0, \Gamma_\gamma, \Gamma_g \subseteq \mathcal{P}_{\mathcal{R}} \wedge ds^2, \widehat{ds}^{\,2}, \widehat{ds}_0^{\,2}, \widehat{ds}_{\bar{g}}^{\,2} : E_{\mathcal{R}} \to \mathbb{R} \wedge \Theta, \Phi_{\mathrm{sp}} : \mathcal{P}_{\mathcal{R}} \to \mathbb{R} \wedge \mathrm{Hol} : \mathcal{P}_{\mathcal{R}} \to \mathrm{U}(1)
Sema:
\mathcal{P}_{\mathcal{R}} := \Bigl\{ (e_1, \dots, e_k) \in E_{\mathcal{R}}^k : k \in \tau_+ \wedge \forall j < k : t(e_j) = s(e_{j+1}) \Bigr\} \wedge s(e_1, \dots, e_k) := s(e_1) \wedge t(e_1, \dots, e_k) := t(e_k) \wedge \partial c := t(c) - s(c) \wedge \mathcal{P}_\circ := \{ c \in \mathcal{P}_{\mathcal{R}} : \partial c = 0 \wedge c \in \mathcal{B}_J \} \wedge \mathcal{P}_\to := \mathcal{P}_{\mathcal{R}} \setminus \mathcal{P}_\circ \wedge \Delta S := \mathsf{E}_\circ + \mathsf{E}_\to \wedge ds^2(e) := g_{\mu\nu}(e)\,\Delta x^\mu_e\,\Delta x^\nu_e \wedge \widehat{ds}^{\,2}(e) := \frac{ds^2(e)}{\mathfrak{h}^2} \wedge \widehat{ds}_0^{\,2}(e) := \widehat{ds}^{\,2}(e) \wedge \widehat{ds}_{\bar{g}}^{\,2}(e) := \frac{ds^2(e)}{\mathfrak{h}(e)^2} = \frac{\bar{g}_{\mu\nu}(e)\,\Delta x^\mu_e\,\Delta x^\nu_e}{\mathfrak{h}^2} \wedge \bigl( \widehat{ds}^{\,2}(e) = 0 \iff \widehat{ds}_{\bar{g}}^{\,2}(e) = 0 \iff ds^2(e) = 0 \bigr) \wedge \Delta x^{\mu}_{(q,p)} = -\Delta x^{\mu}_{(p,q)} \wedge \Theta(\gamma) := \sum_{e \in \gamma} \widehat{ds}^{\,2}(e) \wedge \Phi_{\mathrm{sp}}(\gamma) := \sum_{e \in \gamma} \alpha_e\,\widehat{ds}^{\,2}(e) \wedge \mathrm{Hol}(\gamma) := e^{i\Phi_{\mathrm{sp}}(\gamma)} \wedge \mathcal{T}_0 := \{ \gamma \in \mathcal{P}_{\mathcal{R}} : \forall e \in \gamma : \widehat{ds}^{\,2}(e) = 0 \} \wedge \Gamma_\gamma := \{ c \in \mathcal{T}_0 : V(c) \subseteq V_2 \} \wedge \Gamma_g := \{ c \in \mathcal{T}_0 : V(c) \cap V_3 \neq \emptyset \}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.0.7}, \text{D.BT.1.1}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.0.4}, \text{D.QB.0.5}, \text{D.QB.1.1}

D.QB.1.4 [f_v,\aleph,q_{\mathrm{EM}},G,\mathcal{J}]
Type: f_v : V_{(1,1)} \to \{-1,0,+1\} \wedge \aleph : \{\pm 1\}^{E_C} \times \mathfrak{C}(\mathcal{R}) \to \tau \wedge q_{\mathrm{EM}} : \mathcal{P}_{\mathcal{R}} \to \{-1,0,+1\} \wedge G^{(n)} : E_{\mathcal{R}} \to \mathrm{U}(1) \wedge \mathcal{J} : \mathfrak{C}(\mathcal{R}) \to \mathbb{C}
Sema:
f_v := \frac{\sigma_{\rightarrow}(v) - \sigma_{\leftarrow}(v)}{2} \wedge \aleph_v := |f_v| \wedge \aleph(\sigma, C) := \sum_{v \in C} \aleph_v \wedge q_{\mathrm{EM}}(c) := \frac{\sigma_{s(c)} - \sigma_{t(c)}}{2} \wedge G^{(n)}(e) := \sigma_e \exp\bigl(i\alpha_e \widehat{ds}^{\,2}(e)\bigr) \wedge \mathcal{J}(C) := \prod_{e \in J_C^{-1}(+1)} (+1) \cdot \prod_{e \in J_C^{-1}(-1)} (+1)^*
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.QB.0.4}, \text{D.QB.0.5}, \text{D.QB.1.2}, \text{D.QB.1.3}

D.QB.1.5 [\mathbf{F},\mathcal{K}_n,\mathcal{P}_M^{(n)},\varTheta_\star]
Type: \mathfrak{I}_{\mathbf{F}} : \mathbf{Set} \wedge \mathcal{K}_A : \mathbf{Set} \wedge \mathbf{F} : \mathcal{K}_A \to \mathcal{K}_A \wedge \varTheta_\star : M \to \mathbb{R}_{>0} \wedge \varTheta_\star^{(0)} \in \mathbb{R}_{>0} \wedge \iota_n : \mathfrak{u}(n) \to \mathcal{K}_A\ (n \in \{1,2,3\}) \wedge \mathcal{A} : \tau \to \mathcal{P}(\mathfrak{I}_{\mathbf{F}}) \wedge \mathcal{K}_n \subseteq \mathcal{K}_A \wedge \mathcal{P}_M^{(n)} \in \mathrm{End}(\mathcal{K}_A)
Sema:
\mathfrak{I}_{\mathbf{F}} := \{ J^+, J^-, G, W, H, D^+, \mathrm{EM}, \mathrm{S}, D^- \} \wedge \mathcal{K}_A := \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} \mathcal{K}^{(A)} \wedge \mathbf{F} := \mathbf{F}_{(+,\mathcal{R})} \oplus \mathbf{F}_{(-,\mathcal{R})} \oplus \mathbf{F}_{(+,\mathcal{V})} \oplus \mathbf{F}_{(-,\mathcal{V})} \oplus \mathbf{F}_{\mathrm{v}} \wedge \mathbf{F}_{(+,\mathcal{R})} := F_G \oplus F_H \oplus F_{D^+} \wedge \mathbf{F}_{(-,\mathcal{R})} := F_{W^+} \oplus F_{W^-} \oplus F_Z \wedge \mathbf{F}_{(+,\mathcal{V})} := F_{J^+} \wedge \mathbf{F}_{(-,\mathcal{V})} := F_{J^-} \wedge \mathbf{F}_{\mathrm{v}} := F_{\mathrm{EM}} \oplus F_{\mathrm{S}} \oplus F_{D^-} \wedge F_{D^+} := \varTheta_\star\,\mathbb{I} \wedge \varTheta_\star : M \to \mathbb{R}_{>0} \wedge \varTheta_\star(x) := \Omega(x)^2\,\varTheta_\star^{(0)} \wedge \varTheta_\star^{(0)} := \varTheta\,\mathfrak{h}^2 \wedge F_{D^-} := \bigoplus_{n \ge 4} F_n \wedge \iota_2(Z(\mathfrak{u}(2))) := \mathcal{K}^{(\mathrm{EM})} \wedge \iota_3(\mathfrak{su}(3)) := \mathcal{K}^{(\mathrm{S})} \wedge \mathcal{K}_n := \bigoplus_{A \in \mathcal{A}(n)} \mathcal{K}^{(A)} \wedge (\mathcal{P}_M^{(n)})^2 = \mathcal{P}_M^{(n)} = (\mathcal{P}_M^{(n)})^\dagger \wedge \operatorname{im}(\mathcal{P}_M^{(n)}) = \mathcal{K}_n \wedge \mathbf{F}_M^{(n)} := \mathcal{P}_M^{(n)} \mathbf{F} \mathcal{P}_M^{(n)}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.3.2}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.4}

D.QB.1.6 [w,Z,\mathfrak{U}_\star]
Type: w : \mathfrak{C}(\mathcal{R}) \to \mathbb{C} \wedge Z : \mathcal{P}(\mathcal{Q}^2) \to \mathbb{C} \wedge Z_n : \mathcal{P}(\mathcal{Q}^2) \to \mathbb{C} \wedge \mathfrak{U}_\star \subseteq \mathfrak{C}(\mathcal{R})
Sema:
w(C) := \mathcal{J}(C) \Bigl( \prod_{e \in E_C} G(e) \Bigr) (-1)^{\aleph(\sigma, C)} \wedge Z(\mathcal{R}) := \sum_{C \in \mathfrak{C}(\mathcal{R})} \sum_{\sigma} w(C) \wedge Z_n(\mathcal{R}) := \lim_{\varepsilon \to 0^+} \langle \psi_1 | \bigl((1 + i\varepsilon)I - \mathbf{F}_M^{(n)}\bigr)^{-1} | \psi_0 \rangle \wedge \bigl( \mathrm{pole}(Z_n(\mathcal{R})) = k^2 \implies m^2 := k^2 \bigr) \wedge \mathfrak{U}_\star := \bigl\{ C \in \mathfrak{C}(\mathcal{R}) : \partial C = 0 \wedge C \in \mathcal{B}_J \wedge C \in \operatorname{im}(\mathcal{P}_M) \bigr\}
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.QB.0.4}, \text{D.QB.1.2}, \text{D.QB.1.4}, \text{D.QB.1.5}

D.QB.1.7 [W^\pm,Z,A,B,M,\Pi_{\mathcal{C}}]
Type: W^\pm \in \mathfrak{su}(2)_{\mathbb{C}} \wedge Z, A \in \mathcal{K}_A \wedge \theta_W \in \mathbb{R} \wedge q^i \in \mathcal{H}_{\mathfrak{s}}^{(3)} \wedge r_i \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \wedge B, M \in \mathbb{C} \wedge \Pi_{\mathcal{C}}(\Sigma; C) \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(\Sigma)})
Sema:
W^\pm := \frac{1}{\sqrt{2}}(W_1 \mp i W_2) \wedge Z := \cos\theta_W\, W_3 - \sin\theta_W\, Y \wedge A := \sin\theta_W\, W_3 + \cos\theta_W\, Y \wedge B := \varepsilon_{ijk} q^i q^j q^k \wedge M := \delta^i{}_j q^j r_i \wedge \partial\Sigma := \{ e \in E_{\mathcal{R}} : |\{s(e),t(e)\} \cap \Sigma| = 1 \} \wedge \mathcal{M}(\Sigma) := \{ C|_\Sigma : C \in \mathfrak{U}_\star \} \wedge \partial_{\mathrm{c}}(\Sigma; C) := \{ v \in \mathcal{Q}_{\mathrm{c}}(\Sigma) : \pi_C(v) \not\subseteq \Sigma \} \wedge \mathcal{C}(\Sigma; C) := \mathbf{1}_{\{\emptyset\}}(\partial_{\mathrm{c}}(\Sigma; C)) \wedge \Pi_{\mathcal{C}}(\Sigma; C) := \mathcal{C}(\Sigma; C)\,\mathbb{I}_\Sigma^{(\mathrm{S})}
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.1.6}

D.QB.1.8 [\omega,\Theta_{\mathfrak{L}},\mathfrak{M}]
Type: \omega, \Theta_{\mathfrak{L}} : \mathfrak{C}(\mathcal{R}) \to \mathfrak{C}(\mathcal{R}) \wedge \mathfrak{M} \in \mathrm{End}(V_0 \oplus V_1) \wedge \operatorname{Str} : \mathrm{End}(V_0 \oplus V_1) \to \mathbb{C} \wedge [\cdot,\cdot\} : \mathrm{End}(V_0 \oplus V_1)^2 \to \mathrm{End}(V_0 \oplus V_1)
Sema:
\omega := \bigl( (p,q) \mapsto (q,p) \wedge z \mapsto z^* \bigr) \wedge \Theta_{\mathfrak{L}} : \bigl( (t_0,\dots,t_k) \mapsto (t_k,\dots,t_0) \wedge J^+ \leftrightarrow J^- \wedge G(e) \mapsto G(e)^* \wedge \mathcal{J}(C) \mapsto \mathcal{J}(C)^* \bigr) \wedge \mathfrak{M} = \begin{pmatrix} B & Q \\ R & F \end{pmatrix} \wedge \bigl( \mathfrak{M}^\dagger = \mathfrak{M} \iff B^\dagger = B \wedge F^\dagger = F \wedge R = Q^\dagger \bigr) \wedge \operatorname{Str}(\mathfrak{M}) := \mathfrak{T}(B) - \mathfrak{T}(F) \wedge [X, Y\} := XY - (-1)^{|X||Y|} YX
Basis: \text{A.3}, \text{D.BT.0.1}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.0.4}, \text{D.QB.1.2}, \text{D.QB.1.4}, \text{D.QB.1.7}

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
\mathfrak{u}(n) = \mathfrak{su}(n) \oplus \mathfrak{u}(1) &\implies \bigl( n = 2 : \dim Z(\mathfrak{u}(2)) = 1 \wedge \iota_2(\mathfrak{su}(2)) \cong \operatorname{span}\{W_i\} \implies \dim \mathcal{K}_2 = 17 \bigr) && [\text{D.QB.1.5}, \text{T.QB.0.5}, \text{M.BT.3.1}] \\
n = 3 &\implies \dim \mathfrak{su}(3) = 3^2 - 1 = 8 \implies \dim \mathcal{K}_3 = 17 + 8 = 25 && [\text{D.QB.1.5}, \text{M.BT.3.1}] \\
n \ge 4 &\implies O(n) > 0 \implies D^- \in \mathcal{A}(n) && [\text{T.QB.0.15}, \text{D.QB.1.5}] \\
(\mathcal{P}_M^{(n)})^2 = \mathcal{P}_M^{(n)} = (\mathcal{P}_M^{(n)})^\dagger &\implies \mathfrak{T}(\mathcal{P}_M^{(n)}) = \dim \operatorname{im}(\mathcal{P}_M^{(n)}) = \dim \mathcal{K}_n && [\text{D.QB.1.5}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.QB.1.6 [\omega,\Theta_{\mathfrak{L}}]
Stmt: \bigl( S = \mathrm{Ad}_{\mathbb{S}} \bigr) \wedge \bigl( \exists X,Y \in \mathfrak{H}(\mathbb{C}^4) : T(XY) \neq T(X)T(Y) \bigr) \wedge \langle S, T \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 \wedge \bigl( q_{\mathrm{EM}} \circ \omega = -q_{\mathrm{EM}} \wedge \omega(W^\pm) = W^\mp \wedge \omega^2 = \mathrm{id} \wedge \Theta_{\mathfrak{L}}^2 = \mathrm{id} \wedge [\omega, \Theta_{\mathfrak{L}}] = 0 \wedge \langle \omega, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 \bigr) \wedge \Bigl( |V| \ge 3 \wedge E = (V \times V) \setminus \Delta_V \implies \neg \exists p \in \mathrm{Sym}(V) : \forall (a,b) \in E : (p(a) = b \wedge p(b) = a) \Bigr)
Proof:
\[\begin{aligned}
S(X) = \mathbb{S} X \mathbb{S} = \mathrm{Ad}_{\mathbb{S}}(X) \wedge S^2 = T^2 = \mathbb{1} \wedge [S, T] = 0 &\implies \langle S, T \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 && [\text{T.BT.3.3}, \text{T.QB.0.4}] \\
T((\sigma_0 \otimes \sigma_1)(\sigma_0 \otimes \sigma_2)) &= T(\sigma_0 \otimes \sigma_2) T(\sigma_0 \otimes \sigma_1) = -i(\sigma_0 \otimes \sigma_3) \neq i(\sigma_0 \otimes \sigma_3) = T(\sigma_0 \otimes \sigma_1) T(\sigma_0 \otimes \sigma_2) && [\text{T.BT.3.3}] \\
s(p,q) := p \wedge t(p,q) := q \wedge \omega := \bigl( (p,q) \mapsto (q,p) \wedge z \mapsto z^* \bigr) &\implies \bigl( s \circ \omega = t \wedge t \circ \omega = s \bigr) \wedge q_{\mathrm{EM}}(c) := \tfrac{1}{2}\bigl( \sigma_{s(c)} - \sigma_{t(c)} \bigr) \implies q_{\mathrm{EM}} \circ \omega = -q_{\mathrm{EM}} && [\text{D.QB.1.2}, \text{D.QB.1.4}] \\
W^\pm := \tfrac{1}{\sqrt{2}}(W_1 \mp i W_2) \wedge (z^*)^* = z &\implies (W^\pm)^* = W^\mp \implies \omega(W^\pm) = W^\mp && [\text{D.QB.1.7}, \text{T.BT.2.3}] \\
\bigl((p,q) \mapsto (q,p)\bigr)^2 = \mathrm{id} \wedge (z^*)^* = z &\implies \omega^2 = \mathrm{id} \wedge \Theta_{\mathfrak{L}}^2 = \mathrm{id} && [\text{T.BT.2.3}, \text{D.QB.1.8}] \\
\bigl( (p,q) \mapsto (q,p) \bigr) \circ \Theta_{\mathfrak{L}} = \Theta_{\mathfrak{L}} \circ \bigl( (p,q) \mapsto (q,p) \bigr) \wedge [z \mapsto z^*, z \mapsto z^*] = 0 &\implies [\omega, \Theta_{\mathfrak{L}}] = 0 \wedge \langle \omega, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2 \times \mathbb{Z}_2 && [\text{T.BT.2.3}, \text{D.QB.1.8}] \\
|\{a,b,c\}| = 3 \wedge p(a) = b \wedge p(a) = c &\implies b = c \implies \bot && [\text{M.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.QB.1.7 [\mathcal{U}_\odot]
Stmt: \mathcal{U}_\odot \in \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) \wedge \Bigl[ \mathcal{U}_\odot \notin \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathcal{U}_\odot = \mathfrak{L}_\odot \wedge \mathcal{U}_\odot \in \mathfrak{S}(\mathfrak{L}) &\implies \mathcal{U}_\odot \in \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) && [\text{A.6}, \text{D.QB.1.6}] \\
\mathcal{U}_\odot \notin \mathfrak{S}\bigl( Z[\mathbf{F}_\oplus, M_\oplus] \bigr) &\implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) && [\text{A.6}, \text{D.QB.0.4}, \text{D.QB.1.6}] \quad \blacksquare
\end{aligned}\]

M.QB.2.1 [\mathrm{GB}]
Stmt: \forall M : \Bigl( \partial M = \emptyset \wedge \dim M = 2 \Bigr) \implies \int_{M} K\, dA = 2\pi\chi(M)
Proof: \[\begin{aligned} \nu : M \to S^2 \wedge K\, dA = \nu^* \omega_{S^2} &\implies \int_M K\, dA = 4\pi \deg \nu && [\text{M.QB.2.1}] \\ \deg \nu = \tfrac{1}{2} \chi(M) &\implies \int_M K\, dA = 2\pi \chi(M) && [\text{M.QB.2.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.2307/1969302

M.QB.2.2 [\mathrm{AN}]
Stmt: \forall a < b, \forall f \in C^0([a, b]) \cap C^1((a, b)) : \exists c \in (a, b) : f'(c) = \frac{f(b) - f(a)}{b - a}
Proof: \[\begin{aligned} g(x) := f(x) - f(a) - \frac{f(b) - f(a)}{b - a}(x - a) &\implies g(a) = g(b) = 0 && [\text{M.QB.2.2}] \\ g(a) = g(b) = 0 \wedge g \in C^0([a, b]) \cap C^1((a, b)) &\implies \exists c \in (a, b) : g'(c) = 0 && [\text{M.QB.2.2}] \\ g'(c) = f'(c) - \frac{f(b) - f(a)}{b - a} = 0 &\implies f'(c) = \frac{f(b) - f(a)}{b - a} && [\text{M.QB.2.2}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/978-3-642-59315-4

M.QB.2.3 [\mathrm{JN}]
Stmt: \forall n \in \tau_+, \forall x_1, \dots, x_n, \forall p_1, \dots, p_n \in [0, 1] : \Bigl( \sum_{i=1}^{n} p_i = 1 \wedge \forall x, y, \forall \theta \in [0, 1] : f(\theta x + (1 - \theta) y) \le \theta f(x) + (1 - \theta) f(y) \Bigr) \implies f\Bigl(\sum_{i=1}^{n} p_i x_i\Bigr) \le \sum_{i=1}^{n} p_i f(x_i)
Proof: \[\begin{aligned} n = 1 \wedge \sum_{i=1}^{1} p_i = 1 &\implies f\Bigl( \sum_{i=1}^{1} p_i x_i \Bigr) = f(x_1) = \sum_{i=1}^{1} p_i f(x_i) && [\text{M.QB.2.3}] \\ q_i := \frac{p_i}{1 - p_{n+1}} \wedge \sum_{i=1}^{n} q_i = 1 \wedge \sum_{i=1}^{n+1} p_i x_i = (1 - p_{n+1}) \sum_{i=1}^{n} q_i x_i + p_{n+1} x_{n+1} &\implies f\Bigl( \sum_{i=1}^{n+1} p_i x_i \Bigr) \le (1 - p_{n+1}) f\Bigl( \sum_{i=1}^{n} q_i x_i \Bigr) + p_{n+1} f(x_{n+1}) && [\text{M.QB.2.3}] \\ f\Bigl( \sum_{i=1}^{n} q_i x_i \Bigr) \le \sum_{i=1}^{n} q_i f(x_i) &\implies f\Bigl( \sum_{i=1}^{n+1} p_i x_i \Bigr) \le \sum_{i=1}^{n+1} p_i f(x_i) && [\text{A.3}, \text{M.QB.2.3}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/bf02418571

D.QB.2.1 [S_0,K,\tilde{\mathcal{T}}_\gamma,V]
Type: S_0 : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathbb{R}_{\ge 0} \wedge K, \tilde{K} : \mathcal{D}_1^+(\mathcal{H}_{pq}) \to \mathfrak{H}(\mathcal{H}_{pq}) \wedge \gamma \in \mathbb{R} \wedge \tilde{\mathcal{T}}_\gamma : \mathfrak{H}(\mathcal{H}_{pq}) \rightharpoonup \mathfrak{H}(\mathcal{H}_{pq}) \wedge \mathbb{V}_\rho, V : \mathfrak{H}(\mathcal{H}_{pq}) \to \mathbb{R}_{\ge 0}
Sema:
S_0(\rho) := -\mathfrak{T}(\rho \ln \rho) \wedge K(\rho) := -\ln \rho \wedge \gamma := 1 - 4\varepsilon_q \wedge Z_\gamma(X) := \mathfrak{T}(X e^{-\gamma X}) \wedge \bigl( Z_\gamma(X) \neq 0 \implies \tilde{\mathcal{T}}_\gamma(X) := \frac{X e^{-\gamma X}}{Z_\gamma(X)} \bigr) \wedge \mathbb{V}_\rho(X) := \mathfrak{T}(\rho X^2) - (\mathfrak{T}(\rho X))^2 \wedge \tilde{K}(\rho) := K(\rho) - \mathfrak{T}(K(\rho)\rho) I_4 \wedge V(X) := \mathfrak{T}(X^2)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.1}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.7}

D.QB.2.2 [\delta\rho,S(\cdot\|\cdot),\Delta S_2,\Delta S,V_\Sigma,\phi_\gamma]
Type: \delta\rho : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathfrak{H}(\mathbb{C}^4) \wedge S(\cdot\|\cdot) : \mathcal{D}_1^+(\mathcal{H}_{pq})^2 \to \mathbb{R}_{\ge 0} \wedge \Delta S_2 : \mathcal{D}_1(\mathcal{H}_{pq}) \to \mathbb{R}_{\ge 0} \wedge \Delta S, V_\Sigma, m_i^2 : \mathcal{Q} \to \mathbb{R}_{\ge 0} \wedge \phi_\gamma : (-\tfrac{1}{4}, \infty) \to \mathbb{R}
Sema:
\delta\rho := \rho - \rho_\circ \wedge |\delta\rho|^2 := \mathfrak{T}(\delta\rho^2) \wedge S(\rho\|\sigma) := \mathfrak{T}\bigl(\rho(\ln\rho - \ln\sigma)\bigr) \wedge \Delta S_2(\rho) := 2|\delta\rho|^2 \wedge n_{\mathcal{V}}(q) := n_{E_{\mathcal{R}} \cup \mathcal{V}}(q) - n_{\mathcal{R}}(q) \wedge \Delta S(q) := \sum_{(q,p) \in \mathcal{V}} S(\rho_{qp} \| \rho_\circ) \wedge \langle \Delta S_2 \rangle_q := \frac{1}{n_{\mathcal{V}}(q)} \sum_{(q,p) \in \mathcal{V}} \Delta S_2(\rho_{qp}) \wedge \langle |\delta\rho|^2 \rangle_q := \frac{1}{n_{\mathcal{V}}(q)} \sum_{(q,p) \in \mathcal{V}} |\delta\rho_{qp}|^2 \wedge V_\Sigma(q) := \sum_{(q,p) \in \mathcal{V}} V(\tilde{K}(\rho_{qp})) \wedge m_i^2(q) := \Delta S(q) \wedge \phi_\gamma(x) := 2x\ln(1 + 4x) - \gamma x^2
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.1}, \text{D.BT.3.2}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.2.1}

T.QB.2.1 [\rho_\circ,S_0]
Stmt: n_{\mathcal{R}} = 0 \implies \Bigl( \forall (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : \bigl[ (p,q) \in \mathcal{V} \wedge \rho_{pq} = \rho_\circ = \tfrac{1}{4} I_4 \bigr] \wedge S_0(\rho_\circ) = \ln 4 = \max_{\rho \in \mathcal{D}_1(\mathbb{C}^4)} S_0(\rho) \wedge \arg\max_{\rho \in \mathcal{D}_1(\mathbb{C}^4)} S_0(\rho) = \{ \tfrac{1}{4} I_4 \} \Bigr)
Proof:
\[\begin{aligned}
n_{\mathcal{R}} = 0 &\implies \mathcal{R} = \emptyset \implies \forall (p,q) \in \mathcal{Q}^2 \setminus \Delta_{\mathcal{Q}} : (p,q) \in \mathcal{V} && [\text{D.QB.0.4}, \text{T.QB.0.11}] \\
(p,q) \in \mathcal{V} &\implies \rho_{pq} = \rho_\circ = \tfrac{1}{4} I_4 && [\text{T.BT.3.4}] \\
S_0(\tfrac{1}{4} I_4) &= -\mathfrak{T}(\tfrac{1}{4} I_4 \ln \tfrac{1}{4} I_4) = -4 \cdot \tfrac{1}{4} \ln \tfrac{1}{4} = \ln 4 && [\text{D.QB.2.1}] \\
\forall \rho \in \mathcal{D}_1(\mathbb{C}^4) &: S_0(\rho) \le \ln 4 \wedge (S_0(\rho) = \ln 4 \iff \rho = \tfrac{1}{4} I_4) && [\text{T.BT.3.1}, \text{M.QB.2.1}] \quad \blacksquare
\end{aligned}\]

T.QB.2.2 [V,\phi_\gamma]
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1], \forall U \in \mathrm{SU}(2) : \Bigl[ \bigl( \mu := \operatorname{spec}(\delta\rho) \subset (-\tfrac{1}{4}, \tfrac{3}{4}) \wedge \sum_{i=1}^{4} \mu_i = 0 \wedge \rho' := \tilde{\mathcal{T}}_\gamma(\rho) \bigr) \implies \bigl( V(\tilde{K}(\rho)) = 0 \iff \rho = \rho_\circ \bigr) \wedge V(\tilde{K}(\mathcal{T}_U(\rho))) = V(\tilde{K}(\rho)) \wedge \bigl( V(\tilde{K}(\rho')) - V(\tilde{K}(\rho)) = -\gamma \sum_{i=1}^{4} \phi_\gamma(\mu_i) + O(\delta\rho^4) \bigr) \wedge \Bigl( \forall x \in \bigl[\tfrac{1-2\sqrt{2}}{4}, \tfrac{1+2\sqrt{2}}{4}\bigr] : \phi_\gamma''(x) = \frac{14 + 16x - 32x^2}{(1 + 4x)^2} + 2(1 - \gamma) \ge 0 \Bigr) \wedge \bigl( V(\tilde{K}(\rho')) \le V(\tilde{K}(\rho)) \wedge (V(\tilde{K}(\rho')) = V(\tilde{K}(\rho)) \iff \rho = \rho_\circ) \bigr) \Bigr]
Proof:
\[\begin{aligned}
V(\tilde{K}(\rho)) = \mathfrak{T}(\tilde{K}(\rho)^2) = 0 &\iff \tilde{K}(\rho) = 0 \iff K(\rho) = c I_4 \iff \rho = \tfrac{1}{4} I_4 = \rho_\circ && [\text{D.QB.2.1}, \text{M.BT.3.1}] \\
\tilde{K}(U \rho U^\dagger) = U \tilde{K}(\rho) U^\dagger &\implies V(\tilde{K}(\mathcal{T}_U(\rho))) = \mathfrak{T}(U \tilde{K}(\rho)^2 U^\dagger) = V(\tilde{K}(\rho)) && [\text{D.BT.3.3}, \text{D.QB.2.1}, \text{M.BT.3.1}] \\
\lambda_i = \tfrac{1}{4} + \mu_i \wedge \lambda_i' = \frac{\lambda_i e^{-\gamma \lambda_i}}{Z_\gamma(\rho)} &\implies V(\tilde{K}(\rho')) - V(\tilde{K}(\rho)) = -\gamma \sum_{i=1}^{4} \phi_\gamma(\mu_i) + O(\delta\rho^4) && [\text{D.QB.2.1}, \text{D.QB.2.2}, \text{M.QB.2.2}] \\
\phi_\gamma'(x) = 2\ln(1+4x) + \frac{8x}{1+4x} - 2\gamma x &\implies \phi_\gamma''(x) = \frac{8}{1+4x} + \frac{8}{(1+4x)^2} - 2\gamma = \frac{14 + 16x - 32x^2}{(1+4x)^2} + 2(1-\gamma) && [\text{D.QB.2.2}, \text{M.QB.2.2}] \\
16x^2 - 8x - 7 = 0 &\iff x = \frac{1 \pm 2\sqrt{2}}{4} \wedge \bigl[-\tfrac{1}{4}, \tfrac{3}{4}\bigr] \subset \Bigl[\tfrac{1-2\sqrt{2}}{4}, \tfrac{1+2\sqrt{2}}{4}\Bigr] \wedge \gamma \in (0,1] \implies \phi_\gamma'' \ge 0 && [\text{T.BT.2.2}, \text{M.QB.2.2}] \\
\sum_{i=1}^{4} \mu_i = 0 &\implies \tfrac{1}{4}\sum_{i=1}^{4} \phi_\gamma(\mu_i) \ge \phi_\gamma\Bigl(\tfrac{1}{4}\sum_{i=1}^{4}\mu_i\Bigr) = \phi_\gamma(0) = 0 && [\text{M.QB.2.3}] \\
&\implies V(\tilde{K}(\rho')) \le V(\tilde{K}(\rho)) \wedge \bigl( V(\tilde{K}(\rho')) = V(\tilde{K}(\rho)) \iff \rho = \rho_\circ \bigr) && [\text{M.QB.2.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.QB.2.3 [V']
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1] : \Bigl[ V(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho))) - V(\tilde{K}(\rho)) = -\frac{\gamma(8 - \gamma)}{16}\, V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge V(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho))) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^2 V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge \mu' = \Bigl(1 - \frac{\gamma}{4}\Bigr)\mu + O(\mu^2) \wedge \Bigl( \gamma = 1 \implies V(\tilde{K}(\tilde{\mathcal{T}}_1(\rho))) = \tfrac{9}{16} V(\tilde{K}(\rho)) + O(\delta\rho^3) \Bigr) \Bigr]
Proof:
\[\begin{aligned}
K(\rho) = -\ln(\tfrac{1}{4} I_4 + \delta\rho) = (\ln 4) I_4 - 4\delta\rho + O(\delta\rho^2) &\implies \tilde{K}(\rho) = -4\delta\rho + O(\delta\rho^2) \implies V(\tilde{K}(\rho)) = 16\sum_{i=1}^{4}\mu_i^2 + O(\delta\rho^3) && [\text{D.QB.2.1}, \text{D.QB.2.2}, \text{M.QB.2.2}] \\
\phi_\gamma(x) = 2x(4x + O(x^2)) - \gamma x^2 &= (8 - \gamma)x^2 + O(x^3) && [\text{D.QB.2.2}, \text{M.QB.2.2}] \\
V(\tilde{K}(\rho')) - V(\tilde{K}(\rho)) &= -\gamma(8 - \gamma)\sum_{i=1}^{4}\mu_i^2 + O(\delta\rho^3) = -\frac{\gamma(8 - \gamma)}{16} V(\tilde{K}(\rho)) + O(\delta\rho^3) && [\text{T.QB.2.2}] \\
1 - \frac{\gamma(8 - \gamma)}{16} = \Bigl(1 - \frac{\gamma}{4}\Bigr)^2 &\implies V(\tilde{K}(\rho')) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^2 V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge \mu' = \Bigl(1 - \frac{\gamma}{4}\Bigr)\mu + O(\mu^2) && [\text{T.BT.1.1}, \text{M.QB.2.2}] \\
\gamma = 1 &\implies \Bigl(1 - \frac{1}{4}\Bigr)^2 = \tfrac{9}{16} && [\text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.QB.2.4 [K',Z_\gamma,\mathfrak{L}]
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1], \forall t \in \tau, \forall U_1, \dots, U_k \in \mathrm{SU}(2) : \Bigl[ K(\tilde{\mathcal{T}}_\gamma(\rho)) = K(\rho) + \gamma\rho + (\ln Z_\gamma(\rho)) I_4 \wedge Z_\gamma(\rho) \in (0, e^{-\gamma/4}] \wedge \mathfrak{T}\bigl(K(\tilde{\mathcal{T}}_\gamma(\rho)) - K(\rho)\bigr) = \gamma + 4\ln Z_\gamma(\rho) \le 0 \wedge \bigl( \gamma + 4\ln Z_\gamma(\rho) = 0 \iff \rho = \rho_\circ \bigr) \wedge \Bigl( k := |\mathfrak{L}(t)| = \sum_{j < t} \nu_{\mathcal{R}}(j) \implies V\Bigl(\tilde{K}\bigl((\tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_{U_k} \circ \cdots \circ \tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_{U_1})(\rho)\bigr)\Bigr) = V\bigl(\tilde{K}(\tilde{\mathcal{T}}_\gamma^k(\rho))\bigr) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^{2k} V(\tilde{K}(\rho)) + O(\delta\rho^3) \wedge \mu_k = \Bigl(1 - \frac{\gamma}{4}\Bigr)^k \mu_0 + O(\mu_0^2) \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\lambda_i' = \frac{\lambda_i e^{-\gamma \lambda_i}}{Z_\gamma(\rho)} &\implies -\ln \lambda_i' = -\ln \lambda_i + \gamma \lambda_i + \ln Z_\gamma(\rho) \implies K(\tilde{\mathcal{T}}_\gamma(\rho)) = K(\rho) + \gamma\rho + (\ln Z_\gamma(\rho)) I_4 && [\text{D.QB.2.1}, \text{M.BT.3.1}] \\
g(p) := p e^{-\gamma p} &\implies \forall p \in [0,1] : g''(p) = (\gamma^2 p - 2\gamma) e^{-\gamma p} \le 0 && [\text{M.QB.2.2}] \\
Z_\gamma(\rho) = \sum_{i=1}^{4} g(\lambda_i) &\le 4 g(\tfrac{1}{4}) = e^{-\gamma/4} \wedge (Z_\gamma(\rho) = e^{-\gamma/4} \iff \rho = \rho_\circ) && [\text{M.QB.2.3}] \\
\mathfrak{T}\bigl(K(\tilde{\mathcal{T}}_\gamma(\rho)) - K(\rho)\bigr) &= \gamma \mathfrak{T}(\rho) + 4\ln Z_\gamma(\rho) = \gamma + 4\ln Z_\gamma(\rho) \le \gamma + 4(-\tfrac{\gamma}{4}) = 0 && [\text{D.BT.3.1}, \text{M.QB.2.2}] \\
k = |\mathfrak{L}(t)| = \sum_{j < t} \nu_{\mathcal{R}}(j) &\wedge \forall U \in \mathrm{SU}(2) : \tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_U = \mathcal{T}_U \circ \tilde{\mathcal{T}}_\gamma \wedge V \circ \tilde{K} \circ \mathcal{T}_U = V \circ \tilde{K} && [\text{T.BT.0.2}, \text{T.QB.2.2}] \\
&\implies V\bigl(\tilde{K}((\tilde{\mathcal{T}}_\gamma \circ \mathcal{T}_{U_k} \circ \cdots \circ \mathcal{T}_{U_1})(\rho))\bigr) = V\bigl(\tilde{K}(\tilde{\mathcal{T}}_\gamma^k(\rho))\bigr) = \Bigl(1 - \frac{\gamma}{4}\Bigr)^{2k} V(\tilde{K}(\rho)) + O(\delta\rho^3) && [\text{T.QB.2.3}, \text{A.3}] \\
\mu' = \Bigl(1 - \frac{\gamma}{4}\Bigr)\mu + O(\mu^2) &\implies \mu_k = \Bigl(1 - \frac{\gamma}{4}\Bigr)^k \mu_0 + O(\mu_0^2) && [\text{T.QB.2.3}, \text{A.3}] \quad \blacksquare
\end{aligned}\]

T.QB.2.5 [\Delta S_2]
Stmt: \forall \rho \in \mathcal{D}_1^+(\mathcal{H}_{pq}), \forall \gamma \in (0,1] : \Bigl[ \Bigl( \delta\rho = \tfrac{1}{4}\sum_{a=1}^{15} r_a G_a \wedge \{G_a\}_{a=1}^{15} = \mathfrak{P}_4 \wedge r \in \mathbb{R}^{15} \Bigr) \implies \Delta S_2(\rho) = 2|\delta\rho|^2 = \tfrac{1}{2}|r|^2 \wedge S(\rho \| \rho_\circ) = \Delta S_2(\rho) + O(\delta\rho^3) \wedge V(\tilde{K}(\rho)) = 8\,\Delta S_2(\rho) + O(\delta\rho^3) \wedge V(\tilde{K}(\tilde{\mathcal{T}}_\gamma(\rho))) - V(\tilde{K}(\rho)) = -\frac{\gamma(8 - \gamma)}{2}\,\Delta S_2(\rho) + O(\delta\rho^3) \wedge \Bigl( \gamma = 1 \implies V(\tilde{K}(\tilde{\mathcal{T}}_1(\rho))) - V(\tilde{K}(\rho)) = -\tfrac{7}{2}\,\Delta S_2(\rho) + O(\delta\rho^3) \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathfrak{T}(G_a G_b) = 4\delta_{ab} &\implies |\delta\rho|^2 = \tfrac{1}{16}\sum_{a,b=1}^{15} r_a r_b (4\delta_{ab}) = \tfrac{1}{4}|r|^2 \implies \Delta S_2(\rho) = 2|\delta\rho|^2 = \tfrac{1}{2}|r|^2 && [\text{D.QB.0.3}, \text{D.QB.2.2}, \text{M.BT.3.1}] \\
S(\rho \| \rho_\circ) &= \sum_{i=1}^{4}(\tfrac{1}{4} + \mu_i)\ln(1 + 4\mu_i) = 2\sum_{i=1}^{4}\mu_i^2 + O(\mu^3) = \Delta S_2(\rho) + O(\delta\rho^3) && [\text{D.QB.2.2}, \text{M.QB.2.2}] \\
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
\rho e^{-\gamma \rho} &= e^{-\gamma/4}(\tfrac{1}{4} E_0 + \delta\rho) e^{-\gamma \delta\rho} = e^{-\gamma/4}\bigl( \tfrac{1}{4} E_0 + c\,\delta\rho - d\,\delta\rho^2 + O(\delta\rho^3) \bigr) && [\text{D.QB.2.1}, \text{M.QB.2.2}] \\
Z_\gamma(\rho) &= e^{-\gamma/4}\bigl( 1 - d|\delta\rho|^2 + O(\delta\rho^3) \bigr) \implies \delta\rho' = c\,\delta\rho - d\bigl(\delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0\bigr) + O(\delta\rho^3) && [\text{D.QB.2.1}, \text{M.QB.2.2}] \\
\mathfrak{T}\bigl(\delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0\bigr) &= |\delta\rho|^2 - \tfrac{1}{4}|\delta\rho|^2(4) = 0 \wedge (\delta\rho^\dagger = \delta\rho \implies \delta\rho^2 \succeq 0) && [\text{D.QB.0.2}, \text{D.QB.2.2}, \text{M.BT.3.1}] \\
\delta\rho \in \mathcal{E}_{st} &\implies S(\delta\rho^2) = S(\delta\rho)^2 = s^2 \delta\rho^2 = \delta\rho^2 \wedge T(\delta\rho^2) = T(\delta\rho)^2 = t^2 \delta\rho^2 = \delta\rho^2 && [\text{T.BT.3.3}, \text{D.QB.0.1}] \\
&\implies \delta\rho^2 \in \mathcal{E}_{++} \wedge \delta\rho^2 - \tfrac{1}{4}|\delta\rho|^2 E_0 \in \mathcal{E}_{++} \cap \ker\mathfrak{T} = \operatorname{span}_{\mathbb{R}}\{\Sigma, \hat{E}^{ij}\} && [\text{T.QB.0.9}, \text{M.BT.3.1}] \\
\ln Z_\gamma(\rho) &= -\frac{\gamma}{4} - d|\delta\rho|^2 + O(\delta\rho^3) = -\frac{\gamma}{4} - \frac{\gamma(8-\gamma)}{16}\,\Delta S_2(\rho) + O(\delta\rho^3) && [\text{T.QB.2.5}, \text{M.QB.2.2}] \\
\mathfrak{T}\bigl(K(\tilde{\mathcal{T}}_\gamma(\rho)) - K(\rho)\bigr) &= \gamma + 4\ln Z_\gamma(\rho) = -4d|\delta\rho|^2 + O(\delta\rho^3) = -\frac{\gamma(8-\gamma)}{4}\,\Delta S_2(\rho) + O(\delta\rho^3) && [\text{T.QB.2.4}, \text{T.QB.2.5}] \\
\gamma = 1 &\implies (c, d, 1 - c^2, \tfrac{d}{2}, 2d) = (\tfrac{3}{4}, \tfrac{7}{8}, \tfrac{7}{16}, \tfrac{7}{16}, \tfrac{7}{2}) && [\text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

M.BO.0.1 [\mathrm{DG}]
Stmt: \forall (M, g), \forall \mu, \nu : \nabla^\mu \bigl( R_{\mu\nu} - \tfrac{1}{2} g_{\mu\nu} R \bigr) = 0
Proof: \[\begin{aligned} \nabla_\lambda R^\rho{}_{\sigma\mu\nu} + \nabla_\mu R^\rho{}_{\sigma\nu\lambda} + \nabla_\nu R^\rho{}_{\sigma\lambda\mu} = 0 \wedge \nabla_\lambda g_{\mu\nu} = 0 &\implies \nabla^\mu R_{\mu\nu} = \tfrac{1}{2}\nabla_\nu R && [\text{M.BO.0.1}] \\ \nabla^\mu\bigl( R_{\mu\nu} - \tfrac{1}{2} g_{\mu\nu} R \bigr) = \nabla^\mu R_{\mu\nu} - \tfrac{1}{2}\nabla_\nu R &= \tfrac{1}{2}\nabla_\nu R - \tfrac{1}{2}\nabla_\nu R = 0 && [\text{M.BO.0.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1063/1.1665613

D.BO.0.1 [\Gamma,R,G]
Type: \Gamma^\lambda{}_{\mu\nu}, \bar{\Gamma}^\lambda{}_{\mu\nu}, C^\lambda{}_{\mu\nu}, R^\rho{}_{\sigma\mu\nu}, R_{\mu\nu}, G_{\mu\nu} \in \mathcal{T}(M) \wedge R, \bar{R} \in C^\infty(M)
Sema:
\Gamma^\lambda{}_{\mu\nu} := \tfrac{1}{2} g^{\lambda\rho}(\partial_\mu g_{\rho\nu} + \partial_\nu g_{\rho\mu} - \partial_\rho g_{\mu\nu}) \wedge C^\lambda{}_{\mu\nu} := \Gamma^\lambda{}_{\mu\nu} - \bar{\Gamma}^\lambda{}_{\mu\nu} \wedge R^\rho{}_{\sigma\mu\nu} := \partial_\mu \Gamma^\rho{}_{\nu\sigma} - \partial_\nu \Gamma^\rho{}_{\mu\sigma} + \Gamma^\rho{}_{\mu\lambda}\Gamma^\lambda{}_{\nu\sigma} - \Gamma^\rho{}_{\nu\lambda}\Gamma^\lambda{}_{\mu\sigma} \wedge R_{\sigma\nu} := R^\mu{}_{\sigma\mu\nu} \wedge R := g^{\mu\nu} R_{\mu\nu} \wedge G_{\mu\nu} := R_{\mu\nu} - \tfrac{1}{2} g_{\mu\nu} R \wedge \bar{\Box}\Upsilon := \bar{g}^{\mu\nu}\bar{\nabla}_\mu\bar{\nabla}_\nu\Upsilon \wedge |\bar{\nabla}\Upsilon|^2 := \bar{g}^{\mu\nu}\Upsilon_\mu\Upsilon_\nu
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.0.7}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.1}, \text{D.QB.1.4}, \text{D.QB.1.7}

D.BO.0.2 [\bar{G}^{(1)}]
Type: \hat{h}^{(4)}_{\mu\nu} \in \mathcal{T}^0_2(M) \wedge \bar{G}^{(1)} : \mathcal{T}^0_2(M) \to \mathcal{T}^0_2(M)
Sema:
\eta^{\mu\nu}\hat{h}^{(4)}_{\mu\nu} = 0 \wedge \Box := \eta^{\alpha\beta}\partial_\alpha\partial_\beta \wedge \bar{G}^{(1)}[h]_{\mu\nu} := \tfrac{1}{2}\Bigl( -\Box h_{\mu\nu} - \partial_\mu\partial_\nu h^\lambda{}_\lambda + \partial_\mu\partial^\lambda h_{\nu\lambda} + \partial_\nu\partial^\lambda h_{\mu\lambda} + \eta_{\mu\nu}\bigl(\Box h^\lambda{}_\lambda - \partial^\lambda\partial^\sigma h_{\lambda\sigma}\bigr) \Bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.0.4}, \text{D.QB.1.7}, \text{D.BO.0.1}

D.BO.0.3 [S_{\mathrm{eff}},T_{\mu\nu}]
Type: S_{\mathrm{eff}}, S_{\mathrm{g}}, S_{\mathbf{F}} : \mathcal{M}_g \to \mathbb{R} \wedge T_{\mu\nu}, T^{\circ}_{\mu\nu}, T^{\to}_{\mu\nu} \in \mathcal{T}^0_2(M)
Sema:
Z[g] := \sum_{C : g(C) = g} \sum_\sigma w(C) \wedge S_{\mathrm{eff}}[g] := -i\ln Z[g] \wedge S_{\mathbf{F}}[g] := -i\ln Z_{\mathbf{F}}[g] \wedge T_{\mu\nu} := -\frac{2}{\sqrt{-g}}\frac{\delta S_{\mathbf{F}}}{\delta g^{\mu\nu}} \wedge S_{\mathrm{eff}} := S_{\mathrm{g}} + S_{\mathbf{F}}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.5}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.BO.0.1}

D.BO.0.4 [\mathcal{H}_{\mathfrak{L}},|\Psi\rangle]
Type: \langle \cdot | \cdot \rangle : \mathbb{C}[\mathfrak{C}(\mathcal{R})]^2 \to \mathbb{C} \wedge \mathcal{H}_{\mathfrak{L}} : \mathbf{Set} \wedge A : \mathfrak{C}(\mathcal{R}) \to \mathbb{C} \wedge |\Psi\rangle \in \mathcal{H}_{\mathfrak{L}}
Sema:
\langle A_1 | A_2 \rangle := Z[\Theta_{\mathfrak{L}} A_1 \cup A_2] \wedge \mathcal{N}_M := \{ A : \langle A | A \rangle = 0 \} \wedge \mathcal{H}_{\mathfrak{L}} := \overline{\mathbb{C}[\mathfrak{C}(\mathcal{R})] / \mathcal{N}_M} \wedge A(C) := \sum_\sigma w(C) \wedge |\Psi\rangle := \sum_{C \in \mathfrak{C}(\mathcal{R})} A(C)\,|g(C)\rangle
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.QB.0.4}, \text{D.QB.1.2}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.BO.0.1}

D.BO.0.5 [\mathcal{P},\Theta_{\mathcal{P}},\bar{\kappa}]
Type: \mathcal{P} : \mathcal{P}(E_{\mathcal{R}}) \to \mathcal{P}(E_{\mathcal{R}}) \wedge \Theta_{\mathcal{P}} : \mathcal{P}_{\mathcal{R}} \to \mathbb{R} \wedge \bar{\kappa} : \mathcal{P}_\circ \to \mathbb{Q}_{>0}
Sema:
\forall X \subseteq E_{\mathcal{R}} : \mathcal{P}(X) := \{ e \in X : \alpha_e = \pi \} \wedge \Theta_{\mathcal{P}}(c) := \sum_{e \in \mathcal{P}(c)} \widehat{ds}^{\,2}(e) \wedge \kappa_e := \widehat{ds}^{\,2}(e) \wedge \bar{\kappa}(c) := \frac{\Theta(c)}{\delta h(c)} \wedge A_\circ(c) := \Theta(c)\,\mathfrak{h}^2
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.1.1}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.2}, \text{D.QB.1.3}, \text{D.QB.1.7}, \text{D.BO.0.1}

D.BO.0.6 [\mathfrak{H}_M,\Theta_{\mathcal{P}}^\circ,\mathcal{W}_\circ,A_{\mathrm{phys}},\iota]
Type: \mathfrak{H}_M : \mathbf{Prop} \wedge \Theta_{\mathcal{P}}^\circ : \mathcal{P}(\mathcal{Q}) \to \mathbb{R} \wedge \mathrm{Hol}^\circ : \mathcal{P}(\mathcal{Q}) \to \mathrm{U}(1) \wedge \mathcal{W}_\circ \subseteq \mathcal{P}_\circ \wedge A_{\mathrm{phys}} : \mathcal{P}(\mathcal{Q}) \to \mathbb{R}_{\ge 0} \wedge \iota : \partial\mathcal{B} \to M
Sema:
\mathfrak{H}_M := \Bigl( U_\star \in \mathfrak{U}_\star \wedge \bigl( \forall U \in \mathcal{U}_M : \lim_{\mathfrak{h} \to 0} |E_{\mathcal{R}}(U)| = \infty \bigr) \wedge \Bigl( \sup_{(U, U') \in \mathcal{E}(\mathcal{U}_M)} \| (a_{00}, q_{ij}, w_i)(U) - (a_{00}, q_{ij}, w_i)(U') \| < \infty \Bigr) \wedge \varkappa \|q\|_{\mathrm{op}} < 1 \Bigr) \wedge \Theta_{\mathcal{P}}^\circ(\Sigma) := \sum_{e \in \mathcal{P}(E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma)} \widehat{ds}^{\,2}(e) \wedge \mathrm{Hol}^\circ(\Sigma) := e^{i\pi \Theta_{\mathcal{P}}^\circ(\Sigma)} \wedge \mathcal{W}_\circ := \bigl\{ c \in \mathcal{P}_\circ : \exists v \in V(c) : \partial_c^{\leftarrow}(v) + \partial_c^{\rightarrow}(v) \ge 3 \bigr\} \wedge A_{\mathrm{phys}}(\Sigma) := \int_{\Sigma} \sqrt{\det(\iota^* g)}\,d^2x
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.3}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}

T.BO.0.1 [g_{\mu\nu}]
Stmt: \delta^{ij}\hat{h}_{ij} = 0 \wedge \bigl( \forall a_{00} \in \mathbb{R} : \Omega > 0 \bigr) \wedge \bigl( \bar{g}_{ij} \succ 0 \iff \forall a \in \{1,2,3\} : 1 + \varkappa\lambda_a(q) > 0 \bigr) \wedge \bigl( \bar{g}_{ij} \succ 0 \implies \operatorname{sig}(\bar{g}_{\mu\nu}) = \operatorname{sig}(g_{\mu\nu}) = (-,+,+,+) \bigr) \wedge \dim_{\mathbb{R}}(\mathcal{E}_{++} \oplus \mathcal{E}_{+-}) = 10 = \tfrac{4 \cdot 5}{2}
Proof:
\[\begin{aligned}
\delta^{ij}\hat{h}_{ij} &= \delta^{ij}q_{ij} - \tfrac{1}{3}\delta^{ij}\delta_{ij}\Sigma_{\mathrm{tr}} = \Sigma_{\mathrm{tr}} - \Sigma_{\mathrm{tr}} = 0 && [\text{D.QB.1.1}] \\
a_{00} \in \mathbb{R} &\implies \Omega = e^{\alpha_\Omega a_{00}} > 0 \implies \Omega^2 > 0 && [\text{D.QB.1.1}, \text{M.QB.2.2}] \\
\bar{g}_{ij} = \delta_{ij} + \varkappa q_{ij} &\implies \operatorname{spec}(\bar{g}_{ij}) = \{ 1 + \varkappa\lambda_a(q) \}_{a=1}^{3} \implies \bigl( \bar{g}_{ij} \succ 0 \iff \forall a : 1 + \varkappa\lambda_a(q) > 0 \bigr) && [\text{D.QB.1.1}, \text{M.BT.3.1}] \\
\det \bar{g} &= \det(\bar{g}_{ij})\bigl( -1 - \varkappa^2 N_i (\bar{g}^{-1})^{ij} N_j \bigr) && [\text{D.QB.1.1}, \text{M.BT.3.1}] \\
\bar{g}_{ij} \succ 0 &\implies \det(\bar{g}_{ij}) > 0 \wedge (\bar{g}^{-1})^{ij} \succ 0 \implies \det\bar{g} < 0 \implies \operatorname{sig}(\bar{g}) = \operatorname{sig}(\Omega^2\bar{g}) = (-,+,+,+) && [\text{M.BT.3.1}] \\
\dim(\mathcal{E}_{++} \oplus \mathcal{E}_{+-}) &= 7 + 3 = 10 = \tfrac{4 \cdot 5}{2} && [\text{T.QB.0.2}] \quad \blacksquare
\end{aligned}\]

T.BO.0.2 [\Gamma,R^\rho{}_{\sigma\mu\nu}]
Stmt: g^{\mu\nu} = \Omega^{-2}\bar{g}^{\mu\nu} \wedge C^\lambda{}_{\mu\nu} = \delta^\lambda{}_\mu\Upsilon_\nu + \delta^\lambda{}_\nu\Upsilon_\mu - \bar{g}_{\mu\nu}\bar{g}^{\lambda\rho}\Upsilon_\rho \wedge R^\rho{}_{\sigma\mu\nu} = \bar{R}^\rho{}_{\sigma\mu\nu} + 2\bar{\nabla}_{[\mu}C^\rho{}_{\nu]\sigma} + 2 C^\rho{}_{[\mu|\lambda|}C^\lambda{}_{\nu]\sigma}
Proof:
\[\begin{aligned}
g^{\mu\alpha}g_{\alpha\nu} = \delta^\mu{}_\nu &\implies g^{\mu\nu} = \Omega^{-2}\bar{g}^{\mu\nu} && [\text{D.QB.1.1}, \text{M.BT.3.1}] \\
\partial_\rho g_{\mu\nu} &= \Omega^2(2\Upsilon_\rho\bar{g}_{\mu\nu} + \partial_\rho\bar{g}_{\mu\nu}) \implies C^\lambda{}_{\mu\nu} = \delta^\lambda{}_\mu\Upsilon_\nu + \delta^\lambda{}_\nu\Upsilon_\mu - \bar{g}_{\mu\nu}\bar{g}^{\lambda\rho}\Upsilon_\rho && [\text{D.QB.1.1}, \text{D.BO.0.1}] \\
\Gamma = \bar{\Gamma} + C &\implies R^\rho{}_{\sigma\mu\nu} = \bar{R}^\rho{}_{\sigma\mu\nu} + 2\bar{\nabla}_{[\mu}C^\rho{}_{\nu]\sigma} + 2 C^\rho{}_{[\mu|\lambda|}C^\lambda{}_{\nu]\sigma} && [\text{D.BO.0.1}, \text{M.BO.0.1}] \quad \blacksquare
\end{aligned}\]

T.BO.0.3 [R_{\mu\nu},R,G_{\mu\nu}]
Stmt: \forall D \in \mathbb{N}_{\ge 2} : \Bigl[ R_{\mu\nu} = \bar{R}_{\mu\nu} - (D - 2)\bar{\nabla}_\mu\bar{\nabla}_\nu\Upsilon - \bar{g}_{\mu\nu}\bar{\Box}\Upsilon + (D - 2)(\Upsilon_\mu\Upsilon_\nu - \bar{g}_{\mu\nu}|\bar{\nabla}\Upsilon|^2) \wedge R = \Omega^{-2}\bigl(\bar{R} - 2(D - 1)\bar{\Box}\Upsilon - (D - 1)(D - 2)|\bar{\nabla}\Upsilon|^2\bigr) \Bigr] \wedge \Bigl[ D = 4 \implies R = \Omega^{-2}\bigl(\bar{R} - 6\bar{\Box}\Upsilon - 6|\bar{\nabla}\Upsilon|^2\bigr) \wedge G_{\mu\nu} = \bar{G}_{\mu\nu} - 2\bar{\nabla}_\mu\bar{\nabla}_\nu\Upsilon + 2\bar{g}_{\mu\nu}\bar{\Box}\Upsilon + 2\Upsilon_\mu\Upsilon_\nu + \bar{g}_{\mu\nu}|\bar{\nabla}\Upsilon|^2 \Bigr]
Proof:
\[\begin{aligned}
C^\mu{}_{\mu\sigma} &= D\Upsilon_\sigma \wedge \bar{\nabla}_\mu C^\mu{}_{\nu\sigma} - \bar{\nabla}_\nu C^\mu{}_{\mu\sigma} = -(D - 2)\bar{\nabla}_\nu\bar{\nabla}_\sigma\Upsilon - \bar{g}_{\nu\sigma}\bar{\Box}\Upsilon && [\text{T.BO.0.2}, \text{M.BO.0.1}] \\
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
\bar{G}^{(1)}[\partial_\mu\xi_\nu + \partial_\nu\xi_\mu] &= 0 \wedge \bigl(\partial^\lambda\hat{h}^{(4)}_{\lambda\nu} = 0 \implies \bar{G}^{(1)}[\hat{h}^{(4)}]_{\mu\nu} = -\tfrac{1}{2}\Box\hat{h}^{(4)}_{\mu\nu}\bigr) && [\text{D.BO.0.2}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.BO.0.5 [\mathbf{F}_M^{(n)},Z_n]
Stmt: \forall n \in \tau : \Bigl[ \mathbf{F}_M^{(n)}\big|_{\mathcal{K}_n^\perp} = 0 \wedge \mathbf{F}_M^{(n)}(\mathcal{K}_A) \subseteq \mathcal{K}_n \wedge \bigl(\mathbf{F}^\dagger = \mathbf{F} \implies (\mathbf{F}_M^{(n)})^\dagger = \mathbf{F}_M^{(n)}\bigr) \wedge \mathbf{F}_M^{(n)} = \bigoplus_{A \in \mathcal{A}(n)} F_A\big|_{\mathcal{K}^{(A)}} \wedge \Bigl( \mathbf{F}_M^{(n)} = \sum_a \lambda_a P_a \implies Z_n(\mathcal{R}) = \lim_{\varepsilon \to 0^+} \sum_a \frac{\langle \psi_1 | P_a | \psi_0 \rangle}{1 + i\varepsilon - \lambda_a} \wedge \operatorname{Res}_{\lambda_a \to 1} Z_n(\mathcal{R}) = -\langle \psi_1 | P_a | \psi_0 \rangle \Bigr) \Bigr]
Proof:
\[\begin{aligned}
x \in \mathcal{K}_n^\perp &\implies \mathcal{P}_M^{(n)} x = 0 \implies \mathbf{F}_M^{(n)} x = 0 \wedge \mathbf{F}_M^{(n)}(\mathcal{K}_A) \subseteq \operatorname{im}(\mathcal{P}_M^{(n)}) = \mathcal{K}_n && [\text{D.QB.1.5}] \\
(\mathcal{P}_M^{(n)}\mathbf{F}\mathcal{P}_M^{(n)})^\dagger &= \mathcal{P}_M^{(n)}\mathbf{F}^\dagger\mathcal{P}_M^{(n)} = \mathbf{F}_M^{(n)} \wedge \mathbf{F} = \bigoplus_{A} F_A \implies \mathbf{F}_M^{(n)} = \bigoplus_{A \in \mathcal{A}(n)} F_A\big|_{\mathcal{K}^{(A)}} && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
\dim\mathcal{K}_n < \aleph_0 \wedge (\mathbf{F}_M^{(n)})^\dagger = \mathbf{F}_M^{(n)} &\implies \bigl((1+i\varepsilon)I - \mathbf{F}_M^{(n)}\bigr)^{-1} = \sum_a \frac{P_a}{1 + i\varepsilon - \lambda_a} \implies \operatorname{Res}_{\lambda_a \to 1} Z_n(\mathcal{R}) = -\langle \psi_1 | P_a | \psi_0 \rangle && [\text{D.QB.1.6}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.0.6 [\mathcal{H}_{\mathfrak{L}},\operatorname{Str}]
Stmt: \Bigl( \forall C \in \mathfrak{C}(\mathcal{R}) : w(\Theta_{\mathfrak{L}} C) = w(C)^* \wedge w(C) = w(C_{\mathrm{L}}) w(C_{\mathrm{R}}) \Bigr) \wedge \Bigl( \forall A_1 \in \mathbb{C}[\mathfrak{C}(\mathcal{R})] : \langle A_1 | A_1 \rangle = \sum_C |w(C)|^2 \ge 0 \wedge \bigl(\langle A_1 | A_1 \rangle = 0 \iff A_1 \in \ker \mathcal{P}_M\bigr) \Bigr) \wedge \Bigl( \forall X,Y \in \mathrm{End}(V_0 \oplus V_1) : \operatorname{Str}(XY) = (-1)^{|X||Y|}\operatorname{Str}(YX) \wedge \operatorname{Str}[X,Y\} = 0 \Bigr)
Proof:
\[\begin{aligned}
\mathcal{J}(\Theta_{\mathfrak{L}} C) = \mathcal{J}(C)^* \wedge G(\Theta_{\mathfrak{L}} e) = G(e)^* \wedge \aleph(\Theta_{\mathfrak{L}} C) = \aleph(C) &\implies w(\Theta_{\mathfrak{L}} C) = w(C)^* && [\text{D.QB.1.4}, \text{D.QB.1.6}, \text{D.QB.1.8}] \\
E_C = E_{\mathrm{L}} \sqcup E_{\mathrm{R}} \wedge \aleph = \sum_v \aleph_v &\implies w(C) = w(C_{\mathrm{L}}) w(C_{\mathrm{R}}) && [\text{D.QB.1.2}, \text{D.QB.1.6}] \\
\langle A_1 | A_1 \rangle = \sum_C w(\Theta_{\mathfrak{L}} C) w(C) = \sum_C |w(C)|^2 \ge 0 &\wedge \bigl( |G(e)| = 1 \wedge \mathcal{J} \neq 0 \implies (\langle A_1 | A_1 \rangle = 0 \iff A_1 \in \ker\mathcal{P}_M) \bigr) && [\text{D.BO.0.4}, \text{D.QB.1.4}] \\
(|X|=|Y|=0 \implies \operatorname{Str}(XY)=\operatorname{Str}(YX)) &\wedge (|X|\neq|Y| \implies \operatorname{Str}(XY)=0) && [\text{D.QB.1.8}, \text{M.BT.3.1}] \\
|X|=|Y|=1 \implies \operatorname{Str}(XY) = \mathfrak{T}(X_1 Y_2) - \mathfrak{T}(X_2 Y_1) = -\operatorname{Str}(YX) &\implies \operatorname{Str}[X,Y\} = 0 && [\text{D.QB.1.8}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.0.7 [M,\int g]
Stmt: \mathfrak{H}_M \implies \Bigl[ \dim M = 4 \wedge g_{\mu\nu} \in C^\infty(M) \wedge \Bigl( \Delta x_e^\mu = \mathfrak{h}\,\dot{x}^\mu(\lambda_e) + O(\mathfrak{h}^2) \wedge L := \mathfrak{h}\, n_{\mathcal{R}}(\gamma) \implies ds^2(e) = \mathfrak{h}^2\, g_{\mu\nu}(x_e)\,\dot{x}_e^\mu\,\dot{x}_e^\nu + O(\mathfrak{h}^3) \wedge \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) \Bigr) \wedge \bigl( \widehat{ds}^{\,2}(e) = 0 \iff \widehat{ds}_{\bar{g}}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\,\Delta x_e^\mu\,\Delta x_e^\nu = 0 \bigr) \Bigr]
Proof:
\[\begin{aligned}
\mathfrak{H}_M \wedge \chi([v]) := (\tau_n, h_1, h_2, h_3) \in \mathbb{R}^4 &\implies \dim M = 4 \wedge g_{\mu\nu} \in C^\infty(M) \wedge \operatorname{sig}(g_{\mu\nu}) = (-,+,+,+) && [\text{D.QB.1.2}, \text{D.BO.0.6}, \text{T.BO.0.1}, \text{M.BO.0.1}] \\
\Delta x_e^\mu = \mathfrak{h}\,\dot{x}^\mu(\lambda_e) + O(\mathfrak{h}^2) &\implies ds^2(e) = \mathfrak{h}^2\, g_{\mu\nu}(x_e)\,\dot{x}_e^\mu\,\dot{x}_e^\nu + O(\mathfrak{h}^3) \wedge \sum_{e \in \gamma} ds^2(e) = \mathfrak{h} \sum_{e \in \gamma} \mathfrak{h}\, g_{\mu\nu}(x_e)\dot{x}_e^\mu\dot{x}_e^\nu + O(\mathfrak{h}^2 L) && [\text{D.QB.1.3}, \text{M.QB.2.2}] \\
&\implies \sum_{e \in \gamma} ds^2(e) = L \int_0^1 g_{\mu\nu}(x(\lambda))\dot{x}^\mu\dot{x}^\nu\, d\lambda + O(\mathfrak{h} L) && [\text{M.QB.2.2}] \\
\widehat{ds}^{\,2}(e) = \frac{ds^2(e)}{\mathfrak{h}^2} \wedge \widehat{ds}_{\bar{g}}^{\,2}(e) = \frac{ds^2(e)}{\mathfrak{h}(e)^2} &\implies \bigl( \widehat{ds}^{\,2}(e) = 0 \iff \widehat{ds}_{\bar{g}}^{\,2}(e) = 0 \iff g_{\mu\nu}(e)\Delta x_e^\mu \Delta x_e^\nu = 0 \bigr) && [\text{D.QB.1.3}, \text{D.QB.1.1}] \quad \blacksquare
\end{aligned}\]

T.BO.0.8 [S_{\mathrm{g}},G_{\mu\nu}]
Stmt: \mathfrak{H}_M \implies \Bigl[ S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\varTheta) \wedge \Bigl( \mathcal{G} := R^2 - 4 R_{\mu\nu}R^{\mu\nu} + R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma} \implies \delta \int_M d^4x\,\sqrt{-g}\,\mathcal{G} = 0 \Bigr) \wedge T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} \wedge T^\circ_{\mu\nu} = (\rho + p) u_\mu u_\nu + p\,g_{\mu\nu} \wedge T^\to_{\mu\nu} = \sum_a \bigl( F^{(a)}_{\mu\rho} F^{(a)\,\rho}{}_\nu - \tfrac{1}{4} g_{\mu\nu} F^{(a)}_{\alpha\beta} F^{(a)\alpha\beta} \bigr) \wedge \Bigl( \frac{\delta S_{\mathrm{eff}}}{\delta g^{\mu\nu}} = 0 \iff G_{\mu\nu} + \varTheta g_{\mu\nu} = \kappa^2 T_{\mu\nu} \Bigr) \Bigr]
Proof:
\[\begin{aligned}
\operatorname{ord}(\mathrm{dom}_\tau) \le 2 \wedge \dim M = 4 \wedge F_{D^+} = \varTheta_\star\,\mathbb{I} \wedge \varTheta_\star = \Omega(x)^2\,\varTheta_\star^{(0)} \wedge \varTheta_\star^{(0)} = \varTheta\,\mathfrak{h}^2 &\implies \delta \int_M d^4x\,\sqrt{-g}\,\mathcal{G} = 0 \wedge S_{\mathrm{g}}[g] = \frac{1}{2\kappa^2} \int_M d^4x\,\sqrt{-g}\,(R - 2\varTheta) && [\text{D.QB.1.2}, \text{D.QB.1.5}, \text{T.BO.0.7}, \text{M.BO.0.1}] \\
\Delta S = \mathsf{E}_\circ + \mathsf{E}_\to \wedge S_a = -\tfrac{1}{4}\int d^4x\,\sqrt{-g}\, F^{(a)}_{\mu\nu} F^{(a)\mu\nu} &\implies T_{\mu\nu} = T^\circ_{\mu\nu} + T^\to_{\mu\nu} && [\text{D.QB.1.3}, \text{D.BO.0.3}, \text{M.QB.2.2}] \\
\delta S_{\mathrm{g}} = \frac{1}{2\kappa^2} \int d^4x\,\sqrt{-g}\,(G_{\mu\nu} + \varTheta g_{\mu\nu})\,\delta g^{\mu\nu} &\wedge \delta S_{\mathbf{F}} = -\tfrac{1}{2}\int d^4x\,\sqrt{-g}\, T_{\mu\nu}\,\delta g^{\mu\nu} && [\text{D.BO.0.3}, \text{M.BO.0.1}, \text{M.QB.2.2}] \\
\delta(S_{\mathrm{g}} + S_{\mathbf{F}}) = 0 &\iff G_{\mu\nu} + \varTheta g_{\mu\nu} = \kappa^2 T_{\mu\nu} && [\text{D.BO.0.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.BO.0.9 [\nabla^\mu T_{\mu\nu},w_{D^+}]
Stmt: \Bigl( \varTheta \in \mathbb{R} \wedge \kappa^2 \neq 0 \wedge G_{\mu\nu} + \varTheta g_{\mu\nu} = \kappa^2 T_{\mu\nu} \implies \nabla^\mu T_{\mu\nu} = 0 \Bigr) \wedge \Bigl( \forall \xi \in C_c^\infty(TM) : \delta_\xi Z = 0 \implies \nabla_\mu T^{\mu\nu} = 0 \Bigr) \wedge \Bigl( T^{(D^+)}_{\mu\nu} = -\frac{\varTheta}{\kappa^2} g_{\mu\nu} \wedge \rho_{D^+} = \frac{\varTheta}{\kappa^2} \wedge p_{D^+} = -\rho_{D^+} \wedge w_{D^+} := \frac{p_{D^+}}{\rho_{D^+}} = -1 \Bigr)
Proof:
\[\begin{aligned}
\nabla^\mu G_{\mu\nu} = 0 \wedge \nabla^\mu(\varTheta g_{\mu\nu}) = 0 &\implies \kappa^2 \nabla^\mu T_{\mu\nu} = 0 \implies \nabla^\mu T_{\mu\nu} = 0 && [\text{T.BO.0.8}, \text{M.BO.0.1}] \\
0 = \delta_\xi \ln Z = \tfrac{1}{2}\int d^4x\,\sqrt{-g}\,T^{\mu\nu}(\nabla_\mu\xi_\nu + \nabla_\nu\xi_\mu) &= -\int d^4x\,\sqrt{-g}\,(\nabla_\mu T^{\mu\nu})\xi_\nu \implies \nabla_\mu T^{\mu\nu} = 0 && [\text{D.BO.0.3}, \text{M.BO.0.1}, \text{M.QB.2.2}] \\
T^{(D^+)}_{\mu\nu} = -\frac{2}{\sqrt{-g}}\frac{\delta}{\delta g^{\mu\nu}}\Bigl(-\frac{\varTheta}{\kappa^2}\int d^4x\,\sqrt{-g}\Bigr) &= -\frac{\varTheta}{\kappa^2} g_{\mu\nu} \implies \rho_{D^+} = \frac{\varTheta}{\kappa^2} \wedge p_{D^+} = -\rho_{D^+} \wedge w_{D^+} = -1 && [\text{D.BO.0.3}, \text{T.BO.0.8}, \text{M.BO.0.1}] \quad \blacksquare
\end{aligned}\]

T.BO.0.10 [|\Psi\rangle,\kappa_{\mathrm{ind}}]
Stmt: \bigl( \langle g(C) | g(C') \rangle = \delta_{CC'} \implies Z_B = \langle B | \Psi \rangle \wedge \langle \Psi | \Psi \rangle = \sum_C |A(C)|^2 \ge 0 \bigr) \wedge \bigl( \forall v \in \mathcal{Q}, \forall \mathfrak{h} > 0 : n_{E_{\mathcal{R}}}(v) \le 3 \implies \kappa_{\mathrm{ind}}(v) \le f(C_{\mathfrak{q}}, \mathfrak{h}) = f(16, \mathfrak{h}) < \infty \bigr)
Proof:
\[\begin{aligned}
Z(\mathcal{R}) = \sum_C A(C) \wedge \langle g(C) | g(C') \rangle = \delta_{CC'} &\implies \langle \Psi | \Psi \rangle = \sum_C |A(C)|^2 \ge 0 && [\text{D.BO.0.4}, \text{T.BO.0.6}] \\
n_{E_{\mathcal{R}}}(v) \le 3 \iff D_\tau(n_{E_{\mathcal{R}}}(v)) \le 16 = C_{\mathfrak{q}} &\implies \kappa_{\mathrm{ind}}(v) \le f(16, \mathfrak{h}) < \infty && [\text{T.BT.3.2}, \text{T.QB.0.15}] \quad \blacksquare
\end{aligned}\]

T.BO.0.11 [S_{\partial\mathcal{B}},G_N,\kappa]
Stmt: \Bigl( A_{\mathrm{phys}}(\partial\mathcal{B}) := \int_{\partial\mathcal{B}} \sqrt{\det(\iota^* g)}\,d^2x \implies \Omega_{\partial\mathcal{B}} = 2^{n_{\mathcal{R}}(\partial\mathcal{B})} \wedge S_{\partial\mathcal{B}} = n_{\mathcal{R}}(\partial\mathcal{B})\ln 2 = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 \Bigr) \wedge \Bigl( S_{\partial\mathcal{B}} = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{4 G_N} \iff \mathfrak{h}^2 = 4 G_N \ln 2 \iff G_N = \frac{\mathfrak{h}^2}{4\ln 2} \wedge \kappa^2 = 8\pi G_N = \frac{2\pi\mathfrak{h}^2}{\ln 2} \Bigr) \wedge \Bigl( \sqrt{\det(\iota^* g)} = \Omega^2 \sqrt{\det(\iota^* \bar{g})} \wedge n_{\mathcal{R}}(\partial\mathcal{B}) = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2} + O(\mathfrak{h}) \Bigr) \wedge \bigl( [L] = -\tfrac{1}{2} \wedge [A_{\mathrm{phys}}] = -1 \wedge [E] = +\tfrac{1}{2} \wedge [T_{\mu\nu}] = +2 \wedge [G_{\mu\nu}] = [\varTheta] = +1 \wedge [G_N] = [\kappa^2] = -1 \wedge [S_{\mathrm{g}}] = [S_{\partial\mathcal{B}}] = [G_E] = 0 \bigr)
Proof:
\[\begin{aligned}
|\Phi| = 2 &\implies \Omega_{\partial\mathcal{B}} = 2^{n_{\mathcal{R}}(\partial\mathcal{B})} \implies S_{\partial\mathcal{B}} = \ln \Omega_{\partial\mathcal{B}} = n_{\mathcal{R}}(\partial\mathcal{B})\ln 2 && [\text{T.QB.0.13}, \text{D.BT.2.3}] \\
A_{\mathrm{phys}}(\partial\mathcal{B}) := \int_{\partial\mathcal{B}} \sqrt{\det(\iota^* g)}\,d^2x \wedge n_{\mathcal{R}}(\partial\mathcal{B}) = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2} + O(\mathfrak{h}) &\implies S_{\partial\mathcal{B}} = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{4 G_N} && [\text{D.BO.0.6}, \text{D.QB.1.1}] \\
\frac{A_{\mathrm{phys}}\ln 2}{\mathfrak{h}^2} = \frac{A_{\mathrm{phys}}}{4 G_N} &\iff \mathfrak{h}^2 = 4 G_N \ln 2 \iff G_N = \frac{\mathfrak{h}^2}{4\ln 2} \implies \kappa^2 = 8\pi G_N = \frac{2\pi\mathfrak{h}^2}{\ln 2} && [\text{D.QB.1.1}] \\
g_{\mu\nu} = \Omega^2 \bar{g}_{\mu\nu} &\implies \det(\iota^* g) = \Omega^4 \det(\iota^* \bar{g}) \implies \sqrt{\det(\iota^* g)} = \Omega^2 \sqrt{\det(\iota^* \bar{g})} && [\text{D.QB.1.1}, \text{M.BT.3.1}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \wedge c = \hbar = k_B = 1 &\implies [L] = -\tfrac{1}{2} \wedge [A_{\mathrm{phys}}] = -1 \wedge [E] = +\tfrac{1}{2} \wedge [G_{\mu\nu}] = +1 \wedge [T_{\mu\nu}] = +2 \wedge [\kappa^2] = -1 \wedge [S_{\mathrm{g}}] = [S_{\partial\mathcal{B}}] = [G_E] = 0 && [\text{D.QB.1.1}, \text{T.BO.0.8}] \quad \blacksquare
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

M.BO.1.1 [\mathrm{CM}]
Stmt: \forall n \in \tau_+, \forall x, y : (x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k}
Proof: \[\begin{aligned} (x + y)\sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k} &= \sum_{k=0}^{n} \binom{n}{k} x^{k+1} y^{n-k} + \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k+1} && [\text{M.BO.1.1}] \\ \binom{n}{k-1} + \binom{n}{k} = \binom{n+1}{k} &\implies (x + y)^{n+1} = \sum_{k=0}^{n+1} \binom{n+1}{k} x^k y^{n+1-k} && [\text{M.BO.1.1}] \\ n = 0 \wedge (x + y)^0 = 1 = \binom{0}{0} &\implies \forall n \in \tau : (x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k} && [\text{A.3}, \text{M.BO.1.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1017/9781009262538

M.BO.1.2 [\mathrm{GT}]
Stmt: \forall G, \forall H : \bigl( H \le G \wedge |G| < \aleph_0 \bigr) \implies \exists m \in \tau_+ : |G| = m\,|H|
Proof: \[\begin{aligned} \forall g \in G : |gH| = |H| \wedge \bigl( g_1 H \cap g_2 H \neq \emptyset \implies g_1 H = g_2 H \bigr) &\implies G = \bigsqcup_{j=1}^{m} g_j H && [\text{M.BO.1.2}] \\ |G| = \sum_{j=1}^{m} |g_j H| = m\,|H| &\implies \exists m \in \tau_+ : |G| = m\,|H| && [\text{M.BO.1.2}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/978-1-4612-4176-8

D.BO.1.1 [S_3,U(3),\mathfrak{u}(3),\mathfrak{su}(3)]
Type: S_3, U(3), SU(3) \subset \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(3)}) \wedge \mathfrak{u}(3), \mathfrak{su}(3) \subset M_3(\mathbb{C}) \wedge P_\pi \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(3)})
Sema:
S_3 := \mathrm{Sym}(\{1,2,3\}) \wedge \forall \pi \in S_3, \forall i \in \{1,2,3\} : P_\pi |i\rangle := |\pi(i)\rangle \wedge U(3) := \{ L \in M_3(\mathbb{C}) : L^\dagger L = I_3 \} \wedge SU(3) := \{ U \in U(3) : \det U = 1 \} \wedge \mathfrak{u}(3) := \{ X \in M_3(\mathbb{C}) : X^\dagger = X \} \wedge \mathfrak{su}(3) := \{ X \in \mathfrak{u}(3) : \mathfrak{T}(X) = 0 \}
Basis: \text{D.BT.0.3}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.1.7}

D.BO.1.2 [\lambda_a,T_a,f_{abc}]
Type: \lambda_a, T_a \in \mathfrak{su}(3) \wedge f_{abc} \in \mathbb{R}\ (a,b,c \in \{1,\dots,8\})
Sema:
\lambda_1 := \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \wedge \lambda_2 := \begin{pmatrix} 0 & -i & 0 \\ i & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \wedge \lambda_3 := \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix} \wedge \lambda_4 := \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 0 \end{pmatrix} \wedge \lambda_5 := \begin{pmatrix} 0 & 0 & -i \\ 0 & 0 & 0 \\ i & 0 & 0 \end{pmatrix} \wedge \lambda_6 := \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} \wedge \lambda_7 := \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & -i \\ 0 & i & 0 \end{pmatrix} \wedge \lambda_8 := \tfrac{1}{\sqrt{3}}\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -2 \end{pmatrix} \wedge T_a := \tfrac{1}{2}\lambda_a \wedge f_{abc} := -2i\,\mathfrak{T}([T_a, T_b] T_c)
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BO.0.1}, \text{D.BO.1.1}

D.BO.1.3 [g(N),F_{\mathrm{S}}^\Sigma]
Type: g : \tau_+ \to \tau \wedge F_{\mathrm{S}}^\Sigma(C) \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(\Sigma)})
Sema:
g(N) := \sum_{\substack{a,b \in \tau \\ 2a + 3b = N}} \frac{N!}{a!\, b!\, 2^a\, 6^b} \wedge F_{\mathrm{S}}^\Sigma(C) := \Pi_{\mathcal{C}}(\Sigma; C)\, F_{\mathrm{S}}\big|_\Sigma\, \Pi_{\mathcal{C}}(\Sigma; C)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.3.2}, \text{D.QB.0.2}, \text{D.QB.1.7}

T.BO.1.1 [S_3,U(3),\mathfrak{u}(3)]
Stmt: |S_3| = 6 \wedge \bigl( \forall \pi, \rho \in S_3 : P_\pi \in U(3) \wedge P_\pi P_\rho = P_{\pi \circ \rho} \wedge (P_\pi = I_3 \iff \pi = \mathrm{id}) \bigr) \wedge \bigl( \forall L \in M_3(\mathbb{C}) : (\forall \psi,\phi \in \mathcal{H}_{\mathfrak{s}}^{(3)} : \langle L\psi | L\phi \rangle = \langle \psi | \phi \rangle) \iff L \in U(3) \bigr) \wedge \mathfrak{u}(3) = \mathfrak{su}(3) \oplus \operatorname{span}_{\mathbb{R}}\{I_3\} \wedge [\mathfrak{su}(3), \operatorname{span}_{\mathbb{R}}\{I_3\}] = \{0\} \wedge \dim_{\mathbb{R}} \mathfrak{u}(3) = 9 \wedge \dim_{\mathbb{R}} \mathfrak{su}(3) = 8
Proof:
\[\begin{aligned}
|S_3| = 3! = 6 &\wedge \langle P_\pi i | P_\pi j \rangle = \delta_{\pi(i)\pi(j)} = \delta_{ij} \implies P_\pi^\dagger P_\pi = I_3 \implies P_\pi \in U(3) && [\text{D.BO.1.1}, \text{M.BT.3.1}] \\
P_\pi P_\rho |i\rangle = |\pi(\rho(i))\rangle = P_{\pi\circ\rho}|i\rangle &\wedge (P_\pi = I_3 \iff \forall i : \pi(i) = i \iff \pi = \mathrm{id}) && [\text{D.BO.1.1}] \\
\forall \psi, \phi : \psi^\dagger L^\dagger L \phi = \psi^\dagger \phi &\iff L^\dagger L = I_3 \iff L \in U(3) && [\text{D.BO.1.1}, \text{M.BT.3.1}] \\
\forall X \in \mathfrak{u}(3) : X = \bigl(X - \tfrac{\mathfrak{T}(X)}{3} I_3\bigr) + \tfrac{\mathfrak{T}(X)}{3} I_3 &\implies \mathfrak{u}(3) = \mathfrak{su}(3) \oplus \operatorname{span}_{\mathbb{R}}\{I_3\} \wedge [\mathfrak{su}(3), I_3] = \{0\} && [\text{D.BO.1.1}, \text{M.BT.3.1}] \\
\dim_{\mathbb{R}} \mathfrak{u}(3) = 3 + 2\binom{3}{2} = 9 &\wedge \mathfrak{T}(I_3) = 3 \neq 0 \implies \dim_{\mathbb{R}} \mathfrak{su}(3) = 9 - 1 = 8 && [\text{D.BO.1.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.1.2 [T_a,f_{abc}]
Stmt: \Bigl( \forall a,b \in \{1,\dots,8\} : T_a^\dagger = T_a \wedge \mathfrak{T}(T_a) = 0 \wedge \mathfrak{T}(T_a T_b) = \tfrac{1}{2}\delta_{ab} \wedge [T_a, T_b] = i\, f_{abc} T_c \Bigr) \wedge \mathfrak{su}(3) = \operatorname{span}_{\mathbb{R}}\{T_a\}_{a=1}^{8} \wedge \Bigl( \forall \pi \in S_3 : f_{\pi(a)\pi(b)\pi(c)} = \operatorname{sgn}(\pi)\, f_{abc} \Bigr) \wedge f_{123} = 1 \wedge f_{147} = f_{246} = f_{257} = f_{345} = \tfrac{1}{2} \wedge f_{156} = f_{367} = -\tfrac{1}{2} \wedge f_{458} = f_{678} = \tfrac{\sqrt{3}}{2}
Proof:
\[\begin{aligned}
\forall a : \lambda_a^\dagger = \lambda_a \wedge \mathfrak{T}(\lambda_a) = 0 &\wedge \mathfrak{T}(\lambda_a \lambda_b) = 2\delta_{ab} \implies \mathfrak{T}(T_a T_b) = \tfrac{1}{2}\delta_{ab} \wedge \mathfrak{su}(3) = \operatorname{span}_{\mathbb{R}}\{T_a\}_{a=1}^{8} && [\text{D.BO.1.2}, \text{T.BO.1.1}, \text{M.BT.3.1}] \\
[T_a, T_b] = i f_{abd} T_d &\implies \mathfrak{T}([T_a, T_b] T_c) = \tfrac{i}{2} f_{abc} \implies f_{abc} = -2i\,\mathfrak{T}([T_a, T_b] T_c) && [\text{D.QB.0.1}, \text{D.BO.1.2}] \\
\mathfrak{T}([T_a, T_b] T_c) = \mathfrak{T}(T_a [T_b, T_c]) &\implies f_{abc} = -f_{bac} = -f_{acb} && [\text{M.BT.3.1}] \\
[T_1, T_2] = i T_3 \wedge [T_4, T_5] = \tfrac{i}{2}(T_3 + \sqrt{3} T_8) &\implies f_{123} = 1 \wedge f_{345} = \tfrac{1}{2} \wedge f_{458} = \tfrac{\sqrt{3}}{2} && [\text{D.BO.1.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.1.3 [\mathfrak{su}(3),\mathrm{Ad}]
Stmt: \Bigl( \pi_{\mathfrak{s}}(X) := X - \tfrac{\mathfrak{T}(X)}{3} I_3 \implies \mathfrak{u}(3)/\operatorname{span}_{\mathbb{R}}\{I_3\} \cong \mathfrak{su}(3) \Bigr) \wedge \Bigl( \forall f \in \mathbb{R}^8, \forall c \in \mathbb{R} : \sum_{a=1}^{8} f_a T_a = c I_3 \iff c = 0 \wedge f = 0 \Bigr) \wedge \Bigl( U_2 := i\lambda_2 + I_3 - \lambda_2^2 \wedge U_5 := i\lambda_5 + I_3 - \lambda_5^2 \implies U_2, U_5 \in SU(3) \wedge \forall a \in \{1,\dots,8\}, \exists U \in \{U_2, U_5\} : U T_a U^\dagger \notin \operatorname{span}_{\mathbb{R}}\{T_a\} \Bigr)
Proof:
\[\begin{aligned}
\ker \pi_{\mathfrak{s}} = \operatorname{span}_{\mathbb{R}}\{I_3\} \wedge \operatorname{im} \pi_{\mathfrak{s}} = \mathfrak{su}(3) &\implies \mathfrak{u}(3)/\operatorname{span}_{\mathbb{R}}\{I_3\} \cong \mathfrak{su}(3) && [\text{T.BO.1.1}, \text{M.BT.3.1}] \\
\sum_{a=1}^{8} f_a T_a = c I_3 &\implies 3c = \mathfrak{T}\Bigl(\sum_{a=1}^{8} f_a T_a\Bigr) = 0 \implies c = 0 \implies f = 0 && [\text{T.BO.1.2}, \text{M.BT.3.1}] \\
U_2^\dagger U_2 = U_5^\dagger U_5 = I_3 \wedge \det U_2 = \det U_5 = 1 &\wedge U_5 T_1 U_5^\dagger = -T_6 \notin \operatorname{span}_{\mathbb{R}}\{T_1\} && [\text{D.BO.1.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.1.4 [B,M,g(N)]
Stmt: \forall U \in SU(3), \forall q \in \mathcal{H}_{\mathfrak{s}}^{(3)}, \forall r \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^* : \Bigl[ \bigl( q'^i := U^i{}_a q^a \wedge r'_i := r_b (U^{-1})^b{}_i \bigr) \implies \varepsilon_{ijk} q'^i q'^j q'^k = \varepsilon_{abc} q^a q^b q^c \wedge \delta^i{}_j q'^j r'_i = \delta^a{}_b q^b r_a \wedge \varepsilon^{ijk} r'_i r'_j r'_k = \varepsilon^{abc} r_a r_b r_c \Bigr] \wedge \Bigl( U = I_3 + i\theta^a T_a + O(\theta^2) \implies \det U = 1 + O(\theta^2) \Bigr) \wedge \bigl( g(1) = 0 \wedge g(2) = 1 \wedge g(3) = 1 \wedge g(4) = 3 \wedge g(5) = 10 \wedge g(6) = 25 \wedge g(7) = 105 \bigr)
Proof:
\[\begin{aligned}
\varepsilon_{ijk} U^i{}_a U^j{}_b U^k{}_c = \det(U)\,\varepsilon_{abc} = \varepsilon_{abc} &\implies \varepsilon_{ijk} q'^i q'^j q'^k = B && [\text{D.QB.1.7}, \text{D.BO.1.1}, \text{M.BT.3.1}] \\
U^i{}_a (U^{-1})^b{}_i = \delta^b{}_a \wedge \det((U^{-1})^{\mathrm{T}}) = 1 &\implies \delta^i{}_j q'^j r'_i = M \wedge \varepsilon^{ijk} r'_i r'_j r'_k = \varepsilon^{abc} r_a r_b r_c && [\text{D.QB.1.7}, \text{M.BT.3.1}] \\
\det U = \exp\mathfrak{T}(\ln U) = \exp\bigl(i\theta^a \mathfrak{T}(T_a) + O(\theta^2)\bigr) &= 1 + O(\theta^2) && [\text{T.BO.1.2}, \text{M.QB.2.2}] \\
(a,b) \in \tau^2 \wedge 2a + 3b = N &\implies g(1..7) = (0, 1, 1, 3, 10, 25, 105) && [\text{D.BO.1.3}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.BO.1.5 [\Pi_{\mathcal{C}},F_{\mathrm{S}}^\Sigma]
Stmt: \Bigl( |\mathcal{Q}_{\mathrm{c}}(\Sigma)| = 1 \implies \mathcal{C}(\Sigma; C) = 0 \Bigr) \wedge \Bigl( \mathcal{C}(\Sigma; C) = 0 \implies F_{\mathrm{S}}^\Sigma(C) = 0 \Bigr) \wedge \Bigl( \mathcal{C}(\Sigma; C) = 1 \implies F_{\mathrm{S}}^\Sigma(C) = F_{\mathrm{S}}\big|_\Sigma \wedge \bigl( F_{\mathrm{S}}\big|_\Sigma \neq 0 \iff f \neq 0 \wedge \mathcal{Q}_{\mathrm{c}}(\Sigma) \neq \emptyset \bigr) \Bigr) \wedge \Bigl( \forall |\psi_0\rangle \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes k} : (\forall U \in SU(3) : U^{\otimes k}|\psi_0\rangle = |\psi_0\rangle) \implies \forall a : T_a|\psi_0\rangle = 0 \wedge \langle \psi_0 | F_{\mathrm{S}} | \psi_0 \rangle = 0 \Bigr) \wedge \Bigl( \forall C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) : \langle C | C \rangle = 0 \Bigr)
Proof:
\[\begin{aligned}
|\mathcal{Q}_{\mathrm{c}}(\Sigma)| = 1 \wedge (p \neq q) &\implies \pi_C(v) \not\subseteq \Sigma \implies \partial_{\mathrm{c}}(\Sigma; C) \neq \emptyset \implies \mathcal{C}(\Sigma; C) = 0 && [\text{A.1}, \text{D.QB.1.7}] \\
\mathcal{C}(\Sigma; C) \in \{0,1\} &\implies \Pi_{\mathcal{C}}(\Sigma; C)^2 = \mathcal{C}(\Sigma; C)\,\mathbb{I}_\Sigma^{(\mathrm{S})} \implies F_{\mathrm{S}}^\Sigma(C) = \mathcal{C}(\Sigma; C)\, F_{\mathrm{S}}\big|_\Sigma && [\text{D.QB.1.7}, \text{D.BO.1.3}] \\
\mathcal{C} = 1 &\implies \bigl( F_{\mathrm{S}}^\Sigma = 0 \iff \sum_{a=1}^{8} f_a T_a\big|_\Sigma = 0 \iff f = 0 \vee \mathcal{Q}_{\mathrm{c}}(\Sigma) = \emptyset \bigr) && [\text{T.BO.1.3}] \\
U^{\otimes k}|\psi_0\rangle = |\psi_0\rangle\ (\forall U \in SU(3)) &\implies \forall a : T_a|\psi_0\rangle = 0 \implies \langle \psi_0 | F_{\mathrm{S}} | \psi_0 \rangle = 0 && [\text{T.BO.1.4}, \text{M.BO.1.2}] \\
C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) &\implies C \in \ker \mathcal{P}_M^{(3)} \implies \langle C | C \rangle = 0 && [\text{T.BO.0.6}] \quad \blacksquare
\end{aligned}\]

D.BO.2.1 [Y,\alpha_{\mathrm{EM}}^{(n)}]
Type: Y_{\mathrm{A}} \in \mathrm{End}(\mathcal{K}_A) \wedge Y_{\mathrm{c}} \in \mathfrak{H}(\mathcal{H}_q) \wedge \alpha_{\mathrm{EM}}^{(n)} \in \mathbb{R}\ (n \ge 2)
Sema:
Y_{\mathrm{A}} := \mathcal{P}^{(\mathrm{EM})} \wedge Y_{\mathrm{c}} := \tfrac{1}{2}\sigma_0 \wedge \mathbf{F}_M^{(n)}\big|_{\mathcal{K}^{(\mathrm{EM})}} =: \alpha_{\mathrm{EM}}^{(n)}\,\mathrm{id}_{\mathcal{K}^{(\mathrm{EM})}}
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.BT.3.1}, \text{D.QB.0.4}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}

D.BO.2.2 [q_{\mathrm{core}},Q_{\mathrm{EM}}]
Type: q_{\mathrm{core}} : \mathcal{P}_\circ \times \mathcal{Q} \to \{-1,0,+1\} \wedge Q_{\mathrm{EM}} : \mathfrak{U}_\star \to \mathbb{Z}
Sema:
\forall c = (e_1, \dots, e_k) \in \mathcal{P}_\circ : \bigl( s(e_1) = t(e_k) = v \implies q_{\mathrm{core}}(c; v) := \tfrac{1}{2}(\sigma_{e_1} - \sigma_{e_k}) \bigr) \wedge Q_{\mathrm{EM}}(U) := \sum_{c \in U} q_{\mathrm{EM}}(c)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.1.7}, \text{D.QB.1.4}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.BO.0.5}

D.BO.2.3 [A_\mu,F_{\mu\nu},S_{\mathrm{EM}}]
Type: A_\mu \in \mathcal{T}^0_1(M) \wedge F_{\mu\nu} \in \mathcal{T}^0_2(M) \wedge S_{\mathrm{EM}} : \mathcal{T}^0_1(M) \times \mathcal{M}_g \to \mathbb{R} \wedge T^{(\mathrm{EM})}_{\mu\nu} \in \mathcal{T}^0_2(M)
Sema:
F_{\mu\nu} := \nabla_\mu A_\nu - \nabla_\nu A_\mu \wedge S_{\mathrm{EM}}[A, g] := -\tfrac{1}{4}\int_M d^4x\,\sqrt{-g}\, F_{\mu\nu} F^{\mu\nu} \wedge T^{(\mathrm{EM})}_{\mu\nu} := -\frac{2}{\sqrt{-g}}\frac{\delta S_{\mathrm{EM}}}{\delta g^{\mu\nu}}
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.7}, \text{D.BO.0.1}

D.BO.2.4 [M_\Sigma,C_{\mathrm{op}},P_{\mathrm{op}},\mathrm{CPT}]
Type: M_\Sigma : E_{\mathcal{R}}(\Sigma) \xrightarrow{\sim} E_{\mathcal{R}}(\Sigma) \wedge C_{\mathrm{op}}, P_{\mathrm{op}}, \mathrm{CPT} : \mathfrak{C}(\mathcal{R}) \to \mathfrak{C}(\mathcal{R})
Sema:
E_{\mathcal{R}}(\Sigma) := \{ e \in E_{\mathcal{R}} : \{s(e), t(e)\} \cap \Sigma \neq \emptyset \} \wedge M_\Sigma(\mathcal{P}(\Sigma)) := \{ M_\Sigma(e) : e \in \mathcal{P}(\Sigma) \} \wedge C_{\mathrm{op}} : (\sigma_e \mapsto -\sigma_e) \wedge P_{\mathrm{op}} : (\alpha_e \mapsto \pi - \alpha_e) \wedge \mathrm{CPT} := C_{\mathrm{op}} \circ P_{\mathrm{op}} \circ \Theta_{\mathfrak{L}}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.1.7}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.0.5}, \text{D.QB.1.2}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.0.5}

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
F'_{\mu\nu} &= F_{\mu\nu} + \nabla_\mu\nabla_\nu\chi - \nabla_\nu\nabla_\mu\chi = F_{\mu\nu} && [\text{D.BO.2.3}, \text{M.BO.0.1}] \\
\delta S_{\mathrm{EM}} = -\tfrac{1}{4}\int d^4x\,\sqrt{-g}\,(2 F_{\mu\rho} F_\nu{}^\rho - \tfrac{1}{2} g_{\mu\nu} F^2)\,\delta g^{\mu\nu} &\implies T^{(\mathrm{EM})}_{\mu\nu} = F_{\mu\rho} F_\nu{}^\rho - \tfrac{1}{4} g_{\mu\nu} F^2 && [\text{D.BO.2.3}, \text{M.QB.2.2}] \\
D = 4 &\implies g^{\mu\nu} T^{(\mathrm{EM})}_{\mu\nu} = F^2 - \tfrac{4}{4} F^2 = 0 && [\text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.2.5 [\alpha_e,\mathcal{P},\mathrm{CPT}]
Stmt: \Bigl( \forall e \in E_{\mathcal{R}} : \alpha_e = \frac{1}{i}\frac{\partial}{\partial \widehat{ds}^{\,2}(e)}\ln(\sigma_e^{-1} G(e)) \in \Phi_0 \wedge [\alpha_e] = 0 \Bigr) \wedge \Bigl( M_\Sigma(\mathcal{P}(\Sigma)) = \mathcal{P}(\Sigma) \wedge M_\Sigma(\mathcal{P}(\Sigma)) = E_{\mathcal{R}}(\Sigma) \setminus \mathcal{P}(\Sigma) \iff E_{\mathcal{R}}(\Sigma) = \emptyset \Bigr) \wedge \bigl( |\{ \mathcal{P}(\Sigma) \}| = 2^{|E_{\mathcal{R}}(\Sigma)|} \bigr) \wedge \Bigl( C_{\mathrm{op}}^2 = P_{\mathrm{op}}^2 = \Theta_{\mathfrak{L}}^2 = \mathrm{id} \wedge \forall C \in \mathfrak{C}(\mathcal{R}) : w(\mathrm{CPT}\, C) = (-1)^{|E_C|} e^{i\pi\Theta(C)} w(C) \wedge |w(\mathrm{CPT}\, C)|^2 = |w(C)|^2 \wedge \bigl[ (\forall e \in E_C : \widehat{ds}^{\,2}(e) \in \mathbb{Z}) \wedge (|E_C| + \Theta(C) \in 2\mathbb{Z}) \implies w(\mathrm{CPT}\, C) = w(C)^* \bigr] \Bigr)
Proof:
\[\begin{aligned}
\sigma_e^{-1} G(e) = \exp(i\alpha_e \widehat{ds}^{\,2}(e)) &\implies \frac{1}{i}\frac{\partial}{\partial \widehat{ds}^{\,2}(e)}\ln(\sigma_e^{-1} G(e)) = \alpha_e \in \Phi_0 \wedge [\alpha_e] = 0 && [\text{D.QB.0.4}, \text{D.QB.1.4}, \text{T.BO.0.11}] \\
\mathcal{P}(\Sigma) = E_{\mathcal{R}}(\Sigma) \setminus \mathcal{P}(\Sigma) &\iff E_{\mathcal{R}}(\Sigma) = \emptyset \wedge |2^{E_{\mathcal{R}}(\Sigma)}| = 2^{|E_{\mathcal{R}}(\Sigma)|} && [\text{D.BO.0.5}, \text{D.BO.2.4}, \text{M.BO.1.1}] \\
w(\Theta_{\mathfrak{L}} C) = w(C)^* &\implies w(P_{\mathrm{op}} \Theta_{\mathfrak{L}} C) = \mathcal{J}(C)\Bigl(\prod_{e \in E_C} \sigma_e e^{i(\pi + \alpha_e)\widehat{ds}^{\,2}(e)}\Bigr)(-1)^{\aleph} = e^{i\pi\Theta(C)} w(C) && [\text{D.BO.2.4}, \text{T.BO.0.6}] \\
C_{\mathrm{op}}(\sigma_e) = -\sigma_e \wedge \aleph(C_{\mathrm{op}} C) = \aleph(C) &\implies w(\mathrm{CPT}\, C) = (-1)^{|E_C|} e^{i\pi\Theta(C)} w(C) \implies |w(\mathrm{CPT}\, C)|^2 = |w(C)|^2 && [\text{D.BO.2.4}, \text{D.QB.1.4}] \\
\widehat{ds}^{\,2}(e) \in \mathbb{Z} \wedge |E_C| + \Theta(C) \in 2\mathbb{Z} &\implies w(C) \in \mathbb{R} \wedge (-1)^{|E_C|} e^{i\pi\Theta(C)} = 1 \implies w(\mathrm{CPT}\, C) = w(C) = w(C)^* && [\text{T.BT.2.3}] \quad \blacksquare
\end{aligned}\]

D.BO.3.1 [\mathfrak{g}_{\mathrm{EW}},H]
Type: \mathfrak{g}_{\mathrm{EW}} \subset \mathrm{End}(\mathcal{K}_A) \wedge H \in \mathcal{E}_{++} \wedge \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(X) \subseteq \mathfrak{g}_{\mathrm{EW}}
Sema:
\mathfrak{g}_{\mathrm{EW}} := \operatorname{span}_{\mathbb{R}}\{ W_1, W_2, W_3, Y_{\mathrm{A}} \} \wedge H := h\,\Sigma \wedge \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(X) := \{ L \in \mathfrak{g}_{\mathrm{EW}} : [X, L] = 0 \}
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.0.2}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.2.1}

D.BO.3.2 [\mathsf{v},\mathcal{G},M^2]
Type: \mathcal{H}_{\mathsf{v}} : \mathbf{Set} \wedge \mathsf{v} \in \mathcal{H}_{\mathsf{v}} \wedge \mathcal{G}_A \in \mathfrak{H}(\mathcal{H}_{\mathsf{v}}) \wedge M^2 \in M_4(\mathbb{R}) \wedge \mu_\star, \theta_W, e \in \mathbb{R}_{>0} \wedge Q \in \mathfrak{H}(\mathcal{H}_{\mathsf{v}})
Sema:
\mathcal{H}_{\mathsf{v}} := \mathcal{H}_q \cong \mathbb{C}^2 \wedge \|\mathsf{v}\| = 1 \wedge \mathcal{G} := (g\,\tfrac{1}{2}\sigma_1, g\,\tfrac{1}{2}\sigma_2, g\,\tfrac{1}{2}\sigma_3, g'\,Y_{\mathrm{c}}) \wedge \forall a \in \{1,\dots,8\} : T_a \mathsf{v} := 0 \wedge \mu_\star^2 := c_W \varkappa^2 \beta^2 \mathfrak{h}^2 \wedge M^2_{AB} := \mu_\star^2 \operatorname{Re}\langle \mathcal{G}_A \mathsf{v} | \mathcal{G}_B \mathsf{v} \rangle \wedge Q := W_3|_{\mathcal{H}_{\mathsf{v}}} + Y_{\mathrm{c}} \wedge s_g := \sqrt{g^2 + g'^2} \wedge \cos\theta_W := \frac{g}{s_g} \wedge \sin\theta_W := \frac{g'}{s_g} \wedge e := \frac{g g'}{s_g}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.1}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.1.2}, \text{D.BO.2.1}, \text{D.BO.3.1}

T.BO.3.1 [\mathrm{Ad}_{\mathbb{S}},H]
Stmt: \Bigl( \forall i,j \in \{1,2,3\} : [K_j, [\Sigma, J_i]] = 4\varepsilon_{ijk} W_k \wedge [J_j, [\Sigma, K_i]] = -4\varepsilon_{ijk} W_k \wedge [J_j, K_i] \notin \operatorname{span}_{\mathbb{R}}\{W_k\} \Bigr) \wedge \Bigl( \Sigma^2 = 3 E_0 - 2\Sigma \wedge \bigl\{ \lambda \in \{\pm 1\}^5 : \mathrm{Inv}(\text{T.QB.0.4}, \text{T.QB.0.5}, \text{T.QB.0.6}, \text{T.QB.0.7}, \Sigma^2 = 3E_0 - 2\Sigma) \bigr\} = \{ (1,1,1,1,1), (-1,-1,1,1,1) \} \cong \mathbb{Z}_2 \Bigr) \wedge \Bigl( \mathfrak{g}_{\mathrm{EW}} \cong \mathfrak{su}(2) \oplus \mathfrak{u}(1) \wedge \dim_{\mathbb{R}} \mathfrak{g}_{\mathrm{EW}} = 4 \wedge \forall \mathfrak{h} \in \mathbb{R} : \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(\mathfrak{h} \Sigma) = \mathfrak{g}_{\mathrm{EW}} \Bigr)
Proof:
\[\begin{aligned}
[K_j, [\Sigma, J_i]] &= 4i [K_j, K_i] = -4\varepsilon_{jik} W_k = 4\varepsilon_{ijk} W_k \wedge [J_j, [\Sigma, K_i]] = -4i [J_j, J_i] = -4\varepsilon_{ijk} W_k && [\text{T.QB.0.6}, \text{T.QB.0.7}] \\
(\lambda_\Sigma \Sigma)^2 = 3 E_0 - 2\lambda_\Sigma \Sigma &\implies \lambda_\Sigma = 1 \wedge \lambda_J = \lambda_K \wedge \lambda_E = 1 \wedge \lambda_W = 1 \implies \lambda \in \{(1,1,1,1,1), (-1,-1,1,1,1)\} && [\text{T.QB.0.4}, \text{T.QB.0.5}, \text{T.QB.0.6}, \text{T.QB.0.7}, \text{M.BT.3.1}] \\
[W_i, Y_{\mathrm{A}}] = 0 \wedge \operatorname{span}\{W_i\} \cap \operatorname{span}\{Y_{\mathrm{A}}\} = \{0\} &\implies \mathfrak{g}_{\mathrm{EW}} \cong \mathfrak{su}(2) \oplus \mathfrak{u}(1) \wedge \dim \mathfrak{g}_{\mathrm{EW}} = 4 && [\text{T.QB.0.5}, \text{T.BO.2.1}, \text{D.BO.3.1}] \\
[\Sigma, W_i] = 0 \wedge [\Sigma, Y_{\mathrm{A}}] = 0 &\implies \operatorname{Stab}_{\mathfrak{g}_{\mathrm{EW}}}(\mathfrak{h} \Sigma) = \mathfrak{g}_{\mathrm{EW}} && [\text{T.QB.0.6}, \text{T.BO.2.1}, \text{D.BO.3.1}] \quad \blacksquare
\end{aligned}\]

T.BO.3.2 [\mathcal{W}_\circ,\mathsf{v},M^2]
Stmt: \Bigl( \forall c \in \mathcal{W}_\circ : \exists v \in V(c) : n_{E_{\mathcal{R}}}(v) \ge 3 \Bigr) \wedge \Bigl( \max\bigl\{ n \in \tau : D_\tau(n) \le C_{\mathfrak{q}} \wedge \exists c \in \mathcal{W}_\circ, \exists v \in V(c) \cap V_n \bigr\} = 3 \Bigr) \wedge \Bigl( \mathcal{G}_A^{(0)} \in \{\tfrac{1}{2}\sigma_1, \tfrac{1}{2}\sigma_2, \tfrac{1}{2}\sigma_3, Y_{\mathrm{c}}\} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} \Bigr) \wedge \Bigl( M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \ker M^2 = \Bigl\{ c \in \mathbb{R}^4 : \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr\} \wedge (\mathfrak{h} = 0 \implies M^2 = 0) \Bigr) \wedge \Bigl( \exists U \in \mathrm{SU}(2) : \sigma_3 (U\mathsf{v}) = -(U\mathsf{v}) \Bigr)
Proof:
\[\begin{aligned}
c \in \mathcal{W}_\circ &\implies \exists v \in V(c) : n_{E_{\mathcal{R}}}(v) \ge \partial_c^{\leftarrow}(v) + \partial_c^{\rightarrow}(v) \ge 3 && [\text{D.BT.0.8}, \text{D.BO.0.6}] \\
n_{E_{\mathcal{R}}}(v) \ge 3 \wedge (D_\tau(n) \le C_{\mathfrak{q}} \iff n \le 3) &\implies n_{E_{\mathcal{R}}}(v) = 3 && [\text{T.QB.0.15}] \\
\mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_j) = \tfrac{1}{2}\delta_{ij} \wedge \mathfrak{T}(\tfrac{1}{2}\sigma_i \cdot \tfrac{1}{2}\sigma_0) = 0 &\wedge \mathfrak{T}((\tfrac{1}{2}\sigma_0)^2) = \tfrac{1}{2} \implies \mathfrak{T}(\mathcal{G}_A^{(0)}\mathcal{G}_B^{(0)}) = \tfrac{1}{2}\delta_{AB} && [\text{D.BO.2.1}, \text{D.BO.3.2}, \text{M.BT.3.1}] \\
c^{\mathrm{T}} M^2 c = \mu_\star^2 \Bigl\| \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} \Bigr\|^2 \ge 0 &\implies M^2 = (M^2)^{\mathrm{T}} \succeq 0 \wedge \Bigl( c \in \ker M^2 \iff \sum_{A=1}^{4} c_A \mathcal{G}_A \mathsf{v} = 0 \Bigr) && [\text{D.BO.3.2}, \text{M.BT.3.1}] \\
\mathsf{v} \in \mathbb{C}^2 \wedge \|\mathsf{v}\| = 1 &\implies \exists U \in \mathrm{SU}(2) : U\mathsf{v} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} \implies \sigma_3(U\mathsf{v}) = -(U\mathsf{v}) && [\text{D.BO.3.2}, \text{M.BO.1.2}] \quad \blacksquare
\end{aligned}\]

T.BO.3.3 [M_W,M_Z,\theta_W,M_A,M_g]
Stmt: \Bigl( \sigma_3 \mathsf{v} = -\mathsf{v} \wedge \mu_\star^2 > 0 \Bigr) \implies M^2 = \frac{\mu_\star^2}{4}\begin{pmatrix} g^2 & 0 & 0 & 0 \\ 0 & g^2 & 0 & 0 \\ 0 & 0 & g^2 & -g g' \\ 0 & 0 & -g g' & g'^2 \end{pmatrix} \wedge m_{W^+}^2 = m_{W^-}^2 = M_W^2 = \frac{\mu_\star^2 g^2}{4} > 0 \wedge M_Z^2 = \frac{\mu_\star^2 (g^2 + g'^2)}{4} > 0 \wedge M^2 A = 0 \wedge M^2 Z = M_Z^2 Z \wedge M_A^2 = 0 \wedge \Bigl( \forall a \in \{1,\dots,8\}, \forall B : M^2_{aB} = M^2_{ab} = 0 \wedge M_g^2 = 0 \Bigr)
Proof:
\[\begin{aligned}
\mathsf{v} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} &\implies \mathcal{G}_1 \mathsf{v} = \tfrac{g}{2}\begin{pmatrix} 1 \\ 0 \end{pmatrix} \wedge \mathcal{G}_2 \mathsf{v} = \tfrac{-ig}{2}\begin{pmatrix} 1 \\ 0 \end{pmatrix} \wedge \mathcal{G}_3 \mathsf{v} = -\tfrac{g}{2}\mathsf{v} \wedge \mathcal{G}_4 \mathsf{v} = +\tfrac{g'}{2}\mathsf{v} && [\text{D.BO.3.2}, \text{M.BT.3.1}] \\
M^2_{AB} = \mu_\star^2 \operatorname{Re}\langle \mathcal{G}_A \mathsf{v} | \mathcal{G}_B \mathsf{v} \rangle &\implies M^2 = \frac{\mu_\star^2}{4}\operatorname{diag}\Bigl(g^2, g^2, \begin{pmatrix} g^2 & -gg' \\ -gg' & g'^2 \end{pmatrix}\Bigr) && [\text{D.BO.3.2}, \text{M.BT.3.1}] \\
M^2|_{W^\pm} = \frac{\mu_\star^2 g^2}{4} I_2 &\implies m_{W^+}^2 = m_{W^-}^2 = M_W^2 = \frac{\mu_\star^2 g^2}{4} && [\text{D.QB.1.7}, \text{M.BT.3.1}] \\
\det M^2_{\mathrm{neut}} = 0 \wedge \mathfrak{T}(M^2_{\mathrm{neut}}) = \frac{\mu_\star^2(g^2 + g'^2)}{4} &\implies M^2 A = 0 \wedge M^2 Z = M_Z^2 Z \wedge M_A^2 = 0 && [\text{D.QB.1.7}, \text{D.BO.3.2}, \text{M.BT.3.1}] \\
\forall a : T_a \mathsf{v} = 0 &\implies M^2_{aB} = \mu_\star^2 \operatorname{Re}\langle 0 | \mathcal{G}_B \mathsf{v} \rangle = 0 \wedge M^2_{ab} = 0 \implies M_g^2 = 0 && [\text{D.BO.3.2}] \quad \blacksquare
\end{aligned}\]

T.BO.3.4 [\rho,e,Q,N_{\mathrm{pol}},m_H]
Stmt: \Bigl( \rho := \frac{M_W^2}{M_Z^2 \cos^2\theta_W} = 1 \wedge M_W = M_Z \cos\theta_W \Bigr) \wedge \Bigl( \forall j \in \tfrac{1}{2}\mathbb{N}_+ : \frac{\|W_1 |j,-j\rangle\|^2}{\|W_3 |j,-j\rangle\|^2} = \frac{1}{2j} = 1 \iff j = \tfrac{1}{2} \Bigr) \wedge \Bigl( e = g\sin\theta_W = g'\cos\theta_W \wedge \frac{1}{e^2} = \frac{1}{g^2} + \frac{1}{g'^2} \Bigr) \wedge \Bigl( Q = \operatorname{diag}(1,0) \wedge Q\mathsf{v} = 0 \wedge \operatorname{spec}(Q) \cup \operatorname{spec}(-Q) = \{-1,0,+1\} = q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) \Bigr) \wedge \Bigl( k^\mu \neq 0 \wedge k^\mu k_\mu = 0 \implies N_{\mathrm{pol}} := \dim(k^\perp / \operatorname{span}\{k\}) = 2 \Bigr) \wedge \Bigl( \frac{\delta S_{\mathrm{eff}}}{\delta h}\Big|_{\mathfrak{h}} = 0 \wedge \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{\mathfrak{h}} > 0 \implies m_H^2 := \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{\mathfrak{h}} > 0 \Bigr)
Proof:
\[\begin{aligned}
\frac{M_W^2}{M_Z^2} &= \frac{g^2}{g^2 + g'^2} = \cos^2\theta_W \implies \rho = 1 \wedge M_W = M_Z \cos\theta_W && [\text{D.BO.3.2}, \text{T.BO.3.3}] \\
\|W_1 |j,-j\rangle\|^2 = \tfrac{j}{2} \wedge \|W_3 |j,-j\rangle\|^2 = j^2 &\implies \frac{\|W_1 |j,-j\rangle\|^2}{\|W_3 |j,-j\rangle\|^2} = \frac{1}{2j} = 1 \iff j = \tfrac{1}{2} && [\text{M.BO.1.2}] \\
g\sin\theta_W W_3 + g'\cos\theta_W Y_{\mathrm{c}} = \frac{gg'}{s_g}(W_3 + Y_{\mathrm{c}}) = e\,Q &\implies e = g\sin\theta_W = g'\cos\theta_W \wedge \frac{1}{e^2} = \frac{1}{g^2} + \frac{1}{g'^2} && [\text{D.BO.3.2}] \\
Q = \tfrac{1}{2}(\sigma_3 + \sigma_0) = \operatorname{diag}(1,0) &\implies Q\mathsf{v} = 0 \wedge \operatorname{spec}(Q) \cup \operatorname{spec}(-Q) = \{-1,0,+1\} = q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) && [\text{D.BO.3.2}, \text{T.BO.2.3}] \\
\dim M = 4 \wedge k^\mu k_\mu = 0 \wedge k \neq 0 &\implies \dim k^\perp = 3 \wedge k \in k^\perp \implies \dim(k^\perp / \operatorname{span}\{k\}) = 3 - 1 = 2 && [\text{T.BO.0.7}, \text{T.BO.2.4}, \text{M.BT.3.1}] \\
\frac{\delta S_{\mathrm{eff}}}{\delta h}\Big|_{\mathfrak{h}} = 0 \wedge \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{\mathfrak{h}} > 0 &\implies m_H^2 := \frac{\delta^2 S_{\mathrm{eff}}}{\delta h^2}\Big|_{\mathfrak{h}} > 0 && [\text{D.BO.0.3}, \text{T.BO.0.5}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

M.BO.4.1 [\mathrm{PR}]
Stmt: \forall (\Omega, \mathcal{B}, \mathbb{P}), \forall n \in \tau_+, \forall X_1, \dots, X_n : \mathbb{E}\Bigl[ \sum_{i=1}^{n} X_i \Bigr] = \sum_{i=1}^{n} \mathbb{E}[X_i]
Proof: \[\begin{aligned} X_i = \sum_{j} a_{ij} \mathbf{1}_{A_{ij}} &\implies \mathbb{E}\Bigl[ \sum_{i=1}^{n} X_i \Bigr] = \sum_{i=1}^{n} \sum_{j} a_{ij} \mathbb{P}(A_{ij}) = \sum_{i=1}^{n} \mathbb{E}[X_i] && [\text{M.BO.4.1}] \\ \mathbb{E}[S_n + X_{n+1}] = \mathbb{E}[S_n] + \mathbb{E}[X_{n+1}] &\implies \mathbb{E}\Bigl[ \sum_{i=1}^{n+1} X_i \Bigr] = \sum_{i=1}^{n+1} \mathbb{E}[X_i] \wedge \mathbb{E}\Bigl[ \sum_{i=1}^{1} X_i \Bigr] = \mathbb{E}[X_1] && [\text{A.3}, \text{M.BO.4.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/978-3-642-49888-6

M.BO.4.2 [\mathrm{PL}]
Stmt: \forall X, P : \bigl( (X \implies P) \iff (\neg P \implies \neg X) \bigr)
Proof: \[\begin{aligned} (X \implies P) \iff \neg(X \wedge \neg P) \iff \neg(\neg P \wedge X) &\iff (\neg P \implies \neg X) && [\text{M.BO.4.2}] \quad \blacksquare \end{aligned}\]
DOI: 10.1016/b978-0-08-049646-7.50007-2

D.BO.4.1 [f_{\mathrm{adm}},\langle\rho_{D^-}\rangle_\Gamma]
Type: f_{\mathrm{adm}} : \tau \times [0,1] \to [0,1] \wedge \langle \rho_{D^-} \rangle_\Gamma : [0,1] \to \mathbb{R}_{\ge 0}
Sema:
f_{\mathrm{adm}}(n, p) := \sum_{k=0}^{\min(3,n)} \binom{n}{k} p^k (1 - p)^{n - k} \wedge \langle \rho_{D^-} \rangle_\Gamma(p) := \sum_{v \in V_\Gamma} O(n_v)\bigl(1 - f_{\mathrm{adm}}(n_v, p)\bigr)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.BT.3.5}, \text{D.QB.2.1}, \text{D.BO.0.1}

D.BO.4.2 [\mathbf{F}_\oplus,M_\oplus,N_{\mathrm{c}},N_{\mathrm{g}}]
Type: \mathbf{F}_\oplus, M_\oplus \in \mathrm{End}(\mathcal{K}_A) \wedge N_{\mathrm{c}}, N_{\mathrm{g}} \in \tau_+
Sema:
\mathbf{F}_\oplus := \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge M_\oplus := \bigoplus_{n=0}^{3} \mathcal{P}_M^{(n)} \wedge N_{\mathrm{c}} := \max_{n \le 3} \dim_{\mathbb{C}} \mathcal{H}_{\mathfrak{s}}^{(n)} \wedge N_{\mathrm{g}} := \dim_{\mathbb{R}} \mathfrak{su}(3)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.QB.0.6}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.1.1}, \text{D.BO.3.1}

T.BO.4.1 [F_{D^-},\iota_n,w]
Stmt: \Bigl( \forall n \ge 4 : O(n) = 2^{n+1} - 16 > 0 \wedge O(4) = 16 = C_{\mathfrak{q}} \Bigr) \wedge \Bigl( \forall d \ge 2 : O(2d) = 2^{2d+1} - 16 \wedge \bigl(O(4), O(6), O(8), O(10), O(12)\bigr) = (16, 112, 496, 2032, 8176) \Bigr) \wedge \Bigl( \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \Bigr) \wedge \Bigl( \bigl( O(n_{E_{\mathcal{R}}}(v)) > 0 \implies \Delta n_{\mathcal{R}} = 0 \bigr) \wedge \forall C \in \mathfrak{C}(\mathcal{R}) : \bigl( C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) \implies \langle C | C \rangle_{\le 3} = 0 \bigr) \wedge \bigl( (\forall e \in E_C : |G(e)| = 1) \wedge \mathcal{J}(C) \neq 0 \implies w(C) \neq 0 \bigr) \Bigr) \wedge \Bigl( \forall n \ge 4, \forall A \in \mathfrak{I}_{\mathbf{F}}, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}(\mathfrak{su}(n), \mathcal{K}^{(A)}) : \varphi = 0 \Bigr)
Proof:
\[\begin{aligned}
n \ge 4 \implies D_\tau(n) = 2^{n+1} \ge 32 > 16 &\implies O(n) = 2^{n+1} - 16 > 0 \wedge O(2d)_{d=2..6} = (16, 112, 496, 2032, 8176) && [\text{T.BT.3.2}, \text{T.QB.0.15}] \\
\forall n \le 3 : D^- \notin \mathcal{A}(n) \wedge \mathcal{K}^{(D^-)} \perp \mathcal{K}_n &\implies \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
(\rho, \rho') \notin J^+ \cup J^- &\implies \Delta n_{\mathcal{R}} = 0 && [\text{T.QB.1.1}] \\
C \notin \operatorname{im}(\mathcal{P}_M^{(3)}) \implies \langle C | C \rangle_{\le 3} = 0 &\wedge |w(C)| = |\mathcal{J}(C)| \prod_{e \in E_C} |G(e)| \cdot |(-1)^{\aleph}| = |\mathcal{J}(C)| \neq 0 \implies w(C) \neq 0 && [\text{D.QB.1.6}, \text{T.BO.0.6}] \\
n \ge 4 \implies \forall I \triangleleft \mathfrak{su}(n) : (I = \{0\} \vee I = \mathfrak{su}(n)) &\wedge \dim\mathfrak{su}(n) = n^2 - 1 \ge 15 > 8 = \max_{A \in \mathfrak{I}_{\mathbf{F}}} \dim\mathcal{K}^{(A)} \implies \ker\varphi = \mathfrak{su}(n) \implies \varphi = 0 && [\text{T.QB.1.4}, \text{T.BO.1.1}, \text{M.BO.1.2}] \quad \blacksquare
\end{aligned}\]

T.BO.4.2 [T^{(D^-)},w_{D^-},\langle\rho_{D^-}\rangle]
Stmt: \Bigl( T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge p_{D^-} = 0 \wedge w_{D^-} = 0 \wedge (\rho_{D^-} = 0 \iff \neg\exists v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \ge 4) \Bigr) \wedge \Bigl( \Bigl( \forall S \subseteq E_\Gamma : \mathbb{P}\Bigl( \bigcap_{e \in S} (e \in E_{\mathcal{R}}) \Bigr) = p^{|S|} \Bigr) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] \wedge \langle \rho_{D^-} \rangle_\Gamma(0) = 0 \wedge \langle \rho_{D^-} \rangle_\Gamma(1) = \sum_{v \in V_\Gamma} O(n_v) \wedge \langle \rho_{D^-} \rangle_{P_m}(p) = 16 m p^4\ (m \ge 3) \wedge \Bigl( \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(1)\bigr)_{(V,d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\}} = (448, 896, 2976, 2240, 24384) \Bigr) \wedge \Bigl( \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(\tfrac{1}{2})\bigr)_{(V,d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\}} = (154, 308, \tfrac{15159}{8}, 770, 20193) \Bigr) \wedge w_{\mathrm{eff}}(p) = 0 \Bigr)
Proof:
\[\begin{aligned}
\forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 &\implies T^{\to(D^-)}_{\mu\nu} = 0 \wedge p_{D^-} = 0 \implies T^{(D^-)}_{\mu\nu} = \rho_{D^-} u_\mu u_\nu \wedge w_{D^-} = 0 && [\text{T.BO.0.8}, \text{T.BO.4.1}] \\
\forall S \subseteq E_\Gamma : \mathbb{P}\Bigl(\bigcap_{e \in S}(e \in E_{\mathcal{R}})\Bigr) = p^{|S|} &\implies k_v \sim \mathrm{Bin}(n_v, p) \implies \mathbb{P}(k_v \ge 4) = 1 - f_{\mathrm{adm}}(n_v, p) \implies \mathbb{E}[\rho_{D^-}] = \langle \rho_{D^-} \rangle_\Gamma(p) \in \mathbb{Z}[p] && [\text{D.BO.4.1}, \text{M.BO.4.1}] \\
n_v = 2d \wedge (V, d) \in \{(4,3),(8,3),(6,4),(20,3),(12,5)\} &\implies \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(1)\bigr) = (448, 896, 2976, 2240, 24384) \wedge \bigl(\langle \rho_{D^-} \rangle_{\Gamma_{(V,d)}}(\tfrac{1}{2})\bigr) = (154, 308, \tfrac{15159}{8}, 770, 20193) && [\text{T.BO.4.1}, \text{D.BO.4.1}] \\
p_{\mathrm{eff}}(p) &= \sum_C \mu_p(C)\, p_{D^-}(C) = 0 \implies w_{\mathrm{eff}}(p) = 0 && [\text{M.BO.4.1}] \quad \blacksquare
\end{aligned}\]

T.BO.4.3 [S_0,S_{\mathfrak{L}},S_{\mathrm{acc}}]
Stmt: \bigl( w_{D^+} = -1 \neq 0 = w_{D^-} \implies D^+ \neq D^- \bigr) \wedge \Bigl( \bigl\{ (S_0(\rho), S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} \Bigr) \wedge \Bigl( \forall S \subseteq \Gamma : n_{\mathcal{R}}(S) = 0 \implies S_{\mathfrak{L}}(S) = 0 \wedge \Delta S_0(S) = 0 \wedge \rho_{D^-}(S) = 0 \Bigr) \wedge \Bigl( \forall v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \le 3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 \Bigr) \wedge \Bigl( S_{\mathrm{acc}}(\mathcal{B}) \le \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{4 G_N} \Bigr)
Proof:
\[\begin{aligned}
w_{D^+} = -1 \wedge w_{D^-} = 0 &\implies D^+ \neq D^- && [\text{T.BO.0.9}, \text{T.BO.4.2}] \\
\mathcal{E}_{++} = \mathbf{1}_{E_0} \oplus \mathbf{5}_{\hat{E}} \oplus \mathbf{1}_\Sigma \wedge m_H^2 > 0 &\implies \bigl\{ (S_0, S_{\mathfrak{L}}) \bigr\}_{\mathrm{ext}} = \{ (\ln 4, 0),\ (0, 0),\ (\le \ln 3, > 3\ln 2) \} && [\text{T.QB.0.9}, \text{T.QB.2.1}, \text{T.BO.3.4}] \\
n_{\mathcal{R}}(S) = 0 &\implies S_{\mathfrak{L}}(S) = 0 \wedge \rho_{pq} = \rho_\circ \wedge \rho_{D^-}(S) = 0 && [\text{T.QB.2.1}, \text{T.BO.0.11}, \text{T.BO.4.2}] \\
n_{E_{\mathcal{R}}}(v) \le 3 &\implies |\Phi^{n(v)}| \le 2^3 \implies S_{\mathfrak{L}}(v) \le 3\ln 2 && [\text{T.QB.0.13}, \text{T.QB.0.15}] \\
\forall v \in \mathcal{Q} : \mathrm{dom}_\tau(v) \subseteq \{v\} \cup \{e \in E_{\mathcal{R}} : v \in \{s(e), t(e)\}\} &\wedge \mathcal{P}_M^{(n \le 3)} F_{D^-} \mathcal{P}_M^{(n \le 3)} = 0 \implies S_{\mathrm{acc}}(\mathcal{B}) \le S_{\partial\mathcal{B}} = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 = \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{4 G_N} && [\text{D.QB.1.2}, \text{D.BO.0.6}, \text{T.BO.0.11}, \text{T.BO.4.1}] \quad \blacksquare
\end{aligned}\]

T.BO.4.4 [\mathfrak{S},\mathfrak{h}]
Stmt: \bigl( \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset \bigr) \wedge \Bigl( \forall \lambda \in \mathbb{R}_{>0} : \bigl( \mathfrak{h} \mapsto \lambda \mathfrak{h} \implies G_N \mapsto \lambda^2 G_N \wedge \mathfrak{h}(e) \mapsto \lambda\,\mathfrak{h}(e) \wedge A_{\mathrm{phys}}(\partial\mathcal{B}) \mapsto \lambda^2 A_{\mathrm{phys}}(\partial\mathcal{B}) \wedge Q \mapsto \lambda^{k_Q} Q \wedge \forall q \in \{ C_{\mathfrak{q}}, n_{\max}, N_{\mathrm{c}}, N_{\mathrm{g}}, N_{\mathrm{pol}}, \rho, w_{D^+}, w_{D^-} \} : q \mapsto q \bigr) \Bigr) \wedge \Bigl( \Bigl[ (N_{\mathrm{c}} \neq 3) \vee (N_{\mathrm{g}} \neq 8) \vee \bigl( \exists C \in \mathfrak{C}(\mathcal{R}) : \mathcal{C}(U; C) = 0 \wedge \langle C | C \rangle \neq 0 \bigr) \vee \bigl( \exists c \in \mathcal{P}_{\mathcal{R}} : q_{\mathrm{EM}}(c) \notin \{-1,0,+1\} \bigr) \vee (M_A \neq 0) \vee (N_{\mathrm{pol}} \neq 2) \vee (\rho \neq 1) \vee (e \neq g\sin\theta_W) \vee (w_{D^+} \neq -1) \vee (w_{D^-} \neq 0) \vee \Bigl( S_{\partial\mathcal{B}} \neq \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 \Bigr) \vee \Bigl( \delta S_{\mathrm{g}} \neq \delta\Bigl(\frac{1}{2\kappa^2}\int_M d^4x\,\sqrt{-g}\,(R - 2\varTheta)\Bigr) \Bigr) \vee (\nabla^\mu T_{\mu\nu} \neq 0) \vee \bigl( \exists v \in \mathcal{Q}, \exists \mathfrak{h} > 0 : n_{E_{\mathcal{R}}}(v) \le 3 \wedge \kappa_{\mathrm{ind}}(v) = \infty \bigr) \vee \Bigl( S_{\mathrm{acc}}(\mathcal{B}) > \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 \Bigr) \Bigr] \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
(n_{\mathcal{R}} = 0 \wedge \forall (p,q) : \rho_{pq} = \rho_\circ) &\implies \rho_\circ \in \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \implies \mathfrak{S}(Z[\mathbf{F}_\oplus, M_\oplus]) \neq \emptyset && [\text{D.BO.4.2}, \text{T.QB.2.1}, \text{T.BO.0.6}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \wedge [q] = 0 &\implies (\mathfrak{h} \mapsto \lambda\mathfrak{h} \implies Q \mapsto \lambda^{k_Q} Q \wedge q \mapsto q) && [\text{T.BO.0.11}] \\
G_N = \frac{\mathfrak{h}^2}{4\ln 2} \wedge \mathfrak{h}(e) = \Omega(e)\,\mathfrak{h} \wedge \frac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2} = n_{\mathcal{R}}(\partial\mathcal{B}) + O(\mathfrak{h}) &\implies \bigl( \mathfrak{h} \mapsto \lambda\mathfrak{h} \implies G_N \mapsto \lambda^2 G_N \wedge \mathfrak{h}(e) \mapsto \lambda\,\mathfrak{h}(e) \wedge A_{\mathrm{phys}}(\partial\mathcal{B}) \mapsto \lambda^2 A_{\mathrm{phys}}(\partial\mathcal{B}) \bigr) && [\text{D.QB.1.1}, \text{T.BO.0.11}] \\
\Psi &:= \Bigl( N_{\mathrm{c}} = 3 \wedge N_{\mathrm{g}} = 8 \wedge (\forall C : \mathcal{C}(U; C) = 0 \implies \langle C | C \rangle = 0) \wedge (\forall c : q_{\mathrm{EM}}(c) \in \{-1,0,+1\}) \wedge M_A = 0 \wedge N_{\mathrm{pol}} = 2 \wedge \rho = 1 \wedge e = g\sin\theta_W \wedge w_{D^+} = -1 \wedge w_{D^-} = 0 \wedge S_{\partial\mathcal{B}} = \tfrac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 \wedge \delta S_{\mathrm{g}} = \delta\bigl(\tfrac{1}{2\kappa^2}\int \sqrt{-g}(R - 2\varTheta)\bigr) \wedge \nabla^\mu T_{\mu\nu} = 0 \wedge (\forall v : n_{E_{\mathcal{R}}}(v) \le 3 \implies \kappa_{\mathrm{ind}}(v) < \infty) \wedge S_{\mathrm{acc}}(\mathcal{B}) \le \tfrac{A_{\mathrm{phys}}(\partial\mathcal{B})}{\mathfrak{h}^2}\ln 2 \Bigr) && [\text{T.QB.0.15}, \text{T.BO.0.8}, \text{T.BO.0.9}, \text{T.BO.0.10}, \text{T.BO.0.11}, \text{T.BO.0.12}, \text{T.BO.1.1}, \text{T.BO.1.2}, \text{T.BO.1.3}, \text{T.BO.1.4}, \text{T.BO.1.5}, \text{T.BO.2.1}, \text{T.BO.2.2}, \text{T.BO.2.3}, \text{T.BO.2.4}, \text{T.BO.2.5}, \text{T.BO.3.1}, \text{T.BO.3.2}, \text{T.BO.3.3}, \text{T.BO.3.4}, \text{T.BO.4.1}, \text{T.BO.4.2}, \text{T.BO.4.3}] \\
\Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \implies \Psi \Bigr) &\implies \Bigl( \neg \Psi \implies \neg \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \Bigr) \Bigr) && [\text{T.QB.1.7}, \text{M.BO.4.2}] \quad \blacksquare
\end{aligned}\]

D.BO.5.1 [E_{\mathrm{crit}},S_{\mathrm{crit}},k_{\mathrm{crit}}]
Type: E_{\mathrm{crit}}, S_{\mathrm{crit}}, k_{\mathrm{crit}} : \mathbb{R}_{>0} \to \mathbb{R}_{>0}
Sema:
E_{\mathrm{crit}}(r) := \frac{2r}{\mathfrak{h}} \wedge S_{\mathrm{crit}}(r) := \frac{2r\ln 2}{\mathfrak{h}} \wedge k_{\mathrm{crit}}(E_{\mathrm{int}}) := \frac{E_{\mathrm{int}}^2\ln 2}{2}
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.1.1}, \text{D.BO.0.1}

T.BO.5.1 [E_{\mathrm{crit}},S_{\mathrm{crit}},k_{\mathrm{crit}},\mathfrak{h}]
Stmt: \Bigl( \forall \lambda \in \mathbb{R}_{>0} : \bigl( \mathfrak{h} \mapsto \lambda \mathfrak{h} \implies E_{\mathrm{crit}} \mapsto \lambda^{-1} E_{\mathrm{crit}} \wedge S_{\mathrm{crit}} \mapsto \lambda^{-1} S_{\mathrm{crit}} \wedge k_{\mathrm{crit}} \mapsto k_{\mathrm{crit}} \bigr) \Bigr) \wedge \Bigl( \forall r \in \mathbb{R}_{>0} : \lim_{\mathfrak{h} \to 0^+} E_{\mathrm{crit}}(r) = +\infty \wedge \lim_{\mathfrak{h} \to 0^+} S_{\mathrm{crit}}(r) = +\infty \Bigr) \wedge \Bigl( \forall E_{\mathrm{int}} \in \mathbb{R}_{>0} : \lim_{\mathfrak{h} \to 0^+} k_{\mathrm{crit}}(E_{\mathrm{int}}) = k_{\mathrm{crit}}(E_{\mathrm{int}}) \Bigr) \wedge \Bigl( \forall q \in \{ C_{\mathfrak{q}}, n_{\max}, N_{\mathrm{c}}, N_{\mathrm{g}}, N_{\mathrm{pol}}, \rho, w_{D^+}, w_{D^-} \} : \lim_{\mathfrak{h} \to 0^+} q = q \Bigr) \wedge \Bigl( \bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \implies \Bigl( \forall r \in \mathbb{R}_{>0} : \lim_{\mathfrak{h} \to 0^+} E_{\mathrm{crit}}(r) = +\infty \Bigr) \Bigr)
Proof:
\[\begin{aligned}
E_{\mathrm{crit}}(r) = \frac{2r}{\mathfrak{h}} \wedge \mathfrak{h} \mapsto \lambda \mathfrak{h} &\implies E_{\mathrm{crit}}(r) \mapsto \frac{2r}{\lambda \mathfrak{h}} = \lambda^{-1} E_{\mathrm{crit}}(r) \wedge S_{\mathrm{crit}}(r) = (\ln 2) E_{\mathrm{crit}}(r) \mapsto \lambda^{-1} S_{\mathrm{crit}}(r) && [\text{D.BO.5.1}] \\
r > 0 \wedge \lambda \to 0^+ \iff \lambda^{-1} \to +\infty &\implies \lim_{\mathfrak{h} \to 0^+} E_{\mathrm{crit}}(r) = +\infty \wedge \lim_{\mathfrak{h} \to 0^+} S_{\mathrm{crit}}(r) = +\infty && [\text{D.BO.5.1}, \text{M.QB.2.2}] \\
k_{\mathrm{crit}}(E_{\mathrm{int}}) = \frac{E_{\mathrm{int}}^2 \ln 2}{2} \wedge \frac{\partial k_{\mathrm{crit}}}{\partial \mathfrak{h}} = 0 &\implies k_{\mathrm{crit}} \mapsto k_{\mathrm{crit}} \implies \lim_{\mathfrak{h} \to 0^+} k_{\mathrm{crit}}(E_{\mathrm{int}}) = k_{\mathrm{crit}}(E_{\mathrm{int}}) && [\text{D.BO.5.1}] \\
\mathfrak{h} \mapsto \lambda \mathfrak{h} \implies \forall q \in \{ C_{\mathfrak{q}}, n_{\max}, N_{\mathrm{c}}, N_{\mathrm{g}}, N_{\mathrm{pol}}, \rho, w_{D^+}, w_{D^-} \} : q \mapsto q &\implies \lim_{\mathfrak{h} \to 0^+} q = q && [\text{T.BO.4.4}, \text{T.BO.0.11}] \\
\bigwedge_{k=1}^{6} \mathrm{A}.k \wedge \mathrm{D.QB.0.4} \wedge \mathrm{D.QB.1.6} \implies \Psi \wedge \mathfrak{h} \mapsto \lambda \mathfrak{h} &\implies \lim_{\mathfrak{h} \to 0^+} E_{\mathrm{crit}}(r) = +\infty && [\text{T.BO.4.4}, \text{D.BO.5.1}] \quad \blacksquare
\end{aligned}

T.BO.5.2 [F_{D^-},\mathcal{K}^{(A)},\mathcal{K}^{(D^-)},w_{D^-}]
Stmt: \Bigl( \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \wedge \mathcal{K}^{(D^-)} \perp \mathcal{K}_n \wedge D^- \notin \mathcal{A}(n) \Bigr) \wedge \Bigl( \forall n \ge 4, \forall A \in \mathfrak{I}_{\mathbf{F}}, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}(\mathfrak{su}(n), \mathcal{K}^{(A)}) : \varphi = 0 \Bigr) \wedge \Bigl( \forall A \in \mathfrak{I}_{\mathbf{F}}, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}(\mathfrak{u}(1), \mathcal{K}^{(A)}) : \mathrm{im}\,\varphi \cap \mathcal{K}^{(D^-)} = \{0\} \Bigr) \wedge \Bigl( D^- \notin \mathfrak{g}^{(A)} \Bigr) \wedge \bigl( w_{D^-} = 0 \bigr)
Proof:
\[\begin{aligned}
\forall n \le 3 : D^- \notin \mathcal{A}(n) \wedge \mathcal{K}^{(D^-)} \perp \mathcal{K}_n &\implies \mathrm{im}\,\varphi \cap \mathcal{K}^{(D^-)} = \{0\} \wedge \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 && [\text{D.QB.1.5}, \text{T.QB.1.5}, \text{T.BO.4.1}] \\
n \ge 4 \implies [\mathfrak{su}(n), \mathfrak{su}(n)] = \mathfrak{su}(n) \wedge \dim \mathfrak{su}(n) \ge 15 > 8 = \max_{A \in \mathfrak{I}_{\mathbf{F}}} \dim \mathcal{K}^{(A)} &\implies \ker \varphi = \mathfrak{su}(n) \implies \varphi = 0 && [\text{T.QB.1.4}, \text{T.BO.1.1}, \text{M.BO.1.2}] \\
w_{D^-} = 0 \wedge \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 &\implies F_{D^-} \perp \mathcal{A}(n) \implies D^- \notin \mathfrak{g}^{(A)} && [\text{T.BO.4.1}, \text{T.BO.4.2}] \quad \blacksquare
\end{aligned}

D.BO.6.1 [\mathbf{F}_{\mathrm{full}},\mathbf{F}_{\mathrm{core}},\mathbf{V},\mathbf{V}_{\mathrm{EM}},\mathbf{V}_{\mathrm{S}},\mathbf{V}_{D^-},\mathbf{V}_M^{(n)},\mathcal{K}_{\mathrm{core}},\mathsf{U},\mathsf{K}]
Type: \mathcal{K}_{\mathrm{core}} \subseteq \mathcal{K}_A \wedge \mathbf{F}_{\mathrm{core}} \in \mathrm{End}(\mathcal{K}_{\mathrm{core}}) \wedge \mathbf{F}_{\mathrm{full}}, \mathbf{V}, \mathbf{V}_M^{(n)} \in \mathrm{End}(\mathcal{K}_A) \wedge \mathbf{V}_{\mathrm{EM}} \in \mathrm{Hom}\bigl(\mathcal{K}^{(\mathrm{EM})}, \mathcal{K}_{\mathrm{core}}\bigr) \wedge \mathbf{V}_{\mathrm{S}} \in \mathrm{Hom}\bigl(\mathcal{K}^{(\mathrm{S})}, \mathcal{K}_{\mathrm{core}}\bigr) \wedge \mathbf{V}_{D^-} \in \mathrm{Hom}\bigl(\mathcal{K}^{(D^-)}, \mathcal{K}_{\mathrm{core}}\bigr) \wedge \mathsf{U} \in \mathrm{End}(\mathcal{K}_A) \wedge \mathsf{K} \in \mathfrak{u}(26) := \bigl\{ X \in \mathrm{End}(\mathcal{K}_A) : X^\dagger = -X \bigr\}
Sema:
\mathcal{K}_{\mathrm{core}} := \bigoplus_{A \in \mathcal{A}(1)} \mathcal{K}^{(A)} \wedge \mathbf{F} = \mathbf{F}_\oplus = \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge \mathbf{F}_{\mathrm{core}} := \mathbf{F}\big|_{\mathcal{K}_{\mathrm{core}}} \wedge \mathbf{V} := \mathbf{V}_{\mathrm{EM}} + \mathbf{V}_{\mathrm{S}} + \mathbf{V}_{D^-} \wedge \mathsf{U} := \exp\bigl(\theta\,\mathsf{K}\bigr) \wedge \bigl[\mathsf{K}, \mathbf{F}\bigr] \neq 0 \wedge \mathsf{U}\mathsf{U}^\dagger = \mathsf{U}^\dagger\mathsf{U} = \mathbb{I}_{\mathcal{K}_A} \wedge \mathbf{F}_{\mathrm{full}} := \mathsf{U}\,\mathbf{F}\,\mathsf{U}^\dagger \wedge \mathbf{V} + \mathbf{V}^\dagger := \theta\,[\mathsf{K}, \mathbf{F}] \wedge \mathbf{F}_{\mathrm{full}} = \mathbf{F} + \mathbf{V} + \mathbf{V}^\dagger + O\bigl(\|\mathbf{V}\|^2\bigr) \wedge \bigl( \mathbf{F} + \mathbf{V} + \mathbf{V}^\dagger \bigr)^2 = \mathbb{I}_{\mathcal{K}_A} + \mathbf{V}\mathbf{V}^\dagger + \mathbf{V}^\dagger\mathbf{V} + \bigl\{\mathbf{F}, \mathbf{V} + \mathbf{V}^\dagger\bigr\} \neq \mathbb{I}_{\mathcal{K}_A} \wedge \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}_{\mathrm{full}} \wedge \mathbf{F}_{\circ} := \mathbf{F}\,\Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \wedge \mathbf{F}_{\circ}^2 = \Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \wedge \mathbf{F}_{\mathrm{core}}^\dagger = \mathbf{F}_{\mathrm{core}} \wedge \mathbf{F}_{\mathrm{core}}^2 = \mathbb{I}_{\mathcal{K}_{\mathrm{core}} \ominus \mathcal{K}^{(D^+)}} \circ \Pi_{\mathcal{K}_{\mathrm{core}} \ominus \mathcal{K}^{(D^+)}} \wedge \mathbf{V}_M^{(n)} := \mathcal{P}_M^{(n)} \mathbf{V} \mathcal{P}_M^{(n)} \wedge \mathbf{F}_{\mathrm{full}} = \begin{bmatrix} \textcolor{blue}{\mathbf{F}_{\mathrm{core}}} & \mathbf{V}_{\mathrm{EM}} & \mathbf{V}_{\mathrm{S}} & \mathbf{V}_{D^-} \\ \mathbf{V}_{\mathrm{EM}}^\dagger & \textcolor{green}{F_{\mathrm{EM}}} & \mathbf{0} & \mathbf{0} \\ \mathbf{V}_{\mathrm{S}}^\dagger & \mathbf{0} & \textcolor{red}{F_{\mathrm{S}}} & \mathbf{0} \\ \mathbf{V}_{D^-}^\dagger & \mathbf{0} & \mathbf{0} & \textcolor{orange}{F_{D^-}} \end{bmatrix} + O\bigl(\|\mathbf{V}\|^2\bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.3.2}, \text{D.BT.3.5}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.5}, \text{D.BO.4.2}

D.BO.6.2 [v_{\mathrm{EM}},v_{\mathrm{S}},v_{D^-}]
Type: v_{\mathrm{EM}}, v_{\mathrm{S}}, v_{D^-} : \mathcal{A}(1) \to \mathrm{End}(\mathcal{K}_A)
Sema:
\mathbf{F}_{\mathrm{core}} := F_G \oplus F_H \oplus F_{D^+} \oplus F_{J^+} \oplus F_{J^-} \oplus F_{W^+} \oplus F_{W^-} \oplus F_Z \wedge \dim\mathcal{K}^{(J^+)} = \dim\mathcal{K}^{(J^-)} = 3 \wedge \dim\mathcal{K}_{\mathrm{core}} = 16 \wedge \mathbf{V}_{\mathrm{EM}} := \sum_{A \in \mathcal{A}(1)} v_{\mathrm{EM}}(A) \wedge \mathbf{V}_{\mathrm{S}} := \sum_{A \in \mathcal{A}(1)} v_{\mathrm{S}}(A) \wedge \mathbf{V}_{D^-} := \sum_{A \in \mathcal{A}(1)} v_{D^-}(A) \wedge \mathbf{F}_{\mathrm{full}} := \operatorname{diag}\bigl( \mathbf{F}_{\mathrm{core}}, F_{\mathrm{EM}}, F_{\mathrm{S}}, F_{D^-} \bigr) + \mathbf{V} + \mathbf{V}^\dagger + O\bigl(\|\mathbf{V}\|^2\bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.3.2}, \text{D.BT.3.5}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.BO.6.1}

T.BO.6.1 [\mathbf{F}_{\mathrm{full}},\mathbf{F}_{\mathrm{core}},\mathbf{V}_{\mathrm{EM}},\mathbf{V}_{\mathrm{S}},\mathbf{V}_{D^-}]
Stmt: \Bigl( \dim\mathcal{K}_{\mathrm{core}} = 16 = \dim\mathfrak{H}(\mathbb{C}^4) = C_{\mathfrak{q}} \Bigr) \wedge \Bigl( \dim\mathcal{K}^{(\mathrm{EM})} = 17 - 16 = 1 = \dim Z(\mathfrak{u}(2)) \Bigr) \wedge \Bigl( \dim\mathcal{K}^{(\mathrm{S})} = 25 - 17 = 8 = \dim\mathfrak{su}(3) \Bigr) \wedge \Bigl( \mathcal{K}_A = \mathcal{K}_3 \oplus \mathcal{K}^{(D^-)} \implies \dim\mathcal{K}_A = 25 + \dim\mathcal{K}^{(D^-)} \Bigr) \wedge \Bigl( \dim\mathcal{K}^{(D^-)} = 1 \implies \dim\mathcal{K}_A = 16 + 1 + 8 + 1 = 26 \Bigr) \wedge \Bigl( \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}_{\mathrm{full}} \iff \mathbf{F}^\dagger = \mathbf{F} \Bigr)
Proof:
\[\begin{aligned}
\mathcal{A}(1) = \{ J^+, J^-, G, W, H, D^+ \} \wedge \dim\mathcal{K}_1 = 16 &\implies \dim\mathcal{K}_{\mathrm{core}} = 16 = \dim\mathfrak{H}(\mathbb{C}^4) && [\text{T.QB.1.5}, \text{T.QB.0.8}] \\
\iota_2(Z(\mathfrak{u}(2))) = \mathcal{K}^{(\mathrm{EM})} \wedge \mathcal{A}(2) = \mathcal{A}(1) \cup \{ \mathrm{EM} \} \wedge \dim\mathcal{K}_2 = 17 &\implies \dim\mathcal{K}^{(\mathrm{EM})} = 17 - 16 = 1 = \dim Z(\mathfrak{u}(2)) && [\text{D.QB.1.5}, \text{T.QB.1.5}, \text{T.QB.0.5}] \\
\mathcal{A}(3) = \mathcal{A}(2) \cup \{ \mathrm{S} \} \wedge \dim\mathcal{K}_3 = 25 \wedge \dim\mathfrak{su}(3) = 3^2 - 1 = 8 &\implies \dim\mathcal{K}^{(\mathrm{S})} = 25 - 17 = 8 && [\text{D.QB.1.5}, \text{T.BO.1.1}] \\
\mathcal{A}(3) = \mathfrak{I}_{\mathbf{F}} \setminus \{ D^- \} &\implies \mathcal{K}_A = \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} \mathcal{K}^{(A)} = \mathcal{K}_3 \oplus \mathcal{K}^{(D^-)} \implies \dim\mathcal{K}_A = 25 + \dim\mathcal{K}^{(D^-)} && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
\mathbf{F}_{\mathrm{full}} = \mathbf{F} + \mathbf{V} + \mathbf{V}^\dagger &\implies \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}^\dagger + \mathbf{V}^\dagger + \mathbf{V} \implies \bigl( \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}_{\mathrm{full}} \iff \mathbf{F}^\dagger = \mathbf{F} \bigr) && [\text{D.BO.6.1}] \quad \blacksquare
\end{aligned}

T.BO.6.2 [\mathbf{V}_M^{(n)},\mathbf{V}_{\mathrm{EM}},\mathbf{V}_{\mathrm{S}},\mathbf{V}_{D^-}]
Stmt: \forall n \in \tau, \forall X \in \{ \mathrm{EM}, \mathrm{S}, D^- \} : \Bigl( \mathcal{P}_M^{(n)} \mathbf{V}_X \mathcal{P}_M^{(n)} = \mathbf{V}_X \iff X \in \mathcal{A}(n) \Bigr) \wedge \Bigl( \mathbf{V}_M^{(n)} = \mathbf{V} \iff \{ \mathrm{EM}, \mathrm{S}, D^- \} \subseteq \mathcal{A}(n) \iff n \ge 4 \Bigr) \wedge \Bigl( \mathbf{V}_M^{(n)} = 0 \iff n \le 1 \Bigr)
Proof:
\[\begin{aligned}
X \in \mathcal{A}(n) &\implies \mathcal{K}^{(X)} \subseteq \mathcal{K}_n \wedge \mathcal{K}_{\mathrm{core}} = \bigoplus_{A \in \mathcal{A}(1)} \mathcal{K}^{(A)} \subseteq \mathcal{K}_n \implies \mathcal{P}_M^{(n)} \mathbf{V}_X \mathcal{P}_M^{(n)} = \mathbf{V}_X && [\text{D.BO.6.1}, \text{T.QB.1.5}] \\
X \notin \mathcal{A}(n) \wedge \mathcal{K}_A = \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} \mathcal{K}^{(A)} &\implies \mathcal{K}^{(X)} \cap \mathcal{K}_n = \{0\} \implies \mathcal{P}_M^{(n)}\big|_{\mathcal{K}^{(X)}} = 0 \implies \mathcal{P}_M^{(n)} \mathbf{V}_X \mathcal{P}_M^{(n)} = 0 && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
\mathbf{V}_M^{(n)} = \sum_{X} \mathcal{P}_M^{(n)} \mathbf{V}_X \mathcal{P}_M^{(n)} = \sum_{X \in \mathcal{A}(n)} \mathbf{V}_X &\implies \bigl( \mathbf{V}_M^{(n)} = \mathbf{V} \iff \{ \mathrm{EM}, \mathrm{S}, D^- \} \subseteq \mathcal{A}(n) \bigr) && [\text{D.BO.6.1}] \\
\mathcal{A}(1) = \{ J^+, J^-, G, W, H, D^+ \} \wedge \mathcal{A}(0) \subset \mathcal{A}(1) &\implies \mathrm{EM}, \mathrm{S}, D^- \notin \mathcal{A}(0) \cup \mathcal{A}(1) \implies \bigl( \mathbf{V}_M^{(n)} = 0 \iff n \le 1 \bigr) && [\text{T.QB.1.5}] \quad \blacksquare
\end{aligned}

T.BO.6.3 [g_{\mu\nu},G_{\mu\nu},\mathbf{F}_{\mathrm{full}},\mathfrak{I}_{\mathbf{F}}]
Stmt: \Bigl( |\mathfrak{I}_{\mathbf{F}}| = 9 \wedge \mathbf{F} = \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge \max_{A \in \mathfrak{I}_{\mathbf{F}}} \dim\mathcal{K}^{(A)} = 8 \Bigr) \wedge \Bigl( g_{\mu\nu}, G_{\mu\nu} \in \mathcal{T}(M) \wedge \forall A \in \mathfrak{I}_{\mathbf{F}} : F_A \in \mathrm{End}(\mathcal{K}^{(A)}) \Bigr) \wedge \Bigl( g_{\mu\nu} \notin \{ F_A : A \in \mathfrak{I}_{\mathbf{F}} \} \wedge G_{\mu\nu} \notin \{ F_A : A \in \mathfrak{I}_{\mathbf{F}} \} \Bigr) \wedge \Bigl( \frac{\delta S_{\mathrm{g}}}{\delta g^{\mu\nu}} = 0 \iff G_{\mu\nu} + \varTheta g_{\mu\nu} = \kappa^2 T_{\mu\nu} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{I}_{\mathbf{F}} = \{ J^+, J^-, G, W, H, D^+, \mathrm{EM}, \mathrm{S}, D^- \} &\implies |\mathfrak{I}_{\mathbf{F}}| = 9 \wedge \mathbf{F} = \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A && [\text{D.QB.1.5}, \text{D.BO.4.2}] \\
\max_{A \in \mathfrak{I}_{\mathbf{F}}} \dim\mathcal{K}^{(A)} = 8 < \aleph_0 &\implies \forall A \in \mathfrak{I}_{\mathbf{F}} : F_A \in \mathrm{End}(\mathcal{K}^{(A)}) \wedge \dim\mathcal{K}^{(A)} \le 8 && [\text{T.BO.4.1}, \text{T.BO.1.1}] \\
g_{\mu\nu} \in \mathcal{T}(M) \wedge F_A \in \mathrm{End}(\mathcal{K}^{(A)}) &\implies g_{\mu\nu} \notin \{ F_A : A \in \mathfrak{I}_{\mathbf{F}} \} \wedge G_{\mu\nu} \notin \{ F_A : A \in \mathfrak{I}_{\mathbf{F}} \} && [\text{D.BO.0.1}] \\
\frac{\delta S_{\mathrm{g}}}{\delta g^{\mu\nu}} = 0 &\iff G_{\mu\nu} + \varTheta g_{\mu\nu} = \kappa^2 T_{\mu\nu} && [\text{T.BO.0.8}, \text{D.BO.0.3}] \quad \blacksquare
\end{aligned}

D.BO.7.1 [a^\mu,a_\mu,\Gamma_\mu,\mathbf{A},\Pi_{24}]
Type: a^\mu, a_\mu \in \mathcal{T}^0_1(M) \wedge \Gamma_\mu \in \mathrm{End}(\mathcal{K}_A) \wedge \Pi_{24}, \mathbf{A} \in \mathrm{End}(\mathcal{K}_A) \wedge \|\mathbf{A}\| \in \mathbb{R}_{\ge 0} \wedge u^\mu u_\mu = -1 \wedge u^\mu a_\mu = 0
Sema:
a^\mu := u^\nu \nabla_\nu u^\mu \wedge a_\mu := g_{\mu\nu} a^\mu \wedge \Pi_{24} := \mathbb{I}_{26} - P^{(D^+)} - P^{(D^-)} \wedge \Pi_{24}^2 = \Pi_{24} = \Pi_{24}^\dagger \wedge \mathfrak{T}(\Pi_{24}) = 24 \wedge \{\Gamma_\mu, \Gamma_\nu\} := 2 g_{\mu\nu} \Pi_{24} \wedge \Gamma_0^\dagger = -\Gamma_0 \wedge \Gamma_i^\dagger = \Gamma_i\ (i \in \{1, 2, 3\}) \wedge \Gamma_\mu \Pi_{24} = \Gamma_\mu \wedge \mathbf{A} := a^\mu \Gamma_\mu \wedge \|\mathbf{A}\| := \sqrt{g_{\mu\nu} a^\mu a^\nu} \wedge \mathbf{A}^2 = \|\mathbf{A}\|^2 \Pi_{24} \wedge \mathbf{A}(\mathbf{F}_{\mathrm{full}}) := \mathbf{A} \mathbf{F}_{\mathrm{full}} - \mathbf{F}_{\mathrm{full}} \mathbf{A}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.1}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.6.1}

D.BO.7.2 [\mathsf{F},\mathsf{F}^{(\mathrm{g})},\mathsf{F}^{(\mathrm{EM})},\mathsf{F}^{(\mathrm{S})},\mathsf{F}^{(D^-)},\mathsf{F}_\mu,F^{(a)}_{\mu\nu}]
Type: \mathsf{F}, \mathsf{F}^{(\mathrm{g})}, \mathsf{F}^{(\mathrm{EM})}, \mathsf{F}^{(\mathrm{S})}, \mathsf{F}^{(D^-)}, F^{(a)}_{\mu\nu} \in \mathcal{T}^0_2(M)\ (a \in \{1, \dots, 8\}) \wedge \mathsf{F}_\mu \in \mathcal{T}^0_1(M)
Sema:
\mathsf{F}_{\mu\nu} := \mathsf{F}^{(\mathrm{g})}_{\mu\nu} + \mathsf{F}^{(\mathrm{EM})}_{\mu\nu} + \mathsf{F}^{(\mathrm{S})}_{\mu\nu} + \mathsf{F}^{(D^-)}_{\mu\nu} \wedge \mathsf{F}^{(\mathrm{g})}_{\mu\nu} := G_{\mu\nu} \wedge \mathsf{F}^{(\mathrm{EM})}_{\mu\nu} := F_{\mu\nu} \wedge \mathsf{F}^{(\mathrm{S})}_{\mu\nu} := \sum_{a=1}^{8} F^{(a)}_{\mu\nu} \wedge \mathsf{F}^{(D^-)}_{\mu\nu} := \frac{\rho_{D^-}}{\langle \rho_{D^-} \rangle_\Gamma(1)}\,G_{\mu\nu} \wedge \mathsf{F}_\mu := \mathsf{F}_{\mu\nu} u^\nu
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.2.3}, \text{D.BO.4.1}

D.BO.7.3 [\Pi_{\mathrm{EM}},m_a,m_b,m_{|\mathbb{C}|}]
Type: \Pi_{\mathrm{EM}}(\cdot \mid \Sigma) : \mathrm{End}(\mathcal{K}_A) \to \mathbb{C} \wedge m_a, m_b, m_{|\mathbb{C}|} \in \mathbb{R} \wedge \Sigma \in \mathcal{P}(\mathcal{Q}) \wedge |\Sigma_{\rightarrow}\rangle, |\Sigma_{\leftarrow}\rangle \in \mathcal{K}_A
Sema:
|\Sigma_{\rightarrow}\rangle := \sum_{v \in \partial\Sigma} \sigma_{\rightarrow}(v)\,|v\rangle \wedge |\Sigma_{\leftarrow}\rangle := \sum_{v \in \partial\Sigma} \sigma_{\leftarrow}(v)\,|v\rangle \wedge \Pi_{\mathrm{EM}}(\mathbf{F}_{\mathrm{full}} \mid \Sigma) := \langle \Sigma_{\rightarrow} | P^{(\mathrm{EM})} \mathbf{F}_{\mathrm{full}} | \Sigma_{\leftarrow} \rangle\,\mathfrak{h}^{-2} \wedge m_a := \operatorname{Re} \Pi_{\mathrm{EM}}(\mathbf{F}_{\mathrm{full}} \mid \Sigma) \wedge m_b := \operatorname{Im} \Pi_{\mathrm{EM}}(\mathbf{F}_{\mathrm{full}} \mid \Sigma) \wedge m_{|\mathbb{C}|} := \frac{|m_a + i m_b|}{\|\mathbf{A}\|}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.QB.0.2}, \text{D.QB.1.1}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.6.1}, \text{D.BO.7.1}

D.BO.7.4 [\mathsf{D}_{t\phi},\omega_{\mathrm{drag}},I_\phi,\Phi_{\mathrm{N}},v^r,v^\theta]
Type: \mathsf{D}_{t\phi}, I_\phi, \Phi_{\mathrm{N}}, \omega_{\mathrm{drag}}, v^r, v^\theta \in \mathbb{R} \wedge \mathsf{D}_{t\phi} > 0 \wedge g_{\phi\phi}, g_{rr}, g_{\theta\theta} > 0 \wedge m_{|\mathbb{C}|} > 0 \wedge \|\mathbf{A}\| > 0
Sema:
\mathsf{D}_{t\phi} := g_{t\phi}^2 - g_{tt} g_{\phi\phi} \wedge \omega_{\mathrm{drag}} := -\frac{g_{t\phi}}{g_{\phi\phi}} \wedge I_\phi := m_{|\mathbb{C}|} g_{\phi\phi} \wedge \Phi_{\mathrm{N}} := -\tfrac{1}{2}(1 + g_{tt}) \wedge v^r := \frac{p^r}{m_{|\mathbb{C}|}} \sqrt{g_{rr}} \wedge v^\theta := \frac{p^\theta}{m_{|\mathbb{C}|}} \sqrt{g_{\theta\theta}}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.QB.0.5}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.7.1}, \text{D.BO.7.3}

D.BO.7.5 [\rho_{\mathrm{vac}},p_{\mathrm{vac}},w_{\mathrm{vac}},x_{D^+},x_{D^-},\rho_{D^+}]
Type: \rho_{D^+}, \rho_{D^-}, \rho_{\mathrm{vac}}, p_{\mathrm{vac}}, w_{\mathrm{vac}} \in \mathbb{R} \wedge x_{D^+}, x_{D^-} \in [0, 1] \wedge \rho_{D^+} > 0 \wedge \rho_{D^-} \ge 0
Sema:
\rho_{D^+} := \frac{\varTheta}{\kappa^2} \wedge \rho_{D^-} := \langle \rho_{D^-} \rangle_\Gamma \mathfrak{h}^{-4} \wedge \rho_{\mathrm{vac}} := \rho_{D^+} + \rho_{D^-} \wedge p_{\mathrm{vac}} := p_{D^+} + p_{D^-} \wedge x_{D^+} := \frac{\rho_{D^+}}{\rho_{\mathrm{vac}}} \wedge x_{D^-} := \frac{\rho_{D^-}}{\rho_{\mathrm{vac}}} \wedge w_{\mathrm{vac}} := \frac{p_{\mathrm{vac}}}{\rho_{\mathrm{vac}}}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.1}, \text{D.QB.1.6}, \text{D.BO.0.1}, \text{D.BO.4.1}

T.BO.7.1 [m_a,m_b,m_{|\mathbb{C}|},\Pi_{\mathrm{EM}}]
Stmt: \Bigl( [\Pi_{\mathrm{EM}}(\mathbf{F}_{\mathrm{full}} \mid \Sigma)] = [G_{\mu\nu}] = +1 \wedge [a^\mu] = +\tfrac{1}{2} \implies [m_{|\mathbb{C}|}] = +\tfrac{1}{2} = [E] \Bigr) \wedge \Bigl( \mathfrak{T}(\Pi_{24}) = 26 - 1 - 1 = 24 = 6 \cdot 4 \wedge \Pi_{24} P^{(D^+)} = \Pi_{24} P^{(D^-)} = 0 \wedge \mathbf{A}^2 = \|\mathbf{A}\|^2 \Pi_{24} \wedge \mathbf{A}(P^{(D^+)}) = \mathbf{A}(P^{(D^-)}) = 0 \Bigr) \wedge \Bigl( m_{|\mathbb{C}|} \ge 0 \wedge \bigl( m_{|\mathbb{C}|} = 0 \iff m_a = m_b = 0 \bigr) \wedge \bigl( \bigl( u^\mu a_\mu = 0 \wedge \|\mathbf{A}\| = 0 \bigr) \iff a^\mu = 0 \bigr) \Bigr) \wedge \Bigl( \bigl[ P^{(\mathrm{EM})}, \mathbf{F} \bigr] = 0 \Bigr) \wedge \Bigl( \Bigl( \bigl[ P^{(\mathrm{EM})}, \mathbf{F}_{\mathrm{full}} \bigr] = \mathbf{V}^{(\mathrm{EM})\dagger} - \mathbf{V}^{(\mathrm{EM})} \Bigr) \wedge \Bigl( \mathbf{V}^{(\mathrm{EM})} \neq 0 \implies \bigl[ P^{(\mathrm{EM})}, \mathbf{F}_{\mathrm{full}} \bigr] \neq 0 \Bigr) \wedge \Bigl( \mathbf{V}^{(\mathrm{EM})} = 0 \implies \bigl[ P^{(\mathrm{EM})}, \mathbf{F}_{\mathrm{full}} \bigr] = 0 \Bigr) \wedge \Bigl( \forall v \in \partial\Sigma : \sigma_{\rightarrow}(v) = \sigma_{\leftarrow}(v) \wedge \mathbf{V}^{(\mathrm{EM})} = 0 \implies m_b = 0 \Bigr) \wedge \Bigl( \mathbf{V}^{(\mathrm{EM})} \neq 0 \implies \bigl( m_b = \operatorname{Im}\Pi_{\mathrm{EM}} \wedge \bigl( m_b \neq 0 \iff \operatorname{Im}\,\mathrm{pole}\bigl( \langle \psi_1 | P^{(\mathrm{EM})} \bigl( (1 + i\varepsilon)I - \mathbf{F}_M^{(n)} \bigr)^{-1} P^{(\mathrm{EM})} | \psi_0 \rangle \bigr) \neq 0 \bigr) \bigr) \Bigr) \Bigr) \wedge \Bigl( u^\mu \mathsf{F}_\mu = 0 \wedge u^\mu a_\mu = 0 \Bigr) \wedge \Bigl( \mathsf{F}_{\mu\nu} = G_{\mu\nu} \iff F_{\mu\nu} = 0 \wedge \sum_{a=1}^{8} F^{(a)}_{\mu\nu} = 0 \wedge \rho_{D^-} = 0 \Bigr)
Proof:
\[\begin{aligned}
[\mathfrak{h}] = -\tfrac{1}{2} \wedge [L] = -\tfrac{1}{2} \wedge c = \hbar = k_B = 1 &\implies [a^\mu] = [L] - 2[L] = +\tfrac{1}{2} && [\text{D.QB.1.1}, \text{T.BO.0.11}] \\
[\mathbf{F}_{\mathrm{full}}] = 0 \wedge [\mathfrak{h}] = -\tfrac{1}{2} &\implies [\Pi_{\mathrm{EM}}(\mathbf{F}_{\mathrm{full}} \mid \Sigma)] = 0 - 2[\mathfrak{h}] = +1 = [G_{\mu\nu}] && [\text{D.BO.6.1}, \text{D.BO.7.3}, \text{T.BO.6.3}, \text{D.BO.0.1}] \\
\mathfrak{T}(\mathbb{I}_{26}) = 26 \wedge \mathfrak{T}(P^{(D^+)}) = \mathfrak{T}(P^{(D^-)}) = 1 &\implies \mathfrak{T}(\Pi_{24}) = 26 - 1 - 1 = 24 = 6 \cdot 4 && [\text{D.BO.7.1}, \text{T.BO.6.1}] \\
\{\Gamma_\mu, \Gamma_\nu\} = 2 g_{\mu\nu} \Pi_{24} &\implies \mathbf{A}^2 = \tfrac{1}{2} a^\mu a^\nu \{\Gamma_\mu, \Gamma_\nu\} = (g_{\mu\nu} a^\mu a^\nu) \Pi_{24} = \|\mathbf{A}\|^2 \Pi_{24} && [\text{D.BO.7.1}] \\
\Gamma_\mu \Pi_{24} = \Gamma_\mu \wedge \Pi_{24} P^{(D^+)} = \Pi_{24} P^{(D^-)} = 0 &\implies \mathbf{A}(P^{(D^+)}) = \mathbf{A}(P^{(D^-)}) = 0 && [\text{D.BO.7.1}] \\
[m_{|\mathbb{C}|}] = [\Pi_{\mathrm{EM}}] - [a^\mu] = 1 - \tfrac{1}{2} &= +\tfrac{1}{2} = [E] && [\text{D.BO.7.3}, \text{T.BO.0.11}] \\
u^\mu u_\mu = -1 \wedge u^\mu a_\mu = 0 \wedge g_{\mu\nu} a^\mu a^\nu = 0 &\implies a \in u^\perp \wedge g\big|_{u^\perp} > 0 \implies a^\mu = 0 \wedge \|\mathbf{A}\| > 0 && [\text{D.BO.7.1}, \text{M.BO.0.1}] \\
|z| \ge 0 \wedge (|z| = 0 \iff z = 0) \wedge \|\mathbf{A}\| > 0 &\implies m_{|\mathbb{C}|} \ge 0 \wedge \bigl( m_{|\mathbb{C}|} = 0 \iff m_a = m_b = 0 \bigr) && [\text{D.BO.7.3}, \text{M.QB.2.2}] \\
\mathbf{F} = \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge \operatorname{im}(P^{(\mathrm{EM})}) = \mathcal{K}^{(\mathrm{EM})} &\implies \bigl[ P^{(\mathrm{EM})}, \mathbf{F} \bigr] = 0 && [\text{D.QB.1.5}] \\
P^{(\mathrm{EM})}\mathbf{V}^{(\mathrm{EM})} = 0 \wedge P^{(\mathrm{EM})}\mathbf{V}^{(\mathrm{EM})\dagger} = \mathbf{V}^{(\mathrm{EM})\dagger} \wedge P^{(\mathrm{EM})}\mathbf{V}_{\mathrm{S}} = P^{(\mathrm{EM})}\mathbf{V}_{D^-} = 0 &\implies \bigl[ P^{(\mathrm{EM})}, \mathbf{V} + \mathbf{V}^\dagger \bigr] = \mathbf{V}^{(\mathrm{EM})\dagger} - \mathbf{V}^{(\mathrm{EM})} && [\text{D.BO.6.1}] \\
\bigl[ P^{(\mathrm{EM})}, \mathbf{F} \bigr] = 0 \wedge \mathbf{F}_{\mathrm{full}} = \mathbf{F} + \mathbf{V} + \mathbf{V}^\dagger + O\bigl(\|\mathbf{V}\|^2\bigr) &\implies \bigl[ P^{(\mathrm{EM})}, \mathbf{F}_{\mathrm{full}} \bigr] = \mathbf{V}^{(\mathrm{EM})\dagger} - \mathbf{V}^{(\mathrm{EM})} + O\bigl(\|\mathbf{V}\|^2\bigr) \neq 0 && [\text{D.QB.1.5}, \text{D.BO.6.1}] \\
\mathbf{V}^{(\mathrm{EM})} = 0 \wedge \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}_{\mathrm{full}} \wedge \sigma_{\rightarrow} = \sigma_{\leftarrow} &\implies \overline{\Pi_{\mathrm{EM}}} = \langle \Sigma | \mathbf{F}_{\mathrm{full}} P^{(\mathrm{EM})} | \Sigma \rangle = \langle \Sigma | P^{(\mathrm{EM})} \mathbf{F}_{\mathrm{full}} | \Sigma \rangle = \Pi_{\mathrm{EM}} \implies m_b = 0 && [\text{D.BO.7.3}, \text{T.BO.6.1}, \text{M.QB.2.2}] \\
\mathbf{V}^{(\mathrm{EM})} \neq 0 &\implies \bigl( m_b = \operatorname{Im}\Pi_{\mathrm{EM}} \wedge \bigl( m_b \neq 0 \iff \operatorname{Im}\,\mathrm{pole}\bigl( \langle \psi_1 | P^{(\mathrm{EM})} \bigl( (1 + i\varepsilon)I - \mathbf{F}_M^{(n)} \bigr)^{-1} P^{(\mathrm{EM})} | \psi_0 \rangle \bigr) \neq 0 \bigr) \bigr) && [\text{D.BO.7.3}, \text{D.QB.1.6}] \\
u^\mu u_\mu = -1 \wedge a^\mu = u^\nu \nabla_\nu u^\mu \wedge \mathsf{F}_\mu = \mathsf{F}_{\mu\nu} u^\nu &\implies u^\mu a_\mu = 0 \wedge u^\mu \mathsf{F}_\mu = 0 && [\text{D.BO.7.1}, \text{D.BO.7.2}, \text{M.BO.0.1}] \\
\mathsf{F}_{\mu\nu} = \Bigl( 1 + \frac{\rho_{D^-}}{\langle \rho_{D^-} \rangle_\Gamma(1)} \Bigr) G_{\mu\nu} + F_{\mu\nu} + \sum_{a=1}^{8} F^{(a)}_{\mu\nu} &\implies \Bigl( \mathsf{F}_{\mu\nu} = G_{\mu\nu} \iff F_{\mu\nu} = 0 \wedge \sum_{a=1}^{8} F^{(a)}_{\mu\nu} = 0 \wedge \rho_{D^-} = 0 \Bigr) && [\text{D.BO.7.2}, \text{T.BO.4.2}] \quad \blacksquare
\end{aligned}\]

T.BO.7.2 [m_{|\mathbb{C}|},E,\omega_{\mathrm{drag}},I_\phi,\Phi_{\mathrm{N}}]
Stmt: \Bigl( p_\mu = (-E, p_r, p_\theta, L_z) \wedge \mathsf{D}_{t\phi} := g_{t\phi}^2 - g_{tt} g_{\phi\phi} \wedge g^{\mu\nu} p_\mu p_\nu = -m_{|\mathbb{C}|}^2 \implies E = -\frac{g_{t\phi}}{g_{\phi\phi}} L_z + \sqrt{\frac{\mathsf{D}_{t\phi}}{g_{\phi\phi}} \Bigl( m_{|\mathbb{C}|}^2 + \frac{L_z^2}{g_{\phi\phi}} + g_{rr} (p^r)^2 + g_{\theta\theta} (p^\theta)^2 \Bigr)} \Bigr) \wedge \Bigl( \varepsilon_\star := \max\bigl(|g_{tt} + 1|, |g_{t\phi}|, |p^r|, |p^\theta|, |L_z|\bigr) \implies E = m_{|\mathbb{C}|} + \Bigl[ \tfrac{1}{2} m_{|\mathbb{C}|} \bigl((v^r)^2 + (v^\theta)^2\bigr) + m_{|\mathbb{C}|} \Phi_{\mathrm{N}} - \tfrac{1}{2} m_{|\mathbb{C}|} \Phi_{\mathrm{N}}^2 \Bigr] + \Bigl[ \frac{L_z^2}{2 I_\phi} + \omega_{\mathrm{drag}} L_z + \tfrac{1}{2} I_\phi \omega_{\mathrm{drag}}^2 \Bigr] + O(\varepsilon_\star^3) \Bigr)
Proof:
\[\begin{aligned}
g^{tt} = -\frac{g_{\phi\phi}}{\mathsf{D}_{t\phi}} \wedge g^{t\phi} = \frac{g_{t\phi}}{\mathsf{D}_{t\phi}} \wedge g^{\phi\phi} = -\frac{g_{tt}}{\mathsf{D}_{t\phi}} \wedge g^{rr} = \frac{1}{g_{rr}} \wedge g^{\theta\theta} = \frac{1}{g_{\theta\theta}} &\implies g^{\mu\nu} p_\mu p_\nu = -\frac{g_{\phi\phi}}{\mathsf{D}_{t\phi}} E^2 - \frac{2 g_{t\phi}}{\mathsf{D}_{t\phi}} E L_z - \frac{g_{tt}}{\mathsf{D}_{t\phi}} L_z^2 + \frac{(p_r)^2}{g_{rr}} + \frac{(p_\theta)^2}{g_{\theta\theta}} && [\text{D.BO.7.4}, \text{M.BO.0.1}] \\
g^{\mu\nu} p_\mu p_\nu = -m_{|\mathbb{C}|}^2 \wedge p^r = \frac{p_r}{g_{rr}} \wedge p^\theta = \frac{p_\theta}{g_{\theta\theta}} &\iff E^2 + \frac{2 g_{t\phi}}{g_{\phi\phi}} E L_z + \frac{g_{tt}}{g_{\phi\phi}} L_z^2 - \frac{\mathsf{D}_{t\phi}}{g_{\phi\phi}} \Bigl( m_{|\mathbb{C}|}^2 + g_{rr} (p^r)^2 + g_{\theta\theta} (p^\theta)^2 \Bigr) = 0 && [\text{D.BO.7.4}] \\
b^2 - 4ac = \frac{4\mathsf{D}_{t\phi}}{g_{\phi\phi}^2} \Bigl( L_z^2 + g_{\phi\phi} \bigl( m_{|\mathbb{C}|}^2 + g_{rr} (p^r)^2 + g_{\theta\theta} (p^\theta)^2 \bigr) \Bigr) > 0 \wedge a = 1 > 0 &\implies E = -\frac{g_{t\phi}}{g_{\phi\phi}} L_z + \sqrt{\frac{\mathsf{D}_{t\phi}}{g_{\phi\phi}} \Bigl( m_{|\mathbb{C}|}^2 + \frac{L_z^2}{g_{\phi\phi}} + g_{rr} (p^r)^2 + g_{\theta\theta} (p^\theta)^2 \Bigr)} && [\text{D.BO.7.4}, \text{M.QB.2.2}] \\
\frac{\mathsf{D}_{t\phi}}{g_{\phi\phi}} = 1 + 2\Phi_{\mathrm{N}} + g_{\phi\phi} \omega_{\mathrm{drag}}^2 + O(\varepsilon_\star^3) &\implies \sqrt{\frac{\mathsf{D}_{t\phi}}{g_{\phi\phi}} \bigl( m_{|\mathbb{C}|}^2 + g_{rr} (p^r)^2 + g_{\theta\theta} (p^\theta)^2 + \tfrac{L_z^2}{g_{\phi\phi}} \bigr)} = m_{|\mathbb{C}|} + m_{|\mathbb{C}|} \Phi_{\mathrm{N}} - \tfrac{1}{2} m_{|\mathbb{C}|} \Phi_{\mathrm{N}}^2 + \tfrac{1}{2} I_\phi \omega_{\mathrm{drag}}^2 + \frac{g_{rr} (p^r)^2 + g_{\theta\theta} (p^\theta)^2}{2 m_{|\mathbb{C}|}} + \frac{L_z^2}{2 m_{|\mathbb{C}|} g_{\phi\phi}} + O(\varepsilon_\star^3) && [\text{D.BO.7.4}, \text{M.QB.2.2}] \\
\frac{g_{rr} (p^r)^2}{2 m_{|\mathbb{C}|}} = \tfrac{1}{2} m_{|\mathbb{C}|} (v^r)^2 \wedge \frac{g_{\theta\theta} (p^\theta)^2}{2 m_{|\mathbb{C}|}} = \tfrac{1}{2} m_{|\mathbb{C}|} (v^\theta)^2 \wedge \frac{L_z^2}{2 m_{|\mathbb{C}|} g_{\phi\phi}} = \frac{L_z^2}{2 I_\phi} \wedge \tfrac{1}{2} m_{|\mathbb{C}|} g_{\phi\phi} \omega_{\mathrm{drag}}^2 = \tfrac{1}{2} I_\phi \omega_{\mathrm{drag}}^2 \wedge -\frac{g_{t\phi}}{g_{\phi\phi}} L_z = \omega_{\mathrm{drag}} L_z &\implies E = m_{|\mathbb{C}|} + \Bigl[ \tfrac{1}{2} m_{|\mathbb{C}|} \bigl((v^r)^2 + (v^\theta)^2\bigr) + m_{|\mathbb{C}|} \Phi_{\mathrm{N}} - \tfrac{1}{2} m_{|\mathbb{C}|} \Phi_{\mathrm{N}}^2 \Bigr] + \Bigl[ \frac{L_z^2}{2 I_\phi} + \omega_{\mathrm{drag}} L_z + \tfrac{1}{2} I_\phi \omega_{\mathrm{drag}}^2 \Bigr] + O(\varepsilon_\star^3) && [\text{D.BO.7.4}] \quad \blacksquare
\end{aligned}\]

T.BO.7.3 [w_{\mathrm{vac}},x_{D^+},x_{D^-},\rho_{\mathrm{vac}}]
Stmt: \Bigl( [\rho_{\mathrm{vac}}] = [\varTheta] - [\kappa^2] = +2 = [\langle \rho_{D^-} \rangle_\Gamma \mathfrak{h}^{-4}] \Bigr) \wedge \Bigl( x_{D^+} + x_{D^-} = 1 \wedge p_{\mathrm{vac}} = -\rho_{D^+} \wedge w_{\mathrm{vac}} = -x_{D^+} = -1 + x_{D^-} \wedge w_{\mathrm{vac}} \in [-1, 0) \Bigr) \wedge \Bigl( \rho_{D^-} = 0 \iff x_{D^-} = 0 \iff w_{\mathrm{vac}} = w_{D^+} = -1 \Bigr) \wedge \Bigl( w_{\mathrm{vac}} = -\tfrac{1}{2} \iff x_{D^-} = \tfrac{1}{2} \iff \rho_{D^-} = \rho_{D^+} \iff \rho_{\mathrm{vac}} = 2\rho_{D^+} \Bigr) \wedge \Bigl( \lim_{\rho_{D^+} \to 0^+} w_{\mathrm{vac}} = w_{D^-} = 0 \wedge \lim_{\rho_{D^-} \to 0^+} w_{\mathrm{vac}} = w_{D^+} = -1 \Bigr)
Proof:
\[\begin{aligned}
p_{D^+} = -\rho_{D^+} \wedge p_{D^-} = 0 &\implies p_{\mathrm{vac}} = -\rho_{D^+} \implies w_{\mathrm{vac}} = \frac{p_{\mathrm{vac}}}{\rho_{\mathrm{vac}}} = -\frac{\rho_{D^+}}{\rho_{\mathrm{vac}}} = -x_{D^+} && [\text{T.BO.0.9}, \text{T.BO.4.2}, \text{D.BO.7.5}] \\
x_{D^+} + x_{D^-} = \frac{\rho_{D^+} + \rho_{D^-}}{\rho_{\mathrm{vac}}} = 1 \wedge \rho_{D^+} > 0 \wedge \rho_{D^-} \ge 0 &\implies x_{D^-} \in [0, 1) \implies w_{\mathrm{vac}} = -1 + x_{D^-} \in [-1, 0) && [\text{D.BO.7.5}] \\
\rho_{D^-} = 0 \iff \neg\exists\, v \in \mathcal{Q} : n_{E_{\mathcal{R}}}(v) \ge 4 &\implies x_{D^-} = 0 \iff w_{\mathrm{vac}} = -x_{D^+} = -1 = w_{D^+} && [\text{T.BO.4.2}, \text{D.BO.7.5}] \\
w_{\mathrm{vac}} = -\tfrac{1}{2} \iff x_{D^+} = \tfrac{1}{2} \iff \rho_{D^+} = \rho_{D^-} &\iff \rho_{\mathrm{vac}} = 2\rho_{D^+} && [\text{D.BO.7.5}] \\
\rho_{D^+} \to 0^+ \implies x_{D^-} \to 1 &\implies w_{\mathrm{vac}} = -1 + x_{D^-} \to 0 = w_{D^-} && [\text{T.BO.4.2}, \text{D.BO.7.5}] \\
[\varTheta] = +1 \wedge [\kappa^2] = -1 \wedge [\mathfrak{h}] = -\tfrac{1}{2} \wedge [\langle \rho_{D^-} \rangle_\Gamma] = 0 &\implies [\rho_{\mathrm{vac}}] = +2 = [\mathfrak{h}^{-4}] = [T_{\mu\nu}] && [\text{T.BO.0.11}, \text{D.BO.7.5}] \quad \blacksquare
\end{aligned}\]

D.BO.8.1 [\mathrm{Prop}_\infty,\mathfrak{D}_{\mathrm{yn}},\varrho_A,\mathrm{rg}_A,\mu_{(A)}]
Type: \mathrm{Prop}_\infty : \mathfrak{I}_{\mathbf{F}} \to \{\mathrm{true}, \mathrm{false}\} \wedge \mathfrak{D}_{\mathrm{yn}} \subseteq \mathfrak{I}_{\mathbf{F}} \wedge \varrho_A \in \tau \wedge \mathrm{rg}_A, \mu_{(A)} \in \mathbb{R}_{\ge 0} \wedge F^{(A)}_{\mu\nu} \in \mathcal{T}^0_2(M)\ (A \in \mathfrak{I}_{\mathbf{F}})
Sema:
\mu_{(A)}^2 := \operatorname{pole}\bigl(Z_n^{(A)}\bigr) \wedge Z_n^{(A)} := \langle \psi_1 | P^{(A)} \bigl((1 + i\varepsilon)I - \mathbf{F}_M^{(n)}\bigr)^{-1} P^{(A)} | \psi_0 \rangle \wedge \mu_{(\mathrm{EM})} := M_A \wedge \varrho_A := \dim_{\mathbb{R}} \mathcal{K}^{(A)} \wedge \mathfrak{D}_{\mathrm{yn}} := \bigl\{ A \in \mathfrak{I}_{\mathbf{F}} : F^{(A)}_{\mu\nu} \not\equiv 0 \bigr\} \wedge \mathrm{rg}_A := \frac{1}{\mu_{(A)}} \wedge \mathrm{Prop}_\infty(A) :\iff \bigl( \mu_{(A)}^2 = 0 \wedge \varrho_A = 1 \wedge A \in \mathfrak{D}_{\mathrm{yn}} \bigr)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}

T.BO.8.1 [\mathfrak{D}_{\mathrm{yn}},\varrho_A]
Stmt: \Bigl( \mathfrak{D}_{\mathrm{yn}} = \{ \mathrm{EM}, \mathrm{S} \} \Bigr) \wedge \Bigl( \bigl( \varrho_{J^+}, \varrho_{J^-}, \varrho_G, \varrho_W, \varrho_H, \varrho_{D^+}, \varrho_{\mathrm{EM}}, \varrho_{\mathrm{S}}, \varrho_{D^-} \bigr) = (3, 3, 5, 3, 1, 1, 1, 8, 1) \Bigr) \wedge \Bigl( \sum_{A \in \mathfrak{I}_{\mathbf{F}}} \varrho_A = 3 + 3 + 5 + 3 + 1 + 1 + 1 + 8 + 1 = 26 = \dim_{\mathbb{R}} \mathcal{K}_A \Bigr)
Proof:
\[\begin{aligned}
\mathsf{F}_{\mu\nu} = \mathsf{F}^{(\mathrm{g})}_{\mu\nu} + \mathsf{F}^{(\mathrm{EM})}_{\mu\nu} + \mathsf{F}^{(\mathrm{S})}_{\mu\nu} + \mathsf{F}^{(D^-)}_{\mu\nu} &\implies \bigl( F^{(A)}_{\mu\nu} \not\equiv 0 \iff A \in \{ \mathrm{EM}, \mathrm{S} \} \bigr) && [\text{D.BO.7.2}, \text{T.BO.0.8}] \\
F_{D^+} = \varTheta_\star\,\mathbb{I} \wedge T^{\to(D^+)}_{\mu\nu} = 0 &\implies D^+ \notin \mathfrak{D}_{\mathrm{yn}} && [\text{D.QB.1.5}, \text{T.BO.0.9}] \\
\forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \wedge \mathsf{F}^{(D^-)}_{\mu\nu} = \frac{\rho_{D^-}}{\langle \rho_{D^-} \rangle_\Gamma(1)} G_{\mu\nu} &\implies T^{\to(D^-)}_{\mu\nu} = 0 \implies D^- \notin \mathfrak{D}_{\mathrm{yn}} && [\text{T.BO.4.2}, \text{D.BO.7.2}] \\
F_G \oplus F_H \oplus F_{D^+} = \mathbf{F}_{(+,\mathcal{R})} \wedge F_{W^+} \oplus F_{W^-} \oplus F_Z = \mathbf{F}_{(-,\mathcal{R})} &\implies \mathfrak{D}_{\mathrm{yn}} = \{ \mathrm{EM}, \mathrm{S} \} && [\text{D.QB.1.5}, \text{T.QB.1.5}] \\
\bigl( \dim_{\mathbb{R}} F_{J^+}, \dim_{\mathbb{R}} F_{J^-}, \dim_{\mathbb{R}} F_G, \dim_{\mathbb{R}} F_W, \dim_{\mathbb{R}} F_H, \dim_{\mathbb{R}} F_{D^+} \bigr) = (3, 3, 5, 3, 1, 1) &\implies \bigl( \varrho_{J^+}, \varrho_{J^-}, \varrho_G, \varrho_W, \varrho_H, \varrho_{D^+} \bigr) = (3, 3, 5, 3, 1, 1) && [\text{T.QB.1.4}] \\
Y_{\mathrm{A}} = \mathcal{P}^{(\mathrm{EM})} \wedge \operatorname{rk}(Y_{\mathrm{A}}) = \mathfrak{T}(Y_{\mathrm{A}}) = 1 &\implies \varrho_{\mathrm{EM}} = \operatorname{rk}(\mathcal{P}^{(\mathrm{EM})}) = 1 && [\text{D.BO.2.1}, \text{T.BO.2.1}] \\
\iota_3(\mathfrak{su}(3)) = \mathcal{K}^{(\mathrm{S})} \wedge 16 + 1 + 8 + 1 = 26 &\implies \varrho_{\mathrm{S}} = 8 \wedge \varrho_{D^-} = 26 - 16 - 1 - 8 = 1 && [\text{D.QB.1.5}, \text{T.BO.6.1}] \\
3 + 3 + 5 + 3 + 1 + 1 + 1 + 8 + 1 = 26 &\implies \sum_{A \in \mathfrak{I}_{\mathbf{F}}} \varrho_A = \dim_{\mathbb{R}} \mathcal{K}_A && [\text{T.QB.1.4}, \text{T.BO.6.1}] \quad \blacksquare
\end{aligned}\]

T.BO.8.2 [\mathrm{Prop}_\infty,\mathrm{rg}_A]
Stmt: \Bigl( \bigl\{ A \in \mathfrak{I}_{\mathbf{F}} : \mathrm{Prop}_\infty(A) \bigr\} = \{ \mathrm{EM} \} \Bigr) \wedge \Bigl( \mathrm{rg}_{\mathrm{EM}} = +\infty \wedge \varrho_{\mathrm{EM}} = 1 \Bigr) \wedge \Bigl( \mu_{(\mathrm{W})}^2 > 0 \wedge \mu_{(\mathrm{H})}^2 > 0 \wedge \mu_{(\mathrm{S})} = M_g = 0 \wedge \varrho_{\mathrm{S}} = 8 \Bigr) \wedge \Bigl( \varrho_{J^+} = \varrho_{J^-} = 3 \wedge \varrho_G = 5 \wedge D^+, D^- \notin \mathfrak{D}_{\mathrm{yn}} \Bigr)
Proof:
\[\begin{aligned}
\mu_{(\mathrm{EM})} = M_A \wedge M_A^2 = 0 \wedge \varrho_{\mathrm{EM}} = 1 \wedge \mathrm{EM} \in \mathfrak{D}_{\mathrm{yn}} &\implies \mathrm{Prop}_\infty(\mathrm{EM}) && [\text{D.BO.8.1}, \text{T.BO.3.3}, \text{T.BO.8.1}] \\
\varrho_{\mathrm{S}} = 8 \neq 1 &\implies \neg\mathrm{Prop}_\infty(\mathrm{S}) && [\text{T.BO.8.1}] \\
M_W^2 > 0 \wedge M_Z^2 > 0 &\implies \mu_{(\mathrm{W})}^2 > 0 \implies \neg\mathrm{Prop}_\infty(\mathrm{W}) && [\text{T.BO.3.3}] \\
m_H^2 > 0 &\implies \neg\mathrm{Prop}_\infty(\mathrm{H}) && [\text{T.BO.3.4}] \\
\bigl( \varrho_{J^+}, \varrho_{J^-}, \varrho_G \bigr) = (3, 3, 5) \wedge 3 \neq 1 \wedge 5 \neq 1 &\implies \neg\mathrm{Prop}_\infty(A)\ \bigl( A \in \{ J^+, J^-, G \} \bigr) && [\text{T.BO.8.1}] \\
D^+, D^- \notin \mathfrak{D}_{\mathrm{yn}} &\implies \neg\mathrm{Prop}_\infty(D^+) \wedge \neg\mathrm{Prop}_\infty(D^-) && [\text{T.BO.8.1}] \\
\bigl\{ \mathrm{EM}, \mathrm{S}, \mathrm{W}, \mathrm{H}, J^+, J^-, G, D^+, D^- \bigr\} = \mathfrak{I}_{\mathbf{F}} &\implies \bigl\{ A : \mathrm{Prop}_\infty(A) \bigr\} = \{ \mathrm{EM} \} && [\text{D.BO.8.1}] \quad \blacksquare
\end{aligned}\]

T.BO.8.3 [N_{\mathrm{pol}},\mathrm{rg}_{\mathrm{EM}}]
Stmt: \Bigl( \forall A \in \mathfrak{I}_{\mathbf{F}}, \forall k^\mu : k^\mu \neq 0 \wedge k^\mu k_\mu = \mu_{(A)}^2 \implies N_{\mathrm{pol}}(A) := \dim\bigl( k^\perp / \operatorname{span}\{k\} \bigr) = 4 - 1 - \mathbf{1}_{\mu_{(A)} = 0} \Bigr) \wedge \Bigl( N_{\mathrm{pol}}(\mathrm{EM}) = N_{\mathrm{pol}}(\mathrm{S}) = 2 \wedge N_{\mathrm{pol}}(\mathrm{W}) = N_{\mathrm{pol}}(\mathrm{H}) = 3 \Bigr) \wedge \Bigl( N_{\mathrm{pol}}(\mathrm{EM})\,\varrho_{\mathrm{EM}} = 2 \Bigr) \wedge \Bigl( \mathrm{rg}_{\mathrm{EM}} = +\infty \Bigr)
Proof:
\[\begin{aligned}
k^\mu k_\mu = 0 \wedge k^\mu = (1, 0, 0, 1) &\implies \dim k^\perp = 3 \wedge \dim\bigl( k^\perp / \operatorname{span}\{k\} \bigr) = 3 - 1 = 2 && [\text{T.BO.3.4}] \\
k^\mu k_\mu = m^2 > 0 \wedge k^\mu = (m, 0, 0, 0) &\implies \dim k^\perp = 3 \wedge k \notin k^\perp \implies \dim\bigl( k^\perp / \operatorname{span}\{k\} \bigr) = 3 && [\text{T.BO.3.4}] \\
\mu_{(\mathrm{EM})}^2 = 0 \wedge \mu_{(\mathrm{S})}^2 = 0 \wedge \mu_{(\mathrm{W})}^2 > 0 \wedge \mu_{(\mathrm{H})}^2 > 0 &\implies N_{\mathrm{pol}}(\mathrm{EM}) = N_{\mathrm{pol}}(\mathrm{S}) = 2 \wedge N_{\mathrm{pol}}(\mathrm{W}) = N_{\mathrm{pol}}(\mathrm{H}) = 3 && [\text{T.BO.8.2}] \\
\varrho_{\mathrm{EM}} = 1 \wedge N_{\mathrm{pol}}(\mathrm{EM}) = 2 &\implies N_{\mathrm{pol}}(\mathrm{EM})\,\varrho_{\mathrm{EM}} = 2 && [\text{T.BO.8.1}] \\
\mu_{(\mathrm{EM})} = 0 \wedge \mathrm{rg}_{\mathrm{EM}} = \frac{1}{\mu_{(\mathrm{EM})}} &\implies \mathrm{rg}_{\mathrm{EM}} = +\infty && [\text{D.BO.8.1}] \quad \blacksquare
\end{aligned}\]

M.BO.9.1 [\mathrm{IH}]
Stmt: \forall \Gamma, \forall u \in \mathbb{C} : \Bigl( \zeta_\Gamma(u)^{-1} = (1 - u^2)^{r_\Gamma - 1} \det\bigl( \mathbb{I} - \mathsf{A}u + \mathsf{Q}u^2 \bigr) \Bigr) \wedge r_\Gamma := |E_\Gamma| - |V_\Gamma| + 1 \wedge \mathsf{Q} := \mathsf{D} - \mathbb{I} \wedge \zeta_\Gamma(u) := \exp\Bigl( \sum_{n \ge 1} N_n \frac{u^n}{n} \Bigr)
Proof: \[\begin{aligned} \zeta_\Gamma(u) = \prod_{[P]} \bigl( 1 - u^{\nu(P)} \bigr)^{-1} \wedge \log \zeta_\Gamma(u) = \sum_{n \ge 1} N_n \frac{u^n}{n} &\implies u\,\partial_u \log \zeta_\Gamma(u) = \sum_{n \ge 1} N_n u^n && [\text{M.BO.9.1}] \\ \sum_{n \ge 1} \operatorname{tr}\bigl( \mathsf{A}^n \bigr) u^n = \operatorname{tr}\bigl( (\mathbb{I} - \mathsf{A}u)^{-1} \mathsf{A}u \bigr) \wedge \mathsf{A} = \sum_{k} \lambda_k |\lambda_k\rangle\langle \lambda_k| &\implies \zeta_\Gamma(u)^{-1} = \prod_{k} \bigl( 1 - \lambda_k u + q u^2 \bigr) && [\text{M.BO.9.1}] \\ 2(r_\Gamma - 1) + 2|V_\Gamma| = 2|E_\Gamma| \wedge r_\Gamma := |E_\Gamma| - |V_\Gamma| + 1 &\implies \zeta_\Gamma(u)^{-1} = (1 - u^2)^{r_\Gamma - 1} \det\bigl( \mathbb{I} - \mathsf{A}u + \mathsf{Q}u^2 \bigr) && [\text{M.BO.9.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.2969/jmsj/01830219

D.BO.9.1 [\mathsf{T},V_{\mathsf{T}},N_{\mathsf{T}},\zeta_{\mathsf{T}},\mathsf{S},\boxplus,u_\star,\deg_\Gamma,\mathsf{A},\mathsf{Q}]
Type: \mathsf{T} := (V_{\mathsf{T}}, E_{\mathsf{T}}) \wedge V_{\mathsf{T}} := \{ n \in \tau : n \ge 4 \} \wedge N_{\mathsf{T}}, \mathsf{S} : \tau \to \mathbb{Z} \wedge \zeta_{\mathsf{T}} : (0, 1) \to \mathbb{R}_{>0} \wedge \mathsf{A}, \mathsf{Q} \in \mathrm{End}\bigl(\mathbb{R}^{|V_\Gamma|}\bigr) \wedge \deg_\Gamma \in \tau \wedge u_\star \in \mathbb{R}_{>0} \wedge \boxplus : \mathrm{End}(\mathcal{K}_A)^{\tau} \to \mathbb{R}
Sema:
N_{\mathsf{T}}(n) := O(n) = 2^{n+1} - C_{\mathfrak{q}} \wedge \mathsf{S}(n) := \sum_{k=4}^{n} N_{\mathsf{T}}(k) \wedge \zeta_{\mathsf{T}}(u) := \exp\Bigl( \sum_{n \ge 1} N_{\mathsf{T}}(n)\,\frac{u^{n}}{n} \Bigr) \wedge u\,\partial_u \log \zeta_{\mathsf{T}}(u) = \sum_{n \ge 1} N_{\mathsf{T}}(n)\,u^{n} \wedge \zeta_{\mathsf{T}}(u) = (1 - u)^{C_{\mathfrak{q}}}\,(1 - 2u)^{-2} \wedge u_\star := \frac{1}{\deg_\Gamma - 1} \wedge \boxplus_{n \ge 4} F_n := \operatorname{FP}_{u \to u_\star}\Bigl( \partial_u \log \zeta_{\mathsf{T}}(u) \Bigr)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}

D.BO.9.2 [F_\star,F_n,\mathcal{K}^{(D^-)}]
Type: F_\star \in \mathbb{R} \wedge F_n \in \mathrm{End}\bigl(\mathcal{K}^{(D^-)}\bigr)
Sema:
F_\star := F_{D^-} \wedge \dim \mathcal{K}^{(D^-)} = 1 \wedge \forall n, m \ge 4 : F_n = F_m = F_\star \wedge F_\star^\dagger = F_\star \wedge F_\star^2 = \mathbb{I}_{\mathcal{K}^{(D^-)}} \wedge \boxplus_{n \ge 4} F_n = F_\star \cdot \bigl| \boxplus_{n \ge 4} F_n \bigr|
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.9.1}

T.BO.9.1 [\mathsf{S},N_{\mathsf{T}},\zeta_{\mathsf{T}},\boxplus]
Stmt: \Bigl( \mathsf{S}(N) = 4\bigl( 2^{N} - 4N + 4 \bigr) \wedge \mathsf{S}(4) = 16 = C_{\mathfrak{q}} \wedge \forall N > 4 : \mathsf{S}(N) > C_{\mathfrak{q}} \Bigr) \wedge \Bigl( \zeta_{\mathsf{T}}(u) = (1-u)^{C_{\mathfrak{q}}}(1-2u)^{-2} \wedge \forall |u| < \tfrac{1}{2} : u\,\partial_u \log \zeta_{\mathsf{T}}(u) = \sum_{n \ge 1} N_{\mathsf{T}}(n)\,u^{n} \Bigr) \wedge \Bigl( \lim_{u \to 1/2} (1-2u)^2 \zeta_{\mathsf{T}}(u) = 2^{-C_{\mathfrak{q}}} \wedge \partial_u \log \zeta_{\mathsf{T}}\bigl(\tfrac{1}{2} - \varepsilon\bigr) = \frac{2}{\varepsilon} - 2C_{\mathfrak{q}} + O(\varepsilon) \wedge \operatorname{FP}_{u \to 1/2}\bigl( \partial_u \log \zeta_{\mathsf{T}}(u) \bigr) = -2C_{\mathfrak{q}} \Bigr) \wedge \Bigl( u_\star = \tfrac{1}{2} \implies \boxplus_{n \ge 4} F_n = -2C_{\mathfrak{q}} \implies F_\star = -1 \Bigr)
Proof:
\[\begin{aligned}
\sum_{k=4}^{N} 2^{k+1} = 2^{N+2} - 32 \wedge \sum_{k=4}^{N} C_{\mathfrak{q}} = C_{\mathfrak{q}}(N-3) &\implies \mathsf{S}(N) = 2^{N+2} - 16N + 16 = 4\bigl(2^{N} - 4N + 4\bigr) && [\text{D.BO.9.1}] \\
\mathsf{S}(4) = 64 - 64 + 16 = 16 = C_{\mathfrak{q}} \wedge \partial_N \mathsf{S} = 4\bigl( 2^{N}\ln 2 - 4 \bigr) > 0 &\implies \forall N > 4 : \mathsf{S}(N) > C_{\mathfrak{q}} && [\text{D.BO.9.1}] \\
\sum_{n \ge 1} \bigl( 2^{n+1} - 16 \bigr)\frac{u^{n}}{n} = -2\log(1-2u) + 16\log(1-u) &\implies \zeta_{\mathsf{T}}(u) = (1-u)^{C_{\mathfrak{q}}}(1-2u)^{-2} && [\text{D.BO.9.1}] \\
\partial_u \log \zeta_{\mathsf{T}} = \frac{4}{1-2u} - \frac{16}{1-u} &= \frac{2}{\varepsilon} - 2C_{\mathfrak{q}} + O(\varepsilon)\ \bigl( u = \tfrac{1}{2} - \varepsilon \bigr) && [\text{D.BO.9.1}, \text{M.BO.9.1}] \\
u_\star = \tfrac{1}{2} \wedge \partial_u \log \zeta_{\mathsf{T}} = \frac{2}{\varepsilon} - 2C_{\mathfrak{q}} + O(\varepsilon) \wedge \boxplus = F_\star\bigl|\boxplus\bigr| &\implies \boxplus = -2C_{\mathfrak{q}} \implies F_\star = -1 && [\text{D.BO.9.1}, \text{D.BO.9.2}] \quad \blacksquare
\end{aligned}
\]

T.BO.9.2 [u_\star,\deg_\Gamma,\zeta_{\mathsf{T}}]
Stmt: \Bigl( u_\star = \frac{1}{\deg_\Gamma - 1} \wedge \bigl( u_\star = \tfrac{1}{2} \iff \deg_\Gamma = 3 = N_{\mathrm{c}} \bigr) \Bigr) \wedge \Bigl( \forall d \in \{2, 3, 4, 5\} : 1 - d\,u + (d-1)u^2 = (1 - u)\bigl(1 - (d-1)u\bigr) \Bigr) \wedge \Bigl( \deg_\Gamma = 3 \implies \operatorname{ord}_{u = 1/2} \zeta_{\mathsf{T}} = 2 \Bigr) \wedge \Bigl( \deg_\Gamma \neq 3 \implies u_\star \neq \tfrac{1}{2} \Bigr)
Proof:
\[\begin{aligned}
\lambda_{\max} = \deg_\Gamma = d \wedge \mathsf{Q} = (d-1)\mathbb{I} &\implies \det\bigl(\mathbb{I} - \mathsf{A}u + \mathsf{Q}u^2\bigr)\big|_{\lambda = d} = 1 - du + (d-1)u^2 = (1-u)\bigl(1-(d-1)u\bigr) && [\text{M.BO.9.1}] \\
(1-u)\bigl(1-(d-1)u\bigr) = 0 &\implies u \in \bigl\{ 1, \tfrac{1}{d-1} \bigr\} \implies u_\star = \frac{1}{\deg_\Gamma - 1} && [\text{D.BO.9.1}] \\
u_\star = \tfrac{1}{2} &\iff \frac{1}{d-1} = \frac{1}{2} \iff d = 3 = N_{\mathrm{c}} && [\text{T.QB.0.15}] \\
u_\star = \tfrac{1}{2} \wedge \zeta_{\mathsf{T}} = (1-u)^{C_{\mathfrak{q}}}(1-2u)^{-2} &\implies \operatorname{ord}_{u = 1/2} \zeta_{\mathsf{T}} = 2 && [\text{D.BO.9.1}, \text{T.BO.9.1}] \quad \blacksquare
\end{aligned}
\]

T.BO.9.3 [\mathbf{F}_{\mathrm{full}},\mathbf{F}_{\mathrm{core}},\mathsf{U},\mathbf{V}]
Stmt: \Bigl( \mathbf{F}_{\circ} := \mathbf{F}\,\Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \wedge \mathbf{F}_{\circ}^2 = \Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \wedge \mathbf{F}_{\circ}^\dagger = \mathbf{F}_{\circ} \wedge \mathbf{F} = \bigoplus_{A \in \mathfrak{I}_{\mathbf{F}}} F_A \wedge \mathrm{D}^+ \notin \mathfrak{D}_{\mathrm{yn}} \implies \forall A \in \mathfrak{I}_{\mathbf{F}} \setminus \{\mathrm{D}^+\} : F_A^2 = \mathbb{I}_{\mathcal{K}^{(A)}} \Bigr) \wedge \Bigl( F_{D^+} = \varTheta_\star\,\mathbb{I} \wedge \varTheta_\star : M \to \mathbb{R}_{>0} \wedge \varTheta_\star(x) = \Omega(x)^2\,\varTheta_\star^{(0)} \Bigr) \wedge \Bigl( \mathbf{V} \neq 0 \implies \bigl( \mathbf{F}_\circ + \mathbf{V} + \mathbf{V}^\dagger \bigr)^2 \neq \Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \Bigr) \wedge \Bigl( \bigl( \mathbf{F}_\circ + \mathbf{V} + \mathbf{V}^\dagger \bigr)^2 = \Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \iff \mathbf{V} = 0 \Bigr) \wedge \Bigl( \mathbf{F}_{\mathrm{full}} = \mathbf{F} + \mathbf{V} + \mathbf{V}^\dagger + O\bigl(\|\mathbf{V}\|^2\bigr) \Bigr) \wedge \Bigl( \mathbf{F}_{\mathrm{full}}^2 = \mathbb{I}_{\mathcal{K}_A} \wedge \mathrm{D}^+ \notin \mathfrak{D}_{\mathrm{yn}} \implies \operatorname{spec}\bigl(\mathbf{F}_\circ\bigr) \subseteq \{ +1, -1 \} \Bigr) \wedge \Bigl( \mathbf{F}_{\mathrm{full}} = \mathsf{U}\mathbf{F}\mathsf{U}^\dagger \wedge \mathsf{U}^\dagger\mathsf{U} = \mathbb{I}_{\mathcal{K}_A} \implies \operatorname{spec}\bigl(\mathbf{F}_{\mathrm{full}}\bigr) = \operatorname{spec}\bigl(\mathbf{F}\bigr) \Bigr) \wedge \Bigl( \mathsf{K} \in \mathfrak{u}(26) \implies \bigl( \mathbf{V} + \mathbf{V}^\dagger := \theta[\mathsf{K}, \mathbf{F}_\circ] \implies \bigl(\mathbf{V} + \mathbf{V}^\dagger\bigr)^\dagger = \mathbf{V} + \mathbf{V}^\dagger \bigr) \Bigr)
Proof:
\[\begin{aligned}
\mathbf{F}_\circ = \mathbf{F}\,\Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \wedge \mathbf{F}_{\mathrm{full}} = \mathsf{U}\mathbf{F}\mathsf{U}^\dagger \wedge \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}_{\mathrm{full}} &\implies \mathbf{F}_{\circ}^2 = \Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} \wedge \mathbf{F}_{\circ}^\dagger = \mathbf{F}_{\circ} && [\text{D.BO.6.1}] \\
\mathbf{F}_{\mathrm{full}} = \mathsf{U}\mathbf{F}\mathsf{U}^\dagger \wedge \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}_{\mathrm{full}} &\implies \mathbf{F}^\dagger = \mathsf{U}^\dagger \mathbf{F}_{\mathrm{full}} \mathsf{U} = \mathsf{U}^\dagger \mathsf{U} \mathbf{F} \mathsf{U}^\dagger \mathsf{U} = \mathbf{F} && [\text{D.BO.6.1}] \\
\mathbf{F}_{\circ} = \mathbf{F}\,\Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} = \bigoplus_{A \neq \mathrm{D}^+} F_A \wedge \mathbf{F}_{\circ}^2 = \Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} &\implies \forall A \neq \mathrm{D}^+ : F_A^2 = \mathbb{I}_{\mathcal{K}^{(A)}} && [\text{D.BO.6.1}, \text{D.QB.1.5}] \\
F_{D^+} = \varTheta_\star\,\mathbb{I} \wedge \varTheta_\star : M \to \mathbb{R}_{>0} \wedge \varTheta_\star(x) = \Omega(x)^2\,\varTheta_\star^{(0)} &\implies \mathrm{D}^+ \notin \mathfrak{D}_{\mathrm{yn}} \implies \neg\bigl( \varTheta_\star^2 = 1 \bigr) \wedge [\varTheta_\star] = [\varTheta_\star^{(0)}] = 0 && [\text{D.QB.1.5}, \text{T.BO.0.9}, \text{D.QB.1.1}] \\
\bigl(\mathbf{F}_\circ + \mathbf{V} + \mathbf{V}^\dagger\bigr)^2 = \mathbf{F}_\circ^2 + \mathbf{V}\mathbf{V}^\dagger + \mathbf{V}^\dagger\mathbf{V} + \bigl\{\mathbf{F}_\circ, \mathbf{V} + \mathbf{V}^\dagger\bigr\} &= \Pi_{\mathcal{K}_A \ominus \mathcal{K}^{(D^+)}} + \mathbf{V}\mathbf{V}^\dagger + \mathbf{V}^\dagger\mathbf{V} + \bigl\{\mathbf{F}_\circ, \mathbf{V} + \mathbf{V}^\dagger\bigr\} && [\text{D.BO.6.1}] \\
\bigl\{\mathbf{F}_\circ, \mathbf{V} + \mathbf{V}^\dagger\bigr\} = -\bigl(\mathbf{V}\mathbf{V}^\dagger + \mathbf{V}^\dagger\mathbf{V}\bigr) \wedge \bigl[\mathbf{F}_\circ, \mathbf{V}\mathbf{V}^\dagger + \mathbf{V}^\dagger\mathbf{V}\bigr] = \mathbf{0} &\implies \mathbf{V}\mathbf{V}^\dagger + \mathbf{V}^\dagger\mathbf{V} = \mathbf{0} && [\text{D.BO.6.1}] \\
2\operatorname{tr}\bigl(\mathbf{V}\mathbf{V}^\dagger\bigr) = \|\mathbf{V}\|_F^2 \ge 0 &\implies \mathbf{V}\mathbf{V}^\dagger + \mathbf{V}^\dagger\mathbf{V} = \mathbf{0} \iff \mathbf{V} = 0 && [\text{D.BO.6.1}] \\
\mathsf{U} = \exp\bigl(\theta \mathsf{K}\bigr) \wedge [\mathsf{K}, \mathbf{F}] \neq 0 &\implies \mathbf{F}_{\mathrm{full}} = \mathbf{F} + \theta[\mathsf{K}, \mathbf{F}] + \tfrac{\theta^2}{2}\bigl[\mathsf{K}, [\mathsf{K}, \mathbf{F}]\bigr] + O(\theta^3) && [\text{D.BO.6.1}] \\
\mathbf{F}_{\mathrm{full}}^2 = \mathbb{I}_{\mathcal{K}_A} \wedge \mathbf{F}_{\mathrm{full}}^\dagger = \mathbf{F}_{\mathrm{full}} \wedge \mathrm{D}^+ \notin \mathfrak{D}_{\mathrm{yn}} &\implies \operatorname{spec}\bigl(\mathbf{F}_\circ\bigr) \subseteq \{ +1, -1 \} && [\text{D.BO.6.1}, \text{M.QB.2.2}, \text{T.BO.0.9}] \\
\mathbf{F}_{\mathrm{full}} = \mathsf{U}\mathbf{F}\mathsf{U}^\dagger \wedge \mathsf{U}^\dagger = \mathsf{U}^{-1} &\implies \operatorname{spec}\bigl(\mathbf{F}_{\mathrm{full}}\bigr) = \operatorname{spec}\bigl(\mathbf{F}\bigr) && [\text{D.BO.6.1}] \\
\mathsf{K}^\dagger = -\mathsf{K} \wedge \mathbf{F}^\dagger = \mathbf{F} &\implies \bigl(\theta[\mathsf{K}, \mathbf{F}]\bigr)^\dagger = \theta\bigl[\mathbf{F}, \mathsf{K}^\dagger\bigr] = \theta[\mathsf{K}, \mathbf{F}] && [\text{D.BO.6.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}
\]

T.BO.9.4 [F_\star,\varTheta_\star,\rho_{D^+},\rho_{D^-}]
Stmt: \Bigl( [\mathbf{F}_{\mathrm{full}}] = 0 \wedge [F_{D^-}] = 0 \wedge [\varTheta_\star] = [\varTheta] + 2[\mathfrak{h}] = 0 \Bigr) \wedge \Bigl( \rho_{D^+} > 0 \wedge \kappa^2 > 0 \implies \varTheta_\star^{(0)} > 0 \Bigr) \wedge \Bigl( \varTheta_\star(x) = \Omega(x)^2\,\varTheta_\star^{(0)} \wedge \varTheta_\star^{(0)} \in \mathbb{R}_{>0} \Bigr) \wedge \Bigl( [\rho_{D^+}] = [\rho_{D^-}] = [\mathfrak{h}^{-4}] = [T_{\mu\nu}] = +2 \Bigr) \wedge \Bigl( F_\star = -1 \wedge [\varTheta] = +1 \Bigr)
Proof:
\[\begin{aligned}
[\Pi_{\mathrm{EM}}] = [\mathbf{F}_{\mathrm{full}}] + [\mathfrak{h}^{-2}] = [G_{\mu\nu}] = +1 &\implies [\mathbf{F}_{\mathrm{full}}] = 0 && [\text{T.BO.7.1}, \text{T.BO.0.11}] \\
\dim \mathcal{K}^{(D^-)} = 1 \wedge F_\star^2 = 1 &\implies F_\star = \pm 1 \wedge [F_\star] = 0 && [\text{D.BO.9.2}, \text{T.BO.6.1}] \\
[\varTheta_\star] = [\varTheta] + 2[\mathfrak{h}] = 1 - 1 = 0 &\implies [\varTheta_\star] = 0 \wedge [\varTheta_\star^{(0)}] = 0 && [\text{D.QB.1.5}, \text{T.BO.0.11}] \\
\rho_{D^+} = \frac{\varTheta}{\kappa^2} = \varTheta_\star^{(0)}\,\mathfrak{h}^{-2}\,\kappa^{-2} > 0 \wedge \kappa^2 > 0 &\implies \varTheta_\star^{(0)} > 0 && [\text{T.BO.0.9}, \text{D.BO.7.5}, \text{D.QB.1.5}] \\
[\rho_{D^-}] = [\langle \rho_{D^-}\rangle_\Gamma] + 4[\mathfrak{h}^{-1}] = 0 + 2 &= +2 = [\rho_{D^+}] && [\text{D.BO.7.5}, \text{T.BO.7.3}] \quad \blacksquare
\end{aligned}
\]

T.BO.9.5 [\varTheta_\star]
Stmt: \Bigl( \varTheta_\star(x) = \Omega(x)^2\,\varTheta_\star^{(0)} \wedge \varTheta_\star^{(0)} := \varTheta\,\mathfrak{h}^2 > 0 \wedge \mathbf{V}_{D^-} = \sum_{A \in \mathcal{A}(1)} v_{D^-}(A) \wedge \mathrm{D}^+ \in \mathcal{A}(1) \Bigr) \implies \Bigl( v_{D^-}(\mathrm{D}^+) = \varTheta_\star(x) \wedge [v_{D^-}(\mathrm{D}^+)] = 0 \wedge [\varTheta] = +1 \Bigr)
Proof:
\[\begin{aligned}
\varTheta_\star(x) = \Omega(x)^2\,\varTheta_\star^{(0)} > 0 \wedge \mathrm{D}^+ \in \mathcal{A}(1) &\implies v_{D^-}(\mathrm{D}^+) = \varTheta_\star(x) && [\text{T.BO.9.4}, \text{D.BO.6.2}, \text{D.QB.1.5}] \\
[\varTheta_\star] = [\varTheta] + 2[\mathfrak{h}] = 1 - 1 = 0 &\implies [v_{D^-}(\mathrm{D}^+)] = 0 = [\mathbf{F}_{\mathrm{full}}] && [\text{T.BO.9.4}, \text{D.BO.6.1}] \\
\varTheta = \varTheta_\star^{(0)}\,\mathfrak{h}^{-2} \wedge [\varTheta_\star^{(0)}] = 0 &\implies [\varTheta] = +1 && [\text{T.BO.9.4}, \text{D.QB.1.5}] \quad \blacksquare
\end{aligned}\]

D.FR.0.1 [\gamma(o,\Sigma),I_{o\leftarrow\Sigma},\mathcal{F},\mathcal{F}_\rho,N_{\perp},A_{\perp,\mathrm{phys}}]
Type: \gamma : \mathcal{Q} \times \mathcal{P}(\mathcal{Q}) \to \mathcal{P}(E_{\mathcal{R}}) \wedge \Delta\ell, \Delta t, I_{o\leftarrow\Sigma}, \mathcal{F}, \mathcal{F}_{\mathrm{p}}, \mathcal{F}_\rho : \mathcal{P}(E_{\mathcal{R}}) \to \mathbb{R}_{\ge 0} \wedge N_{\perp} : \mathcal{P}(E_{\mathcal{R}}) \to \tau_+ \wedge A_{\perp,\mathrm{phys}} : \mathcal{P}(E_{\mathcal{R}}) \to \mathbb{R}_{\ge 0}
Sema:
o \notin \Sigma \implies \gamma(o, \Sigma) := \{ e \in E_{\mathcal{R}} : \{s(e), t(e)\} \cap \{o\} \neq \emptyset \wedge \{s(e), t(e)\} \cap \Sigma \neq \emptyset \} \cup \bigcup_{P \in \mathcal{P}_{\mathcal{R}}(o, \Sigma; \mathcal{Q} \setminus \Sigma)} E(P) \wedge \Delta\ell(\gamma) := \int_\gamma \Omega\sqrt{\bar{g}_{ij}\,dx^i dx^j} \wedge \Delta t(\gamma) := \int_\gamma \Omega\,dx^0 \wedge I_{o\leftarrow\Sigma}(\gamma) := \sup\bigl\{ \mathsf{E}_\to(\gamma') : \gamma' \subseteq \gamma \wedge \gamma' \in \mathcal{P}_\to \bigr\} \wedge \mathcal{F}(\gamma) := \frac{I_{o\leftarrow\Sigma}(\gamma)}{\delta\tau(\gamma)} \wedge \mathcal{F}_{\mathrm{p}}(\gamma) := \frac{I_{o\leftarrow\Sigma}(\gamma)}{\Delta t(\gamma)} \wedge A_{\perp,\mathrm{phys}}(\gamma) := N_{\perp}(\gamma)\,\mathfrak{h}^2 = \int_{S_{\perp}} \Omega^2\sqrt{\det\bar{\gamma}}\,d^2x \wedge \mathcal{F}_\rho(\gamma) := \frac{\mathcal{F}(\gamma)}{A_{\perp,\mathrm{phys}}(\gamma)}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.1.4}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.3}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.0.5}

D.FR.0.2 [\mathfrak{F}_\circ,\Pi_v,\mu_{\mathrm{hid}},\Theta_{\mathrm{int}}]
Type: \mathfrak{F}_\circ \subseteq \mathcal{Q} \wedge E_{\mathrm{tot}}, E_{\mathrm{vis}}, I_{\mathrm{hid}}, \mu_{\mathrm{hid}}, \Theta_{\mathrm{int}} : \mathcal{M}(\Sigma) \to \mathbb{R} \wedge \mathrm{Hol}_{\mathrm{int}} : \mathcal{M}(\Sigma) \to \mathrm{U}(1) \wedge \Pi_v : \mathcal{M}(\Sigma) \to \{-1,0,+1\} \times \mathbb{R}_{\ge 0}^2
Sema:
\mathfrak{F}_\circ := \{ v \in \mathcal{Q} : \exists c \in \mathcal{P}_\circ : v = s(c) = t(c) \wedge \delta h(c) \ge 2 \wedge n_{E_{\mathcal{R}}}(v) \ge 2 \} \wedge E_{\mathrm{tot}}(\Sigma) := |E_{\mathcal{R}}(\Sigma)| \ln 2 \wedge E_{\mathrm{vis}}(\gamma) := |\partial\Sigma \cap \gamma| \ln 2 \wedge I_{\mathrm{hid}}(\Sigma; \gamma) := E_{\mathrm{tot}}(\Sigma) - E_{\mathrm{vis}}(\gamma) \wedge \mu_{\mathrm{hid}}(\Sigma; \gamma) := \frac{I_{\mathrm{hid}}(\Sigma; \gamma)}{\mathfrak{h}} \wedge \Theta_{\mathrm{int}}(\Sigma) := \sum_{e \in E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma} \widehat{ds}^{\,2}(e) \wedge \mathrm{Hol}_{\mathrm{int}}(\Sigma) := e^{i\pi\Theta_{\mathrm{int}}(\Sigma)} \wedge \Pi_v(C) := \bigl( q_{\mathrm{EM}}(C),\, \mathbf{S}(C),\, \mu_{\mathrm{hid}}(C) \bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.2}, \text{D.QB.1.3}, \text{D.QB.1.4}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.FR.0.1}

D.FR.0.3 [\mathcal{H}_{\mathfrak{s}}(\Sigma),\iota_\Sigma,\mathcal{H}_{\mathfrak{s}}^\circ(\Sigma)]
Type: N : \mathcal{P}(\mathcal{Q}) \to \tau \wedge \mathcal{H}_{\mathfrak{s}}(\Sigma), \mathcal{H}_{\mathfrak{s}}^\circ(\Sigma) : \mathbf{Set} \wedge \iota_\Sigma : \mathfrak{u}(N(\Sigma)) \to \mathcal{K}_A
Sema:
N(\Sigma) := |\partial\Sigma| \wedge \mathcal{H}_{\mathfrak{s}}(\Sigma) := \operatorname{span}_{\mathbb{C}}\{ |e\rangle : e \in \partial\Sigma \} \cong \mathbb{C}^{N(\Sigma)} \wedge \mathcal{E}(e) := \mathcal{E}_{++}(e) \oplus \mathcal{E}_{+-}(e) \wedge \mathcal{H}_{\mathfrak{s}}^\circ(\Sigma) := \bigoplus_{e \in E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma} \mathcal{E}(e) \wedge \forall e \in \partial\Sigma : \iota_\Sigma\big|_{|e\rangle} := \iota_{\mathrm{pair}}(e) \otimes \iota_{n(w_e)}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.2.4}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.0.6}, \text{D.BO.3.1}, \text{D.FR.0.1}

D.FR.0.4 [\mathcal{A}(\Sigma;C),\mathcal{K}_\Sigma,\mathcal{P}_M^{(\Sigma)},Z_\Sigma]
Type: \mathcal{A}_\Sigma : \mathcal{P}(\mathcal{Q}) \times \mathfrak{C}(\mathcal{R}) \to \mathcal{P}(\mathfrak{I}_{\mathbf{F}}) \wedge \mathcal{K}_\Sigma \subseteq \mathcal{K}_A \wedge \mathcal{P}_M^{(\Sigma)}, \mathbf{F}_M^{(\Sigma)} \in \mathrm{End}(\mathcal{K}_A) \wedge Z_\Sigma : \mathcal{P}(\mathcal{Q}^2) \to \mathbb{C}
Sema:
\mathrm{EM} \in \mathcal{A}_\Sigma(\Sigma; C) :\iff \exists v \in \Sigma : f_v \neq 0 \wedge \bigl( G \in \mathcal{A}_\Sigma(\Sigma; C) \iff H \in \mathcal{A}_\Sigma(\Sigma; C) \iff I_{\mathrm{hid}}(\Sigma; \gamma) \neq 0 \bigr) \wedge \bigl( W \in \mathcal{A}_\Sigma(\Sigma; C) \implies \Theta_{\mathrm{int}}(\Sigma) \neq 0 \bigr) \wedge \bigl( \mathrm{S} \in \mathcal{A}_\Sigma(\Sigma; C) :\iff \mathcal{Q}_{\mathrm{c}}(\Sigma) \neq \emptyset \wedge \mathcal{C}(\Sigma; C) = 1 \bigr) \wedge \{ J^+, J^-, D^+, D^- \} \cap \mathcal{A}_\Sigma(\Sigma; C) = \emptyset \wedge \mathcal{K}_\Sigma(C) := \bigoplus_{A \in \mathcal{A}_\Sigma(\Sigma; C)} \mathcal{K}^{(A)} \wedge (\mathcal{P}_M^{(\Sigma)})^2 = \mathcal{P}_M^{(\Sigma)} = (\mathcal{P}_M^{(\Sigma)})^\dagger \wedge \operatorname{im}(\mathcal{P}_M^{(\Sigma)}) = \mathcal{K}_\Sigma(C) \wedge \mathbf{F}_M^{(\Sigma)} := \mathcal{P}_M^{(\Sigma)} \mathbf{F} \mathcal{P}_M^{(\Sigma)} \wedge Z_\Sigma(\mathcal{R}) := \lim_{\varepsilon \to 0^+} \langle \psi_1 | \bigl((1 + i\varepsilon)I - \mathbf{F}_M^{(\Sigma)}\bigr)^{-1} | \psi_0 \rangle
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.1.2}, \text{D.QB.1.4}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.3.1}, \text{D.FR.0.1}, \text{D.FR.0.2}

D.FR.0.5 [V_{E_{\mathrm{int}}},G^{(3)}]
Type: V_{E_{\mathrm{int}}} \in \mathbb{R}_{\ge 0} \wedge \tau_e \in \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(3)}) \wedge G^{(3)} : E_{\mathcal{R}} \to \mathrm{End}(\mathcal{H}_{\mathfrak{s}}^{(3)})
Sema:
V_{E_{\mathrm{int}}} := \Bigl(1 - \frac{\gamma}{4}\Bigr)^{2 E_{\mathrm{int}}} V_0 \wedge G^{(3)}(e) := G^{(2)}(e) \otimes \tau_e
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.QB.0.4}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.1}

D.FR.0.6 [\Omega,N_i,s,d\tau_\pm,\Delta\tau_{\mathrm{rt}},d,\mathcal{R}_o,\mathfrak{R},\epsilon,\ell]
Type: \Omega, s, d \in \mathbb{R} \wedge N_i \in \mathbb{R}^3 \wedge d\tau_\pm, \Delta\tau_{\mathrm{rt}} : \tau_+ \to \mathbb{R} \wedge \mathcal{R}_o = (\mathcal{R}_o^0, \mathcal{R}_o^1) \wedge \ell : \{J^+, J^-\} \to \tau_+ \wedge \mathfrak{R} : \mathbf{Set}
Sema:
s := \sqrt{g_{xx}}N^x \wedge d\tau_\pm := \frac{\sqrt{g_{xx}}\,dx}{\Omega \mp s} \wedge \Delta\tau_{\mathrm{rt}} := d\tau_+ + d\tau_- \wedge d := \tfrac{1}{2}\Delta\tau_{\mathrm{rt}} \wedge \mathcal{R}_o^0 := d \wedge \mathcal{R}_o^1 := \tfrac{1}{2}(d\tau_+ - d\tau_-) \wedge \mathfrak{R} := \{ \mathrm{R}_1, \mathrm{R}_2, \mathrm{R}_3 \} \wedge \mathrm{R}_1(\Sigma) := \sigma_{e_1} - \sigma_{e_k} \wedge \mathrm{R}_2(\gamma) := k(\gamma) \wedge \mathrm{R}_3(\Sigma) := \mathcal{C}(\Sigma; C) \wedge \forall \epsilon \in \{ J^+, J^- \} : \ell(\epsilon) := 1
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.BO.0.1}, \text{D.FR.0.1}

D.FR.0.7 [\zeta,\Phi_n,\widehat{W},W_t,d_j]
Type: \zeta \in \mathbb{C} \wedge \Phi_n \in \mathbb{C}[z] \wedge W_t, \widehat{W} : \tau \to \mathbb{C} \wedge d_j : \tau \to \mathbb{Z}
Sema:
\zeta := e^{2\pi i/n} \wedge \Phi_n(\zeta) = 0 \wedge \widehat{W}(j) := \tfrac{1}{n}\sum_{t=0}^{n-1} W_t \zeta^{-jt} \wedge d_j := \sum_{t=0}^{n-1} W_t \zeta^{-jt}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.1.1}, \text{D.BT.2.4}, \text{D.QB.0.5}, \text{D.QB.1.7}, \text{D.FR.0.6}

T.FR.0.1 [I_{o\leftarrow\Sigma},\mathcal{F},\mathcal{F}_\rho]
Stmt: \Bigl( I_{o\leftarrow\Sigma}(\gamma) \le \min\bigl(\delta h(\gamma), 4\delta\tau(\gamma)\bigr)\ln 2 \wedge \bigl( \exists \gamma' \subseteq \gamma : \gamma' \in \Gamma_\gamma \implies I_{o\leftarrow\Sigma}(\gamma) = \min\bigl(\delta h(\gamma), 4\delta\tau(\gamma)\bigr)\ln 2 \bigr) \Bigr) \wedge \Bigl( \delta h = \frac{\Delta\ell}{\Omega\mathfrak{h}} \wedge \delta\tau = \frac{\Delta t}{\Omega} \implies I_{o\leftarrow\Sigma}(\gamma) \le \frac{1}{\Omega}\min\Bigl(\frac{\Delta\ell(\gamma)}{\mathfrak{h}}, 4\Delta t(\gamma)\Bigr)\ln 2 \wedge \Bigl( \frac{\delta h}{\delta\tau} = 4 \iff \frac{\Delta\ell}{\Delta t} = 4\mathfrak{h} \Bigr) \Bigr) \wedge \Bigl( \mathcal{F}(\gamma) \le \min\Bigl(\frac{\delta h}{\delta\tau}, 4\Bigr)\ln 2 \wedge \mathcal{F}_{\mathrm{p}}(\gamma) = \frac{\mathcal{F}(\gamma)}{\Omega} \wedge \mathcal{F}_\rho(\gamma) \le \frac{\ln 2}{\mathfrak{h}^2} = \frac{1}{4 G_N} \wedge \frac{\mathcal{F}_\rho(\gamma)}{\Omega} \le \frac{1}{4\Omega G_N} \Bigr)
Proof: \[\begin{aligned} \forall \gamma' \subseteq \gamma : \gamma' \in \mathcal{P}_\to &\implies \mathsf{E}_\to(\gamma') \le \min(\delta h(\gamma'), 4\delta\tau(\gamma'))\ln 2 \le \min(\delta h(\gamma), 4\delta\tau(\gamma))\ln 2 && [\text{D.FR.0.1}, \text{T.QB.1.2}] \\ \delta h' := \min(\delta h, 4\delta\tau) \wedge \gamma' \in \Gamma_\gamma &\implies \mathsf{E}_\to(\gamma') = \delta h' \ln 2 \implies I_{o\leftarrow\Sigma}(\gamma) = \min(\delta h, 4\delta\tau)\ln 2 && [\text{D.FR.0.1}, \text{T.BO.2.2}] \\ \delta h = \frac{\Delta\ell}{\Omega\mathfrak{h}} \wedge \delta\tau = \frac{\Delta t}{\Omega} \wedge \Omega > 0 &\implies I_{o\leftarrow\Sigma}(\gamma) \le \frac{1}{\Omega}\min\Bigl(\frac{\Delta\ell}{\mathfrak{h}}, 4\Delta t\Bigr)\ln 2 \wedge \frac{\delta h}{\delta\tau} = \frac{\Delta\ell}{\mathfrak{h}\Delta t} && [\text{D.FR.0.1}, \text{T.BO.0.1}] \\ \mathcal{F}(\gamma) \le N_{\perp}(\gamma)\ln 2 \wedge A_{\perp,\mathrm{phys}}(\gamma) = N_{\perp}(\gamma)\mathfrak{h}^2 &\implies \mathcal{F}_\rho(\gamma) \le \frac{\ln 2}{\mathfrak{h}^2} = \frac{1}{4 G_N} \wedge \frac{\mathcal{F}_\rho(\gamma)}{\Omega} \le \frac{\ln 2}{\Omega \cdot 4 G_N \ln 2} = \frac{1}{4\Omega G_N} && [\text{D.FR.0.1}, \text{T.BO.0.11}] \quad \blacksquare \end{aligned}\]

T.FR.0.2 [I_{\mathrm{hid}}]
Stmt: \Bigl( \gamma(o, \Sigma) = \partial\Sigma \wedge |\partial\Sigma| \le 4\delta\tau(\gamma) \implies E_{\mathrm{vis}}(\gamma) = |\partial\Sigma|\ln 2 \wedge I_{\mathrm{hid}}(\Sigma; \gamma) = |E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma|\ln 2 \wedge \mu_{\mathrm{hid}}(\Sigma; \gamma) = \frac{|E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma|\ln 2}{\mathfrak{h}} \Bigr) \wedge \Bigl( \Sigma = \{v\} \wedge |\gamma(o, \{v\})| = 1 \wedge \delta\tau \ge 1 \implies I_{\mathrm{hid}}(\{v\}; \gamma) = (n_{E_{\mathcal{R}}}(v) - 1)\ln 2 \Bigr) \wedge \Bigl( \delta h(\gamma(o, \Sigma)) = \delta h(\gamma(o, \Sigma')) \wedge \delta\tau(\gamma(o, \Sigma)) = \delta\tau(\gamma(o, \Sigma')) \implies I_{o\leftarrow\Sigma}(\gamma) = I_{o\leftarrow\Sigma'}(\gamma) \Bigr)
Proof: \[\begin{aligned} |\partial\Sigma| \le 4\delta\tau(\gamma) &\implies E_{\mathrm{vis}}(\gamma) = \min(|\partial\Sigma|, 4\delta\tau(\gamma))\ln 2 = |\partial\Sigma|\ln 2 && [\text{D.FR.0.2}, \text{T.FR.0.1}] \\ E_{\mathrm{tot}}(\Sigma) = (|E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma| + |\partial\Sigma|)\ln 2 &\implies I_{\mathrm{hid}}(\Sigma; \gamma) = E_{\mathrm{tot}}(\Sigma) - E_{\mathrm{vis}}(\gamma) = |E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma|\ln 2 && [\text{D.FR.0.2}] \\ \Sigma = \{v\} &\implies |E_{\mathcal{R}}(\{v\})| = n_{E_{\mathcal{R}}}(v) \wedge |\partial\{v\} \cap \gamma| = 1 \implies I_{\mathrm{hid}}(\{v\}; \gamma) = (n_{E_{\mathcal{R}}}(v) - 1)\ln 2 && [\text{A.1}, \text{D.FR.0.2}] \\ I_{o\leftarrow\Sigma}(\gamma) &= \min(\delta h, 4\delta\tau)\ln 2 \implies I_{o\leftarrow\Sigma}(\gamma) = I_{o\leftarrow\Sigma'}(\gamma) && [\text{T.FR.0.1}] \quad \blacksquare \end{aligned}\]

T.FR.0.3 [N_{\mathrm{spin}},\Pi_v,N(\Sigma)]
Stmt: \Bigl( Z(\mathfrak{su}(2)) = \{0\} \wedge \forall c \in \mathcal{P}_\circ : \delta h(c) \ge 2 \wedge N_{\mathrm{charge}}(c) = 2 \wedge N_{\mathrm{spin}}(c) := \delta h(c) - 2 \implies \lim_{\mathfrak{h} \to 0} \frac{N_{\mathrm{charge}}(c)}{\delta h(c)} = 0 \wedge \lim_{\mathfrak{h} \to 0} \frac{N_{\mathrm{spin}}(c)}{\delta h(c)} = 1 \Bigr) \wedge \Bigl( \bigl( (\delta h, \delta\tau, q_{\mathrm{EM}}, \Theta_{\mathrm{int}})(C_1) = (\delta h, \delta\tau, q_{\mathrm{EM}}, \Theta_{\mathrm{int}})(C_2) \bigr) \implies \Pi_v(C_1) = \Pi_v(C_2) \Bigr) \wedge \Bigl( \dim_{\mathbb{R}} \mathfrak{u}(N(\Sigma)) - \dim_{\mathbb{R}} \bigoplus_{e \in \partial\Sigma} \mathfrak{u}(1)_e = N(\Sigma)^2 - N(\Sigma) \Bigr)
Proof: \[\begin{aligned} \forall c \in \mathcal{P}_\circ : s(c) = t(c) \wedge (p \neq q) &\implies \delta h(c) \ge 2 && [\text{A.1}, \text{D.QB.1.3}] \\ q_{\mathrm{EM}}(c) = \tfrac{1}{2}(\sigma_{s(c)} - \sigma_{t(c)}) &\implies N_{\mathrm{charge}}(c) = 2 \wedge N_{\mathrm{spin}}(c) = \delta h(c) - 2 && [\text{D.QB.1.4}, \text{T.BO.2.3}] \\ \Delta\ell = \Omega\mathfrak{h}\,\delta h(c) \implies \lim_{\mathfrak{h} \to 0} \delta h(c) = \infty &\implies \lim_{\mathfrak{h} \to 0} \frac{2}{\delta h(c)} = 0 \wedge \lim_{\mathfrak{h} \to 0} \frac{\delta h(c) - 2}{\delta h(c)} = 1 && [\text{D.FR.0.1}, \text{M.QB.2.2}] \\ \Pi_v(C) = (q_{\mathrm{EM}}(C), \mathbf{S}(\mathrm{Hol}_{\mathrm{int}}(C)), \mu_{\mathrm{hid}}(C)) &\implies \Pi_v(C_1) = \Pi_v(C_2) && [\text{D.FR.0.2}, \text{T.FR.0.1}] \\ \dim_{\mathbb{R}} \mathfrak{u}(N) = N^2 \wedge \dim_{\mathbb{R}} \bigoplus_{e \in \partial\Sigma} \mathfrak{u}(1)_e = N &\implies N^2 - N && [\text{D.FR.0.3}, \text{M.BT.3.1}] \quad \blacksquare \end{aligned}\]

T.FR.0.4 [\mathbf{F}_M^{(\Sigma)},\mathcal{K}_\Sigma]
Stmt: \bigl( (\mathbf{F}_M^{(\Sigma)})^\dagger = \mathbf{F}_M^{(\Sigma)} \wedge \mathbf{F}_M^{(\Sigma)} = \bigoplus_{A \in \mathcal{A}_\Sigma(\Sigma; C)} F_A\big|_{\mathcal{K}^{(A)}} \wedge \dim \mathcal{K}_\Sigma(C) \le 1 + 5 + 1 + 3 + 8 = 18 \bigr) \wedge \Bigl( \Sigma = \{v\} \implies \mathcal{H}_{\mathfrak{s}}(\{v\}) = \mathcal{H}_{\mathfrak{s}}^{(n_{E_{\mathcal{R}}}(v))} \wedge \mathcal{H}_{\mathfrak{s}}^\circ(\{v\}) = \{0\} \wedge W \notin \mathcal{A}_\Sigma(\{v\}; C) \wedge \mathrm{S} \notin \mathcal{A}_\Sigma(\{v\}; C) \wedge \bigl( G \in \mathcal{A}_\Sigma(\{v\}; C) \iff n_{E_{\mathcal{R}}}(v) \ge 2 \bigr) \Bigr)
Proof: \[\begin{aligned} \mathcal{A}_\Sigma(\Sigma; C) \subseteq \{\mathrm{EM}, G, H, W, \mathrm{S}\} &\implies \dim \mathcal{K}_\Sigma(C) \le 1 + 5 + 1 + 3 + 8 = 18 && [\text{D.FR.0.4}, \text{T.QB.1.4}, \text{T.QB.1.5}] \\ (\mathcal{P}_M^{(\Sigma)} \mathbf{F} \mathcal{P}_M^{(\Sigma)})^\dagger = \mathbf{F}_M^{(\Sigma)} &\wedge \mathbf{F}_M^{(\Sigma)} = \bigoplus_{A \in \mathcal{A}_\Sigma} F_A\big|_{\mathcal{K}^{(A)}} && [\text{D.FR.0.4}, \text{T.BO.0.5}] \\ \Sigma = \{v\} &\implies E_{\mathcal{R}}(\{v\}) \setminus \partial\{v\} = \emptyset \implies \Theta_{\mathrm{int}}(\{v\}) = 0 \implies W \notin \mathcal{A}_\Sigma(\{v\}; C) && [\text{A.1}, \text{D.FR.0.2}, \text{D.FR.0.4}] \\ |\mathcal{Q}_{\mathrm{c}}(\{v\})| \le 1 &\implies (\mathcal{Q}_{\mathrm{c}}(\{v\}) = \emptyset \vee \mathcal{C}(\{v\}; C) = 0) \implies \mathrm{S} \notin \mathcal{A}_\Sigma(\{v\}; C) && [\text{D.FR.0.4}, \text{T.BO.1.5}] \\ I_{\mathrm{hid}}(\{v\}; \gamma) = (n_{E_{\mathcal{R}}}(v) - 1)\ln 2 \neq 0 &\iff n_{E_{\mathcal{R}}}(v) \ge 2 && [\text{T.FR.0.2}, \text{D.FR.0.4}] \quad \blacksquare \end{aligned}\]

T.FR.0.5 [V_{E_{\mathrm{int}}},G^{(3)}]
Stmt: \Bigl( \gamma = 1 \implies V_{E_{\mathrm{int}}} = \Bigl(\frac{9}{16}\Bigr)^{E_{\mathrm{int}}} V_0 \Bigr) \wedge \Bigl( \forall e \in E_{\mathcal{R}} : \alpha_{\mathrm{EM}}^{(3)} = \alpha_{\mathrm{EM}}^{(2)} \wedge \bigl( \sum_{a=1}^{8} f_a T_a = c I_3 \iff c = 0 \wedge f = 0 \bigr) \Bigr)
Proof: \[\begin{aligned} \gamma = 1 &\implies \Bigl(1 - \frac{\gamma}{4}\Bigr)^{2 E_{\mathrm{int}}} = \Bigl(\frac{3}{4}\Bigr)^{2 E_{\mathrm{int}}} = \Bigl(\frac{9}{16}\Bigr)^{E_{\mathrm{int}}} && [\text{D.FR.0.5}, \text{T.QB.2.4}] \\ \alpha_{\mathrm{EM}}^{(3)} = \alpha_{\mathrm{EM}}^{(2)} &\wedge \bigl( \sum_{a=1}^{8} f_a T_a = c I_3 \iff c = 0 \wedge f = 0 \bigr) && [\text{T.BO.1.3}, \text{T.BO.2.1}] \quad \blacksquare \end{aligned}\]

T.FR.0.6 [\prec,\Delta\tau_{\mathrm{rt}},d]
Stmt: \Bigl( \forall \prec \subseteq \{e_1, r_1, e_2, r_2\}^2 : \bigl( e_1 \prec r_1 \wedge r_1 \prec e_2 \wedge e_2 \prec r_2 \wedge \forall x \neq y : x \prec y \vee y \prec x \bigr) \implies \prec \; = \bigl\{ (e_1, r_1), (e_1, e_2), (e_1, r_2), (r_1, e_2), (r_1, r_2), (e_2, r_2) \bigr\} \Bigr) \wedge \Bigl( d := \tfrac{1}{2}\Delta\tau_{\mathrm{rt}} \wedge \Delta\tau_{\mathrm{rt}} \in 2\tau \implies d \in \tau \Bigr) \wedge \Bigl( \neg\exists \tfrac{1}{2} \in \tau \wedge 2 \mid \Delta\tau_{\mathrm{rt}} \Bigr)
Proof:
\[\begin{aligned}
e_1 \prec r_1 \wedge r_1 \prec e_2 \wedge e_2 \prec r_2 &\implies e_1 \prec r_1 \prec e_2 \prec r_2 \wedge \bigl|\{ \prec \; : x \prec y \vee y \prec x \}\bigr| = \frac{4!}{4!} = 1 && [\text{D.FR.0.6}, \text{T.BT.1.1}] \\
\Delta\tau_{\mathrm{rt}} = d\tau_+ + d\tau_- \wedge d = \tfrac{1}{2}\Delta\tau_{\mathrm{rt}} &\implies d \in \tau \wedge \tfrac{1}{2}\Delta\tau_{\mathrm{rt}} \notin \tau \setminus \mathbb{Z} && [\text{D.FR.0.6}, \text{T.BT.1.1}] \quad \blacksquare
\end{aligned}

T.FR.0.7 [\mathcal{R}_o,d\tau_\pm,s,\widehat{\mathfrak{L}},\mathfrak{u}_\infty]
Stmt: \Bigl( g_{00} = -\Omega^2 \wedge s := \sqrt{g_{xx}}N^x \wedge \bigl( ds^2 = 0 \implies \Omega\,d\tau = \pm\sqrt{g_{xx}}\,(dx + N^x d\tau) \bigr) \implies |d\tau|_\pm = \frac{\sqrt{g_{xx}}\,dx}{\Omega \mp s} \Bigr) \wedge \Bigl( |d\tau|_+ + |d\tau|_- = \frac{2\sqrt{g_{xx}}\,dx\,\Omega}{\Omega^2 - s^2} \wedge |d\tau|_+ - |d\tau|_- = \frac{2\sqrt{g_{xx}}\,dx\,s}{\Omega^2 - s^2} \Bigr) \wedge \Bigl( s = 0 \iff |d\tau|_+ = |d\tau|_- \iff \mathcal{R}_o^1 = 0 \Bigr) \wedge \Bigl( \mathfrak{B}_\omega(\mathfrak{L}) \cong \{ U \subseteq \widehat{\mathfrak{L}} : U = \overline{U} = U^\circ \} \wedge \mathfrak{u}_\infty \notin \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} \Bigr)
Proof:
\[\begin{aligned}
\bar{g}_{00} = -1 \wedge g_{\mu\nu} = \Omega^2 \bar{g}_{\mu\nu} \wedge \bar{g}_{0i} = \varkappa N_i &\implies g_{00} = -\Omega^2 \wedge g_{0x} = \Omega^2 \varkappa N_x && [\text{D.QB.1.1}] \\
g_{00}d\tau^2 + 2g_{0x}d\tau\,dx + g_{xx}dx^2 = 0 &\implies \Omega\,d\tau = \pm\sqrt{g_{xx}}\,(dx + N^x d\tau) \implies d\tau \in \Bigl\{ \frac{\sqrt{g_{xx}}\,dx}{\Omega - s},\ -\frac{\sqrt{g_{xx}}\,dx}{\Omega + s} \Bigr\} && [\text{D.QB.1.1}, \text{D.FR.0.6}, \text{M.QB.2.2}] \\
\frac{\sqrt{g_{xx}}\,dx}{\Omega - s} + \frac{\sqrt{g_{xx}}\,dx}{\Omega + s} = \frac{2\sqrt{g_{xx}}\,dx\,\Omega}{\Omega^2 - s^2} &\wedge \frac{\sqrt{g_{xx}}\,dx}{\Omega - s} - \frac{\sqrt{g_{xx}}\,dx}{\Omega + s} = \frac{2\sqrt{g_{xx}}\,dx\,s}{\Omega^2 - s^2} && [\text{M.QB.2.2}] \\
s = 0 \iff |d\tau|_+ = |d\tau|_- \iff \mathcal{R}_o^1 = 0 &\wedge \mathfrak{u}_\infty \notin \{ \mathfrak{u}_e : e \in \mathbb{E}_{\mathfrak{L}} \} && [\text{D.FR.0.6}, \text{T.BT.2.1}] \quad \blacksquare
\end{aligned}

T.FR.0.8 [\mathfrak{R},q_{\mathrm{EM}},n_{E_{\mathcal{R}}},\ell,\mathfrak{u}_\infty]
Stmt: \Bigl( q(c, \sigma) = \tfrac{1}{2}(\sigma_{e_1} - \sigma_{e_k}) \wedge \mathrm{R}_1(\Sigma) = \sigma_{e_1} - \sigma_{e_k} \implies I_{o\leftarrow\Sigma} = \tfrac{1}{2}\,|\mathrm{R}_1(\Sigma)|\,\ln 2 \Bigr) \wedge \Bigl( \mathfrak{R} = \{ \mathrm{R}_1, \mathrm{R}_2, \mathrm{R}_3 \} \wedge \neg\exists\, r : r \notin \mathfrak{R} \implies |\mathfrak{R}| = 3 \Bigr) \wedge \Bigl( \forall \epsilon \in \{J^+, J^-\} : \ell(\epsilon) = 1 \wedge n_{\mathrm{in}} := n_{E_{\mathcal{R}}}(A) \wedge n_{\mathrm{out}} := n_{E_{\mathcal{R}}}(B) \implies I_{\mathrm{photon}} = \tfrac{1}{2}\,|\mathrm{R}_1|\,\ln 2 \Bigr) \wedge \Bigl( \lim_{n \to \infty} I_{\mathrm{radar}}(n) = I_{\mathrm{photon}} \Bigr) \wedge \Bigl( I_{o\leftarrow\Sigma} \le \min(\delta h, 4\delta\tau)\ln 2 \Bigr)
Proof:
\[\begin{aligned}
\mathrm{R}_1(\Sigma) = \sigma_{e_1} - \sigma_{e_k} \wedge \mathrm{R}_1 \in \mathfrak{R} &\implies I_{o\leftarrow\Sigma} = \tfrac{1}{2}|\mathrm{R}_1|\ln 2 && [\text{D.FR.0.1}, \text{D.QB.1.4}, \text{D.FR.0.6}] \\
\mathfrak{R} = \{ \mathrm{R}_1, \mathrm{R}_2, \mathrm{R}_3 \} \wedge \neg\exists\, r : r \notin \mathfrak{R} &\implies |\mathfrak{R}| = 3 && [\text{D.FR.0.6}, \text{D.FR.0.4}] \\
\ell(\epsilon) = 1 \wedge n_{\mathrm{in}} = n_{E_{\mathcal{R}}}(A) \wedge n_{\mathrm{out}} = n_{E_{\mathcal{R}}}(B) &\implies I_{\mathrm{photon}} = \tfrac{1}{2}|\mathrm{R}_1|\ln 2 && [\text{D.FR.0.6}, \text{D.QB.0.4}] \\
I_{\mathrm{radar}}(n) = \tfrac{1}{2}|\mathrm{R}_1|\ln 2 &\implies \lim_{n \to \infty} I_{\mathrm{radar}}(n) = \tfrac{1}{2}|\mathrm{R}_1|\ln 2 = I_{\mathrm{photon}} && [\text{D.FR.0.1}, \text{T.FR.0.7}] \\
s = 0 \wedge \mathfrak{u}_\infty \notin \{ \mathfrak{u}_e \} &\implies I_{o\leftarrow\Sigma} \le \min(\delta h, 4\delta\tau)\ln 2 && [\text{T.FR.0.1}, \text{T.BT.2.1}] \quad \blacksquare
\end{aligned}

T.FR.0.9 [\prec,e_j,r_j]
Stmt: \Bigl( \forall n \in \tau_+ : \Bigl( \bigwedge_{j=1}^{n} e_j \prec r_j \wedge \bigwedge_{j=1}^{n-1} r_j \prec e_{j+1} \Bigr) \implies e_1 \prec r_1 \prec e_2 \prec r_2 \prec \dots \prec e_n \prec r_n \Bigr) \wedge \Bigl( \forall n \in \tau_+ : \bigl|\bigl\{ \pi \in S(\{e_1, r_1, \dots, e_n, r_n\}) : \pi^{-1}(e_j) < \pi^{-1}(r_j) \wedge \pi^{-1}(r_j) < \pi^{-1}(e_{j+1}) \bigr\}\bigr| = 1 \Bigr) \wedge \Bigl( \forall n \in \tau_+ : (2n)! \ge 1 \Bigr)
Proof:
\[\begin{aligned}
e_j \prec r_j \wedge r_j \prec e_{j+1} \wedge e_{j+1} \prec r_{j+1} &\implies e_1 \prec r_1 \prec e_2 \prec r_2 \prec \dots \prec e_n \prec r_n \wedge \bigl|S(\cdot)\bigr| = (2n)! && [\text{T.FR.0.6}, \text{T.BT.1.1}] \\
\bigwedge_{j=1}^{n} \pi^{-1}(e_j) < \pi^{-1}(r_j) \wedge \bigwedge_{j=1}^{n-1} \pi^{-1}(r_j) < \pi^{-1}(e_{j+1}) &\implies \pi = (e_1, r_1, e_2, r_2, \dots, e_n, r_n) \iff \bigl|\{\pi\}\bigr| = \frac{(2n)!}{(2n)!} = 1 && [\text{T.FR.0.6}, \text{T.BT.1.1}] \quad \blacksquare
\end{aligned}

T.FR.0.10 [\mathcal{R}_o,d\tau_\pm,n,k]
Stmt: \Bigl( \mathcal{R}_o^0 = d \Bigr) \wedge \Bigl( \mathcal{R}_o^1 = \tfrac{1}{2}\bigl(|d\tau|_+ - |d\tau|_- \bigr) \wedge s = 0 \iff \mathcal{R}_o^1 = 0 \Bigr) \wedge \Bigl( \mathcal{R}_o^2 := \tfrac{1}{2}\bigl(\mathcal{R}_o^1(2) - \mathcal{R}_o^1(1)\bigr) \Bigr) \wedge \Bigl( \forall n, k \in \tau_+ : \bigl( n - k \ge k \iff n \ge 2k \bigr) \wedge \min\{ n \in \tau_+ : k \le \tfrac{n}{2} \} = 2k \Bigr) \wedge \Bigl( \forall t \in \tau : W_t = \sum_{j=0}^{n-1} \widehat{W}(j)\zeta^{jt} \Bigr)
Proof:
\[\begin{aligned}
\mathcal{R}_o^0 = d \wedge \mathcal{R}_o^1 = \tfrac{1}{2}(|d\tau|_+ - |d\tau|_-) &\wedge s = 0 \iff |d\tau|_+ = |d\tau|_- \iff \mathcal{R}_o^1 = 0 && [\text{T.FR.0.7}, \text{D.FR.0.6}] \\
n - k \ge k \iff n \ge 2k \wedge \min\{n : n \ge 2k\} = 2k &\implies \mathcal{R}_o^2 = \tfrac{1}{2}(\mathcal{R}_o^1(2) - \mathcal{R}_o^1(1)) && [\text{T.BT.1.1}] \\
\sum_{t} \zeta^{t(j-k)} = n \delta_{jk} &\implies \sum_{j} \widehat{W}(j)\zeta^{jt} = \tfrac{1}{n}\sum_{j}\sum_{s} W_s \zeta^{s(j-k)}\Big|_{k=t} = W_t && [\text{D.FR.0.7}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}

T.FR.0.11 [\zeta,\Phi_n,\widehat{W},W_t]
Stmt: \Bigl( \forall n \in \tau_{\ge 1} : \sum_{t=0}^{n-1} \zeta^{t(j-k)} = n\,\delta_{jk} \wedge \sum_{t=0}^{n-1} \zeta^t = 0 \Bigr) \wedge \Bigl( \widehat{W}(j) = \tfrac{1}{n}\sum_{t=0}^{n-1} W_t \zeta^{-jt} \implies W_t = \sum_{j=0}^{n-1} \widehat{W}(j)\zeta^{jt} \Bigr) \wedge \Bigl( \sum_{t=0}^{n-1} |W_t|^2 = n \sum_{j=0}^{n-1} |\widehat{W}(j)|^2 \Bigr) \wedge \Bigl( \Phi_n(\zeta) = 0 \Bigr)
Proof:
\[\begin{aligned}
\zeta^n = 1 \wedge \zeta \neq 1 &\implies \sum_{t=0}^{n-1} \zeta^t = \frac{1 - \zeta^n}{1 - \zeta} = 0 \wedge \sum_{t=0}^{n-1} \zeta^{t(j-k)} = \begin{cases} n & j = k \\ 0 & j \neq k \end{cases} && [\text{D.FR.0.7}, \text{M.QB.2.2}] \\
\sum_{t} |W_t|^2 = \sum_t W_t \overline{W_t} \wedge \overline{\zeta} = \zeta^{-1} &\implies \sum_t |W_t|^2 = \sum_{j,k} \widehat{W}(j)\overline{\widehat{W}(k)} \sum_t \zeta^{t(j-k)} = n \sum_j |\widehat{W}(j)|^2 && [\text{D.FR.0.7}, \text{M.QB.2.2}] \\
\zeta^n - 1 = 0 &\implies \Phi_n(\zeta) = 0 && [\text{D.FR.0.7}, \text{M.BT.2.2}] \quad \blacksquare
\end{aligned}

T.FR.0.12 [\mathfrak{R},I_{\mathrm{hid}},\gamma(o,\Sigma),A_\mu,F_{D^-}]
Stmt: \Bigl( |\mathfrak{R}| = 3 \Bigr) \wedge \Bigl( \forall \chi \in C^\infty(M) : I_{o\leftarrow\Sigma}\big|_{A_\mu + \nabla_\mu\chi} = I_{o\leftarrow\Sigma}\big|_{A_\mu} \Bigr) \wedge \Bigl( \gamma(o,\Sigma) \neq \gamma(o',\Sigma) \implies I_{o\leftarrow\Sigma} \neq I_{o'\leftarrow\Sigma} \Bigr) \wedge \Bigl( \mathcal{C}(\Sigma; C) = 0 \implies \mathrm{R}_3(\Sigma) = 0 \Bigr) \wedge \Bigl( \bigl|\{\gamma(o,\Sigma), A_\mu, F_{D^-}\}\bigr| = |\mathfrak{R}| = 3 \Bigr) \wedge \Bigl( \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \wedge w_{D^-} = 0 \wedge \operatorname{im}\varphi \cap \mathcal{K}^{(D^-)} = \{0\} \implies \neg\exists\, r : r \notin \mathfrak{R} \wedge r(F_{D^-}) \neq 0 \Bigr) \wedge \Bigl( I_{\mathrm{hid}} = E_{\mathrm{tot}} - E_{\mathrm{vis}} \wedge \neg\exists\, \chi : I_{\mathrm{hid}}\big|_{A_\mu + \nabla_\mu\chi} \neq I_{\mathrm{hid}}\big|_{A_\mu} \Bigr)
Proof:
\[\begin{aligned}
A_\mu' = A_\mu + \nabla_\mu\chi \wedge F'_{\mu\nu} = F_{\mu\nu} &\implies I_{o\leftarrow\Sigma}\big|_{A'} = I_{o\leftarrow\Sigma}\big|_{A} \wedge I_{\mathrm{hid}}\big|_{A'} = I_{\mathrm{hid}}\big|_{A} && [\text{T.BO.2.4}] \\
\gamma(o,\Sigma) = \gamma(o',\Sigma) \iff \mathrm{R}_1(o) = \mathrm{R}_1(o') &\implies I_{o\leftarrow\Sigma} \neq I_{o'\leftarrow\Sigma} && [\text{D.FR.0.1}, \text{T.FR.0.8}] \\
\mathcal{C}(\Sigma;C) = 0 \implies \mathrm{R}_3(\Sigma) = 0 \wedge \mathrm{R}_3 \in \mathfrak{R} &\implies \bigl|\{\gamma, A_\mu, F_{D^-}\}\bigr| = |\mathfrak{R}| = 3 && [\text{D.FR.0.4}, \text{T.FR.0.8}] \\
\forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \wedge w_{D^-} = 0 \wedge \operatorname{im}\varphi \cap \mathcal{K}^{(D^-)} = \{0\} &\implies \forall r : r(F_{D^-}) = 0 \implies \neg\exists\, r \notin \mathfrak{R} && [\text{T.BO.4.1}, \text{T.BO.5.2}] \quad \blacksquare
\end{aligned}

M.FR.1.1 [\mathrm{AL}]
Stmt: \forall F \subseteq K \subseteq L : [L : F] = [L : K] \cdot [K : F]
Proof: \[\begin{aligned} \dim_F K = n \wedge (f_1, \dots, f_n) \subseteq K \wedge \dim_K L = m \wedge (e_1, \dots, e_m) \subseteq L &\implies L = \Bigl\{ \sum_{i=1}^{m} \sum_{j=1}^{n} c_{ij}\, e_i f_j \Bigr\} && [\text{M.FR.1.1}] \\ \sum_{i=1}^{m} \Bigl( \sum_{j=1}^{n} c_{ij} f_j \Bigr) e_i = 0 &\implies \forall i : \sum_{j=1}^{n} c_{ij} f_j = 0 \implies \forall i, j : c_{ij} = 0 && [\text{M.FR.1.1}] \\ \dim_F L = m n = \dim_K L \cdot \dim_F K &\implies [L : F] = [L : K] \cdot [K : F] && [\text{M.FR.1.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1007/978-1-4613-0041-0

D.FR.1.1 [\tilde{\omega},\mathcal{U}^{\mathrm{spin}},\mu_{\mathrm{pole}}^2]
Type: e_a \in \mathcal{T}^1_0(M) \wedge \omega_\mu{}^{ab} \in \mathcal{T}^0_1(M) \wedge \mathcal{U}_c^{\mathrm{spin}} \in \mathrm{SU}(2) \wedge \Theta_R : \mathcal{P}_\circ \to \mathbb{R} \wedge \hat{\mu}, \hat{\mu}' \in \mathbb{R}_{>0} \wedge \mu_{\mathrm{pole}}^2 : \mathcal{P}_\circ \to \mathbb{R}_{\ge 0}
Sema:
g_{\mu\nu} e_a^\mu e_b^\nu = \delta_{ab} \wedge \omega_\mu{}^{ab} := e^a{}_\lambda \nabla_\mu e^{b\lambda} \wedge \tilde{\omega}_\mu := \tfrac{1}{4}\omega_\mu{}^{ab} \varepsilon_{abc} \sigma_c \wedge \mathcal{U}_c^{\mathrm{spin}} := \mathrm{P}\exp\Bigl( i \oint_c \tilde{\omega}_\mu\, dx^\mu \Bigr) \wedge \operatorname{tr}(\mathcal{U}_c^{\mathrm{spin}}) = 2\cos\Bigl(\frac{\Theta_R(c)}{2}\Bigr) \wedge \varTheta_c := \sum_{e \in c} \sqrt{\kappa_e} \wedge \ell_c := \mathfrak{h}\,\varTheta_c \wedge \mu_{\mathrm{pole}}^2(c) := \hat{\mu}'^2 \cdot 4\sin^2\Bigl(\frac{\Theta_R(c)}{4}\Bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.7.1}, \text{D.FR.0.6}

D.FR.1.2 [\Psi,\mathcal{U}^{(k)}]
Type: \Psi : \{ c \in \mathcal{P}_\circ : k(c) \in \tau \} \to \mathbf{Set} \wedge W_i^{(k)} \in \mathfrak{H}(\mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}})) \wedge \mathcal{U}_c^{(k)} \in \mathrm{End}(\mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}}))
Sema:
k(c) := \frac{\Theta_{\mathcal{P}}(c)}{2} \wedge \Psi(c) := \mathrm{Sym}^{k(c)}(\mathcal{H}_{\mathsf{v}}) \subseteq \mathcal{H}_{\mathsf{v}}^{\otimes k(c)} \wedge \mathcal{U}_c^{(k)} := (\mathcal{U}_c^{\mathrm{spin}})^{\otimes k(c)}\big|_{\mathrm{Sym}^{k(c)}(\mathcal{H}_{\mathsf{v}})} \wedge W_i^{(k)} := \sum_{r=1}^{k} I_2^{\otimes (r-1)} \otimes \tfrac{1}{2}\sigma_i \otimes I_2^{\otimes (k-r)}\big|_{\mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}})}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.1.7}, \text{D.QB.0.2}, \text{D.BO.0.5}, \text{D.BO.3.1}, \text{D.BO.3.2}

D.FR.1.3 [Q_\gamma,\operatorname{ind}_B,\operatorname{nul},P_\gamma]
Type: Q_\gamma : \Gamma(N_\gamma)^2 \to \mathbb{R} \wedge \operatorname{ind}_B, \operatorname{nul} : \mathcal{P}_\circ \to \tau \wedge P_\gamma \in \mathrm{Sp}(2(n-1), \mathbb{R})
Sema:
Q_\gamma(V, V) := \int_0^L \Bigl( |\nabla_{\dot{\gamma}} V|^2 - \langle R(V, \dot{\gamma})\dot{\gamma},\, V \rangle \Bigr) dt \wedge \operatorname{ind}_B(\gamma) := \max\{ \dim W : \forall V \in W \setminus \{0\} : Q_\gamma(V, V) < 0 \} \wedge \operatorname{nul}(\gamma) := \dim \ker Q_\gamma
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}

T.FR.1.1 [\Gamma,d_{12},\kappa_0]
Stmt: \Bigl( \Gamma = c_1 \sqcup P \sqcup c_2 \sqcup \bar{P} \in \mathcal{P}_\circ \wedge \mathrm{Hol}(\Gamma) = \mathrm{Hol}(c_1) = \mathrm{Hol}(c_2) = 1 \wedge \mathcal{P}(\Gamma) = \Gamma \implies d_{12} := \Theta(P) \in \mathbb{Z} \wedge k(\Gamma) = k(c_1) + k(c_2) + d_{12} \Bigr) \wedge \Bigl( \forall e \in P : \kappa_e \in \mathbb{Z}_{\ge 1} \wedge |P| = m \implies \ell(P)^2 \le m\, d_{12}\, \mathfrak{h}^2 \wedge \bigl( \ell(P)^2 = m\, d_{12}\, \mathfrak{h}^2 \iff \forall e, e' \in P : \kappa_e = \kappa_{e'} \bigr) \Bigr) \wedge \Bigl( \nabla_{\dot{x}}\dot{x} = 0 \implies \frac{d}{d\lambda}(g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu) = 0 \wedge \exists \kappa_0 \in \mathbb{Z} : \forall e \in \gamma : \kappa_e = \kappa_0 \Bigr)
Proof:
\[\begin{aligned}
\Theta(\Gamma) = 2k(c_1) + 2k(c_2) + 2\Theta(P) \in 2\mathbb{Z} &\implies \Theta(P) \in \mathbb{Z} \wedge k(\Gamma) = \frac{\Theta(\Gamma)}{2} = k(c_1) + k(c_2) + d_{12} && [\text{T.BO.0.12}] \\
\Bigl( \sum_{e \in P} \sqrt{\kappa_e} \Bigr)^2 \le m \sum_{e \in P} \kappa_e = m\, d_{12} &\implies \ell(P)^2 \le m\, d_{12}\, \mathfrak{h}^2 && [\text{D.FR.1.1}, \text{M.QB.2.2}] \\
\frac{d}{d\lambda}(g_{\mu\nu}\dot{x}^\mu\dot{x}^\nu) = 2 g_{\mu\nu}\dot{x}^\mu (\nabla_{\dot{x}}\dot{x})^\nu = 0 &\implies \exists \kappa_0 \in \mathbb{R} : \kappa_e = \kappa_0 + O(\mathfrak{h}) \implies \kappa_e = \kappa_0 \in \mathbb{Z} && [\text{T.BO.0.7}, \text{M.BO.0.1}] \quad \blacksquare
\end{aligned}\]

T.FR.1.2 [\mu_{\mathrm{pole}}^2,\mathbb{Q}(\sqrt{2},\sqrt{3},\cos\tfrac{\pi}{10})]
Stmt: \Bigl( \forall U = \cos\phi\, I_2 + i\sin\phi\,(\hat{n}\cdot\vec{\sigma}) \in \mathrm{SU}(2), \forall v \in \mathbb{C}^2 : \|v\| = 1 \implies \|(U - I_2)v\|^2 = 2 - 2\cos\phi = 4\sin^2\Bigl(\frac{\phi}{2}\Bigr) \Bigr) \wedge \Bigl( U = e^{iX} \wedge X = \vec{x}\cdot\vec{\sigma} \implies \|(U - I_2)v\|^2 = \|Xv\|^2 + O(|x|^4) \Bigr) \wedge \Bigl( \mu_{\mathrm{pole}}^2 = \hat{\mu}^2 \ell_c^2 G(c) \wedge \mu_{\mathrm{hid}} = \frac{L\ln 2}{\mathfrak{h}} \implies \frac{\mu_{\mathrm{pole}}^2}{\mu_{\mathrm{hid}}^2} = \frac{\hat{\mu}^2 \mathfrak{h}^4 G(c)}{(\ln 2)^2}\Bigl(\frac{\varTheta_c}{L}\Bigr)^2 \le \frac{\hat{\mu}^2 \mathfrak{h}^4 G(c)}{(\ln 2)^2}\bar{\kappa}(c) \Bigr) \wedge \Bigl( \bigl[ \mathbb{Q}\bigl(\sqrt{2}, \sqrt{3}, \cos\tfrac{\pi}{10}\bigr) : \mathbb{Q} \bigr] = 16 \Bigr)
Proof:
\[\begin{aligned}
(U - I_2)^\dagger (U - I_2) = 2I_2 - (U + U^\dagger) = (2 - 2\cos\phi) I_2 &\implies \|(U - I_2)v\|^2 = 2 - 2\cos\phi = 4\sin^2\Bigl(\frac{\phi}{2}\Bigr) && [\text{M.BT.3.1}, \text{M.QB.2.2}] \\
X^2 = |x|^2 I_2 \implies 2 - 2\cos|x| = |x|^2 + O(|x|^4) &= \|Xv\|^2 + O(|x|^4) && [\text{M.BT.3.1}, \text{M.QB.2.2}] \\
\frac{\hat{\mu}^2 (\mathfrak{h}\varTheta_c)^2 G(c)}{(L\ln 2/\mathfrak{h})^2} = \frac{\hat{\mu}^2 \mathfrak{h}^4 G(c)}{(\ln 2)^2}\Bigl(\frac{\varTheta_c}{L}\Bigr)^2 &\wedge \varTheta_c^2 \le L\,\Theta(c) \implies \Bigl(\frac{\varTheta_c}{L}\Bigr)^2 \le \bar{\kappa}(c) && [\text{D.FR.1.1}, \text{D.BO.0.5}, \text{M.QB.2.2}] \\
y := 2\cos\tfrac{\pi}{10} \implies y^4 - 5y^2 + 5 = 0 \wedge \sqrt{5} \notin \mathbb{Q}(\sqrt{2}, \sqrt{3}) &\implies \bigl[\mathbb{Q}(\sqrt{2}, \sqrt{3}, y) : \mathbb{Q}\bigr] = 4 \cdot 4 = 16 && [\text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.FR.1.3 [\Psi,W_i^{(k)},\mu_{\mathrm{pole}}^2(m)]
Stmt: \Bigl( \bigl( R : \mathbb{Z} \to \tfrac{1}{2}\mathbb{Z} \wedge \forall a,b : R(a + b) = R(a) + R(b) \wedge R(1) = \tfrac{1}{2} \bigr) \iff \forall k \in \mathbb{Z} : R(k) = \frac{k}{2} \Bigr) \wedge \Bigl( \bigl[ k(c) \bigr] = +1 \neq 0 = \bigl[ \Theta_R(c) \bigr] \Bigr) \wedge \Bigl( \forall k \in \tau : \dim_{\mathbb{C}} \mathrm{Sym}^k(\mathcal{H}_{\mathsf{v}}) = k + 1 \wedge \sum_{i=1}^{3} \bigl(W_i^{(k)}\bigr)^2 = \frac{k}{2}\Bigl(\frac{k}{2} + 1\Bigr) I_{k+1} \Bigr) \wedge \Bigl( \operatorname{spec}\bigl(\mathcal{U}_c^{(k)}\bigr) = \bigl\{ e^{i m \Theta_R(c) / 2} : m \in \{k, k-2, \dots, -k\} \bigr\} \wedge \forall m : \bigl\|(\mathcal{U}_c^{(k)} - I_{k+1})\psi_m\bigr\|^2 = 4\sin^2\Bigl(\frac{m\,\Theta_R(c)}{4}\Bigr) \Bigr) \wedge \Bigl( \mathrm{Sym}^{k_1}(\mathcal{H}_{\mathsf{v}}) \otimes \mathrm{Sym}^{k_2}(\mathcal{H}_{\mathsf{v}}) \cong \bigoplus_{j = |k_1 - k_2|/2}^{(k_1 + k_2)/2} \mathrm{Sym}^{2j}(\mathcal{H}_{\mathsf{v}}) \Bigr)
Proof:
\[\begin{aligned}
R(a + b) = R(a) + R(b) \wedge R(1) = \tfrac{1}{2} &\iff \forall k \in \mathbb{Z} : R(k) = k R(1) = \frac{k}{2} && [\text{M.FR.1.1}] \\
k(c) = \frac{1}{2\mathfrak{h}^2}\oint_c ds^2 \implies [k(c)] = -2[\mathfrak{h}] = +1 &\wedge [\Theta_R(c)] = 0 && [\text{T.BO.0.11}, \text{D.FR.1.1}] \\
\sum_{i=1}^{3} \bigl(W_i^{(k)}\bigr)^2 = \frac{k}{2}\Bigl(\frac{k}{2} + 1\Bigr) I_{k+1} &\wedge \operatorname{spec}\bigl(\mathcal{U}_c^{(k)}\bigr) = \{ e^{i m \Theta_R / 2} \} && [\text{D.FR.1.2}, \text{M.BO.1.2}] \\
|e^{i m \Theta_R / 2} - 1|^2 = 2 - 2\cos\Bigl(\frac{m\Theta_R}{2}\Bigr) &= 4\sin^2\Bigl(\frac{m\Theta_R}{4}\Bigr) && [\text{T.FR.1.2}, \text{M.QB.2.2}] \\
\mathrm{Sym}^{k_1}(\mathbb{C}^2) \otimes \mathrm{Sym}^{k_2}(\mathbb{C}^2) &\cong \bigoplus_{j = |k_1 - k_2|/2}^{(k_1 + k_2)/2} \mathrm{Sym}^{2j}(\mathbb{C}^2) && [\text{M.BO.1.2}] \quad \blacksquare
\end{aligned}\]

T.FR.1.4 [\iota_\Sigma^{\mathrm{cor}},\iota_\Sigma^{\mathrm{sep}}]
Stmt: \Bigl( \forall N \ge 4, \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}\bigl(\mathfrak{su}(N),\, \mathcal{K}_{\mathrm{pair}}^{\mathrm{obs}} \oplus \mathcal{K}_{\mathrm{stack}}^{\mathrm{obs}}\bigr) : \varphi = 0 \Bigr) \wedge \Bigl( \forall w \in \mathcal{Q} : n_{E_{\mathcal{R}}}(w) = 3 \implies \iota_3\bigl(\tfrac{1}{2}(\lambda_1 + i\lambda_2)\bigr) = E_{12} \Bigr) \wedge \Bigl( \dim_{\mathbb{R}} \mathcal{K}^{(\mathrm{EM})} = 1 \implies \dim_{\mathbb{R}} \operatorname{im}(\iota_\Sigma^{\mathrm{sep}}) = 1 \Bigr)
Proof:
\[\begin{aligned}
\dim\mathcal{K}_{\mathrm{pair}}^{\mathrm{obs}} = 5 + 1 + 3 = 9 \wedge \dim\mathcal{K}_{\mathrm{stack}}^{\mathrm{obs}} = 1 + 8 = 9 &\wedge [\mathcal{K}_{\mathrm{pair}}^{\mathrm{obs}}, \mathcal{K}_{\mathrm{stack}}^{\mathrm{obs}}] = \{0\} && [\text{T.QB.1.4}, \text{T.FR.0.4}] \\
N \ge 4 \implies \dim\mathfrak{su}(N) = N^2 - 1 \ge 15 > 9 &\wedge \forall I \triangleleft \mathfrak{su}(N) : (I = \{0\} \vee I = \mathfrak{su}(N)) \implies \varphi = 0 && [\text{M.BO.1.2}, \text{T.BO.4.1}] \\
\tfrac{1}{2}(\lambda_1 + i\lambda_2) = \tfrac{1}{2}\bigl((E_{12} + E_{21}) + (E_{12} - E_{21})\bigr) = E_{12} &\wedge \dim\mathcal{K}^{(\mathrm{EM})} = 1 \implies \dim\operatorname{im}(\iota_\Sigma^{\mathrm{sep}}) = 1 && [\text{D.BO.1.2}, \text{T.BO.2.1}] \quad \blacksquare
\end{aligned}\]

T.FR.1.5 [\operatorname{ind}_B,P_\gamma]
Stmt: \Bigl( M_0 := S^2(R) \times S^1(2R) \wedge \gamma_A(t) := (\cos\tfrac{t}{R}, \sin\tfrac{t}{R}, 0, 0)\ (t \in [0, 4\pi R]) \wedge \gamma_B(t) := (0, 0, 1, \tfrac{t}{2R})\ (t \in [0, 4\pi R]) \implies \ell(\gamma_A) = \ell(\gamma_B) = 4\pi R \wedge \operatorname{ind}_B(\gamma_A) = 3 \neq 0 = \operatorname{ind}_B(\gamma_B) \wedge \operatorname{nul}(\gamma_A) = 4 \wedge \operatorname{nul}(\gamma_B) = 3 \wedge P_{\gamma_A} = I_2 \wedge P_{\gamma_B} = \begin{pmatrix} 1 & 4\pi R \\ 0 & 1 \end{pmatrix} \wedge \bigl( \mathfrak{h} = \tfrac{2\pi R}{N} \implies w(\gamma_A) = w(\gamma_B) = +1 \bigr) \Bigr) \wedge \Bigl( M \cong S^2 \wedge K \ge 0 \wedge K \not\equiv 0 \implies \forall \gamma \in \mathcal{P}_\circ(M) : (\nabla_{\dot{\gamma}}\dot{\gamma} = 0 \implies \operatorname{ind}_B(\gamma) \ge 1) \Bigr)
Proof:
\[\begin{aligned}
\ell(\gamma_A) = 2(2\pi R) = 4\pi R = \ell(\gamma_B) &\wedge \lambda_n(\gamma_A) = \Bigl(\frac{n^2}{4} - 1\Bigr)\frac{1}{R^2} \implies \operatorname{ind}_B(\gamma_A) = |\{ n \in \mathbb{Z} : |n| < 2 \}| = 3 && [\text{D.FR.1.3}, \text{M.BO.0.1}] \\
R(\cdot, \dot{\gamma}_B)\dot{\gamma}_B = 0 &\implies Q_{\gamma_B}(V, V) = \int_0^{4\pi R} |V'|^2 dt \ge 0 \implies \operatorname{ind}_B(\gamma_B) = 0 \wedge P_{\gamma_B} = \begin{pmatrix} 1 & 4\pi R \\ 0 & 1 \end{pmatrix} && [\text{D.FR.1.3}, \text{M.BO.0.1}] \\
\mathfrak{h} = \frac{2\pi R}{N} \implies \delta h = \Theta = 2N \in 2\mathbb{Z} \wedge \sigma \equiv +1 &\implies w(\gamma_A) = (-1)^{2N} = +1 = w(\gamma_B) && [\text{D.QB.1.6}, \text{T.BO.0.12}] \\
M \cong S^2 \wedge K \ge 0 \wedge K \not\equiv 0 &\implies \forall \gamma : (\nabla_{\dot{\gamma}}\dot{\gamma} = 0 \implies \operatorname{ind}_B(\gamma) \ge 1) && [\text{M.BO.0.1}] \quad \blacksquare
\end{aligned}\]

D.FR.2.1 [\Gamma_S,Z_\Gamma,B_\Gamma,F_\Gamma,p^*_\Gamma]
Type: E_{\mathrm{dir}}(\Gamma) \subseteq \mathbb{V}^2 \setminus \Delta_{\mathbb{V}} \wedge \operatorname{cov}_R : E_{\mathrm{dir}}(\Gamma) \to \{0,1,2\} \wedge Z_\Gamma \in \mathbb{Z} \wedge B_\Gamma, F_\Gamma, L_\Gamma : [0,1] \to [0,1] \wedge p^*_\Gamma \in (0,1)
Sema:
\mathcal{C}_R := \{ v \in V_\Gamma : \tau_R(v) = (1,1) \} \wedge \operatorname{cov}_R(e) := |\{ s(e), t(e) \} \cap \mathcal{C}_R| \wedge Z_\Gamma := \sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} \sum_{\sigma \in \{\pm 1\}^R} (-1)^{|R|} \Bigl( \prod_{e \in R} \sigma_e \Bigr) (-1)^{\aleph(\sigma, R)} \wedge B_\Gamma(p) := \sum_{R : \forall v : k_v(R) \le 3} p^{|R|} (1 - p)^{|E_{\mathrm{dir}}(\Gamma)| - |R|} \wedge F_\Gamma(p) := p^{|E_{\mathrm{dir}}(\Gamma)|} \wedge L_\Gamma(p) := 1 - B_\Gamma(p) \wedge B_\Gamma(p^*_\Gamma) := F_\Gamma(p^*_\Gamma)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.QB.0.5}, \text{D.QB.1.4}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.FR.0.6}

D.FR.2.2 [Z_\Gamma^{E1},Z_\Gamma^{E2},\Omega_{\mathcal{O}},\mu_A,\mu_B]
Type: N_{E1}, N_{E2} : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \tau \wedge Z_\Gamma^{E1}, Z_\Gamma^{E2} \in \mathbb{Z} \wedge \Omega_{\mathcal{O}} \in \tau_+ \wedge \mu_A, \mu_B \in \mathbb{R}
Sema:
N_{E1}(R) := \bigl|\{ D : R = \bigsqcup_{c \in D} E(c) \wedge \forall c \in D : (|E(c)| = 2 \wedge s(c) \neq t(c)) \}\bigr| \wedge R_{\mathrm{hh}} := \{ e \in R : \{s(e), t(e)\} \cap \mathcal{C}_R = \emptyset \} \wedge N_{E2}(R) := N_{E1}(R_{\mathrm{hh}}) \cdot \mathbf{1}_{\forall e \in R : \operatorname{cov}_R(e) \le 1} \cdot \mathbf{1}_{\forall v \in \mathcal{C}_R : s(e_\leftarrow(v)) \neq t(e_\rightarrow(v))} \wedge Z_\Gamma^{E1} := \sum_R N_{E1}(R)\, 2^{|R|} \wedge Z_\Gamma^{E2} := \sum_R N_{E2}(R)\, 2^{|R|} \wedge \Omega_{\mathcal{O}} := |\operatorname{Aut}(\Gamma) \cdot R| \wedge \mu_A(\mathcal{O}) := \frac{|R| \ln 2}{\mathfrak{h}} \wedge \mu_B(\mathcal{O}) := \frac{(|R| - \alpha \ln \Omega_{\mathcal{O}})\ln 2}{\mathfrak{h}}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.3.5}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.FR.0.6}, \text{D.FR.2.1}

T.FR.2.1 [\Sigma_{P_n},\bar{K}A]
Stmt: \Bigl( \forall n \ge 3 : \mu_{\mathrm{hid}}(\Sigma_{P_n}) = \frac{2n\ln 2}{\mathfrak{h}} \wedge \beta_1(\Sigma_{P_n}) = n + 1 \Bigr) \wedge \Bigl( \sum_{i=1}^{n} \alpha_i = (n - 2)\pi + \bar{K} A \wedge (\forall i : \alpha_i < \pi) \implies \bar{K} A < 2\pi \Bigr) \wedge \Bigl( \forall n \in \tau_+ : f_{\mathrm{adm}}(n + 1, p) = f_{\mathrm{adm}}(n, p) - \binom{n}{3} p^4 (1 - p)^{n - 3} \Bigr)
Proof:
\[\begin{aligned}
|E_{\mathrm{dir}}(P_n)| = 2n \wedge |V(P_n)| = n &\implies \mu_{\mathrm{hid}}(\Sigma_{P_n}) = \frac{2n\ln 2}{\mathfrak{h}} \wedge \beta_1(\Sigma_{P_n}) = 2n - n + 1 = n + 1 && [\text{T.FR.0.2}, \text{M.BO.1.2}] \\
\sum_{i=1}^{n} (\pi - \alpha_i) + \bar{K} A = 2\pi &\implies \sum_{i=1}^{n} \alpha_i = (n - 2)\pi + \bar{K} A < n\pi \implies \bar{K} A < 2\pi && [\text{M.BO.0.1}] \\
\mathbb{P}(\mathrm{Bin}(n+1, p) \le 3) &= \mathbb{P}(\mathrm{Bin}(n, p) \le 3) - p\,\mathbb{P}(\mathrm{Bin}(n, p) = 3) = f_{\mathrm{adm}}(n, p) - \binom{n}{3} p^4 (1 - p)^{n - 3} && [\text{D.BO.4.1}, \text{M.BO.4.1}] \quad \blacksquare
\end{aligned}\]

T.FR.2.2 [Z_\Gamma,\operatorname{cov}_R]
Stmt: \Bigl( \forall v \in \mathcal{C}_R : (-1)^{\aleph_v} = \sigma_{e_\leftarrow(v)} \sigma_{e_\rightarrow(v)} \Bigr) \wedge \Bigl( \sum_{\sigma \in \{\pm 1\}^R} (-1)^{|R|} \Bigl(\prod_{e \in R} \sigma_e\Bigr) (-1)^{\aleph(\sigma, R)} = \begin{cases} 4^{|\mathcal{C}_R|} & \forall e \in R : \operatorname{cov}_R(e) = 1 \\ 0 & \exists e \in R : \operatorname{cov}_R(e) \in \{0, 2\} \end{cases} \Bigr) \wedge \Bigl( Z_{\mathrm{byp}}^{\pm}(v, n_{\mathrm{in}}, n_{\mathrm{out}}) = 1 + 4 n_{\mathrm{in}} n_{\mathrm{out}} \wedge Z_{\mathrm{lock}}^{\pm}(v) = 0 \Bigr) \wedge \Bigl( Z_{\mathrm{byp}}^{\pm}(K_4) = 1057 \wedge Z_{\mathrm{lock}}^{\pm}(K_4) = 448 \wedge Z_{\mathrm{byp}}^{\pm}(Q_3) = 1109313 \wedge Z_{\mathrm{lock}}^{\pm}(Q_3) = 1150848 \Bigr)
Proof:
\[\begin{aligned}
\sigma_\leftarrow, \sigma_\rightarrow \in \{\pm 1\} &\implies (-1)^{|\sigma_\rightarrow - \sigma_\leftarrow|/2} = \sigma_\leftarrow \sigma_\rightarrow && [\text{D.QB.1.4}, \text{T.QB.0.13}] \\
w(R, \sigma) = (-1)^{|R|} \prod_{e \in R} \sigma_e^{1 + \operatorname{cov}_R(e)} &\implies \Bigl( \exists e : \operatorname{cov}_R(e) \in \{0,2\} \implies \sum_\sigma w = 0 \Bigr) \wedge \Bigl( \forall e : \operatorname{cov}_R(e) = 1 \implies |R| = 2|\mathcal{C}_R| \wedge \sum_\sigma w = 2^{2|\mathcal{C}_R|} = 4^{|\mathcal{C}_R|} \Bigr) && [\text{D.FR.2.1}, \text{M.BO.1.1}] \\
\mathcal{Z}_{K_4}(y) = 1 + 24y + 72y^2 + 4y^3 &\implies Z_{\mathrm{byp}}^{\pm}(K_4) = 1 + 96 + 960 = 1057 \wedge Z_{\mathrm{lock}}^{\pm}(K_4) = 192 + 256 = 448 && [\text{D.FR.2.1}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.FR.2.3 [p^*_\Gamma,p^*_\infty]
Stmt: \Bigl( \max_{v \in V_\Gamma} n(v) \ge 4 \implies \exists!\, p^*_\Gamma \in (0, 1) : B_\Gamma(p^*_\Gamma) = F_\Gamma(p^*_\Gamma) \Bigr) \wedge \Bigl( \lim_{n \to \infty} p^*_{P_n} = \sqrt{\frac{2}{3}} \Bigr)
Proof:
\[\begin{aligned}
B_\Gamma(0) - F_\Gamma(0) = 1 > 0 \wedge B_\Gamma(1) - F_\Gamma(1) = -1 < 0 &\wedge B_\Gamma'\big|_{(0,1)} < 0 < F_\Gamma'\big|_{(0,1)} \implies \exists!\, p^*_\Gamma \in (0, 1) && [\text{D.FR.2.1}, \text{M.QB.2.2}] \\
\lambda_{\max}(s) = s^2 \wedge s^2 - 4s - 2 = 0 &\implies s = 2 + \sqrt{6} \implies p^*_\infty = \frac{s}{1 + s} = \frac{2 + \sqrt{6}}{3 + \sqrt{6}} = \sqrt{\frac{2}{3}} && [\text{M.BT.3.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.FR.2.4 [\partial_2,Z_1,\mathrm{Cut}]
Stmt: \Bigl( \partial_2 : \mathbb{F}_2^F \to \mathbb{F}_2^E \implies \operatorname{im}(\partial_2) = Z_1 = \ker(\partial_1) \wedge \ker(\partial_2) = \Bigl\{ 0, \sum_{f} f \Bigr\} \wedge \forall z \in Z_1 : |\partial_2^{-1}(z)| = 2 \Bigr) \wedge \Bigl( q := 1 - 2p \wedge j := \dim_{\mathbb{F}_2}(Z_1 \cap \mathrm{Cut}) \implies \mathbb{P}_p(R \in Z_1) = 2^{-(V-1)} \sum_{c \in \mathrm{Cut}} q^{|c|} \wedge \mathbb{P}_p(R \in Z_1 + \mathrm{Cut}) = 2^{-j} \sum_{u \in Z_1 \cap \mathrm{Cut}} q^{|u|} \Bigr)
Proof:
\[\begin{aligned}
\dim\operatorname{im}(\partial_2) = F - 1 = \beta_1 = \dim Z_1 \wedge \operatorname{im}(\partial_2) \subseteq Z_1 &\implies \operatorname{im}(\partial_2) = Z_1 \wedge |\ker(\partial_2)| = 2 && [\text{M.BT.3.1}, \text{M.BO.1.2}] \\
Z_1 = \mathrm{Cut}^\perp \wedge (Z_1 + \mathrm{Cut})^\perp = Z_1 \cap \mathrm{Cut} &\implies \mathbb{P}_p(R \in C^\perp) = \frac{1}{|C|} \sum_{c \in C} (1 - 2p)^{|c|} && [\text{M.BO.1.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.FR.2.5 [N_{E1},N_{E2}]
Stmt: \Bigl( \forall R \subseteq E_{\mathrm{dir}}(\Gamma) : N_{E2}(R) \le N_{E1}(R) \Bigr) \wedge \Bigl( \mathcal{C}_R = \emptyset \implies N_{E2}(R) = N_{E1}(R) \Bigr) \wedge \Bigl( N_{E1}\bigl(E_{\mathrm{dir}}(P_L)\bigr) = \begin{cases} 4 & L \in 2\mathbb{Z} \\ 0 & L \in 2\mathbb{Z} + 1 \end{cases} \Bigr) \wedge \Bigl( \sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} 2^{|R|} = 3^{|E_{\mathrm{dir}}(\Gamma)|} \Bigr)
Proof:
\[\begin{aligned}
M \mapsto \bigl\{ \{e_\leftarrow(v), e_\rightarrow(v)\} : v \in \mathcal{C}_R \bigr\} \sqcup D_{R_{\mathrm{hh}}} &\implies N_{E2}(R) \le N_{E1}(R) \wedge (\mathcal{C}_R = \emptyset \implies R_{\mathrm{hh}} = R \implies N_{E2}(R) = N_{E1}(R)) && [\text{D.FR.2.2}, \text{M.BO.1.1}] \\
E_{\mathrm{dir}}(P_L) = E_+ \sqcup E_- \wedge |E_+| = |E_-| = L &\implies \bigl( L \in 2\mathbb{Z} \implies N_{E1}(E_{\mathrm{dir}}(P_L)) = 2 \cdot 2 = 4 \bigr) \wedge \bigl( L \in 2\mathbb{Z} + 1 \implies N_{E1}(E_{\mathrm{dir}}(P_L)) = 0 \bigr) && [\text{D.FR.2.2}, \text{M.BO.1.1}] \\
\sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} 2^{|R|} &= \sum_{k=0}^{|E_{\mathrm{dir}}|} \binom{|E_{\mathrm{dir}}|}{k} 2^k = (1 + 2)^{|E_{\mathrm{dir}}|} = 3^{|E_{\mathrm{dir}}(\Gamma)|} && [\text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.FR.2.6 [\mu_A,|\mathcal{C}_R|]
Stmt: \Bigl( \forall R \subseteq E_{\mathrm{dir}}(\Gamma) : (\forall e \in R : \operatorname{cov}_R(e) = 1) \implies |R| = 2|\mathcal{C}_R| \wedge |\mathcal{C}_R| \le |V_\Gamma| \wedge \Bigl( \forall v : k_v(R) \le 3 \implies |\mathcal{C}_R| \le \frac{3|V_\Gamma|}{4} \Bigr) \Bigr) \wedge \Bigl( \forall \mathcal{O}_1, \mathcal{O}_2 : \frac{\mu_A(\mathcal{O}_2)}{\mu_A(\mathcal{O}_1)} \le |V_\Gamma| \Bigr)
Proof:
\[\begin{aligned}
2|R| = \sum_{v \in V_\Gamma} k_v(R) \le 3|V_\Gamma| \wedge |R| = 2|\mathcal{C}_R| &\implies |\mathcal{C}_R| \le \frac{3|V_\Gamma|}{4} \wedge |\mathcal{C}_R| \le |V_\Gamma| && [\text{D.FR.2.1}, \text{T.FR.2.2}] \\
|\mathcal{C}_R| \ge 1 &\implies \frac{\mu_A(\mathcal{O}_2)}{\mu_A(\mathcal{O}_1)} = \frac{|\mathcal{C}_{R_2}|}{|\mathcal{C}_{R_1}|} \le |V_\Gamma| && [\text{D.FR.2.2}] \quad \blacksquare
\end{aligned}\]

D.FR.3.1 [S_w,M_w,\iota_\Phi,\mathrm{Cov}]
Type: \mathrm{Cov} \subseteq \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \wedge S_w : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \mathbb{Q}_{\ge 0} \wedge M_w : \mathfrak{G}_{<\omega} \to \mathbb{R}_{\ge 0} \wedge \iota_\Phi : \Phi_0 \to \Phi_0
Sema:
\bigl( R \in \mathrm{Cov}(\Gamma) :\iff \forall e \in R : \operatorname{cov}_R(e) = 1 \bigr) \wedge S_w(R) := \sum_{v \in V_\Gamma} w(\tau_R(v))\, \partial_R^{\rightarrow}(v) \wedge M_w(\Gamma) := \frac{\sum_{R \in \mathrm{Cov}(\Gamma)} 16^{|\mathcal{C}_R|} S_w(R)}{\sum_{R \in \mathrm{Cov}(\Gamma)} 16^{|\mathcal{C}_R|}} \ln 2 \wedge \iota_\Phi(\alpha) := \pi - \alpha
Basis: \text{A.2}, \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.1.1}, \text{D.BT.1.3}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.4}, \text{D.QB.0.5}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.0.6}

T.FR.3.1 [\mathrm{Ad}_{\mathbb{S}},\mathfrak{su}(3)]
Stmt: \Bigl( \Sigma^2 = 3 E_0 - 2\Sigma \wedge \bigl\{ (\lambda_J, \lambda_K, \lambda_W, \lambda_\Sigma, \lambda_E) \in \{\pm 1\}^5 : \mathrm{Inv}(\text{T.QB.0.4}, \text{T.QB.0.5}, \text{T.QB.0.6}, \text{T.QB.0.7}, \Sigma^2 = 3E_0 - 2\Sigma) \bigr\} = \{ (1,1,1,1,1), (-1,-1,1,1,1) \} \cong \mathbb{Z}_2 \Bigr) \wedge \Bigl( H_1 := E_{11} - E_{22} \wedge H_2 := E_{22} - E_{33} \implies [H_1, H_2] = 0 \wedge \Delta(\mathfrak{su}(3)) = \pm\{ (2,-1), (1,1), (-1,2) \} \wedge \det\bigl(\operatorname{tr}(\operatorname{ad}_{B_a}\operatorname{ad}_{B_b})\bigr)_{a,b=1}^{8} \neq 0 \Bigr)
Proof:
\[\begin{aligned}
\Sigma^2 = \Bigl(\sum_{i=1}^{3} \sigma_i \otimes \sigma_i\Bigr)^2 &= 3 E_0 - 2\Sigma \wedge (\lambda_\Sigma \Sigma)^2 = 3 E_0 - 2\lambda_\Sigma \Sigma \implies \lambda_\Sigma = 1 && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
\lambda_\Sigma \lambda_J = \lambda_K \wedge \lambda_J \lambda_K = \lambda_E = \lambda_\Sigma \wedge \lambda_W = \lambda_J^2 = \lambda_W^2 &\implies \lambda \in \{ (1,1,1,1,1), (-1,-1,1,1,1) \} = \{ \mathrm{id}, \mathrm{Ad}_{\mathbb{S}} \} && [\text{T.QB.0.5}, \text{T.QB.0.6}, \text{T.QB.0.7}, \text{T.BO.3.1}] \\
[H_1, E_{12}] = 2 E_{12} \wedge [H_2, E_{12}] = -E_{12} &\implies \Delta(\mathfrak{su}(3)) = \pm\{ (2,-1), (1,1), (-1,2) \} \wedge \det K \neq 0 && [\text{T.BO.1.1}, \text{T.BO.1.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.FR.3.2 [\lambda_2/\lambda_1,v(R^{\mathrm{T}})]
Stmt: \Bigl( \forall e \neq e' \in E_{\mathrm{dir}}(\Gamma) : \mathbb{E}_{\mu_p}[x_e x_{e'}] - \mathbb{E}_{\mu_p}[x_e]\mathbb{E}_{\mu_p}[x_{e'}] = 0 \Bigr) \wedge \Bigl( \lambda_{1,2} := \frac{3 \pm \sqrt{21}}{2} \implies \frac{\lambda_2}{\lambda_1} = \frac{\sqrt{21} - 5}{2} < 0 \Bigr) \wedge \Bigl( \forall R \subseteq E_{\mathrm{dir}}(\Gamma) : v_\Gamma(R^{\mathrm{T}}) = v_\Gamma(R) \wedge \Bigl( \forall f : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \mathbb{R} : (\forall R : f(R^{\mathrm{T}}) = -f(R)) \implies \sum_R v_\Gamma(R) f(R) = 0 \Bigr) \Bigr)
Proof:
\[\begin{aligned}
\mu_p = \bigotimes_{e \in E_{\mathrm{dir}}(\Gamma)} \mathrm{Ber}(p) &\implies \forall e \neq e' : \mathbb{E}_{\mu_p}[x_e x_{e'}] = p^2 = \mathbb{E}_{\mu_p}[x_e]\mathbb{E}_{\mu_p}[x_{e'}] && [\text{M.BO.4.1}] \\
\frac{3 - \sqrt{21}}{3 + \sqrt{21}} &= \frac{(3 - \sqrt{21})^2}{9 - 21} = \frac{30 - 6\sqrt{21}}{-12} = \frac{\sqrt{21} - 5}{2} < 0 && [\text{T.FR.2.3}, \text{M.FR.1.1}] \\
\tau_{R^{\mathrm{T}}}(v) = (\partial_R^{\rightarrow}(v), \partial_R^{\leftarrow}(v)) \implies |\mathcal{C}_{R^{\mathrm{T}}}| = |\mathcal{C}_R| &\wedge \operatorname{cov}_{R^{\mathrm{T}}}(e^{\mathrm{T}}) = \operatorname{cov}_R(e) \implies v_\Gamma(R^{\mathrm{T}}) = v_\Gamma(R) && [\text{D.BT.0.8}, \text{T.FR.2.2}] \\
\sum_R v_\Gamma(R) f(R) &= \tfrac{1}{2}\sum_R \bigl( v_\Gamma(R) f(R) + v_\Gamma(R^{\mathrm{T}}) f(R^{\mathrm{T}}) \bigr) = 0 && [\text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.FR.3.3 [M_w,c_w]
Stmt: \Bigl( \forall R \in \mathrm{Cov}(\Gamma) : S_{\mathbf{1}}(R) = |R| \wedge S_{\mathbf{1}_{(1,1)}}(R) = |\mathcal{C}_R| = \tfrac{1}{2}|R| \Bigr) \wedge \Bigl( c_w := \max_{(a,b) : a + b \le \max_v n(v)} w(a,b)\,b \implies M_w(\Gamma) \le c_w\, |V_\Gamma| \ln 2 \Bigr) \wedge \Bigl( \forall \alpha, \alpha' \in \Phi_0^{E_{\mathrm{int}}(\Sigma)} : \mu_{\mathrm{hid}}(\Sigma; \alpha) = \mu_{\mathrm{hid}}(\Sigma; \alpha') \Bigr)
Proof:
\[\begin{aligned}
\forall R \in \mathrm{Cov}(\Gamma) &: \sum_{v \in V_\Gamma} \partial_R^{\rightarrow}(v) = |R| \wedge \sum_{v \in \mathcal{C}_R} 1 = |\mathcal{C}_R| = \tfrac{1}{2}|R| && [\text{D.FR.3.1}, \text{T.FR.2.2}] \\
\forall R \in \mathrm{Cov}(\Gamma) &: S_w(R) \le |V_\Gamma|\, c_w \implies M_w(\Gamma) \le c_w\, |V_\Gamma| \ln 2 && [\text{D.FR.3.1}, \text{M.QB.2.2}] \\
\mu_{\mathrm{hid}}(\Sigma) = \frac{|E_{\mathcal{R}}(\Sigma) \setminus \partial\Sigma|\ln 2}{\mathfrak{h}} &\implies \forall \alpha, \alpha' \in \Phi_0^{E_{\mathrm{int}}(\Sigma)} : \mu_{\mathrm{hid}}(\Sigma; \alpha) = \mu_{\mathrm{hid}}(\Sigma; \alpha') && [\text{T.FR.0.2}] \quad \blacksquare
\end{aligned}\]

T.FR.3.4 [\Pi_{\mathcal{R}},\Pi_{\mathcal{V}},\iota_\Phi]
Stmt: \Bigl( \forall i \in \{1,2,3\} : W_i \Pi_{\mathcal{R}} = W_i = \Pi_{\mathcal{R}} W_i \Pi_{\mathcal{R}} \neq 0 \wedge W_i \Pi_{\mathcal{V}} = 0 = \Pi_{\mathcal{V}} W_i \Bigr) \wedge \Bigl( \sum_{i=1}^{3} W_i^2 = E_0 + \mathbb{S} = 2\Pi_{\mathcal{R}} \wedge \bigcap_{i=1}^{3} \ker W_i = \operatorname{im} \Pi_{\mathcal{V}} \Bigr) \wedge \Bigl( \iota_\Phi^2 = \mathrm{id}_{\Phi_0} \wedge \neg\exists M \in \mathrm{GL}_4(\mathbb{C}) : M \Pi_{\mathcal{R}} M^{-1} = \Pi_{\mathcal{V}} \Bigr)
Proof:
\[\begin{aligned}
\forall i : W_i \Pi_{\mathcal{V}} = 0 \wedge \Pi_{\mathcal{R}} + \Pi_{\mathcal{V}} = E_0 &\implies W_i = W_i(\Pi_{\mathcal{R}} + \Pi_{\mathcal{V}}) = W_i \Pi_{\mathcal{R}} = \Pi_{\mathcal{R}} W_i \Pi_{\mathcal{R}} && [\text{T.QB.0.4}, \text{T.QB.0.10}] \\
\Sigma = 2\mathbb{S} - E_0 &\implies \sum_{i=1}^{3} W_i^2 = \tfrac{3}{2} E_0 + \tfrac{1}{2}(2\mathbb{S} - E_0) = E_0 + \mathbb{S} = 2\Pi_{\mathcal{R}} && [\text{T.QB.0.4}] \\
\mathfrak{T}(M \Pi_{\mathcal{R}} M^{-1}) = \mathfrak{T}(\Pi_{\mathcal{R}}) = 3 \neq 1 = \mathfrak{T}(\Pi_{\mathcal{V}}) &\implies \neg\exists M \in \mathrm{GL}_4(\mathbb{C}) : M \Pi_{\mathcal{R}} M^{-1} = \Pi_{\mathcal{V}} && [\text{T.QB.0.4}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

D.FR.4.1 [\mathbb{F},W_\Gamma,\bar{\rho}_\Gamma,\Delta_\Gamma^{-1},V_{\mathrm{eff}}]
Type: \mathbb{F} : \mathbf{Set} \wedge p, q, y : (0, \tfrac{1}{4}) \to \mathbb{R}_{>0} \wedge W_\Gamma, N_\Gamma, \hat{p}_\Gamma, G_\Gamma : (0, 1) \to \mathbb{R} \wedge \bar{\rho}_\Gamma \in \mathcal{D}_1^+(\mathbb{C}^4) \wedge \Delta_\Gamma^{-1} \in \mathrm{End}(\mathfrak{H}(\mathbb{C}^4)) \wedge \operatorname{Str}_{\mathbb{S}} : \mathrm{End}(\mathfrak{H}(\mathbb{C}^4)) \to \mathbb{C} \wedge V_{\mathrm{eff}} : (0, \tfrac{1}{4}) \setminus \{\varepsilon_\Gamma^*\} \to \mathbb{R}
Sema:
\mathbb{F} := \{ K_4, Q_3, O_6 \} \wedge p(\varepsilon_q) := 1 - 4\varepsilon_q \wedge q(\varepsilon_q) := 4\varepsilon_q \wedge y(\varepsilon_q) := 16\Bigl(\frac{p}{q}\Bigr)^2 \wedge W_\Gamma(p) := \sum_{k} c_k^{\mathrm{cov}}(\Gamma)\, 16^k p^{2k} q^{2E_\Gamma - 2k} \wedge N_\Gamma(p) := \sum_k 2k\, c_k^{\mathrm{cov}}(\Gamma)\, 16^k p^{2k} q^{2E_\Gamma - 2k} \wedge \hat{p}_\Gamma := \frac{N_\Gamma(p)}{2E_\Gamma W_\Gamma(p)} \wedge \bar{\rho}_\Gamma := \hat{p}_\Gamma \frac{\Pi_{\mathcal{R}}}{3} + (1 - \hat{p}_\Gamma)\Pi_{\mathcal{V}} \wedge G_\Gamma(p) := B_\Gamma(p) - p^{2E_\Gamma} \wedge \operatorname{Str}_{\mathbb{S}}(X) := \mathfrak{T}(\mathrm{Ad}_{\mathbb{S}} \circ X) \wedge V_{1,\Gamma} := \tfrac{9}{2}\ln\frac{3}{\hat{p}_\Gamma} - \tfrac{1}{2}\ln(1 - \hat{p}_\Gamma) - \tfrac{3}{2}\ln(pq) - 6\ln|G_\Gamma(p)| \wedge V_{0,\Gamma} := -\ln W_\Gamma(p) \wedge P(\Gamma | \varepsilon_q) := \frac{W_\Gamma(p)}{\sum_{\Gamma' \in \mathbb{F}} W_{\Gamma'}(p)} \wedge V_{\mathrm{eff}}(\varepsilon_q) := \sum_{\Gamma \in \mathbb{F}} P(\Gamma | \varepsilon_q)\bigl(V_{0,\Gamma} + V_{1,\Gamma}\bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.1}, \text{D.BT.3.2}, \text{D.BT.3.4}, \text{D.BT.3.5}, \text{D.QB.0.4}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.FR.2.1}

D.FR.4.2 [\mathcal{G}_B,Z_B^{\mathrm{A}},Z_B^{\mathrm{N}},\kappa_B^2,\hat{U},Q_J]
Type: \mathcal{G}_B : \mathbf{Set} \wedge \mathcal{W}_\Gamma^{\mathrm{A}}, \mathcal{W}_\Gamma^{\mathrm{N}} : \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \to \mathbb{Z}[t,u] \wedge Z_B^{\mathrm{A}}, Z_B^{\mathrm{N}} : \{-1,0,+1\} \times \tau \to \mathbb{Z}[t,u] \wedge \kappa_B^2 : \{-1,0,+1\} \times \tau \to \mathbb{Q}(t,u) \wedge Q_J \in M_2(\mathbb{Z}[x_+, x_-]) \wedge \hat{U} \in \mathrm{End}(\mathbb{Z}[x_\pm, y_d, z_d][\mathfrak{S}_B])
Sema:
\mathcal{G}_B := \{ [\Gamma] : \Gamma \in \mathfrak{G}_{<\omega}^{\mathrm{conn}} \wedge |V_\Gamma| \le B \} \wedge L(R) := |\{ v \in V_\Gamma : k_v(R) \ge 4 \}| \wedge \mathcal{W}_\Gamma^{\mathrm{A}}(R) := v_\Gamma(R)^2 t^{|R|} u^{L(R)} \wedge \mathcal{W}_\Gamma^{\mathrm{N}}(R) := 2^{|R|} t^{|R|} u^{L(R)} \wedge \Delta S(\Gamma, R) := \tfrac{3}{2}\bigl(2E_\Gamma - |R|\bigr) \wedge Z_B^{\mathrm{N}}(q, S) := \sum_{\Gamma \in \mathcal{G}_B} \sum_{R \subseteq E_{\mathrm{dir}}(\Gamma)} m_q 2^{|R| - 2} t^{|R|} u^{L(R)} N_S(\Gamma, R) \wedge \kappa_B^2(q, S) := \frac{1}{Z_B^{\mathrm{N}}(q, S)} \sum_{\Gamma, R} m_q 2^{|R| - 2} t^{|R|} u^{L(R)} N_S(\Gamma, R) \Delta S(\Gamma, R) \wedge Q_J := \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} \wedge \Phi_{\Gamma_0}(t) := \sum_{R \in \mathrm{Cov}(\Gamma_0)} v_{\Gamma_0}(R)^2 t^{|R|}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.1.3}, \text{D.BT.3.2}, \text{D.QB.0.5}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.QB.2.1}, \text{D.QB.2.2}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.3.2}, \text{D.FR.0.6}, \text{D.FR.3.1}

T.FR.4.1 [\operatorname{Str}_{\mathbb{S}},V_{\mathrm{eff}},\chi_\Gamma]
Stmt: \bigl( \dim\mathcal{E}_{++} + \dim\mathcal{E}_{+-} = 7 + 3 = 10 \wedge \dim\mathcal{E}_{-+} + \dim\mathcal{E}_{--} = 3 + 3 = 6 \bigr) \wedge \operatorname{Str}_{\mathbb{S}}(I_{16}) = 10 - 6 = 4 \wedge \Bigl( \forall \varepsilon_q \in (0, \tfrac{1}{4}) \setminus \{\varepsilon_\Gamma^*\} : \operatorname{Spec}(\Delta_\Gamma^{-1}) = \bigl\{ \tfrac{3}{\hat{p}_\Gamma}\ (\times 9),\, \tfrac{1}{1-\hat{p}_\Gamma}\ (\times 1),\, p G_\Gamma^2\ (\times 3),\, q G_\Gamma^2\ (\times 3) \bigr\} \wedge V_{1,\Gamma} = \tfrac{1}{2}\operatorname{Str}_{\mathbb{S}}\ln \Delta_\Gamma^{-1} \Bigr) \wedge \Bigl( \lim_{\varepsilon_q \to 0^+} V_{\mathrm{eff}}(\varepsilon_q) = \lim_{\varepsilon_q \to \frac{1}{4}^-} V_{\mathrm{eff}}(\varepsilon_q) = \lim_{\varepsilon_q \to \varepsilon_\Gamma^*} V_{\mathrm{eff}}(\varepsilon_q) = +\infty \Bigr) \wedge \Bigl( \chi_\Gamma(y) := \frac{d\langle K \rangle_\Gamma^{\mathrm{cov}}}{dy} = \frac{2\operatorname{Var}_y(|\mathcal{C}|)}{y} \Bigr)
Proof:
\[\begin{aligned}
\dim\mathcal{E}_{++} + \dim\mathcal{E}_{+-} = 7 + 3 = 10 \wedge \dim\mathcal{E}_{-+} + \dim\mathcal{E}_{--} = 3 + 3 = 6 &\implies \operatorname{Str}_{\mathbb{S}}(I_{16}) = 10 - 6 = 4 && [\text{T.QB.0.2}, \text{D.FR.4.1}] \\
\tfrac{1}{2}\Bigl(9\ln\frac{3}{\hat{p}_\Gamma} + \ln\frac{1}{1-\hat{p}_\Gamma} - 3\ln(p G_\Gamma^2) - 3\ln(q G_\Gamma^2)\Bigr) &= \tfrac{9}{2}\ln\frac{3}{\hat{p}_\Gamma} - \tfrac{1}{2}\ln(1-\hat{p}_\Gamma) - \tfrac{3}{2}\ln(pq) - 6\ln|G_\Gamma| = V_{1,\Gamma} && [\text{D.FR.4.1}, \text{M.QB.2.2}] \\
G_\Gamma(p_\Gamma^*) = 0 \wedge W_\Gamma(1) = 0 \wedge \lim_{\varepsilon_q \to \frac{1}{4}^-} \hat{p}_\Gamma = 0 &\implies \lim_{\varepsilon_q \to 0^+} V_{\mathrm{eff}} = \lim_{\varepsilon_q \to \frac{1}{4}^-} V_{\mathrm{eff}} = \lim_{\varepsilon_q \to \varepsilon_\Gamma^*} V_{\mathrm{eff}} = +\infty && [\text{D.FR.4.1}, \text{T.FR.2.3}, \text{M.QB.2.2}] \\
\langle K \rangle_\Gamma^{\mathrm{cov}} = 2y\frac{\mathcal{Z}_\Gamma'(y)}{\mathcal{Z}_\Gamma(y)} &\implies \frac{d\langle K \rangle_\Gamma^{\mathrm{cov}}}{dy} = \frac{2\operatorname{Var}_y(|\mathcal{C}|)}{y} && [\text{D.FR.4.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.FR.4.2 [Z_B^{\mathrm{N}},\kappa_B^2]
Stmt: \Bigl( m_q := \bigl|\{ (\sigma_1, \sigma_2) \in \{\pm 1\}^2 : \tfrac{1}{2}(\sigma_1 - \sigma_2) = q \}\bigr| = 2\delta_{q,0} + \delta_{|q|,1} \implies \sum_{\sigma : q(c,\sigma) = q} |w(R, \sigma)|^2 = m_q 2^{|R|-2} \Bigr) \wedge \Bigl( Z_B^{\bullet}(q, S) = Z_B^{\bullet}(-q, S) \Bigr) \wedge \Bigl( \bigl|\Pi_{\mathcal{V}} - \rho_\circ\bigr|^2 = \tfrac{3}{4} \wedge \bigl|\tfrac{1}{3}\Pi_{\mathcal{R}} - \rho_\circ\bigr|^2 = \tfrac{1}{12} \Bigr) \wedge \Bigl( \forall q, q' \in \{-1,0,+1\} : \kappa_B^2(q, S) = \kappa_B^2(q', S) \wedge 0 < \kappa_B^2(q, S) \le \tfrac{3}{2} B(B - 1) \Bigr)
Proof:
\[\begin{aligned}
|w(R, \sigma)| = 1 \wedge \bigl|\{\sigma \in \{\pm 1\}^R : q(c, \sigma) = q\}\bigr| = m_q 2^{|R|-2} &\implies \sum_{\sigma : q(c,\sigma) = q} |w(R, \sigma)|^2 = m_q 2^{|R|-2} && [\text{T.BO.2.3}, \text{T.BO.4.1}, \text{M.BO.1.1}] \\
(\sigma \mapsto -\sigma) \implies (q \mapsto -q \wedge |w| \mapsto |w|) &\implies Z_B^{\bullet}(q, S) = Z_B^{\bullet}(-q, S) && [\text{D.FR.4.2}, \text{T.BO.2.5}] \\
\operatorname{spec}(\Pi_{\mathcal{V}} - \tfrac{1}{4} I_4) = (-\tfrac{1}{4}, -\tfrac{1}{4}, -\tfrac{1}{4}, \tfrac{3}{4}) &\implies |\Pi_{\mathcal{V}} - \rho_\circ|^2 = \tfrac{3}{16} + \tfrac{9}{16} = \tfrac{3}{4} && [\text{T.QB.0.4}, \text{M.BT.3.1}] \\
\operatorname{spec}(\tfrac{1}{3}\Pi_{\mathcal{R}} - \tfrac{1}{4} I_4) = (\tfrac{1}{12}, \tfrac{1}{12}, \tfrac{1}{12}, -\tfrac{1}{4}) &\implies |\tfrac{1}{3}\Pi_{\mathcal{R}} - \rho_\circ|^2 = \tfrac{3}{144} + \tfrac{1}{16} = \tfrac{1}{12} && [\text{T.QB.0.4}, \text{M.BT.3.1}] \\
\Delta S(\Gamma, R) = \tfrac{3}{2}(2E_\Gamma - |R|) \le \tfrac{3}{2} B(B - 1) &\implies \kappa_B^2(q, S) = \kappa_B^2(q', S) \le \tfrac{3}{2} B(B - 1) && [\text{D.FR.4.2}, \text{T.QB.2.6}] \quad \blacksquare
\end{aligned}\]

T.FR.4.3 [Q_J,\hat{U},\Phi_{\Gamma_0}]
Stmt: \Bigl( \forall x_+^{a_+} x_-^{a_-} \prod_d y_d^{m_d} z_d^{n_d} \in \operatorname{supp}\langle s' | \hat{U}^n | s \rangle : a_+ - a_- = |R'| - |R| \wedge \sum_d (m_d - n_d) = |V'| - |V| \wedge \sum_d d(m_d - n_d) = E' - E \Bigr) \wedge \Bigl( (x_-, x_+) Q_J = (0, 0) \wedge \operatorname{rk} Q_J = 1 \wedge p = \frac{x_+}{x_+ + x_-} \Bigr) \wedge \Bigl( \sum_{n=0}^{\infty} \langle \varnothing | \hat{U}_{\mathrm{pair}}^n | \varnothing \rangle w^n = \frac{1}{1 - w^2 x_+ x_-} \Bigr) \wedge \Bigl( q^{2E_{\Gamma_0}} \Phi_{\Gamma_0}\Bigl(\frac{p}{q}\Bigr) = W_{\Gamma_0}(p) \Bigr) \wedge \Bigl( Z_\gamma\bigl(\tfrac{1}{3}\Pi_{\mathcal{R}}\bigr) = e^{-\gamma/3} \wedge Z_\gamma(\Pi_{\mathcal{V}}) = e^{-\gamma} \Bigr)
Proof:
\[\begin{aligned}
\Delta(V, E, |R|)\bigl(J^\pm, N^+(d), N^-(d, r)\bigr) = \bigl((0,0,\pm 1), (1,d,0), (-1,-d,-r)\bigr) &\implies (a_+ - a_-, \sum (m_d - n_d), \sum d(m_d - n_d)) = (\Delta|R|, \Delta V, \Delta E) && [\text{D.FR.4.2}, \text{A.3}] \\
(x_-, x_+)\begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} = (0, 0) \wedge \det Q_J = 0 &\implies \ker Q_J^{\mathrm{T}} = \operatorname{span}\{(x_-, x_+)\} \implies p = \frac{x_+}{x_+ + x_-} && [\text{D.FR.4.2}, \text{M.BT.3.1}] \\
\langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m} | \varnothing \rangle = (x_+ x_-)^m \wedge \langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m+1} | \varnothing \rangle = 0 &\implies \sum_{n=0}^{\infty} \langle \varnothing | \hat{U}_{\mathrm{pair}}^n | \varnothing \rangle w^n = \frac{1}{1 - w^2 x_+ x_-} && [\text{M.FR.1.1}] \\
q^{2E_{\Gamma_0}} \sum_k c_k^{\mathrm{cov}} 16^k \Bigl(\frac{p}{q}\Bigr)^{2k} &= \sum_k c_k^{\mathrm{cov}} 16^k p^{2k} q^{2E_{\Gamma_0} - 2k} = W_{\Gamma_0}(p) && [\text{D.FR.4.1}, \text{D.FR.4.2}] \\
\operatorname{spec}(\tfrac{1}{3}\Pi_{\mathcal{R}}) = (\tfrac{1}{3}, \tfrac{1}{3}, \tfrac{1}{3}, 0) \wedge \operatorname{spec}(\Pi_{\mathcal{V}}) = (0,0,0,1) &\implies Z_\gamma(\tfrac{1}{3}\Pi_{\mathcal{R}}) = e^{-\gamma/3} \wedge Z_\gamma(\Pi_{\mathcal{V}}) = e^{-\gamma} && [\text{D.QB.2.1}, \text{T.QB.0.4}] \quad \blacksquare
\end{aligned}\]

D.FR.5.1 [U_{C_3},H(a,z),r_j(\delta),Q_r,\mathcal{H}_c,\mathcal{H}_c^{(q)}]
Type: u \in \mathrm{SU}(2) \wedge U_{C_3} \in \mathrm{U}(4) \wedge P \in S_3 \wedge H(a, z) \in \mathfrak{H}(\mathbb{C}^3) \wedge r_j, Q_r : \mathbb{R} \to \mathbb{R} \wedge \mathcal{H}_c, \mathcal{H}_c^{(q)} : \mathbf{Set}
Sema:
u := \tfrac{1}{2}\bigl(I_2 - i(\sigma_1 + \sigma_2 + \sigma_3)\bigr) \wedge U_{C_3} := u \otimes u \wedge P := P_{(123)} \wedge H(a, z) := a I_3 + z P + z^* P^{\mathrm{T}} \wedge \forall j \in \{0,1,2\} : r_j(\delta) := 1 + \sqrt{2}\cos\Bigl(\delta + \frac{2\pi j}{3}\Bigr) \wedge Q_r(\delta) := \frac{\sum_{j=0}^{2} r_j(\delta)^2}{\bigl(\sum_{j=0}^{2} r_j(\delta)\bigr)^2} \wedge \mathcal{H}_c := F_{J^\pm} \otimes \mathcal{H}_{T(1)} \wedge \mathcal{H}_c^{(q)} := \mathcal{H}_c \otimes \mathcal{H}_{\mathfrak{s}}^{(3)}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.2}, \text{D.BO.0.1}, \text{D.BO.1.1}, \text{D.BO.3.1}, \text{D.FR.0.6}

D.FR.5.2 [\ell_{\mathrm{rung}},\mathcal{C}_{\mathrm{ch}},\varsigma,\varkappa_\nu,\varepsilon_q^{(\nu)}]
Type: \ell_{\mathrm{rung}} : \tau_0 \to \mathbf{Set} \wedge \varsigma : \mathcal{C}_{\mathrm{ch}} \cup \{ J^+, J^- \} \to \mathbf{Set} \wedge \mathcal{C}_{\mathrm{ch}},\mathrm{K}^{(\nu)} : \mathbf{Set} \wedge \varkappa_\nu,\varepsilon_q^{(\nu)} \in \mathbb{R} \wedge \mathsf{w}_\nu \in \mathbb{C}
Sema:
\mathcal{C}_{\mathrm{ch}} := \{ G, W^+, W^-, Z, H, \mathrm{EM}, S, \mathrm{D}^+, \mathrm{D}^- \} \wedge \dim\mathcal{C}_{\mathrm{ch}} = 9 \wedge \ell_{\mathrm{rung}}(0) := \varnothing \wedge \ell_{\mathrm{rung}}(1) := \mathrm{K}^{(\nu)} \wedge \mathrm{K}^{(\nu)} \subset K_1 \wedge \dim K_1 = 16 \wedge \varkappa_\nu := \frac{2}{\dim K_1} = \frac{1}{8} \wedge \varepsilon_q^{(\nu)} := \frac{1}{2}\sin^2(\varkappa_\nu) \wedge \mathcal{C}_{\mathrm{ch}} \cap \{ J^+, J^- \} = \varnothing \wedge J^\pm \in \mathcal{A}(0) \cup \mathcal{A}(1) \wedge \ell_{\mathrm{rung}}(J^\pm) = \varnothing \wedge \varsigma(J^+) = \varsigma(J^-) = \{ W^+, W^-, Z, \mathrm{D}^+, \mathrm{D}^- \} \wedge \mathsf{w}_\nu := e^{i\varkappa_\nu}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.1.2}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.FR.0.6}

D.FR.5.6 [\mathsf{w},\varphi_j,\mathfrak{r}_j,\hat Q_r,\mathfrak{C}^{\cos}_{1},\mathfrak{C}^{\cos}_{2},\sigma^{\mathrm{br}}_j,Q_r^{\mathrm{sb}},\Phi_{\mathrm{adm}},\mathsf{D}_{\mathrm{fam}},\mathsf{s}_j]
Type: \mathsf{w}, \mathsf{s}_j \in \mathbb{R} \wedge \varphi_j, \mathfrak{r}_j, \hat Q_r, Q_r^{\mathrm{sb}} : \mathbb{R}^3 \to \mathbb{R} \wedge \mathfrak{C}^{\cos}_{1}, \mathfrak{C}^{\cos}_{2} : \mathbb{R}^2 \to \mathbb{R} \wedge \sigma^{\mathrm{br}}_j : \mathbb{R}^2 \to \{-1,+1\} \wedge \Phi_{\mathrm{adm}} \subset \mathbb{R} \wedge \mathsf{D}_{\mathrm{fam}} : \mathbf{Set}
Sema:
\forall j \in \{0,1,2\} : \varphi_j(\delta, \mathsf{s}_0, \mathsf{s}_1) := \delta + \sum_{k<j} \mathsf{s}_k \wedge \mathfrak{r}_j := 1 + \sqrt{2}\cos\varphi_j \wedge \mathfrak{C}^{\cos}_{1} := \sum_{j=0}^{2}\cos\varphi_j \wedge \mathfrak{C}^{\cos}_{2} := \sum_{j=0}^{2}\cos 2\varphi_j \wedge \hat Q_r := \frac{\sum_{j=0}^{2}\mathfrak{r}_j^2}{\bigl(\sum_{j=0}^{2}\mathfrak{r}_j\bigr)^2} \wedge \sigma^{\mathrm{br}}_j := \operatorname{sgn}\mathfrak{r}_j \wedge Q_r^{\mathrm{sb}} := \frac{\sum_{j=0}^{2}\mathfrak{r}_j^2}{\bigl(\sum_{j=0}^{2}|\mathfrak{r}_j|\bigr)^2} \wedge \Phi_{\mathrm{adm}} := \Bigl[0, \frac{3\pi}{4}\Bigr] \cup \Bigl[\frac{5\pi}{4}, 2\pi\Bigr) \wedge \bigl(\varphi_j \in \Phi_{\mathrm{adm}} \iff \mathfrak{r}_j \ge 0\bigr) \wedge \bigl(\mathsf{s}_0 = \mathsf{s}_1 = \tfrac{2\pi}{3} + \mathsf{w} \implies \varphi_j = \delta + \tfrac{2\pi j}{3} + \mathsf{w}j\bigr) \wedge \mathsf{D}_{\mathrm{fam}} := \bigl\{ (-1.793029, 0.666661), (-1.680979, 0.731428), (-1.645182, 0.849006), (-1.992765, 0.582071) \bigr\}
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.0.5}, \text{D.QB.1.6}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.5.1}

T.FR.5.1 [\Sigma,H(a,z),Q_r]
Stmt: \Bigl( \sum_{i=1}^{3} [J_i, K_i] = 2i\Sigma \in \mathcal{E}_{++} \wedge \operatorname{tr} T(1) = 3 \wedge \dim \mathcal{H}_c = 9 \Bigr) \wedge \Bigl( U_{C_3}^3 = I_4 \wedge \forall X \in \{W, J, K\}, \forall i \in \{1,2,3\} : U_{C_3} X_i U_{C_3}^\dagger = X_{(i \bmod 3) + 1} \Bigr) \wedge \Bigl( \{ H \in \mathfrak{H}(\mathbb{C}^3) : [H, P] = 0 \} = \{ H(a, z) : a \in \mathbb{R}, z \in \mathbb{C} \} \wedge \det(x I_3 - H(a, z)) = (x - a)^3 - 3|z|^2(x - a) - 2\operatorname{Re}(z^3) \Bigr) \wedge \Bigl( \lambda_j = A + B\cos\Bigl(\delta + \frac{2\pi j}{3}\Bigr) \wedge \sum_{j=0}^{2} \lambda_j = 3 \wedge \sum_{j=0}^{2} (\lambda_j - A)^2 = 3 \implies A = 1 \wedge B = \sqrt{2} \wedge \forall j : 2(r_j(\delta) - 1)^3 - 3(r_j(\delta) - 1) - \sqrt{2}\cos(3\delta) = 0 \wedge Q_r(\delta) = \frac{2}{3} \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{3} [J_i, K_i] = i\sum_{i=1}^{3}(\Sigma - E^{ii}) = i(3\Sigma - \Sigma) &= 2i\Sigma \in \mathcal{E}_{++} && [\text{T.QB.0.3}, \text{T.QB.0.7}] \\
\det(x I_4 - T(1)) = x^4 - 3x^3 - 3x^2 &\implies \operatorname{tr} T(1) = 3 \implies \dim \mathcal{H}_c = 3 \cdot 3 = 9 && [\text{T.QB.1.4}, \text{T.FR.2.3}, \text{D.FR.5.1}] \\
U_{C_3}^3 = u^3 \otimes u^3 = I_4 &\wedge \forall X \in \{W, J, K\} : U_{C_3} X_i U_{C_3}^\dagger = X_{(i \bmod 3) + 1} && [\text{D.FR.5.1}, \text{T.QB.0.1}, \text{M.BT.3.1}] \\
[H, P] = 0 \wedge H^\dagger = H &\iff \exists a \in \mathbb{R}, z \in \mathbb{C} : H = H(a, z) \implies \det(x I_3 - H(a,z)) = (x - a)^3 - 3|z|^2(x - a) - 2\operatorname{Re}(z^3) && [\text{D.FR.5.1}, \text{M.BT.3.1}] \\
\sum_{j=0}^{2} \cos\Bigl(\delta + \frac{2\pi j}{3}\Bigr) = 0 \wedge \sum_{j=0}^{2} \cos^2\Bigl(\delta + \frac{2\pi j}{3}\Bigr) = \frac{3}{2} &\implies 3A = 3 \wedge \frac{3}{2} B^2 = 3 \implies A = 1 \wedge B = \sqrt{2} && [\text{M.QB.2.2}] \\
\sum_{j=0}^{2} r_j(\delta) = 3 \wedge \sum_{j=0}^{2} r_j(\delta)^2 = 3 + 2\cdot\frac{3}{2} = 6 &\implies Q_r(\delta) = \frac{6}{9} = \frac{2}{3} \wedge 2(r_j - 1)^3 - 3(r_j - 1) - \sqrt{2}\cos(3\delta) = 0 && [\text{D.FR.5.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.FR.5.2 [S_3,A_3,\varepsilon,C]
Stmt: \Bigl( \bigl(\dim_{\mathbb{R}} \operatorname{comm}_{\mathfrak{H}(\mathbb{C}^3)}(G)\bigr)_{G \in \{\{e\}, \mathbb{Z}_2, C_3, S_3\}} = (9, 5, 3, 2) \wedge \operatorname{spec}(a I_3 + b J_3) = \{a + 3b, a, a\} \Bigr) \wedge \Bigl( \operatorname{disc}\bigl(\det(x I_3 - H(a, z))\bigr) = 108(\operatorname{Im} z^3)^2 = 0 \iff \arg z \in \tfrac{\pi}{3}\mathbb{Z} \Bigr) \wedge \Bigl( \operatorname{Stab}_{S_3}(\varepsilon) = A_3 = C_3 = S_3 \cap \mathrm{SU}(3) \Bigr) \wedge \Bigl( \forall H \in \mathfrak{H}(\mathbb{C}^3) : \sum_{l=1}^{3}(H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = \mathfrak{T}(H)\varepsilon_{ijk} \wedge (H \otimes I_3 - I_3 \otimes H^{\mathrm{T}})\operatorname{vec}(I_3) = 0 \Bigr) \wedge \Bigl( C_3^{\otimes} := \tfrac{1}{2}\Bigl(\sum_{i,j} \rho_3(E_{ij})\rho_3(E_{ji}) - \tfrac{1}{3}\rho_3(I_3)^2\Bigr) \implies C_3^{\otimes}(C_3^{\otimes} - 3I_{27})(C_3^{\otimes} - 6I_{27}) = 0 \wedge (\dim \ker C_3^{\otimes}, \dim \ker(C_3^{\otimes} - 3I_{27}), \dim \ker(C_3^{\otimes} - 6I_{27})) = (1, 16, 10) \Bigr)
Proof:
\[\begin{aligned}
\dim\{H \in \mathfrak{H}(\mathbb{C}^3) : [H, P_\pi] = 0\ (\forall \pi \in G)\} &= (9, 5, 3, 2) \wedge \operatorname{charpoly}(a I_3 + b J_3) = (x - a - 3b)(x - a)^2 && [\text{T.BO.1.1}, \text{M.BT.3.1}] \\
\operatorname{disc} = -4(-3|z|^2)^3 - 27(-2\operatorname{Re} z^3)^2 &= 108\bigl(|z|^6 - (\operatorname{Re} z^3)^2\bigr) = 108(\operatorname{Im} z^3)^2 = 0 \iff \arg z \in \tfrac{\pi}{3}\mathbb{Z} && [\text{T.FR.5.1}, \text{M.FR.1.1}] \\
\varepsilon_{ijk} (P_\pi)^i{}_a (P_\pi)^j{}_b (P_\pi)^k{}_c = \det(P_\pi)\varepsilon_{abc} = \operatorname{sgn}(\pi)\varepsilon_{abc} &\implies \operatorname{Stab}_{S_3}(\varepsilon) = \{ \pi \in S_3 : \operatorname{sgn}(\pi) = 1 \} = A_3 = S_3 \cap \mathrm{SU}(3) && [\text{T.BO.1.4}, \text{M.BO.1.2}] \\
\sum_l (H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = \mathfrak{T}(H)\varepsilon_{ijk} &\wedge \operatorname{vec}(H I_3 - I_3 H) = 0 && [\text{T.BO.1.4}, \text{M.BT.3.1}] \\
\operatorname{tr}(C_3^{\otimes}) = 108 \wedge \operatorname{tr}((C_3^{\otimes})^2) = 504 \wedge C_3^{\otimes}(C_3^{\otimes} - 3)(C_3^{\otimes} - 6) = 0 &\implies (m_0, m_3, m_6) = (1, 16, 10) && [\text{M.BO.1.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.FR.5.3 [\delta_\ell,\delta_q,\delta_\nu]
Stmt: \Bigl( \sum_{i=1}^{3} [J_i \otimes I_3, K_i \otimes I_3] = 2i\Sigma \otimes I_3 \wedge \sum_{a=1}^{8} T_a^2 = \tfrac{4}{3} I_3 \wedge \dim \mathcal{H}_c^{(q)} = 27 \Bigr) \wedge \Bigl( \delta_\ell := \frac{2}{\dim \mathcal{H}_c} = \frac{2}{9} \wedge \delta_q := \frac{2}{\dim \mathcal{H}_c^{(q)}} = \frac{2}{27} \wedge \delta_\nu := \frac{2}{\dim \mathcal{K}_1} = \frac{1}{8} \implies 16\delta_\nu = 9\delta_\ell = 27\delta_q = 2 \wedge 3\delta_q = \delta_\ell \wedge \delta_q < \delta_\nu < \delta_\ell \wedge 216(\delta_q, \delta_\nu, \delta_\ell) = (16, 27, 48) \Bigr) \wedge \Bigl( \forall \delta \in \{ \delta_\ell, \delta_q, \delta_\nu \} : Q_r(\delta) = \frac{2}{3} \wedge r_1(\delta)^2 < r_2(\delta)^2 < r_0(\delta)^2 \Bigr) \wedge \Bigl( \mathsf{w} = 0 \implies Q_r(\delta) = \hat Q_r(\delta, 0) = \frac{2}{3} \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{3} [J_i \otimes I_3, K_i \otimes I_3] = \Bigl(\sum_{i=1}^{3}[J_i, K_i]\Bigr) \otimes I_3 &= 2i\Sigma \otimes I_3 \wedge \sum_{a=1}^{8} T_a^2 = \tfrac{1}{2}(3 I_3 - \tfrac{1}{3} I_3) = \tfrac{4}{3} I_3 && [\text{T.FR.5.1}, \text{T.BO.1.2}, \text{M.BT.3.1}] \\
\dim \mathcal{H}_c^{(q)} = 9 \cdot 3 = 27 \wedge \dim \mathcal{K}_1 = 16 &\implies \delta_\ell = \frac{2}{9} \wedge \delta_q = \frac{2}{27} \wedge \delta_\nu = \frac{2}{16} = \frac{1}{8} && [\text{T.QB.1.5}, \text{D.FR.5.1}, \text{T.FR.5.1}] \\
16\cdot\frac{1}{8} = 9\cdot\frac{2}{9} = 27\cdot\frac{2}{27} = 2 \wedge 3\cdot\frac{2}{27} = \frac{2}{9} &\wedge 216\Bigl(\frac{2}{27}, \frac{1}{8}, \frac{2}{9}\Bigr) = (16, 27, 48) && [\text{T.BT.1.1}] \\
\mathsf{w} = 0 \implies \varphi_j = \delta + \tfrac{2\pi j}{3} \wedge \sum_{j=0}^{2} \mathfrak{r}_j = 3 \wedge \sum_{j=0}^{2} \mathfrak{r}_j^2 = 6 &\implies Q_r(\delta) = \hat Q_r(\delta, 0) = \frac{6}{9} = \frac{2}{3} && [\text{D.FR.5.6}, \text{D.FR.5.1}] \\
\forall \delta \in \Bigl(0, \frac{\pi}{12}\Bigr) : r_1(\delta) > 0 \wedge r_1(\delta) < r_2(\delta) < r_0(\delta) &\implies Q_r(\delta) = \frac{2}{3} \wedge r_1(\delta)^2 < r_2(\delta)^2 < r_0(\delta)^2 && [\text{T.FR.5.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.FR.5.4 [r_j]
Stmt: \Bigl( r_1\Bigl( \frac{\pi}{12} \Bigr) = 0 \wedge \min\bigl\{ \delta > 0 : \exists j \in \{0,1,2\}, r_j(\delta) = 0 \bigr\} = \frac{\pi}{12} \Bigr) \wedge \Bigl( \forall j \in \{0,1,2\}, \forall \delta \in \Bigl( 0, \frac{\pi}{12} \Bigr) : r_j(\delta) > 0 \Bigr) \wedge \Bigl( \forall \delta \in \Bigl( 0, \frac{\pi}{12} \Bigr) : r_1(\delta) = \min_{j} r_j(\delta) \Bigr)
Proof:
\[\begin{aligned}
r_1\Bigl( \frac{\pi}{12} \Bigr) = 1 + \sqrt{2}\cos\Bigl( \frac{\pi}{12} + \frac{2\pi}{3} \Bigr) = 1 + \sqrt{2}\cos\Bigl( \frac{3\pi}{4} \Bigr) = 1 - 1 = 0 && [\text{D.FR.5.1}] \\
r_1(\delta) = 0 \iff \delta \equiv \frac{\pi}{12} \pmod{\frac{2\pi}{3}} \wedge r_0(\delta) = 0 \iff \delta \equiv \frac{3\pi}{4} \pmod{\frac{2\pi}{3}} \wedge r_2(\delta) = 0 \iff \delta \equiv \frac{17\pi}{12} \pmod{\frac{2\pi}{3}} && [\text{D.FR.5.1}] \\
\frac{\pi}{12} = \min\Bigl\{ \frac{\pi}{12}, \frac{3\pi}{4}, \frac{17\pi}{12} \Bigr\} \wedge r_j(0) = 1 + \sqrt{2}\cos\Bigl( \frac{2\pi j}{3} \Bigr) > 0 &\implies \forall \delta \in \Bigl( 0, \frac{\pi}{12} \Bigr) : r_j(\delta) > 0 && [\text{D.FR.5.1}] \\
r_0(\delta) - r_1(\delta) = 2\sqrt{2}\sin\Bigl( \delta + \frac{\pi}{3} \Bigr)\sin\Bigl( \frac{\pi}{3} \Bigr) > 0 \wedge r_2(\delta) - r_1(\delta) = 2\sqrt{2}\sin(\delta)\sin\Bigl( \frac{\pi}{3} \Bigr) > 0 &\implies r_1(\delta) = \min_{j} r_j(\delta) && [\text{D.FR.5.1}] \quad \blacksquare
\end{aligned}\]

T.FR.5.5 [\varkappa_\nu,\varepsilon_q^{(\nu)}]
Stmt: \Bigl( \varkappa_\nu = \frac{1}{8} \wedge \varepsilon_q^{(\nu)} = \frac{1}{2}\sin^2(\varkappa_\nu) \Bigr) \implies \Bigl( \varepsilon_q^{(\nu)} = 7.77189 \times 10^{-3} \wedge 1 - 4\varepsilon_q^{(\nu)} = \cos\Bigl( \frac{1}{4} \Bigr) = 0.968912 \wedge \varepsilon_q^{(\nu)} < \frac{1}{4} \Bigr)
Proof:
\[\begin{aligned}
\varkappa_\nu = \frac{1}{8} &\implies \varepsilon_q^{(\nu)} = \frac{1}{2}\sin^2\Bigl( \frac{1}{8} \Bigr) = 7.77189 \times 10^{-3} && [\text{D.FR.5.2}, \text{D.FR.5.1}] \\
1 - 4\varepsilon_q^{(\nu)} = 1 - 2\sin^2\Bigl( \frac{1}{8} \Bigr) = \cos\Bigl( \frac{1}{4} \Bigr) = 0.968912 && [\text{D.FR.5.2}] \\
\frac{1}{8} < \frac{\pi}{4} \wedge \sin\Bigl( \frac{1}{8} \Bigr) < \frac{1}{\sqrt{2}} &\implies \varepsilon_q^{(\nu)} = \frac{1}{2}\sin^2\Bigl( \frac{1}{8} \Bigr) < \frac{1}{4} && [\text{T.FR.5.4}] \quad \blacksquare
\end{aligned}\]

T.FR.5.6 [\hat Q_r,\mathfrak{C}^{\cos}_{1},\mathfrak{C}^{\cos}_{2},Q_r]
Stmt: \Bigl( \sum_{j=0}^{2}\mathfrak{r}_j = 3 + \sqrt{2}\,\mathfrak{C}^{\cos}_{1} \wedge \sum_{j=0}^{2}\mathfrak{r}_j^2 = 6 + 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + \mathfrak{C}^{\cos}_{2} \Bigr) \implies \Bigl( \hat Q_r = \frac{6 + 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + \mathfrak{C}^{\cos}_{2}}{\bigl(3 + \sqrt{2}\,\mathfrak{C}^{\cos}_{1}\bigr)^2} \wedge \Bigl( \hat Q_r = \frac{2}{3} \iff \mathfrak{C}^{\cos}_{2} = 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + \frac{4}{3}\bigl(\mathfrak{C}^{\cos}_{1}\bigr)^2 \Bigr) \wedge \hat Q_r(\delta, \tfrac{2\pi}{3}, \tfrac{2\pi}{3}) = Q_r(\delta) = \frac{2}{3} \Bigr)
Proof:
\[\begin{aligned}
\sum_{j=0}^{2}\mathfrak{r}_j = \sum_{j=0}^{2}\bigl(1 + \sqrt{2}\cos\varphi_j\bigr) &= 3 + \sqrt{2}\,\mathfrak{C}^{\cos}_{1} && [\text{D.FR.5.6}] \\
\sum_{j=0}^{2}\cos^2\varphi_j = \frac{3 + \mathfrak{C}^{\cos}_{2}}{2} &\implies \sum_{j=0}^{2}\mathfrak{r}_j^2 = 3 + 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + 2\cdot\frac{3 + \mathfrak{C}^{\cos}_{2}}{2} = 6 + 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + \mathfrak{C}^{\cos}_{2} && [\text{D.FR.5.6}] \\
\hat Q_r = \frac{6 + 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + \mathfrak{C}^{\cos}_{2}}{\bigl(3 + \sqrt{2}\,\mathfrak{C}^{\cos}_{1}\bigr)^2} \wedge 3\bigl(6 + 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + \mathfrak{C}^{\cos}_{2}\bigr) &= 2\bigl(3 + \sqrt{2}\,\mathfrak{C}^{\cos}_{1}\bigr)^2 \iff \mathfrak{C}^{\cos}_{2} = 2\sqrt{2}\,\mathfrak{C}^{\cos}_{1} + \frac{4}{3}\bigl(\mathfrak{C}^{\cos}_{1}\bigr)^2 && [\text{D.FR.5.6}] \\
\mathsf{w} = 0 \implies \varphi_j = \delta + \tfrac{2\pi j}{3} \implies \mathfrak{C}^{\cos}_{1} &= \mathfrak{C}^{\cos}_{2} = 0 \implies \hat Q_r = \frac{6}{9} = \frac{2}{3} = Q_r(\delta) && [\text{T.FR.5.1}, \text{D.FR.5.6}] \quad \blacksquare
\end{aligned}\]

T.FR.5.7 [\mathfrak{r}_j,\hat Q_r,\sigma^{\mathrm{br}}_j,Q_r^{\mathrm{sb}},\mathsf{w}]
Stmt: \Bigl( \mathfrak{r}_j(\delta, 0) = \mathfrak{r}_{3-j}(-\delta, 0) \wedge \hat Q_r(-\delta, 0) = \hat Q_r(\delta, 0) = \frac{2}{3} \Bigr) \wedge \Bigl( \mathfrak{r}_j(-\delta, -\mathsf{w}) = \mathfrak{r}_{3-j}(\delta, \mathsf{w}) \iff \bigl(\mathsf{w} = 0 \vee \forall j \in \{0,1,2\} : 2j = 3\bigr) \Bigr) \wedge \Bigl( Q_r^{\mathrm{sb}} \le \hat Q_r \wedge \bigl(Q_r^{\mathrm{sb}} = \hat Q_r \iff \forall j : \sigma^{\mathrm{br}}_j = +1\bigr) \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{r}_j(-\delta, 0) = 1 + \sqrt{2}\cos\Bigl(-\delta + \tfrac{2\pi j}{3}\Bigr) &= 1 + \sqrt{2}\cos\Bigl(\delta - \tfrac{2\pi j}{3}\Bigr) = 1 + \sqrt{2}\cos\Bigl(\delta + \tfrac{2\pi(3-j)}{3}\Bigr) = \mathfrak{r}_{3-j}(\delta, 0) && [\text{D.FR.5.6}] \\
\{\mathfrak{r}_j(-\delta,0)\}_{j} = \{\mathfrak{r}_j(\delta,0)\}_{j} &\implies \sum_j \mathfrak{r}_j(-\delta,0) = \sum_j \mathfrak{r}_j(\delta,0) \wedge \sum_j \mathfrak{r}_j(-\delta,0)^2 = \sum_j \mathfrak{r}_j(\delta,0)^2 \implies \hat Q_r(-\delta,0) = \hat Q_r(\delta,0) && [\text{T.FR.5.6}, \text{D.FR.5.6}] \\
\mathfrak{r}_j(-\delta, -\mathsf{w}) = 1 + \sqrt{2}\cos\Bigl(\delta - \tfrac{2\pi j}{3} + \mathsf{w}j\Bigr) \wedge \mathfrak{r}_{3-j}(\delta, \mathsf{w}) &= 1 + \sqrt{2}\cos\Bigl(\delta - \tfrac{2\pi j}{3} + 3\mathsf{w} - \mathsf{w}j\Bigr) && [\text{D.FR.5.6}] \\
\mathfrak{r}_j(-\delta, -\mathsf{w}) = \mathfrak{r}_{3-j}(\delta, \mathsf{w}) &\iff 2\mathsf{w}j = 3\mathsf{w} \iff \bigl(\mathsf{w} = 0 \vee 2j = 3\bigr) \wedge \forall j \in \{0,1,2\} : 2j \neq 3 && [\text{D.FR.5.6}] \\
\sum_j |\mathfrak{r}_j| \ge \Bigl|\sum_j \mathfrak{r}_j\Bigr| \wedge \sum_j \mathfrak{r}_j^2 = \sum_j |\mathfrak{r}_j|^2 \implies Q_r^{\mathrm{sb}} = \frac{\sum_j \mathfrak{r}_j^2}{\bigl(\sum_j |\mathfrak{r}_j|\bigr)^2} \le \frac{\sum_j \mathfrak{r}_j^2}{\bigl(\sum_j \mathfrak{r}_j\bigr)^2} = \hat Q_r && [\text{D.FR.5.6}] \\
\sum_j |\mathfrak{r}_j| = \Bigl|\sum_j \mathfrak{r}_j\Bigr| &\iff \forall j : \sigma^{\mathrm{br}}_j = +1 \implies \bigl(Q_r^{\mathrm{sb}} = \hat Q_r \iff \forall j : \sigma^{\mathrm{br}}_j = +1\bigr) && [\text{D.FR.5.6}] \quad \blacksquare
\end{aligned}\]

T.FR.5.8 [\hat Q_r,Q_r^{\mathrm{sb}},\sigma^{\mathrm{br}}_j,\mathsf{D}_{\mathrm{fam}},\mathsf{w}]
Stmt: \Bigl( \hat Q_r(-1.793029, -0.000006771) = 0.666661 \wedge (\sigma^{\mathrm{br}}_0, \sigma^{\mathrm{br}}_1, \sigma^{\mathrm{br}}_2) = (+1, +1, -1) \wedge Q_r^{\mathrm{sb}} = 0.633498 \neq \hat Q_r \Bigr) \wedge \Bigl( \hat Q_r(-1.680979, 0.087413) = 0.731428 \wedge (\sigma^{\mathrm{br}}_0, \sigma^{\mathrm{br}}_1, \sigma^{\mathrm{br}}_2) = (+1, +1, -1) \wedge Q_r^{\mathrm{sb}} = 0.516364 \neq \hat Q_r \Bigr) \wedge \Bigl( \forall \mathsf{w} \in \mathbb{R} : \hat Q_r(-1.645182, \mathsf{w}) \le 0.808013 < 0.849006 \Bigr) \wedge \Bigl( \hat Q_r(-1.992765, -0.103265) = 0.582071 \wedge (\sigma^{\mathrm{br}}_0, \sigma^{\mathrm{br}}_1, \sigma^{\mathrm{br}}_2) = (+1, +1, +1) \wedge Q_r^{\mathrm{sb}} = \hat Q_r = 0.582071 \Bigr) \wedge \Bigl( \hat Q_r(-1.793029, 0) = \frac{2}{3} \wedge \hat Q_r(-1.793029, -0.000006771) = 0.666661 \neq \frac{2}{3} \Bigr)
Proof:
\[\begin{aligned}
\hat Q_r(-1.793029, \cdot) = 0.666661 &\iff \mathsf{w} \in \{-0.000006771, +0.696864\} \implies \mathfrak{r} = (0.688296, 2.350480, -0.038761) && [\text{D.FR.5.6}] \\
\sigma^{\mathrm{br}} = (+1,+1,-1) \wedge \sum_{j=0}^{2}\mathfrak{r}_j^2 = 6.000000 &\implies Q_r^{\mathrm{sb}} = \frac{6.000000}{(0.688296 + 2.350480 + 0.038761)^2} = 0.633498 \neq 0.666661 && [\text{T.FR.5.7}, \text{D.FR.5.6}] \\
\hat Q_r(-1.680979, \cdot) = 0.731428 &\iff \mathsf{w} \in \{+0.087413, +0.525533\} \implies \mathfrak{r} = (0.844493, 2.240527, -0.267864) && [\text{D.FR.5.6}] \\
\sigma^{\mathrm{br}} = (+1,+1,-1) \wedge \sum_{j=0}^{2}\mathfrak{r}_j^2 = 6.000000 &\implies Q_r^{\mathrm{sb}} = \frac{6.000000}{(0.844493 + 2.240527 + 0.267864)^2} = 0.516364 \neq 0.731428 && [\text{T.FR.5.7}, \text{D.FR.5.6}] \\
\partial_{\mathsf{w}} \hat Q_r(-1.645182, \cdot) = 0 &\iff \mathsf{w} = 0.298807 \wedge \hat Q_r(-1.645182, 0.298807) = 0.808013 < 0.849006 && [\text{D.FR.5.6}] \\
\hat Q_r(-1.992765, \cdot) = 0.582071 &\iff \mathsf{w} \in \{-0.103265, +0.952187\} \implies \mathfrak{r} = (0.420799, 2.414212, 0.425020) && [\text{D.FR.5.6}] \\
\hat Q_r(-1.793029, 0) = \frac{6}{9} = \frac{2}{3} \wedge \hat Q_r(-1.793029, -0.000006771) = 0.666661 \neq \frac{2}{3} && [\text{D.FR.5.6}, \text{T.FR.5.3}] \\
\sigma^{\mathrm{br}} = (+1,+1,+1) &\implies Q_r^{\mathrm{sb}} = \hat Q_r = 0.582071 && [\text{T.FR.5.7}] \quad \blacksquare
\end{aligned}\]

T.FR.5.9 [\mathsf{s}_j,\mathfrak{r}_j,Q_r^{\mathrm{sb}},\mathsf{D}_{\mathrm{fam}},\Phi_{\mathrm{adm}}]
Stmt: \forall (\delta, Q) \in \mathsf{D}_{\mathrm{fam}} : \exists (\mathsf{s}_0, \mathsf{s}_1) \in (0, 2\pi)^2 : \Bigl( \forall j \in \{0,1,2\} : \mathfrak{r}_j \ge 0 \Bigr) \wedge Q_r^{\mathrm{sb}} = Q
Proof:
\[\begin{aligned}
\mathfrak{r}_j \ge 0 &\iff \varphi_j \in \Phi_{\mathrm{adm}} \implies Q_r^{\mathrm{sb}} \in C^0(\Phi_{\mathrm{adm}}^3) && [\text{D.FR.5.6}] \\
\delta = -1.793029 \wedge \mathsf{s}_0 = 3.996805 \wedge \mathsf{s}_1 \in (1.736603, 1.745329) &\implies Q_r^{\mathrm{sb}} : 0.668802 \to 0.655698 \ni 0.666661 && [\text{D.FR.5.6}] \\
\delta = -1.680979 \wedge \mathsf{s}_0 = 3.892084 \wedge \mathsf{s}_1 \in (1.719149, 1.727876) &\implies Q_r^{\mathrm{sb}} : 0.733047 \to 0.720492 \ni 0.731428 && [\text{D.FR.5.6}] \\
\delta = -1.645182 \wedge \mathsf{s}_0 = 3.944444 \wedge \mathsf{s}_1 \in (1.640610, 1.649336) &\implies Q_r^{\mathrm{sb}} : 0.861375 \to 0.846093 \ni 0.849006 && [\text{D.FR.5.6}] \\
\delta = -1.992765 \wedge \mathsf{s}_0 = 0.436332 \wedge \mathsf{s}_1 \in (3.900844, 3.909538) &\implies Q_r^{\mathrm{sb}} : 0.577042 \to 0.584025 \ni 0.582071 && [\text{D.FR.5.6}] \\
Q_r^{\mathrm{sb}} \in C^0(\Phi_{\mathrm{adm}}^3) \wedge \min_{\mathsf{s}_1} Q_r^{\mathrm{sb}} \le Q \le \max_{\mathsf{s}_1} Q_r^{\mathrm{sb}} &\implies \exists (\mathsf{s}_0, \mathsf{s}_1) : Q_r^{\mathrm{sb}} = Q \wedge \forall j : \mathfrak{r}_j \ge 0 && [\text{T.FR.5.7}, \text{D.FR.5.6}] \quad \blacksquare
\end{aligned}\]

D.FR.6.1 [\mathcal{H}_\omega,\hat{\chi},\hat{\kappa},\mathcal{H}_{\mathrm{ext}},\mathbf{F}_{\mathrm{ext}}]
Type: \mathcal{H}_\omega(c), \mathcal{H}_{\mathrm{ext}}(c) : \mathbf{Set} \wedge \hat{\omega}, \hat{\chi}, \hat{\kappa}, P_L, P_R \in \mathfrak{H}(\mathcal{H}_\omega(c)) \wedge h(\mathbf{c}) \in \mathfrak{H}(\mathcal{H}_{\mathsf{v}}) \wedge \mathbf{F}_{\mathrm{ext}} \in \mathfrak{H}(\mathcal{H}_{\mathrm{ext}}(c))
Sema:
\mathcal{H}_\omega(c) := \operatorname{span}_{\mathbb{C}}\{ |c\rangle, |\omega(c)\rangle \} \wedge \hat{\omega}|c\rangle := |\omega(c)\rangle \wedge \hat{\omega}|\omega(c)\rangle := |c\rangle \wedge \hat{\chi} := i\bigl(|c\rangle\langle\omega(c)| - |\omega(c)\rangle\langle c|\bigr) \wedge \hat{\kappa} := |c\rangle\langle c| - |\omega(c)\rangle\langle\omega(c)| \wedge P_L := \tfrac{1}{2}(I_2 + \hat{\chi}) \wedge P_R := \tfrac{1}{2}(I_2 - \hat{\chi}) \wedge |L\rangle := \tfrac{1}{\sqrt{2}}(|c\rangle - i|\omega(c)\rangle) \wedge |R\rangle := \tfrac{1}{\sqrt{2}}(|c\rangle + i|\omega(c)\rangle) \wedge \mathcal{H}_{\mathrm{ext}}(c) := \mathcal{H}_{\mathsf{v}} \otimes \mathcal{H}_\omega(c) \wedge P_{L/R}^{\mathrm{ext}} := I_2 \otimes P_{L/R} \wedge S_\chi := \begin{pmatrix} 1 & 1 \\ -i & i \end{pmatrix} \wedge U_\chi := I_2 \otimes S_\chi \wedge h(\mathbf{c}) := \tfrac{1}{2}\sum_{a=0}^{3} c_a \sigma_a \wedge \mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c}) := h(\mathbf{c}) \otimes I_2 \wedge \hat{Q}_{\mathrm{EM}} := q_{\mathrm{core}}(c)\,\hat{\kappa} \wedge \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) := h(\mathbf{c}) \otimes I_2 + q\, I_2 \otimes \hat{\kappa}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.1.5}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.2.2}, \text{D.BO.3.1}, \text{D.BO.3.2}

T.FR.6.1 [\hat{\omega},\hat{\chi},\hat{\kappa},H^1]
Stmt: \bigl( \hat{\omega}^2 = \hat{\chi}^2 = \hat{\kappa}^2 = I_2 \wedge \{\hat{\omega}, \hat{\chi}\} = \{\hat{\chi}, \hat{\kappa}\} = \{\hat{\kappa}, \hat{\omega}\} = 0 \wedge \hat{\omega}\hat{\chi} = -i\hat{\kappa} \wedge \hat{\chi}\hat{\kappa} = -i\hat{\omega} \wedge \hat{\kappa}\hat{\omega} = -i\hat{\chi} \bigr) \wedge \bigl( P_L^2 = P_L \wedge P_R^2 = P_R \wedge P_L P_R = 0 \wedge P_L + P_R = I_2 \wedge \mathfrak{T}(P_L) = \mathfrak{T}(P_R) = 1 \wedge \hat{\omega} P_L \hat{\omega} = P_R \wedge \hat{\kappa}|L\rangle = |R\rangle \bigr) \wedge \Bigl( \{ M \in \mathfrak{H}(\mathcal{H}_\omega) : \hat{\omega} M \hat{\omega} = -M \wedge M^2 = I_2 \} = \Bigl\{ \begin{pmatrix} a & iy \\ -iy & -a \end{pmatrix} : a^2 + y^2 = 1 \Bigr\} \Bigr) \wedge \Bigl( \forall h \in \mathrm{Hom}(\mathbb{Z}, \mathbb{Z}_2), \forall n \in \mathbb{Z} : h(-n) = h(n) \Bigr)
Proof:
\[\begin{aligned}
\hat{\omega} = \sigma_1 \wedge \hat{\chi} = -\sigma_2 \wedge \hat{\kappa} = \sigma_3 &\implies \hat{\omega}^2 = \hat{\chi}^2 = \hat{\kappa}^2 = I_2 \wedge \hat{\omega}\hat{\chi} = -i\hat{\kappa} \wedge \hat{\chi}\hat{\kappa} = -i\hat{\omega} \wedge \hat{\kappa}\hat{\omega} = -i\hat{\chi} && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
\hat{\omega} P_L \hat{\omega} = \tfrac{1}{2}(I_2 - \hat{\chi}) = P_R &\wedge \hat{\kappa}(|c\rangle - i|\omega(c)\rangle) = |c\rangle + i|\omega(c)\rangle \implies \hat{\kappa}|L\rangle = |R\rangle && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
M = \begin{pmatrix} a & x + iy \\ x - iy & b \end{pmatrix} \wedge \hat{\omega} M \hat{\omega} = -M \wedge M^2 = I_2 &\iff b = -a \wedge x = 0 \wedge a^2 + y^2 = 1 && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
\forall h \in \mathrm{Hom}(\mathbb{Z}, \mathbb{Z}_2) : h(-n) = -h(n) = h(n) \pmod{2} && [\text{M.BO.1.2}] \quad \blacksquare
\end{aligned}\]

T.FR.6.2 [\mathbf{F}_{\mathrm{ext}},F_{LR}]
Stmt: \Bigl( \forall i \in \{1,2,3\} : \bigl[\tfrac{1}{2}\sigma_i \otimes I_2, P_{L/R}^{\mathrm{ext}}\bigr] = 0 \wedge \sum_{i=1}^{3}\bigl(\tfrac{1}{2}\sigma_i \otimes I_2\bigr)^2 = \tfrac{3}{4} I_4 \neq 2\Pi_{\mathcal{R}} \wedge \{ M \in \mathrm{End}(\mathbb{C}^4) : \forall i : [M, \sigma_i \otimes I_2] = 0 \} = I_2 \otimes \mathrm{End}(\mathcal{H}_\omega) \Bigr) \wedge \Bigl( \tfrac{1}{2} U_\chi^\dagger \mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c}) U_\chi = h(\mathbf{c}) \otimes I_2 \wedge P_L^{\mathrm{ext}} \mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c}) P_R^{\mathrm{ext}} = 0 \Bigr) \wedge \Bigl( \bigl[h(\mathbf{c}) \otimes I_2, q I_2 \otimes \hat{\kappa}\bigr] = 0 \wedge \tfrac{1}{2} U_\chi^\dagger \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) U_\chi = h(\mathbf{c}) \otimes I_2 + q I_2 \otimes \sigma_1 \implies F_{LR} = F_{RL} = q I_2 \Bigr) \wedge \Bigl( \operatorname{spec}\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) = \Bigl\{ \tfrac{1}{2}(c_0 + s|\mathbf{c}|) + t q : s, t \in \{\pm 1\} \Bigr\} \wedge \Delta E_\chi = 2|q| \in \{0, 2\} \Bigr)
Proof:
\[\begin{aligned}
(\tfrac{1}{2}\sigma_i \otimes I_2)(I_2 \otimes P_{L/R}) = \tfrac{1}{2}\sigma_i \otimes P_{L/R} = (I_2 \otimes P_{L/R})(\tfrac{1}{2}\sigma_i \otimes I_2) &\wedge \sum_{i=1}^{3}\bigl(\tfrac{1}{2}\sigma_i \otimes I_2\bigr)^2 = \tfrac{3}{4} I_4 \neq 2\Pi_{\mathcal{R}} && [\text{D.FR.6.1}, \text{T.FR.3.4}, \text{M.BT.3.3}] \\
\tfrac{1}{2} S_\chi^\dagger I_2 S_\chi = I_2 \wedge \tfrac{1}{2} S_\chi^\dagger \hat{\kappa} S_\chi = \sigma_1 &\implies \tfrac{1}{2} U_\chi^\dagger \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) U_\chi = h(\mathbf{c}) \otimes I_2 + q I_2 \otimes \sigma_1 && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
&\implies F_{LL} = F_{RR} = h(\mathbf{c}) \wedge F_{LR} = F_{RL} = q I_2 && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
\bigl[h(\mathbf{c}) \otimes I_2, q I_2 \otimes \hat{\kappa}\bigr] = 0 \wedge \operatorname{spec}(h(\mathbf{c})) = \{\tfrac{1}{2}(c_0 \pm |\mathbf{c}|)\} \wedge \operatorname{spec}(q\hat{\kappa}) = \{\pm q\} &\implies \operatorname{spec}\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) = \{\tfrac{1}{2}(c_0 + s|\mathbf{c}|) + t q\} \wedge \Delta E_\chi = 2|q| && [\text{D.FR.6.1}, \text{T.BO.2.3}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.FR.6.3 [\mathbb{Z}_2^4,\mathrm{CPT}|_{\mathcal{H}_\omega}]
Stmt: \bigl( \langle \omega, C_{\mathrm{op}}, P_{\mathrm{op}}, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2^4 \bigr) \wedge \Bigl( \forall C \in \mathfrak{C}(\mathcal{R}) : w(C_{\mathrm{op}} C) = (-1)^{|E_C|} w(C) \wedge w(\Theta_{\mathfrak{L}} C) = w(C)^* \wedge w(P_{\mathrm{op}} C) = e^{i\pi\Theta(C)} w(C)^* \Bigr) \wedge \Bigl( \lambda_C := (-1)^{|E_C|} e^{i\pi\Theta(C)} \implies \mathrm{CPT}\big|_{\mathcal{H}_\omega(c)} = \lambda_c I_2 \wedge [\lambda_c I_2, \hat{\chi}] = 0 \wedge \mathfrak{T}(\lambda_c I_2) = 2\lambda_c \neq 0 = \mathfrak{T}(\pm\hat{\kappa}) \Bigr) \wedge \Bigl( \forall \mathbf{a} \in \{0,1\}^{E_{\mathrm{dir}}} : v_{\mathbf{a}}(R) = (-1)^{\sum_{e \in R} a_e} v_{\mathbf{0}}(R) \Bigr) \wedge \Bigl( \forall i,j \in \{1,2,3\} : \mathrm{Ad}_{\mathbb{S}}([J_i, K_j]) = [J_i, K_j] \Bigr)
Proof:
\[\begin{aligned}
[X, Y] = 0 \wedge X^2 = \mathrm{id}\ (\forall X, Y \in \{\omega, C_{\mathrm{op}}, P_{\mathrm{op}}, \Theta_{\mathfrak{L}}\}) &\implies \langle \omega, C_{\mathrm{op}}, P_{\mathrm{op}}, \Theta_{\mathfrak{L}} \rangle \cong \mathbb{Z}_2^4 && [\text{D.BO.2.4}, \text{T.QB.1.6}, \text{M.BO.1.2}] \\
w(P_{\mathrm{op}} C) = \mathcal{J}(C)\Bigl(\prod_{e \in E_C} \sigma_e e^{i(\pi - \alpha_e)\widehat{ds}^{\,2}(e)}\Bigr)(-1)^{\aleph} &= e^{i\pi\Theta(C)} w(C)^* && [\text{D.BO.2.4}, \text{T.BO.2.5}] \\
\lambda_{\omega(c)} = (-1)^{|E_{\omega(c)}|} e^{i\pi\Theta(\omega(c))} = \lambda_c &\implies \mathrm{CPT}\big|_{\mathcal{H}_\omega(c)} = \lambda_c I_2 \wedge \mathfrak{T}(\lambda_c I_2) = 2\lambda_c \neq 0 = \mathfrak{T}(\pm\hat{\kappa}) && [\text{T.BO.0.12}, \text{T.BO.2.5}, \text{D.FR.6.1}] \\
\sum_{\sigma} \prod_{e \in R} \sigma_e (-1)^{a_e} (-1)^{\aleph(\sigma)} &= (-1)^{\sum_{e \in R} a_e} v_{\mathbf{0}}(R) && [\text{D.FR.2.1}] \\
\mathrm{Ad}_{\mathbb{S}}([J_i, K_j]) &= [-J_i, -K_j] = [J_i, K_j] && [\text{T.QB.0.3}, \text{T.QB.0.4}] \quad \blacksquare
\end{aligned}\]

T.FR.6.4 [\mathrm{Ad}_{\mathbb{S}},J^+J^-]
Stmt: \Bigl( \operatorname{tr}(\mathrm{Ad}_{\mathbb{S}}) = 10 - 6 = 4 \wedge \bigl|\{ \mathcal{Y} \subseteq \{G, W, H, D^+, J^+, J^-\} : \mathcal{Y} \cap \{G, W, H, D^+\} \neq \emptyset \wedge \mathcal{Y} \cap \{J^+, J^-\} \neq \emptyset \}\bigr| = 45 \Bigr) \wedge \Bigl( \forall w = (s_1, \dots, s_L) \in \{J^+, J^-\}^L : \bigl( \forall r \le L : n_r := \sum_{j=1}^{r} \mathbf{1}_{J^+}(s_j) - \mathbf{1}_{J^-}(s_j) \in \{0, 1\} \bigr) \iff \bigl( \forall j \le L : (j \in 2\mathbb{Z} + 1 \implies s_j = J^+) \wedge (j \in 2\mathbb{Z} \implies s_j = J^-) \bigr) \Bigr) \wedge \Bigl( \forall n \in \tau_+ : \sum_{m_0 + m_1 = n} \frac{(2n)!}{(2m_0)!\,(2m_1)!} = 2^{2n - 1} \Bigr)
Proof:
\[\begin{aligned}
(2^4 - 1)(2^2 - 1) &= 15 \cdot 3 = 45 \wedge \operatorname{tr}(\mathrm{Ad}_{\mathbb{S}}) = 10 - 6 = 4 && [\text{T.FR.4.1}, \text{M.BO.1.1}] \\
n_0 = 0 \wedge (n_{r-1} = 0 \implies s_r = J^+) \wedge (n_{r-1} = 1 \implies s_r = J^-) &\iff w \in \operatorname{Pref}\bigl((J^+ J^-)^\omega\bigr) && [\text{D.QB.1.2}, \text{A.3}] \\
\sum_{m=0}^{n} \binom{2n}{2m} &= \tfrac{1}{2}\bigl((1 + 1)^{2n} + (1 - 1)^{2n}\bigr) = 2^{2n - 1} && [\text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.FR.6.5 [J_\eta,\mathcal{W},U_{ij}]
Stmt: \Bigl( J_\eta := \operatorname{diag}(-1, 1, 1, 1) \implies \bar{g}(a_{00}, q, -w) = J_\eta^{\mathrm{T}} \bar{g}(a_{00}, q, w) J_\eta \wedge \operatorname{sig}\bar{g}(a_{00}, q, -w) = (-,+,+,+) \Bigr) \wedge \Bigl( \mathcal{W} := W_1 + W_2 + W_3 \implies \mathcal{W}^3 = 3\mathcal{W} \wedge U_{C_3} = E_0 - \tfrac{1}{2}\mathcal{W}^2 - \tfrac{i}{2}\mathcal{W} \Bigr) \wedge \Bigl( \forall i \neq j \in \{1,2,3\}, k := 6 - i - j : U_{ij} := E_0 - (W_i + W_j)^2 \implies U_{ij}^2 = E_0 \wedge \forall X \in \{W, J, K\} : U_{ij} X_i U_{ij}^\dagger = X_j \wedge U_{ij} X_k U_{ij}^\dagger = -X_k \Bigr)
Proof:
\[\begin{aligned}
(J_\eta^{\mathrm{T}} \bar{g} J_\eta)_{00} = \bar{g}_{00} \wedge (J_\eta^{\mathrm{T}} \bar{g} J_\eta)_{ij} = \bar{g}_{ij} &\wedge (J_\eta^{\mathrm{T}} \bar{g} J_\eta)_{0i} = -\bar{g}_{0i} = \bar{g}_{0i}(a_{00}, q, -w) && [\text{D.QB.1.1}, \text{T.BO.0.1}] \\
\mathcal{W} = \sqrt{3}(\hat{n}\cdot W) \wedge \operatorname{spec}(\hat{n}\cdot W) = \{1, 0, -1\} &\implies \mathcal{W}^3 = 3\mathcal{W} \wedge \exp\Bigl(-\frac{2\pi i}{3}\hat{n}\cdot W\Bigr) = E_0 - \tfrac{1}{2}\mathcal{W}^2 - \tfrac{i}{2}\mathcal{W} = U_{C_3} && [\text{D.FR.5.1}, \text{T.QB.0.5}, \text{M.BT.3.1}] \\
X_{ij} := \frac{W_i + W_j}{\sqrt{2}} \wedge X_{ij}^3 = X_{ij} &\implies \exp(-i\pi X_{ij}) = E_0 - 2 X_{ij}^2 = E_0 - (W_i + W_j)^2 = U_{ij} \wedge U_{ij}^2 = E_0 && [\text{T.QB.0.5}, \text{M.BT.3.1}] \\
\forall X \in \{W, J, K\} : [W_a, X_b] = i\varepsilon_{abc} X_c &\implies U_{ij} X_i U_{ij}^\dagger = X_j \wedge U_{ij} X_k U_{ij}^\dagger = -X_k && [\text{T.QB.0.5}, \text{T.QB.0.7}, \text{M.BO.1.2}] \quad \blacksquare
\end{aligned}\]

T.FR.6.6 [T_{ab}(\mathbf{F}_{\mathrm{ext}})]
Stmt: \Bigl( \forall M \in \mathfrak{H}(\mathbb{C}^4) : T_{ab}(M) := \tfrac{1}{4}\mathfrak{T}\bigl(M(\sigma_a \otimes \sigma_b)\bigr)_{a,b=0}^{3} \Bigr) \implies \Bigl[ \operatorname{rk} T\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})\bigr) = \mathbf{1}_{\mathbf{c} \neq 0} \wedge \mathfrak{T}\bigl((h(\mathbf{c}) \otimes I_2)^\dagger (q I_2 \otimes \hat{\kappa})\bigr) = 0 \wedge \Bigl( \operatorname{rk} T\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q)\bigr) = 2 \iff q \neq 0 \wedge (c_1, c_2, c_3) \neq (0,0,0) \Bigr) \wedge \bigl( F_{LR} \neq 0 \iff q \neq 0 \bigr) \wedge \Bigl( \forall \lambda \in \mathbb{R} : \mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q) + \lambda I_4 = \mathbf{F}_{\mathrm{ext}}\bigl((c_0 + 2\lambda, c_1, c_2, c_3), q\bigr) \wedge P_L^{\mathrm{ext}}(\lambda I_4) P_R^{\mathrm{ext}} = 0 \Bigr) \Bigr]
Proof:
\[\begin{aligned}
T_{ab}\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})\bigr) = \tfrac{1}{2} c_a \delta_{b0} &\implies \operatorname{rk} T\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})\bigr) = \mathbf{1}_{\mathbf{c} \neq 0} && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
\mathfrak{T}(\hat{\kappa}) = 0 &\implies \mathfrak{T}\bigl((h(\mathbf{c}) \otimes I_2)^\dagger (q I_2 \otimes \hat{\kappa})\bigr) = q\,\mathfrak{T}(h(\mathbf{c}))\,\mathfrak{T}(\hat{\kappa}) = 0 && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
T_{ab}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q)\bigr) = \tfrac{1}{2} c_a \delta_{b0} + q \delta_{a0}\delta_{b3} &\implies \bigl( \operatorname{rk} T(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, q)) = 2 \iff q \neq 0 \wedge (c_1, c_2, c_3) \neq (0,0,0) \bigr) && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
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
\sum_{i=1}^{3} \hat{E}^{ii} = \sum_{i=1}^{3} E^{ii} - 3\cdot\tfrac{1}{3}\Sigma = 0 &\implies \dim_{\mathbb{R}} \operatorname{span}_{\mathbb{R}}\{\hat{E}^{11}, \hat{E}^{22}, \hat{E}^{33}\} = 3 - 1 = 2 && [\text{D.QB.0.2}, \text{M.BT.3.1}] \\
\det(x I_3 - P) = x^3 - 1 = (x - 1)(x^2 + x + 1) &\implies \det\bigl(x I_2 - P\big|_{\{\sum x_i = 0\}}\bigr) = x^2 + x + 1 \wedge \forall r \in \mathbb{Q} : \bigl(r + \tfrac{1}{2}\bigr)^2 + \tfrac{3}{4} > 0 && [\text{D.FR.5.1}, \text{M.FR.1.1}] \\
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

D.FR.7.1 [B,M,Q_k,W_k,g_\delta,g_\varepsilon]
Type: B \in (\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes 3} \wedge M \in \mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \wedge Q_k : \mathcal{P}_\circ^k \rightharpoonup \mathbb{Z} \wedge W_k : \mathbb{Z} \to \tau \wedge g_\delta, g_\varepsilon : \tau_+ \to \tau
Sema:
B(c_1, c_2, c_3) := \varepsilon_{ijk} c_1^i c_2^j c_3^k \wedge M(c, \bar{c}) := \delta^i{}_j c^j \bar{c}_i \wedge \Bigl( \mathcal{C}(\Sigma; C) = 1 \implies Q_k(c_1, \dots, c_k) := \sum_{i=1}^{k} q_{\mathrm{core}}(c_i) \Bigr) \wedge W_k(Q) := \bigl[ z^Q \bigr] (2 + z + z^{-1})^k \wedge g_\varepsilon(N) := \sum_{\substack{b \in \tau \\ 3b = N}} \frac{N!}{b!\, 6^b} \wedge g_\delta(N) := g(N) - g_\varepsilon(N)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.1.7}, \text{D.QB.0.2}, \text{D.QB.1.7}, \text{D.BO.0.5}, \text{D.BO.1.3}, \text{D.BO.2.2}, \text{D.BO.3.1}, \text{D.FR.0.6}

D.FR.7.2 [\mathcal{E}_\varepsilon,\mathcal{E}_\delta,\Sigma_n,\Sigma_p,\Sigma_{\bar{p}},\Sigma_{\pi^0},\Sigma_{\pi^\pm}]
Type: \mathcal{E}_\varepsilon, \mathcal{E}_\delta, \mathcal{E}_{\mathrm{ext}} \subseteq \mathcal{P}(E_{\mathrm{dir}}(\Gamma)) \wedge \Sigma_n, \Sigma_p, \Sigma_{\bar{p}}, \Sigma_{\pi^0}, \Sigma_{\pi^\pm} : \mathbf{Set}
Sema:
\mathcal{E}_\varepsilon(\mathcal{X}) := \{ R \in \mathcal{E}(\mathcal{X}) : \mathrm{tp}_{\mathcal{C}}(R) = \varepsilon \} \wedge \mathcal{E}_\delta(\mathcal{X}) := \{ R \in \mathcal{E}(\mathcal{X}) : \mathrm{tp}_{\mathcal{C}}(R) = \delta \} \wedge \mathcal{E}_{\mathrm{ext}}(\mathcal{X}) := \mathcal{E}_\varepsilon(\mathcal{X}) \cup \mathcal{E}_\delta(\mathcal{X}) \wedge \Sigma_n := \{ B : Q_3(B) = 0 \} \wedge \Sigma_p := \{ B : Q_3(B) = +1 \} \wedge \Sigma_{\bar{p}} := \omega(\Sigma_p) \wedge \Sigma_{\pi^0} := \{ M : Q_2(M) = 0 \} \wedge \Sigma_{\pi^\pm} := \{ M : Q_2(M) = \pm 1 \}
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.QB.0.2}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.FR.7.1}

D.FR.7.3 [\Pi_\nu,\Pi_\ell,T_3^{(\nu)},T_3^{(\ell)},T_3^{(\bar\nu)},T_3^{(\bar\ell)},T_3^{(n)},T_3^{(p)},T_3^{(\pi)},Y^{(\nu)},Y^{(\ell)},Y^{(\bar\nu)},Y^{(\bar\ell)},Y^{(n)},Y^{(p)},Y^{(\pi)}]
Type: \Pi_\nu, \Pi_\ell \in \mathrm{End}(\mathcal{H}_{\mathsf{v}}) \wedge T_3^{(\nu)}, T_3^{(\ell)}, T_3^{(\bar\nu)}, T_3^{(\bar\ell)}, T_3^{(n)}, T_3^{(p)}, Y^{(\nu)}, Y^{(\ell)}, Y^{(\bar\nu)}, Y^{(\bar\ell)}, Y^{(n)}, Y^{(p)} \in \tfrac{1}{2}\mathbb{Z} \wedge T_3^{(\pi)}, Y^{(\pi)} : \mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \to \mathbb{Z}
Sema:
\Pi_\nu := \tfrac{1}{2}(\sigma_0 - \sigma_3) \wedge \Pi_\ell := \tfrac{1}{2}(\sigma_0 + \sigma_3) \wedge T_3^{(\nu)} := -\tfrac{1}{2} \wedge T_3^{(\ell)} := +\tfrac{1}{2} \wedge T_3^{(\bar\nu)} := -T_3^{(\nu)} \wedge T_3^{(\bar\ell)} := -T_3^{(\ell)} \wedge T_3^{(n)} := -\tfrac{1}{2} \wedge T_3^{(p)} := +\tfrac{1}{2} \wedge T_3^{(\pi)}(M) := Q_2(M) \wedge Y^{(\nu)} := \mathfrak{T}(\Pi_\nu Q) - T_3^{(\nu)} \wedge Y^{(\ell)} := \mathfrak{T}(\Pi_\ell Q) - T_3^{(\ell)} \wedge Y^{(\bar\nu)} := -\mathfrak{T}(\Pi_\nu Q) - T_3^{(\bar\nu)} \wedge Y^{(\bar\ell)} := -\mathfrak{T}(\Pi_\ell Q) - T_3^{(\bar\ell)} \wedge Y^{(n)} := 0 - T_3^{(n)} \wedge Y^{(p)} := 1 - T_3^{(p)} \wedge Y^{(\pi)}(M) := Q_2(M) - T_3^{(\pi)}(M)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.3.2}, \text{D.QB.1.7}, \text{D.BO.2.1}, \text{D.BO.3.1}, \text{D.BO.3.2}, \text{D.FR.0.6}, \text{D.FR.7.1}

D.FR.7.4 [\mathfrak{ad},\mathsf{n}^{(\varepsilon)},\mathsf{n}^{(\delta)}]
Type: \mathfrak{ad} := \mathfrak{su}(3) \wedge \mathcal{N}^{(\varepsilon)}, \mathcal{N}^{(\delta)} \in \tau
Sema:
\mathcal{N}^{(\delta)} := \dim\bigl(\mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^*\bigr) - \dim \operatorname{span}_{\mathbb{C}}\{I_3\} \wedge \mathcal{N}^{(\varepsilon)} := \dim(\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes 3} - \dim\wedge^3(\mathcal{H}_{\mathfrak{s}}^{(3)}) - \dim\mathrm{Sym}^3(\mathcal{H}_{\mathfrak{s}}^{(3)}) \wedge \dim\mathfrak{ad} := |\Delta(\mathfrak{su}(3))| + \operatorname{rk}\mathfrak{su}(3)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.BO.1.1}, \text{D.BO.3.1}, \text{D.FR.0.6}

T.FR.7.1 [B,M,\Pi_{\mathcal{C}}]
Stmt: \Bigl( \partial_{\mathrm{c}}(\Sigma; C) = \emptyset \implies \mathcal{C}(\Sigma; C) = 1 \wedge F_{\mathrm{S}}^\Sigma(C) = F_{\mathrm{S}}\big|_\Sigma \Bigr) \wedge \Bigl( \forall H = H(a, z) \in \mathfrak{H}(\mathbb{C}^3) : \sum_{l=1}^{3} (H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = 3a\,\varepsilon_{ijk} \wedge (H \otimes I_3 - I_3 \otimes H^{\mathrm{T}})\operatorname{vec}(I_3) = 0 \Bigr) \wedge \Bigl( \dim_{\mathbb{C}} \bigl( (\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes 3} \bigr)^{\mathfrak{sl}(3)} = \dim_{\mathbb{C}} \bigl( \mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^* \bigr)^{\mathfrak{sl}(3)} = 1 \Bigr) \wedge \Bigl( \operatorname{Stab}_{S_3}(\varepsilon) = A_3 = C_3 = S_3 \cap \mathrm{SU}(3) \Bigr)
Proof:
\[\begin{aligned}
\partial_{\mathrm{c}}(\Sigma; C) = \emptyset &\implies \mathcal{C}(\Sigma; C) = 1 \implies F_{\mathrm{S}}^\Sigma(C) = F_{\mathrm{S}}\big|_\Sigma && [\text{D.QB.1.7}, \text{T.BO.1.5}] \\
\mathfrak{T}(H(a, z)) = 3a &\implies \sum_{l=1}^{3}(H_{il}\varepsilon_{ljk} + H_{jl}\varepsilon_{ilk} + H_{kl}\varepsilon_{ijl}) = 3a\,\varepsilon_{ijk} \wedge (H \otimes I_3 - I_3 \otimes H^{\mathrm{T}})\operatorname{vec}(I_3) = 0 && [\text{D.FR.5.1}, \text{T.FR.5.2}] \\
\operatorname{rk}(\rho_3) = 26 \wedge \operatorname{rk}(\rho_M) = 8 &\implies 27 - 26 = 1 \wedge 9 - 8 = 1 \wedge \operatorname{Stab}_{S_3}(\varepsilon) = A_3 = S_3 \cap \mathrm{SU}(3) && [\text{T.FR.5.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.FR.7.2 [Q_k,W_k,g_\delta,g_\varepsilon]
Stmt: \Bigl( Q_1(c) = q_{\mathrm{core}}(c) \wedge Q_{k_1 + k_2}(c_1, \dots, c_{k_1}, c'_1, \dots, c'_{k_2}) = Q_{k_1}(c_1, \dots, c_{k_1}) + Q_{k_2}(c'_1, \dots, c'_{k_2}) \wedge \operatorname{im}(Q_k) = \{-k, \dots, k\} \subset \mathbb{Z} \wedge \Bigl\{\pm\tfrac{1}{3}, \pm\tfrac{2}{3}\Bigr\} \cap \operatorname{im}(Q_k) = \emptyset \Bigr) \wedge \Bigl( \bigl(W_3(Q)\bigr)_{Q=-3}^{3} = (1, 6, 15, 20, 15, 6, 1) \wedge \bigl(W_2(Q)\bigr)_{Q=-2}^{2} = (1, 4, 6, 4, 1) \wedge \forall Q : W_k(Q) = W_k(-Q) \wedge \frac{W_3(0)}{W_3(\pm 1)} = \frac{4}{3} \Bigr) \wedge \Bigl( \bigl(g_\delta(N)\bigr)_{N=2}^{7} = (1, 0, 3, 10, 15, 105) \wedge \bigl(g_\varepsilon(N)\bigr)_{N=2}^{7} = (0, 1, 0, 0, 10, 0) \wedge \bigl( g_\varepsilon(N) \neq 0 \iff 3 \mid N \bigr) \wedge \bigl( N = 3 \implies \mathcal{E}_\delta = \emptyset \wedge Z_\delta = 0 \bigr) \Bigr)
Proof:
\[\begin{aligned}
\forall i : q_{\mathrm{core}}(c_i) \in \{-1, 0, +1\} \subset \mathbb{Z} &\implies \operatorname{im}(Q_k) = \{-k, \dots, k\} \subset \mathbb{Z} \wedge \Bigl\{\pm\tfrac{1}{3}, \pm\tfrac{2}{3}\Bigr\} \cap \mathbb{Z} = \emptyset && [\text{D.FR.7.1}, \text{T.BO.2.3}] \\
(2 + z + z^{-1})^2 = z^{-2} + 4 z^{-1} + 6 + 4 z + z^2 &\wedge (2 + z + z^{-1})^3 = z^{-3} + 6 z^{-2} + 15 z^{-1} + 20 + 15 z + 6 z^2 + z^3 && [\text{D.FR.7.1}, \text{M.FR.1.1}] \\
&\implies W_k(Q) = W_k(-Q) \wedge \frac{W_3(0)}{W_3(\pm 1)} = \frac{20}{15} = \frac{4}{3} && [\text{D.FR.7.1}, \text{T.BT.1.1}] \\
g(2..7) = (1, 1, 3, 10, 25, 105) \wedge g_\varepsilon(2..7) = (0, 1, 0, 0, 10, 0) &\implies g_\delta(2..7) = (1, 0, 3, 10, 15, 105) && [\text{T.BO.1.4}, \text{D.FR.7.1}] \\
N = 3 \wedge g_\delta(3) = 0 &\implies (3 - 2 = 1 \implies \mathcal{C} = 0) \implies \mathcal{E}_\delta = \emptyset \implies Z_\delta = 0 && [\text{T.BO.1.5}, \text{D.FR.7.1}] \quad \blacksquare
\end{aligned}\]

T.FR.7.3 [\omega,\Sigma_{\bar{A}},\mu_{\mathrm{hid}}]
Stmt: \Bigl( \omega|_{\mathcal{Q}} = \mathrm{id} \wedge \forall e \in E_{\mathcal{R}}(\Sigma) : \omega(e) \in E_{\mathcal{R}}(\Sigma) \Bigr) \implies \Bigl( |E_{\mathcal{R}}(\Sigma_{\bar{A}})| = |E_{\mathcal{R}}(\Sigma_A)| \wedge |\partial\Sigma_{\bar{A}}| = |\partial\Sigma_A| \wedge I_{\mathrm{hid}}(\Sigma_{\bar{A}}) = I_{\mathrm{hid}}(\Sigma_A) \wedge \mu_{\mathrm{hid}}(\Sigma_{\bar{A}}) = \mu_{\mathrm{hid}}(\Sigma_A) \Bigr) \wedge \Bigl( q_{\mathrm{EM}}(\omega C) = -q_{\mathrm{EM}}(C) \wedge \Theta_{\mathrm{int}}(\Sigma_{\bar{A}}) = \Theta_{\mathrm{int}}(\Sigma_A) \wedge \Pi_v(\omega C) = \bigl( -q_{\mathrm{EM}}(C),\, \mathbf{S}(C),\, \mu_{\mathrm{hid}}(C) \bigr) \Bigr) \wedge \Bigl( \Sigma_{\bar{A}} := \omega(\Sigma_A) \implies \forall A : m(\Sigma_{\bar{A}}) = m(\Sigma_A) \Bigr)
Proof: \[\begin{aligned} \omega : (p,q) \mapsto (q,p) &\implies \{s(\omega(e)), t(\omega(e))\} = \{s(e), t(e)\} \wedge \omega|_{\mathcal{Q}} = \mathrm{id} && [\text{D.QB.1.8}, \text{T.FR.6.3}] \\ \omega(\{s,t\}) = \{s,t\} \wedge \partial\Sigma = \{e : |\{s(e),t(e)\} \cap \Sigma| = 1\} &\implies |\partial\Sigma_{\bar{A}}| = |\partial\Sigma_A| \wedge |E_{\mathcal{R}}(\Sigma_{\bar{A}})| = |E_{\mathcal{R}}(\Sigma_A)| && [\text{D.FR.0.2}] \\ E_{\mathrm{tot}} = |E_{\mathcal{R}}|\ln 2 \wedge E_{\mathrm{vis}} = |\partial\Sigma|\ln 2 &\implies I_{\mathrm{hid}}(\Sigma_{\bar{A}}) = I_{\mathrm{hid}}(\Sigma_A) \implies \mu_{\mathrm{hid}}(\Sigma_{\bar{A}}) = \mu_{\mathrm{hid}}(\Sigma_A) && [\text{D.FR.0.2}] \\ \widehat{ds}^{\,2}(p,q) = \widehat{ds}^{\,2}(q,p) &\implies \Theta_{\mathrm{int}}(\Sigma_{\bar{A}}) = \Theta_{\mathrm{int}}(\Sigma_A) \wedge \mathrm{Hol}_{\mathrm{int}}(\Sigma_{\bar{A}}) = \mathrm{Hol}_{\mathrm{int}}(\Sigma_A) \wedge \mathbf{S}(\omega C) = \mathbf{S}(C) && [\text{T.BO.0.12}, \text{D.FR.0.2}] \\ q_{\mathrm{EM}}(c) = \tfrac{1}{2}(\sigma_{s(c)} - \sigma_{t(c)}) \wedge \omega : (\sigma_e \mapsto -\sigma_e,\ s \leftrightarrow t) &\implies q_{\mathrm{EM}}(\omega C) = \tfrac{1}{2}(-\sigma_t + \sigma_s) = -q_{\mathrm{EM}}(C) && [\text{D.QB.1.4}, \text{D.QB.1.8}] \\ \kappa_B^2(q,S) = \kappa_B^2(-q,S) \wedge \mu_{\mathrm{hid}}(\Sigma_{\bar{A}}) = \mu_{\mathrm{hid}}(\Sigma_A) &\implies m(\Sigma_{\bar{A}}) = m(\Sigma_A) && [\text{T.FR.4.2}, \text{D.FR.7.2}] \quad \blacksquare \end{aligned}\]

T.FR.7.4 [\mathsf{n}^{(\varepsilon)},\mathsf{n}^{(\delta)},\mathfrak{ad},C_{\mathfrak{q}}]
Stmt: \Bigl( \dim\bigl(\mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^*\bigr) = 9 \wedge \dim\operatorname{span}_{\mathbb{C}}\{I_3\} = 1 \implies \mathcal{N}^{(\delta)} = 9 - 1 = 8 \Bigr) \wedge \Bigl( \dim(\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes 3} = 27 \wedge \dim\wedge^3(\mathcal{H}_{\mathfrak{s}}^{(3)}) = 1 \wedge \dim\mathrm{Sym}^3(\mathcal{H}_{\mathfrak{s}}^{(3)}) = \binom{5}{3} = 10 \implies \mathcal{N}^{(\varepsilon)} = 27 - 1 - 10 = 16 \Bigr) \wedge \Bigl( \dim\mathfrak{su}(3) = 8 \wedge |\Delta(\mathfrak{su}(3))| = 6 \wedge \operatorname{rk}\mathfrak{su}(3) = 2 \implies \dim\mathfrak{ad} = 6 + 2 = 8 \wedge \mathcal{N}^{(\delta)} = \dim\mathfrak{ad} \Bigr) \wedge \Bigl( \mathcal{N}^{(\varepsilon)} = 2\dim\mathfrak{ad} = 16 = C_{\mathfrak{q}} \Bigr) \wedge \Bigl( P_{(123)} \in S_3 \cap \mathrm{SU}(3) = A_3 \wedge \mathrm{Ad}_{P_{(123)}}(X) := P_{(123)} X P_{(123)}^\dagger \implies \bigl(\dim\ker(\mathrm{Ad}_{P_{(123)}} - \omega^j I_8)\bigr)_{j=0}^{2} = (2, 3, 3) \Bigr) \wedge \Bigl( \forall \Sigma, \forall C : \mathcal{C}(\Sigma; C) = 1 \implies \Sigma \in \mathcal{E}_\varepsilon \cup \mathcal{E}_\delta \Bigr)
Proof:
\[\begin{aligned}
\dim\bigl(\mathcal{H}_{\mathfrak{s}}^{(3)} \otimes (\mathcal{H}_{\mathfrak{s}}^{(3)})^*\bigr) = 3 \cdot 3 = 9 &\wedge \dim\operatorname{span}_{\mathbb{C}}\{I_3\} = 1 \implies \mathcal{N}^{(\delta)} = 9 - 1 = 8 && [\text{T.BO.1.1}, \text{D.BO.1.2}, \text{M.BT.3.1}] \\
\dim(\mathcal{H}_{\mathfrak{s}}^{(3)})^{\otimes 3} = 27 \wedge \dim\wedge^3(\mathcal{H}_{\mathfrak{s}}^{(3)}) = \binom{3}{3} = 1 &\wedge \dim\mathrm{Sym}^3(\mathcal{H}_{\mathfrak{s}}^{(3)}) = \binom{5}{3} = 10 \implies \mathcal{N}^{(\varepsilon)} = 27 - 1 - 10 = 16 && [\text{T.FR.7.1}, \text{M.BO.1.1}, \text{M.BO.1.2}] \\
\dim\mathfrak{su}(3) = 3^2 - 1 = 8 \wedge \Delta(\mathfrak{su}(3)) = \pm\{(2,-1), (1,1), (-1,2)\} &\implies |\Delta(\mathfrak{su}(3))| = 6 \wedge \operatorname{rk}\mathfrak{su}(3) = 2 \implies \dim\mathfrak{ad} = 6 + 2 = 8 = \mathcal{N}^{(\delta)} && [\text{T.BO.1.2}, \text{T.FR.3.1}, \text{D.BO.1.2}] \\
\mathcal{N}^{(\varepsilon)} = 16 = 2 \cdot 8 = 2\dim\mathfrak{ad} \wedge \dim \mathcal{K}_1 = 16 &\implies \mathcal{N}^{(\varepsilon)} = C_{\mathfrak{q}} && [\text{T.FR.5.2}, \text{D.FR.7.1}] \\
P_{(123)} \in S_3 \cap \mathrm{SU}(3) = A_3 \wedge \mathrm{Ad}_{P_{(123)}}(P_{(123)}) = P_{(123)} &\implies \bigl(\dim\ker(\mathrm{Ad}_{P_{(123)}} - \omega^j I_8)\bigr)_{j=0}^{2} = (2, 3, 3) && [\text{T.FR.5.2}, \text{T.BO.1.1}, \text{M.BT.3.1}] \\
\partial_{\mathrm{c}}(\Sigma; C) = \emptyset \implies \mathcal{C}(\Sigma; C) = 1 &\implies \Sigma \in \mathcal{E}_\varepsilon \cup \mathcal{E}_\delta && [\text{T.FR.7.1}, \text{D.FR.7.2}] \quad \blacksquare
\end{aligned}

T.FR.7.5 [B,\mathbb{F},O(n),n_{\max}]
Stmt: \Bigl( \forall \Sigma, \forall C : \mathcal{C}(\Sigma; C) = 1 \wedge \Sigma \in \mathcal{E}_\varepsilon \implies |V(\Sigma)| \ge 4 \Bigr) \wedge \Bigl( \bigl(|V|, |E|, d\bigr)_{K_4} = (4,6,3) \wedge \bigl(|V|, |E|, d\bigr)_{Q_3} = (8,12,3) \wedge \bigl(|V|, |E|, d\bigr)_{O_6} = (6,12,4) \Bigr) \wedge \Bigl( d \le n_{\max} = 3 \iff O(n) = 0 \wedge d(O_6) = 4 > 3 \implies O\bigl(d(O_6)\bigr) > 0 \Bigr) \wedge \Bigl( |R| = 2|C_R| \wedge |C_R| = 2 \implies 4^{|C_R|} = 16 = \mathsf{n}^{(\varepsilon)} = C_{\mathfrak{q}} \Bigr)
Proof:
\[\begin{aligned}
\varepsilon_{ijk} = 0 \wedge i = j &\implies B(c_1, c_2, c_3) = 0 \implies |V| \ge 4 \wedge \bigl(|V|, |E|, d\bigr) \in \{(4,6,3), (8,12,3), (6,12,4)\} && [\text{D.FR.7.1}, \text{D.FR.4.1}] \\
d \le 3 = n_{\max} &\iff D_\tau(n) \le 16 = C_{\mathfrak{q}} \iff O(n) = 0 \wedge d(O_6) = 4 > 3 \implies D_\tau(4) = 32 > 16 && [\text{T.BT.3.2}, \text{T.BO.4.1}] \\
|R| = 2|C_R| \wedge |C_R| = 2 &\implies 4^{|C_R|} = 16 = \mathsf{n}^{(\varepsilon)} = C_{\mathfrak{q}} && [\text{T.FR.2.2}, \text{T.FR.2.6}, \text{T.FR.7.4}] \quad \blacksquare
\end{aligned}

T.FR.7.6 [\Pi_\nu,\Pi_\ell,T_3^{(\nu)},T_3^{(\ell)},T_3^{(\bar\nu)},T_3^{(\bar\ell)},T_3^{(n)},T_3^{(p)},T_3^{(\pi)},Y^{(\nu)},Y^{(\ell)},Y^{(\bar\nu)},Y^{(\bar\ell)},Y^{(n)},Y^{(p)},Y^{(\pi)}]
Stmt: \Bigl( \mathfrak{T}(\Pi_\nu Q) = 0 \wedge \mathfrak{T}(\Pi_\ell Q) = 1 \implies Y^{(\nu)} = \tfrac{1}{2} \wedge Y^{(\ell)} = \tfrac{1}{2} \Bigr) \wedge \Bigl( Y^{(\bar\nu)} = -\tfrac{1}{2} \wedge Y^{(\bar\ell)} = -\tfrac{1}{2} \Bigr) \wedge \Bigl( Q_3(B) = 0\ (B \in \Sigma_n) \wedge Q_3(B) = +1\ (B \in \Sigma_p) \implies Y^{(n)} = \tfrac{1}{2} \wedge Y^{(p)} = \tfrac{1}{2} \Bigr) \wedge \Bigl( \forall M : Y^{(\pi)}(M) = 0 \Bigr) \wedge \Bigl( T_3^{(\nu)} + Y^{(\nu)} = 0 \wedge T_3^{(\ell)} + Y^{(\ell)} = 1 \wedge T_3^{(\bar\nu)} + Y^{(\bar\nu)} = 0 \wedge T_3^{(\bar\ell)} + Y^{(\bar\ell)} = -1 \wedge T_3^{(n)} + Y^{(n)} = 0 \wedge T_3^{(p)} + Y^{(p)} = 1 \wedge \forall M : T_3^{(\pi)}(M) + Y^{(\pi)}(M) = Q_2(M) \Bigr) \wedge \Bigl( Y^{(\bar\nu)} = -Y^{(\nu)} \wedge Y^{(\bar\ell)} = -Y^{(\ell)} \Bigr) \wedge \Bigl( Y^{(\nu)} = Y^{(\ell)} = Y^{(n)} = Y^{(p)} = \tfrac{1}{2} \wedge Y^{(\bar\nu)} = Y^{(\bar\ell)} = -\tfrac{1}{2} \Bigr)
Proof:
\[\begin{aligned}
Q = \operatorname{diag}(1,0) = \tfrac{1}{2}(\sigma_0 + \sigma_3) &\implies \Pi_\nu Q = \tfrac{1}{4}(\sigma_0 - \sigma_3)(\sigma_0 + \sigma_3) = 0 \wedge \Pi_\ell Q = \tfrac{1}{4}(\sigma_0 + \sigma_3)^2 = \tfrac{1}{2}(\sigma_0 + \sigma_3) \implies \mathfrak{T}(\Pi_\nu Q) = 0 \wedge \mathfrak{T}(\Pi_\ell Q) = 1 && [\text{D.BO.3.2}, \text{T.BO.3.3}, \text{D.FR.7.3}, \text{M.BT.3.1}] \\
\mathfrak{T}(\Pi_\nu Q) = 0 \wedge T_3^{(\nu)} = -\tfrac{1}{2} &\implies Y^{(\nu)} = \tfrac{1}{2} \wedge T_3^{(\nu)} + Y^{(\nu)} = 0 && [\text{D.FR.7.3}] \\
\mathfrak{T}(\Pi_\ell Q) = 1 \wedge T_3^{(\ell)} = +\tfrac{1}{2} &\implies Y^{(\ell)} = \tfrac{1}{2} \wedge T_3^{(\ell)} + Y^{(\ell)} = 1 && [\text{D.FR.7.3}] \\
T_3^{(\bar\nu)} = -T_3^{(\nu)} \wedge Y^{(\bar\nu)} = -\mathfrak{T}(\Pi_\nu Q) - T_3^{(\bar\nu)} &\implies Y^{(\bar\nu)} = -\tfrac{1}{2} = -Y^{(\nu)} \wedge T_3^{(\bar\nu)} + Y^{(\bar\nu)} = 0 && [\text{D.FR.7.3}, \text{T.BO.2.3}] \\
T_3^{(\bar\ell)} = -T_3^{(\ell)} \wedge Y^{(\bar\ell)} = -\mathfrak{T}(\Pi_\ell Q) - T_3^{(\bar\ell)} &\implies Y^{(\bar\ell)} = -\tfrac{1}{2} = -Y^{(\ell)} \wedge T_3^{(\bar\ell)} + Y^{(\bar\ell)} = -1 && [\text{D.FR.7.3}, \text{T.BO.2.3}] \\
B \in \Sigma_n \wedge Q_3(B) = 0 \wedge T_3^{(n)} = -\tfrac{1}{2} &\implies Y^{(n)} = \tfrac{1}{2} \wedge T_3^{(n)} + Y^{(n)} = 0 && [\text{D.FR.7.2}, \text{D.FR.7.3}] \\
B \in \Sigma_p \wedge Q_3(B) = +1 \wedge T_3^{(p)} = +\tfrac{1}{2} &\implies Y^{(p)} = \tfrac{1}{2} \wedge T_3^{(p)} + Y^{(p)} = 1 && [\text{D.FR.7.2}, \text{D.FR.7.3}] \\
T_3^{(\pi)}(M) = Q_2(M) &\implies Y^{(\pi)}(M) = 0 \wedge T_3^{(\pi)}(M) + Y^{(\pi)}(M) = Q_2(M) && [\text{D.FR.7.3}] \quad \blacksquare
\end{aligned}

D.FR.8.1 [\theta_A,\kappa_A,\varpi_A]
Type: A \in \mathfrak{I}_{\mathbf{F}} \wedge \theta_A, \kappa_A, \varpi_A \in \mathbb{R}
Sema:
\varrho_A \ge 1 \wedge \theta_A := \frac{4}{\varrho_A} \wedge \kappa_A := \frac{\theta_A}{2} \wedge \varepsilon_q = \tfrac{1}{2}\sin^2\kappa_A \wedge \varpi_A := \cos\theta_A \wedge \varpi_A = 1 - 4\varepsilon_q
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.8.1}

D.FR.8.2 [a_{\varrho=1},\varepsilon_q^{(\varrho=1)}]
Type: a_{\varrho=1} \in \mathbb{C} \wedge \varepsilon_q^{(\varrho=1)} \in \mathbb{R}
Sema:
\varepsilon_q^{(\varrho=1)} := \tfrac{1}{2}\sin^2 2 \wedge a_{\varrho=1} := \sqrt{1 - 2\varepsilon_q^{(\varrho=1)}} + i\sqrt{2\varepsilon_q^{(\varrho=1)}} \wedge |a_{\varrho=1}| = 1 \wedge a_{\varrho=1} = \cos(\pi - 2) + i\sin(\pi - 2) = e^{i(\pi - 2)}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BO.0.1}

D.FR.8.3 [\mathcal{R},\varepsilon_q^{\mathrm{floor}},\varepsilon_q^{\mathrm{pole}},\varepsilon_q^{\mathrm{fam}},\varepsilon_q^{\mathrm{real}},\varepsilon_q^{\mathrm{amb}},\Omega^{\mathrm{floor}},m^{\mathrm{pole}},\mathfrak{n}]
Type: \varepsilon_q^{\mathrm{floor}}, \varepsilon_q^{\mathrm{pole}}, \varepsilon_q^{\mathrm{fam}}, \varepsilon_q^{\mathrm{real}}, \Omega^{\mathrm{floor}} \in \mathbb{R} \wedge m^{\mathrm{pole}} : \mathbb{N} \to \mathbb{R}_{>0} \wedge \mathfrak{n} \in \mathbb{N}
Sema:
\mathcal{R} := \{ \mathrm{floor}, \mathrm{pole}, \mathrm{fam}, \mathrm{real} \} \wedge \varepsilon_q^{\mathrm{floor}} = 0 \wedge \Omega^{\mathrm{floor}} = 1 \wedge \varepsilon_q^{\mathrm{pole}} = 0 \wedge m^{\mathrm{pole}}(\mathfrak{n}) := \frac{\ln \mathfrak{n}}{\mathfrak{h}} \wedge \varepsilon_q^{\mathrm{fam}} := \varepsilon_q \wedge \varepsilon_q^{\mathrm{real}} := \varepsilon_q^{\mathrm{amb}} \wedge 0 \le \varepsilon_q^{\mathrm{fam}} \le \tfrac{1}{2} \wedge 0 \le \varepsilon_q^{\mathrm{amb}} \le \tfrac{1}{4}
Basis: \text{D.FR.8.1}, \text{D.FR.5.1}, \text{D.FR.5.6}, \text{D.FR.0.1}, \text{D.QB.1.1}

D.FR.8.4 [\theta_j,\Theta_j,\delta_{\mathrm{ch}},\varepsilon_q^{(j)},\mathrm{Or}]
Type: \theta_j, \Theta_j : \mathbb{R} \to \mathbb{R} \wedge \delta_{\mathrm{ch}} \in \mathbb{R} \wedge \varepsilon_q^{(j)} \in \mathbb{R} \wedge \mathrm{Or} : \{0,1,2\} \to \{e,\mu,\tau\}
Sema:
\theta_j(\delta_{\mathrm{ch}}) := \Bigl( \frac{\pi}{6} - \delta_{\mathrm{ch}} \Bigr) + \frac{2\pi j}{3} \wedge \Theta_j := \arccos\bigl( \cos\theta_j(\delta_{\mathrm{ch}}) \bigr) \wedge \varepsilon_q^{(j)} := \frac{1}{2}\sin^2\Bigl( \frac{\Theta_j}{2} \Bigr) = \frac{1 - \cos\Theta_j}{4} \wedge 0 \le \varepsilon_q^{(j)} \le \frac{1}{2} \wedge \Bigl( \varepsilon_q^{(j)} < \frac{2 - \sqrt{2}}{8} \iff \Theta_j < \frac{\pi}{4} \Bigr) \wedge \Bigl( \frac{2 - \sqrt{2}}{8} \le \varepsilon_q^{(j)} \le \frac{2 + \sqrt{2}}{8} \iff \frac{\pi}{4} \le \Theta_j \le \frac{3\pi}{4} \Bigr) \wedge \Bigl( \varepsilon_q^{(j)} > \frac{2 + \sqrt{2}}{8} \iff \Theta_j > \frac{3\pi}{4} \Bigr) \wedge \mathrm{Or}(0) := e \wedge \mathrm{Or}(1) := \mu \wedge \mathrm{Or}(2) := \tau \wedge \varepsilon_q(\mathrm{Or}(j)) = \varepsilon_q^{(j)}
Basis: \text{D.FR.8.1}, \text{D.FR.8.3}, \text{D.FR.5.1}, \text{D.FR.0.1}, \text{T.FR.5.3}, \text{T.FR.5.4}, \text{T.FR.5.5}

D.FR.8.5 [\varepsilon_q^{\mathrm{amb}},\Omega^{\mathrm{amb}},\mathcal{M}]
Type: \varepsilon_q^{\mathrm{amb}}, \Omega^{\mathrm{amb}} : \mathcal{M} \to \mathbb{R}
Sema:
\varepsilon_q^{\mathrm{amb}}(x) \in \Bigl[ 0, \frac{1}{4} \Bigr] \wedge \Omega^{\mathrm{amb}}(x)^2 := 1 - 4\varepsilon_q^{\mathrm{amb}}(x) \wedge \Bigl( \varepsilon_q^{\mathrm{amb}} = 0 \implies \Omega^{\mathrm{amb}} = 1 \Bigr) \wedge \Bigl( \varepsilon_q^{\mathrm{amb}} \to \frac{1}{4} \implies \Omega^{\mathrm{amb}} \to 0 \Bigr) \wedge \varepsilon_q^{\mathrm{real}} = \varepsilon_q^{\mathrm{amb}} \wedge \Omega^{\mathrm{amb}} = \Omega
Basis: \text{D.FR.8.1}, \text{D.FR.8.3}, \text{D.FR.8.4}, \text{D.FR.0.1}, \text{D.QB.1.1}

D.FR.8.6 [\sigma_{\mathrm{rot}},\rho_{\mathrm{rot}}]
Type: \sigma_{\mathrm{rot}} : \{0,1,2\} \to \{0,1,2\} \wedge \rho_{\mathrm{rot}} \in \{+1,-1\}
Sema:
\sigma_{\mathrm{rot}}(k) := (k+1) \bmod 3 \wedge \rho_{\mathrm{rot}} := \operatorname{sgn}\sigma_{\mathrm{rot}} = +1 \wedge \forall j \in \{0,1,2\} : \theta_j(\delta_{\mathrm{ch}}) = \varphi_{\sigma_{\mathrm{rot}}(j)}\Bigl( \delta_{\mathrm{ch}}; \tfrac{2\pi}{3}, \tfrac{2\pi}{3} \Bigr) - \Bigl( \tfrac{\pi}{2} + 2\delta_{\mathrm{ch}} \Bigr)
Basis: \text{D.FR.5.1}, \text{D.FR.8.1}, \text{D.FR.8.4}, \text{T.FR.5.1}, \text{T.FR.5.3}

T.FR.8.1 [\varpi_A,\varrho_A,\theta_A]
Stmt: \Bigl( \varpi_A = \cos\frac{4}{\varrho_A} \wedge \varrho_A \ge 1 \Bigr) \implies \Bigl( \varpi_A < 0 \iff \frac{8}{3\pi} < \varrho_A < \frac{8}{\pi} \Bigr)
Proof:
\[\begin{aligned}
\varpi_A = \cos\theta_A \wedge \theta_A = \frac{4}{\varrho_A} \wedge \varrho_A \ge 1 &\implies 0 < \theta_A \le 4 < \frac{3\pi}{2} && [\text{D.FR.8.1}] \\
0 < \theta_A < \frac{3\pi}{2} &\implies \Bigl( \varpi_A < 0 \iff \frac{\pi}{2} < \theta_A < \frac{3\pi}{2} \Bigr) && [\text{D.FR.8.1}] \\
\frac{\pi}{2} < \frac{4}{\varrho_A} < \frac{3\pi}{2} \iff \frac{8}{3\pi} < \varrho_A < \frac{8}{\pi} \wedge \frac{8}{3\pi} = 0.84883 \wedge \frac{8}{\pi} = 2.54648 && [\text{D.FR.8.1}] \quad \blacksquare
\end{aligned}
\]

T.FR.8.2 [\theta_A,\varrho_A]
Stmt: \forall A \in \mathfrak{I}_{\mathbf{F}} : \theta_A \neq \frac{\pi}{2} \wedge \theta_A \neq \pi
Proof:
\[\begin{aligned}
\theta_A = \frac{\pi}{2} &\implies \varrho_A = \frac{8}{\pi} = 2.54648 \notin \mathbb{Z} && [\text{D.FR.8.1}] \\
\theta_A = \pi &\implies \varrho_A = \frac{4}{\pi} = 1.27324 \notin \mathbb{Z} && [\text{D.FR.8.1}] \\
\bigl( \varrho_{J^+}, \varrho_{J^-}, \varrho_G, \varrho_W, \varrho_H, \varrho_{D^+}, \varrho_{\mathrm{EM}}, \varrho_{\mathrm{S}}, \varrho_{D^-} \bigr) = (3, 3, 5, 3, 1, 1, 1, 8, 1) &\implies \varrho_A \in \mathbb{Z} \implies \theta_A \notin \bigl\{ \tfrac{\pi}{2}, \pi \bigr\} && [\text{T.BO.8.1}] \quad \blacksquare
\end{aligned}
\]

T.FR.8.3 [\varpi_A,\varrho_A]
Stmt: \Bigl( \bigl\{ \varrho_A \bigr\}_{A \in \mathfrak{I}_{\mathbf{F}}} = \{ 1, 3, 5, 8 \} \Bigr) \implies \Bigl( \varpi_A < 0 \iff \varrho_A = 1 \Bigr)
Proof:
\[\begin{aligned}
0.84883 < \varrho_A < 2.54648 \wedge \{ 1, 3, 5, 8 \} \cap (0.84883, 2.54648) = \{ 1 \} &\implies \bigl( \varpi_A < 0 \iff \varrho_A = 1 \bigr) && [\text{T.FR.8.1}, \text{T.BO.8.1}] \\
\varrho_A = 1 &\implies \varpi_A = \cos 4 = -0.65364 && [\text{D.FR.8.1}] \\
\varrho_A \in \{ 3, 5, 8 \} &\implies \varpi_A \in \{ 0.23524, 0.69671, 0.87758 \} && [\text{D.FR.8.1}] \quad \blacksquare
\end{aligned}
\]

T.FR.8.4 [\theta_A,\kappa_A,\varpi_A,\varrho_A]
Stmt: \Bigl( A, B \in \mathfrak{I}_{\mathbf{F}} \wedge \varrho_A > \varrho_B \ge 3 \Bigr) \implies \Bigl( \varepsilon_q(A) < \varepsilon_q(B) \wedge \varpi_A > \varpi_B \Bigr)
Proof:
\[\begin{aligned}
\varrho_A > \varrho_B \ge 3 &\implies 0 < \theta_A < \theta_B \le \tfrac{4}{3} && [\text{D.FR.8.1}, \text{T.BO.8.1}] \\
0 < \tfrac{\theta_A}{2} < \tfrac{\theta_B}{2} \le \tfrac{2}{3} < \tfrac{\pi}{2} &\implies \sin\tfrac{\theta_A}{2} < \sin\tfrac{\theta_B}{2} \implies \varepsilon_q(A) < \varepsilon_q(B) && [\text{D.FR.8.1}] \\
0 < \theta_A < \theta_B \le \tfrac{4}{3} < \pi &\implies \cos\theta_A > \cos\theta_B \implies \varpi_A > \varpi_B && [\text{D.FR.8.1}] \quad \blacksquare
\end{aligned}

T.FR.8.5 [\mathsf{w}_\nu,\varkappa_\nu,\theta_{\varrho=1},C_{\mathfrak{q}},a_{\varrho=1}]
Stmt: \Bigl( \frac{\theta_{\varrho=1}}{2\,C_{\mathfrak{q}}} = \frac{4}{32} = \varkappa_\nu = \frac{1}{8} \Bigr) \wedge \Bigl( \mathsf{w}_\nu^{C_{\mathfrak{q}}} = e^{i\varkappa_\nu C_{\mathfrak{q}}} = e^{2i} = -\overline{a_{\varrho=1}} \Bigr)
Proof:
\[\begin{aligned}
\theta_A := \frac{4}{\varrho_A} \wedge \varrho_A \ge 1 &\implies \theta_{\varrho=1} = \frac{4}{1} = 4 && [\text{D.FR.8.1}] \\
C_{\mathfrak{q}} = 16 \wedge \varkappa_\nu := \frac{2}{\dim\mathcal{K}_1} = \frac{1}{8} \wedge \dim\mathcal{K}_1 = 16 &\implies \varkappa_\nu = \frac{1}{8} = \frac{4}{32} = \frac{\theta_{\varrho=1}}{2 C_{\mathfrak{q}}} && [\text{D.FR.5.2}, \text{T.BT.3.2}, \text{T.FR.5.2}] \\
\mathsf{w}_\nu := e^{i\varkappa_\nu} \wedge C_{\mathfrak{q}} = 16 &\implies \mathsf{w}_\nu^{C_{\mathfrak{q}}} = e^{i\varkappa_\nu C_{\mathfrak{q}}} = e^{i \cdot \tfrac{1}{8} \cdot 16} = e^{2i} && [\text{D.FR.5.2}, \text{T.BT.3.2}] \\
a_{\varrho=1} = e^{i(\pi - 2)} \wedge e^{i\pi} e^{-i(\pi - 2)} = e^{2i} &\implies e^{2i} = -\overline{a_{\varrho=1}} && [\text{D.FR.8.2}, \text{T.BT.2.3}] \quad \blacksquare
\end{aligned}

T.FR.8.6 [\varrho_A,\theta_A,\varepsilon_q]
Stmt: \Bigl( \forall k \in \tau_+ \setminus \{1\} : \frac{4}{\arccos\bigl( 1 - 2\sin^2\tfrac{2}{k} \bigr)} = k \Bigr) \wedge \Bigl( \frac{4}{\arccos\bigl( 1 - 2\sin^2 2 \bigr)} = \frac{4}{2\pi - 4} = 1.75193 \Bigr) \wedge \Bigl( \frac{4}{\arccos(1 - 4\varepsilon_q)} \in \mathbb{Z} \implies \exists k \in \tau_+ \setminus \{1\} : \varepsilon_q = \tfrac{1}{2}\sin^2\tfrac{2}{k} \Bigr)
Proof:
\[\begin{aligned}
1 - 2\sin^2\tfrac{2}{k} = \cos\tfrac{4}{k} \wedge 0 < \tfrac{4}{k} < \pi\ (k \ge 2) &\implies \arccos\bigl( 1 - 2\sin^2\tfrac{2}{k} \bigr) = \tfrac{4}{k} \implies \frac{4}{\arccos(\cdot)} = k && [\text{M.BT.2.2}] \\
1 - 2\sin^2 2 = \cos 4 \wedge \pi < 4 < 2\pi &\implies \arccos(\cos 4) = 2\pi - 4 \implies \frac{4}{2\pi - 4} = 1.75193 && [\text{M.BT.2.2}] \\
\varrho(\varepsilon_q) := \frac{4}{\arccos(1 - 4\varepsilon_q)} \in \mathbb{Z} \wedge \varrho \ge 1 &\implies \varrho = k \in \tau_+ \implies 1 - 4\varepsilon_q = \cos\tfrac{4}{k} \implies \varepsilon_q = \tfrac{1}{2}\sin^2\tfrac{2}{k} && [\text{D.FR.8.1}] \quad \blacksquare
\end{aligned}

T.FR.8.7 [\theta_j,\Theta_j,\mathrm{Or},\delta_\ell,\rho_{\mathrm{rot}},\sigma_{\mathrm{rot}}]
Stmt: \Bigl( \delta_{\mathrm{ch}} = \delta_\ell = \tfrac{2}{9} \wedge \sigma_{\mathrm{rot}}(j) := (j+1) \bmod 3 \wedge \rho_{\mathrm{rot}} = +1 \wedge \forall j \in \{0,1,2\} : \theta_j(\delta_\ell) = \varphi_{\sigma_{\mathrm{rot}}(j)}\Bigl( \delta_\ell; \tfrac{2\pi}{3}, \tfrac{2\pi}{3} \Bigr) - \Bigl( \tfrac{\pi}{2} + 2\delta_\ell \Bigr) \Bigr) \implies \Bigl( \Theta_0(\delta_\ell) < \tfrac{\pi}{4} \wedge \Theta_1(\delta_\ell) > \tfrac{3\pi}{4} \wedge \tfrac{\pi}{4} \le \Theta_2(\delta_\ell) \le \tfrac{3\pi}{4} \Bigr)
Proof:
\[\begin{aligned}
\delta_\ell = \tfrac{2}{9} \wedge \theta_j(\delta) := \tfrac{\pi}{6} - \delta + \tfrac{2\pi j}{3} &\implies \theta_0 = \tfrac{\pi}{6} - \tfrac{2}{9} \wedge \theta_1 = \tfrac{5\pi}{6} - \tfrac{2}{9} \wedge \theta_2 = \tfrac{3\pi}{2} - \tfrac{2}{9} && [\text{D.FR.8.4}] \\
\Theta_j := \arccos(\cos\theta_j) \wedge \theta_0 \in \bigl(0, \tfrac{\pi}{4}\bigr) &\implies \Theta_0 < \tfrac{\pi}{4} && [\text{D.FR.8.4}, \text{M.BT.2.2}] \\
\theta_1 \in \bigl(\tfrac{3\pi}{4}, \pi\bigr) &\implies \Theta_1 > \tfrac{3\pi}{4} && [\text{D.FR.8.4}, \text{M.BT.2.2}] \\
\theta_2 - 2\pi \in \bigl[\tfrac{\pi}{4}, \tfrac{3\pi}{4}\bigr] &\implies \tfrac{\pi}{4} \le \Theta_2 \le \tfrac{3\pi}{4} && [\text{D.FR.8.4}, \text{M.BT.2.2}] \\
\sigma_{\mathrm{rot}}(j) := (j+1) \bmod 3 &\implies \bigl( \sigma_{\mathrm{rot}}(0), \sigma_{\mathrm{rot}}(1), \sigma_{\mathrm{rot}}(2) \bigr) = (1,2,0) \wedge \mathrm{Or}(\sigma_{\mathrm{rot}}(j)) = \mathrm{Or}(j+1) && [\text{D.FR.8.6}, \text{D.FR.8.4}] \\
\rho_{\mathrm{rot}} = +1 \wedge \sigma_{\mathrm{rot}}(j) = (j+1) \bmod 3 &\implies \mathrm{Or}(\sigma_{\mathrm{rot}}(j)) = \mathrm{Or}(j+1) \wedge \Theta_0 < \Theta_1 \wedge \Theta_0 < \Theta_2 && [\text{D.FR.8.6}, \text{D.FR.8.4}] \quad \blacksquare
\end{aligned}
\]

D.HD.1.1 [T_\ell,D_\ell,\mathcal{L}_\phi,T^{\mathrm{H}},T^{\mathrm{C}},Z_N,X_N,\hat{L}_z]
Type: T_\ell, D_\ell : \mathbb{Q}[x, \ell] \to \mathbb{Q}[x, \ell] \wedge \mathcal{L}_\phi \in C^\infty(M) \wedge T^{\mathrm{H}}_{\mu\nu}, T^{\mathrm{C}}_{\mu\nu} \in \mathcal{T}^0_2(M) \wedge Z_N, X_N \in \mathrm{U}(N) \wedge \hat{L}_z : C^\infty(S^1) \to C^\infty(S^1)
Sema:
(T_\ell f)(x) := f(x + \ell) \wedge (D_\ell f)(x) := \frac{f(x + \ell) - f(x)}{\ell} \wedge \mathcal{L}_\phi := -\tfrac{1}{2} g^{\alpha\beta}\partial_\alpha\phi\,\partial_\beta\phi - \tfrac{1}{2} m^2 \phi^2 \wedge T^{\mathrm{H}}_{\mu\nu} := \partial_\mu\phi\,\partial_\nu\phi + g_{\mu\nu}\mathcal{L}_\phi \wedge T^{\mathrm{C}}_{\mu\nu} := \frac{\partial\mathcal{L}_\phi}{\partial(\partial^\mu\phi)}\partial_\nu\phi - g_{\mu\nu}\mathcal{L}_\phi \wedge Z_N |k\rangle := \zeta_N^k |k\rangle \wedge X_N |k\rangle := |k + 1 \bmod N\rangle \wedge \hat{L}_z := -i\partial_\theta
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.BO.3.1}, \text{D.FR.0.6}, \text{D.FR.0.7}, \text{D.FR.7.1}

T.HD.1.1 [\mathrm{Cat}_m,j(e),\mathrm{Hom}(\mathbb{Q}/\mathbb{Z},S_3)]
Stmt: \Bigl( \mathcal{D}_{2m} := \Bigl\{ (s_1, \dots, s_{2m}) \in \{J^+, J^-\}^{2m} : \forall r \le 2m : \sum_{j=1}^{r}(\mathbf{1}_{J^+}(s_j) - \mathbf{1}_{J^-}(s_j)) \ge 0 \wedge \sum_{j=1}^{2m}(\mathbf{1}_{J^+}(s_j) - \mathbf{1}_{J^-}(s_j)) = 0 \Bigr\} \implies |\mathcal{D}_{2m}| = \frac{1}{m + 1}\binom{2m}{m} \Bigr) \wedge \Bigl( \forall c = (e_1, \dots, e_k) \in \mathcal{P}_{\mathcal{R}} : j(e) := \tfrac{1}{2}(\sigma_{s(e)} - \sigma_{t(e)}) \implies \sum_{i=1}^{k} j(e_i) = q_{\mathrm{EM}}(c) \wedge (\partial c = 0 \implies q_{\mathrm{EM}}(c) = 0) \wedge \partial^2 = 0 \Bigr) \wedge \Bigl( \mathrm{Hom}_{\mathrm{Grp}}(\mathbb{Q}/\mathbb{Z}, S_3) = \{ 1 \} \Bigr)
Proof:
\[\begin{aligned}
|\mathcal{D}_{2m}| = \frac{1}{m + 1}\binom{2m}{m} && [\text{M.BO.1.1}] \\
\sum_{i=1}^{k} \tfrac{1}{2}(\sigma_{s(e_i)} - \sigma_{t(e_i)}) &= \tfrac{1}{2}(\sigma_{s(e_1)} - \sigma_{t(e_k)}) = q_{\mathrm{EM}}(c) \wedge (s(c) = t(c) \implies q_{\mathrm{EM}}(c) = 0) && [\text{D.QB.1.3}, \text{D.QB.1.4}] \\
\forall \varphi \in \mathrm{Hom}_{\mathrm{Grp}}(\mathbb{Q}/\mathbb{Z}, S_3), \forall x \in \mathbb{Q}/\mathbb{Z} &: \exists y \in \mathbb{Q}/\mathbb{Z} : 6y = x \implies \varphi(x) = \varphi(y)^6 = e && [\text{T.BO.1.1}, \text{M.BO.1.2}] \quad \blacksquare
\end{aligned}\]

T.HD.1.2 [D_\ell,u(\theta)]
Stmt: \Bigl( \forall f \in \mathbb{Q}[x, \ell] : [\hat{x}, D_\ell] f = -T_\ell f \wedge T_\ell(\hat{x} f) = (\hat{x} + \ell)(T_\ell f) \wedge D_\ell x^k = \sum_{j=1}^{k} \binom{k}{j} x^{k-j}\ell^{j-1} \wedge \lim_{\ell \to 0} [\hat{x}, -i D_\ell] = i \Bigr) \wedge \Bigl( X := \tfrac{1}{\sqrt{3}}\mathcal{W} \wedge u(\theta) := E_0 + (\cos\theta - 1) X^2 - i\sin\theta\, X \implies X^3 = X \wedge \forall \theta, \phi \in \mathbb{R} : u(\theta) u(\phi) = u(\theta + \phi) \wedge u(\tfrac{2\pi}{3}) = U_{C_3} \Bigr) \wedge \Bigl( \forall \gamma \in (0, 1] : \frac{\gamma(8 - \gamma)}{16} > 0 \Bigr)
Proof:
\[\begin{aligned}
\bigl(\hat{x} D_\ell - D_\ell \hat{x}\bigr) f(x) &= \frac{x(f(x+\ell) - f(x)) - ((x+\ell)f(x+\ell) - xf(x))}{\ell} = -f(x+\ell) = -(T_\ell f)(x) && [\text{D.HD.1.1}, \text{M.FR.1.1}] \\
\frac{(x+\ell)^k - x^k}{\ell} = \sum_{j=1}^{k} \binom{k}{j} x^{k-j}\ell^{j-1} &\implies \lim_{\ell \to 0} D_\ell = \partial_x \implies [\hat{x}, -i\partial_x] = i && [\text{D.HD.1.1}, \text{M.QB.2.2}] \\
X^3 = X \implies X^4 = X^2 &\implies u(\theta)u(\phi) = E_0 + (\cos(\theta+\phi) - 1) X^2 - i\sin(\theta+\phi) X = u(\theta + \phi) && [\text{T.FR.6.5}, \text{M.FR.1.1}] \\
\gamma \in (0, 1] &\implies 8 - \gamma \ge 7 > 0 \implies \frac{\gamma(8 - \gamma)}{16} > 0 && [\text{T.QB.2.3}] \quad \blacksquare
\end{aligned}\]

T.HD.1.3 [T^{\mathrm{H}},T^{\mathrm{C}},\kappa^2\rho]
Stmt: \Bigl( T^{\mathrm{C}}_{\mu\nu} = -T^{\mathrm{H}}_{\mu\nu} \wedge \partial^\mu T^{\mathrm{H}}_{\mu\nu} = (\Box\phi - m^2\phi)\partial_\nu\phi \wedge g^{\mu\nu} T^{\mathrm{H}}_{\mu\nu} = -g^{\alpha\beta}\partial_\alpha\phi\,\partial_\beta\phi - 2 m^2 \phi^2 \Bigr) \wedge \Bigl( g_{\mu\nu} = \mathrm{diag}(-1,1,1,1) \wedge u = (1,0,0,0) \wedge p = 0 \implies T^{\circ}_{\mu\nu} = \mathrm{diag}(\rho, 0, 0, 0) \wedge g^{\mu\nu} T^{\circ}_{\mu\nu} = -\rho \Bigr) \wedge \Bigl( \rho := \frac{\mu_{\mathrm{hid}}}{V} \wedge \mu_{\mathrm{hid}} = \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} \implies \kappa^2 \rho = \frac{2\pi \mathfrak{h} E_{\mathrm{int}}}{V} \wedge [\rho] = +2 \Bigr)
Proof:
\[\begin{aligned}
\frac{\partial \mathcal{L}_\phi}{\partial(\partial^\mu\phi)} = -\partial_\mu\phi &\implies T^{\mathrm{C}}_{\mu\nu} = -\partial_\mu\phi\,\partial_\nu\phi - g_{\mu\nu}\mathcal{L}_\phi = -T^{\mathrm{H}}_{\mu\nu} && [\text{D.HD.1.1}] \\
\partial^\mu(\partial_\mu\phi\,\partial_\nu\phi + g_{\mu\nu}\mathcal{L}_\phi) &= (\Box\phi)\partial_\nu\phi + \partial^\mu\phi\,\partial_\mu\partial_\nu\phi - \partial^\alpha\phi\,\partial_\nu\partial_\alpha\phi - m^2\phi\,\partial_\nu\phi = (\Box\phi - m^2\phi)\partial_\nu\phi && [\text{D.HD.1.1}, \text{M.QB.2.2}] \\
g^{\mu\nu} T^{\mathrm{H}}_{\mu\nu} &= (\partial\phi)^2 + 4\bigl(-\tfrac{1}{2}(\partial\phi)^2 - \tfrac{1}{2} m^2\phi^2\bigr) = -(\partial\phi)^2 - 2 m^2 \phi^2 && [\text{D.HD.1.1}, \text{M.BT.3.1}] \\
\kappa^2 \rho &= \frac{2\pi\mathfrak{h}^2}{\ln 2} \cdot \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h} V} = \frac{2\pi\mathfrak{h} E_{\mathrm{int}}}{V} \wedge [\rho] = +\tfrac{1}{2} - (-\tfrac{3}{2}) = +2 && [\text{T.BO.0.11}, \text{T.FR.0.2}] \quad \blacksquare
\end{aligned}\]

T.HD.1.4 [\mathfrak{T},Z_N,X_N,\Delta x\Delta p,\Delta L_z]
Stmt: \Bigl( \forall d \in \tau_+, \forall A, B \in M_d(\mathbb{C}) : [A, B] \neq i I_d \Bigr) \wedge \Bigl( \forall N \in \tau_+ : Z_N X_N = \zeta_N X_N Z_N \wedge Z_N^N = X_N^N = I_N \Bigr) \wedge \Bigl( [\hat{x}, \hat{p}] = i \wedge A := \hat{x} + i\hat{p} \implies [A, A^\dagger] = 2 \wedge \langle \hat{x}^2 \rangle_n = \langle \hat{p}^2 \rangle_n = n + \tfrac{1}{2} \wedge \Delta x\,\Delta p \ge \tfrac{1}{2} \Bigr) \wedge \Bigl( H := \tfrac{1}{2}\sigma_3 \wedge A_0 := \tfrac{1}{2}\sigma_1 \wedge \psi := \tfrac{1}{\sqrt{2}}(1, i)^{\mathrm{T}} \implies \Delta A_0 = \Delta H = \tfrac{1}{2} \wedge \bigl|i\langle [H, A_0] \rangle_\psi\bigr| = \tfrac{1}{2} \wedge \frac{\Delta A_0}{|i\langle [H, A_0] \rangle_\psi|} \Delta H = \tfrac{1}{2} \Bigr) \wedge \Bigl( [\hat{L}_z, \sin\theta] = -i\cos\theta \wedge [\hat{L}_z, \cos\theta] = i\sin\theta \implies \Delta L_z\,\Delta(\sin\theta) \ge \tfrac{1}{2}|\langle \cos\theta \rangle| \wedge \bigl(\psi = e_0 \implies \Delta L_z = 0 \wedge \Delta(\sin\theta) = \tfrac{1}{\sqrt{2}}\bigr) \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}([A, B]) = \mathfrak{T}(AB) - \mathfrak{T}(BA) = 0 \neq d i = \mathfrak{T}(i I_d) &\implies [A, B] \neq i I_d && [\text{M.BT.3.1}] \\
Z_N X_N |k\rangle = \zeta_N^{k+1}|k+1\rangle = \zeta_N X_N Z_N |k\rangle &\implies Z_N X_N = \zeta_N X_N Z_N \wedge Z_N^N = X_N^N = I_N && [\text{D.HD.1.1}, \text{M.BT.3.1}] \\
[A, A^\dagger] = [\hat{x} + i\hat{p}, \hat{x} - i\hat{p}] = 2 &\implies \langle \hat{x}^2 \rangle_n = \langle \hat{p}^2 \rangle_n = \tfrac{1}{4}\langle 2 A^\dagger A + 2 \rangle_n = n + \tfrac{1}{2} \implies \Delta x\,\Delta p \ge \tfrac{1}{2} && [\text{M.QB.2.2}, \text{M.BT.3.1}] \\
[H, A_0] = \tfrac{i}{2}\sigma_2 \wedge \langle \sigma_2 \rangle_\psi = 1 &\implies \bigl|i\langle [H, A_0] \rangle_\psi\bigr| = \tfrac{1}{2} \wedge \frac{\Delta A_0}{|i\langle[H, A_0]\rangle_\psi|}\Delta H = \tfrac{1}{2} && [\text{M.BT.3.1}] \\
[\hat{L}_z, \sin\theta] = -i\cos\theta \wedge [\hat{L}_z, \cos\theta] = i\sin\theta &\implies \Delta L_z\,\Delta(\sin\theta) \ge \tfrac{1}{2}|\langle \cos\theta \rangle| && [\text{D.HD.1.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.1.5 [D_\ell,g_{\mathrm{pp}}]
Stmt: \Bigl( \forall f \in \mathbb{Q}[x], \forall n \in \tau_+ : \sum_{j=0}^{n-1} \ell\,(D_\ell f)(x_0 + j\ell) = f(x_0 + n\ell) - f(x_0) = \int_{x_0}^{x_0 + n\ell} f'(x)\, dx \Bigr) \wedge \Bigl( g_{uu} = H(u, x, y) \wedge g_{uv} = g_{vu} = -1 \wedge g_{xx} = g_{yy} = 1 \implies \det g = -1 \wedge R_{\mu\nu} = -\tfrac{1}{2}(\partial_x^2 + \partial_y^2)H\,\delta_\mu^u\delta_\nu^u \wedge R = 0 \wedge \nabla_\mu G^{\mu\nu} = 0 \Bigr) \wedge \Bigl( T^{\mu\nu} = \mathrm{diag}(\rho, 0, 0, 0) \implies \partial_\mu T^{\mu\nu} = (\partial_0\rho, 0, 0, 0) \Bigr)
Proof:
\[\begin{aligned}
\sum_{j=0}^{n-1} \bigl(f(x_0 + (j+1)\ell) - f(x_0 + j\ell)\bigr) &= f(x_0 + n\ell) - f(x_0) = \int_{x_0}^{x_0 + n\ell} f'(x)\, dx && [\text{D.HD.1.1}, \text{M.QB.2.2}] \\
g = \begin{pmatrix} H & -1 & 0 & 0 \\ -1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} &\implies \det g = -1 \wedge R_{uu} = -\tfrac{1}{2}(\partial_x^2 + \partial_y^2)H \wedge R = 0 \wedge \nabla_\mu G^{\mu\nu} = 0 && [\text{D.BO.0.1}, \text{M.BO.0.1}] \\
\partial_\mu \mathrm{diag}(\rho, 0, 0, 0)^{\mu\nu} &= (\partial_0\rho, 0, 0, 0) && [\text{T.HD.1.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

D.HD.2.1 [\Delta x_{\mathrm{B}},V_{\mathrm{eff}},\rho_{\mathrm{B}},\ell_R,r_s,\ell_G]
Type: \Delta x_{\mathrm{B}}, V_{\mathrm{eff}}, \rho_{\mathrm{B}}, \ell_R, r_s, \ell_G \in \mathbb{R}_{>0}
Sema:
\Delta x_{\mathrm{B}} := \frac{1}{\mu_{\mathrm{hid}}} = \frac{\mathfrak{h}}{E_{\mathrm{int}}\ln 2} \wedge V_{\mathrm{eff}} := (\Delta x_{\mathrm{B}})^3 \wedge \rho_{\mathrm{B}} := \frac{\mu_{\mathrm{hid}}}{V_{\mathrm{eff}}} \wedge \ell_R := \frac{1}{\sqrt{\kappa^2 \rho_{\mathrm{B}}}} \wedge r_s := 2 G_N \mu_{\mathrm{hid}} \wedge \ell_G := \sqrt{G_N}
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.QB.1.1}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.FR.0.2}, \text{D.FR.0.6}, \text{D.FR.4.1}, \text{D.FR.7.1}

T.HD.2.1 [\Delta x_{\mathrm{B}},\rho_{\mathrm{B}},R]
Stmt: \Bigl( \Delta x_{\mathrm{B}} < \mathfrak{h} \iff E_{\mathrm{int}} \ge 2 \Bigr) \wedge \Bigl( V_{\mathrm{eff}} = \frac{\mathfrak{h}^3}{(E_{\mathrm{int}}\ln 2)^3} \wedge \rho_{\mathrm{B}} = \frac{(E_{\mathrm{int}}\ln 2)^4}{\mathfrak{h}^4} \wedge \kappa^2 \rho_{\mathrm{B}} = \frac{2\pi E_{\mathrm{int}}^4 (\ln 2)^3}{\mathfrak{h}^2} \Bigr) \wedge \Bigl( g_{\mu\nu} = \mathrm{diag}(-1,1,1,1) \wedge T_{\mu\nu} = \mathrm{diag}(\rho, p, p, p) \wedge G_{\mu\nu} + \varTheta g_{\mu\nu} = \kappa^2 T_{\mu\nu} \implies R = \kappa^2(\rho - 3p) + 4\varTheta \wedge \bigl( p = 0 \implies R_{00} = \tfrac{1}{2}\kappa^2\rho - \varTheta \wedge R_{ii} = \tfrac{1}{2}\kappa^2\rho + \varTheta \wedge R = \kappa^2\rho + 4\varTheta \bigr) \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{2} < \ln 2 < 1 &\implies \bigl( E_{\mathrm{int}}\ln 2 > 1 \iff E_{\mathrm{int}} \ge 2 \bigr) \implies \bigl( \Delta x_{\mathrm{B}} < \mathfrak{h} \iff E_{\mathrm{int}} \ge 2 \bigr) && [\text{D.HD.2.1}, \text{M.QB.2.2}] \\
\rho_{\mathrm{B}} = \frac{E_{\mathrm{int}}\ln 2 / \mathfrak{h}}{\mathfrak{h}^3 / (E_{\mathrm{int}}\ln 2)^3} &= \frac{(E_{\mathrm{int}}\ln 2)^4}{\mathfrak{h}^4} \wedge \kappa^2 \rho_{\mathrm{B}} = \frac{2\pi\mathfrak{h}^2}{\ln 2} \cdot \frac{(E_{\mathrm{int}}\ln 2)^4}{\mathfrak{h}^4} = \frac{2\pi E_{\mathrm{int}}^4 (\ln 2)^3}{\mathfrak{h}^2} && [\text{D.HD.2.1}, \text{T.BO.0.11}] \\
g^{\mu\nu}(G_{\mu\nu} + \varTheta g_{\mu\nu}) = -R + 4\varTheta = \kappa^2(-\rho + 3p) &\implies R = \kappa^2(\rho - 3p) + 4\varTheta && [\text{D.BO.0.1}, \text{T.BO.0.8}] \\
R_{\mu\nu} = \kappa^2(T_{\mu\nu} - \tfrac{1}{2} g_{\mu\nu} T) + \varTheta g_{\mu\nu} \wedge p = 0 &\implies R_{00} = \tfrac{1}{2}\kappa^2\rho - \varTheta \wedge R_{ii} = \tfrac{1}{2}\kappa^2\rho + \varTheta && [\text{T.BO.0.8}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.HD.2.2 [\Delta x_{\mathrm{B}}^2\kappa^2\rho_{\mathrm{B}},r_s,\ell_G]
Stmt: \Bigl( (\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} = 2\pi E_{\mathrm{int}}^2 \ln 2 > 1 \implies \ell_R < \Delta x_{\mathrm{B}} \Bigr) \wedge \Bigl( r_s = \frac{\mathfrak{h} E_{\mathrm{int}}}{2} \wedge \Delta x_{\mathrm{B}} \cdot r_s = 2 G_N = \frac{\mathfrak{h}^2}{2\ln 2} \Bigr) \wedge \Bigl( \Bigl(\frac{\Delta x_{\mathrm{B}}}{\ell_G}\Bigr)^2 = \frac{4}{E_{\mathrm{int}}^2 \ln 2} \wedge \bigl( \Delta x_{\mathrm{B}} < \ell_G \iff E_{\mathrm{int}} \ge 3 \bigr) \wedge \frac{r_s}{\Delta x_{\mathrm{B}}} = \frac{E_{\mathrm{int}}^2 \ln 2}{2} \wedge \forall E_{\mathrm{int}} \ge 2 : r_s > \Delta x_{\mathrm{B}} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \implies V_{\mathrm{eff}} = \frac{\mathfrak{h}^3}{216(\ln 2)^3} \wedge \rho_{\mathrm{B}} = \frac{1296(\ln 2)^4}{\mathfrak{h}^4} \wedge \kappa^2 \rho_{\mathrm{B}} = \frac{2592\pi(\ln 2)^3}{\mathfrak{h}^2} \wedge r_s = 3\mathfrak{h} \wedge (\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} = 72\pi\ln 2 \Bigr)
Proof:
\[\begin{aligned}
(\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} &= \frac{\mathfrak{h}^2}{(E_{\mathrm{int}}\ln 2)^2} \cdot \frac{2\pi E_{\mathrm{int}}^4 (\ln 2)^3}{\mathfrak{h}^2} = 2\pi E_{\mathrm{int}}^2 \ln 2 > 1 \implies \ell_R < \Delta x_{\mathrm{B}} && [\text{D.HD.2.1}, \text{T.HD.2.1}] \\
r_s = 2\cdot\frac{\mathfrak{h}^2}{4\ln 2}\cdot\frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} = \frac{\mathfrak{h} E_{\mathrm{int}}}{2} &\implies \Delta x_{\mathrm{B}} r_s = \frac{\mathfrak{h}^2}{2\ln 2} = 2 G_N && [\text{D.HD.2.1}, \text{T.BO.0.11}] \\
\frac{\Delta x_{\mathrm{B}}^2}{G_N} = \frac{4}{E_{\mathrm{int}}^2 \ln 2} \wedge \bigl( E_{\mathrm{int}}^2 \ln 2 > 4 \iff E_{\mathrm{int}} \ge 3 \bigr) &\wedge \frac{r_s}{\Delta x_{\mathrm{B}}} = \frac{E_{\mathrm{int}}^2 \ln 2}{2} \ge 2\ln 2 > 1\ (E_{\mathrm{int}} \ge 2) && [\text{D.HD.2.1}, \text{M.QB.2.2}] \\
E_{\mathrm{int}} = 6 &\implies (6^3, 6^4, 2\cdot 6^4, 6/2, 2\cdot 6^2) = (216, 1296, 2592, 3, 72) && [\text{T.HD.2.1}, \text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.2.3 [C_{\mathfrak q},D_\tau,N_{\mathrm{c}},\Delta x_{\mathrm{B}}]
Stmt: \Bigl( D_\tau(3) = 2^4 = 16 = C_{\mathfrak q} \wedge \bigl(\forall n \in \tau_+ : D_\tau(n) \le C_{\mathfrak q} \iff n \le 3\bigr) \wedge N_{\mathrm{c}} = \lfloor\log_2 C_{\mathfrak q}\rfloor - 1 = 3 \Bigr) \wedge \Bigl( \bigl(\forall N \ge 4 : \dim\mathfrak{su}(N) = N^2 - 1 \ge 15 > 9\bigr) \wedge \bigl(\Delta x_{\mathrm{B}} < \ell_G \iff E_{\mathrm{int}} \ge 3\bigr) \Bigr)
Proof:
\[
\begin{aligned}
D_\tau(3) = 2^{3 + 1} = 16 = C_{\mathfrak q} \wedge \bigl(\forall n \in \tau_+ : D_\tau(n) \le C_{\mathfrak q} \iff n \le 3\bigr) && [\text{T.BT.1.2}, \text{T.BT.3.2}] \\
N_{\mathrm{c}} = \lfloor\log_2 16\rfloor - 1 = 3 && [\text{D.BO.4.2}, \text{T.QB.0.15}] \\
\forall N \ge 4 : \dim\mathfrak{su}(N) = N^2 - 1 \ge 15 > 9 \wedge \forall \varphi \in \mathrm{Hom}_{\mathrm{Lie}}\bigl(\mathfrak{su}(N), \mathcal{K}_{\mathrm{pair}}^{\mathrm{obs}} \oplus \mathcal{K}_{\mathrm{stack}}^{\mathrm{obs}}\bigr) : \varphi = 0 && [\text{T.FR.1.4}] \\
E_{\mathrm{int}}^2 \ln 2 > 4 \iff E_{\mathrm{int}} \ge 3 \wedge \Bigl(\frac{\Delta x_{\mathrm{B}}}{\ell_G}\Bigr)^2 = \frac{4}{E_{\mathrm{int}}^2 \ln 2} \implies \bigl(\Delta x_{\mathrm{B}} < \ell_G \iff E_{\mathrm{int}} \ge 3\bigr) && [\text{T.HD.2.2}] \quad \blacksquare
\end{aligned}
\]

D.HD.3.1 [\mathcal{B},E_\pm]
Type: \mathcal{B} : \tau^4 \to \mathbb{Q} \wedge E_\pm \in M_2(\mathbb{C})
Sema:
\mathcal{B}(S_j; S_1, S_2, S_3) := \kappa_B^2(0, S_j) - \sum_{i=1}^{3} \kappa_B^2(0, S_i) \wedge E_\pm := \tfrac{1}{2}(\sigma_1 \pm i\sigma_2)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.1.1}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.BO.1.1}, \text{D.FR.4.2}, \text{D.FR.7.1}

T.HD.3.1 [RV,\mathcal{B},E_\pm,x_+ x_-]
Stmt: \Bigl( (R - 4\varTheta) V = \kappa^2 m \Bigr) \wedge \Bigl( m_4^2(\cdot, 0) > m_4^2(\cdot, 1) > m_4^2(\cdot, 3) > m_4^2(\cdot, 2) \wedge \forall S_j \in \{0,1,2,3\} : \mathcal{B}(S_j; 1, 1, 1) < 0 \wedge \mathcal{B}(1; 1, 1, 1) = -2 m_4^2(\cdot, 1) = -\frac{3843324}{393679} \Bigr) \wedge \Bigl( [E_+, E_-] = \sigma_3 \wedge [\sigma_3, E_\pm] = \pm 2 E_\pm \Bigr) \wedge \Bigl( x_+ = 1 - 4\varepsilon_q \wedge x_- = 4\varepsilon_q \implies x_+ x_- = 4\varepsilon_q(1 - 4\varepsilon_q) \le \tfrac{1}{4} \wedge \bigl( \varepsilon_q = 0 \implies (1 - w^2 x_+ x_-)^{-1} = 1 \bigr) \Bigr)
Proof:
\[\begin{aligned}
R = \kappa^2 \rho + 4\varTheta \wedge \rho V = m &\implies (R - 4\varTheta) V = \kappa^2 m && [\text{T.HD.1.3}, \text{T.HD.2.1}] \\
\frac{843957}{98956} > \frac{1921662}{393679} > \frac{13713}{3088} > \frac{91}{23} &\implies \forall S_j \in \{0,1,2,3\} : m_4^2(\cdot, S_j) < 3 m_4^2(\cdot, 1) \implies \mathcal{B}(S_j; 1, 1, 1) < 0 && [\text{D.HD.3.1}, \text{T.FR.4.2}, \text{T.BT.1.1}] \\
[\tfrac{1}{2}(\sigma_1 + i\sigma_2), \tfrac{1}{2}(\sigma_1 - i\sigma_2)] = -\tfrac{i}{2}[\sigma_1, \sigma_2] = \sigma_3 &\wedge [\sigma_3, \tfrac{1}{2}(\sigma_1 \pm i\sigma_2)] = \pm 2\cdot\tfrac{1}{2}(\sigma_1 \pm i\sigma_2) && [\text{D.HD.3.1}, \text{M.BT.3.1}] \\
\tfrac{1}{4} - 4\varepsilon_q(1 - 4\varepsilon_q) = \bigl(\tfrac{1}{2} - 4\varepsilon_q\bigr)^2 \ge 0 &\implies x_+ x_- \le \tfrac{1}{4} \wedge (\varepsilon_q = 0 \implies x_+ x_- = 0) && [\text{T.FR.4.3}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.3.2 [\Theta_{\mathfrak{L}},Z_B^{\mathrm{N}},T_q]
Stmt: \Bigl( \forall m \in \tau_+ : \Theta_{\mathfrak{L}}\bigl((J^+ J^-)^m\bigr) = (J^+ J^-)^m \Bigr) \wedge \Bigl( \Theta(C) \in 4\mathbb{Z} \implies \lambda_C = (-1)^{|E_C|} \in \{\pm 1\} \Bigr) \wedge \Bigl( \forall S \in \{0,1,2,3\} : Z_4^{\mathrm{N}}(0, S) = 2 Z_4^{\mathrm{N}}(\pm 1, S) \wedge Z_4^{\mathrm{N}}(+1, S) = Z_4^{\mathrm{N}}(-1, S) \Bigr) \wedge \Bigl( \forall c \in \mathbb{R} \setminus \{0\} : \frac{\sum_R c\, v(R)\,\Delta S(R)}{\sum_R c\, v(R)} = \frac{\sum_R v(R)\,\Delta S(R)}{\sum_R v(R)} \Bigr) \wedge \Bigl( T_q(S) := W_3(q) \sum_R v(R)\,\Delta S(R) \implies \frac{T_0(S)}{T_{\pm 1}(S)} = \frac{4}{3} \wedge T_{+1}(S) = T_{-1}(S) \Bigr) \wedge \Bigl( \frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} \wedge 1 \neq \frac{4}{3} \neq \frac{58}{13} \neq \frac{2398}{401} \Bigr)
Proof:
\[\begin{aligned}
\Theta_{\mathfrak{L}}\bigl((J^+ J^-)^m\bigr) = \operatorname{swap}_{J^+ \leftrightarrow J^-}\bigl((J^- J^+)^m\bigr) &= (J^+ J^-)^m && [\text{D.QB.1.8}] \\
\Theta(C) \in 4\mathbb{Z} &\implies e^{i\pi\Theta(C)} = 1 \implies \lambda_C = (-1)^{|E_C|} && [\text{T.FR.6.3}] \\
m_0 = 2 \wedge m_{+1} = m_{-1} = 1 &\implies Z_4^{\mathrm{N}}(0, S) = 2 Z_4^{\mathrm{N}}(\pm 1, S) \wedge Z_4^{\mathrm{N}}(+1, S) = Z_4^{\mathrm{N}}(-1, S) && [\text{T.FR.4.2}] \\
W_3(0) = 20 \wedge W_3(\pm 1) = 15 &\implies \frac{T_0(S)}{T_{\pm 1}(S)} = \frac{20}{15} = \frac{4}{3} \wedge T_{+1}(S) = T_{-1}(S) && [\text{T.FR.7.2}] \\
\frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} &\implies 1 \neq \frac{4}{3} \neq \frac{58}{13} \neq \frac{2398}{401} && [\text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

D.HD.4.1 [\gamma_{ij},\mathcal{N},\mathcal{N}_i,E,\mathrm{KE},\Delta S_{\mathfrak{L}}]
Type: \gamma_{ij}, \gamma^{ij} \in M_3(\mathbb{R}) \wedge \mathcal{N}, E, \mathrm{KE}, \Delta S_{\mathfrak{L}}, \mu_{\mathrm{rest}} \in \mathbb{R} \wedge \mathcal{N}_i, \mathcal{N}^i \in \mathbb{R}^3
Sema:
\gamma_{ij} := g_{ij} \wedge \gamma^{ik}\gamma_{kj} := \delta^i{}_j \wedge \mathcal{N}_i := g_{0i} \wedge \mathcal{N}^i := \gamma^{ij}\mathcal{N}_j \wedge \mathcal{N}^2 := \Omega^2 + \gamma^{ij}\mathcal{N}_i\mathcal{N}_j \wedge E := -p_0 \wedge \mathrm{KE} := E - \mathcal{N} m \wedge \Delta S_{\mathfrak{L}} := E_{\mathrm{int}}\ln 2 \wedge \mu_{\mathrm{rest}} := \frac{\Delta S_{\mathfrak{L}}}{\mathfrak{h}}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.1.1}, \text{D.QB.2.2}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.7.1}

D.HD.4.2 [c(i),A_0,B_0,M^{\mu\nu\lambda},L_{ij}]
Type: c : \{0,1,2\} \to \mathbb{R}^4 \wedge A_0, B_0 \in \mathbb{Q}[g, g'] \wedge M^{\mu\nu\lambda} \in \mathcal{T}^3_0(M) \wedge L_{ij} \in \mathbb{R}
Sema:
c(0) := \bigl(\cos\delta, \cos(\delta + \tfrac{2\pi}{3}), \cos(\delta + \tfrac{4\pi}{3}), \tfrac{1}{2}\bigr) \wedge c(i) := \mathrm{Ad}_{U_{C_3}^i} c(0) \wedge A_0 := \frac{3g^2}{8} + \frac{g'^2}{16} \wedge B_0 := \frac{g g'}{4} \wedge m_i^2 := M_c^2\bigl(A_0 - B_0\cos(\delta - \tfrac{2\pi i}{3})\bigr) \wedge M^{\mu\nu\lambda} := x^\nu T^{\mu\lambda} - x^\lambda T^{\mu\nu} \wedge L_{ij} := x_i p_j - x_j p_i \wedge L^2 := \sum_{i < j} L_{ij}^2
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.5.1}, \text{D.FR.7.1}

T.HD.4.1 [\mathcal{N},E,\mathrm{KE},\Delta S_{\mathfrak{L}}]
Stmt: \Bigl( \mathcal{N}^2 \det\gamma = -\det g \wedge g^{00} = -\frac{1}{\mathcal{N}^2} \wedge g^{0i} = \frac{\mathcal{N}^i}{\mathcal{N}^2} \wedge g^{ij} = \gamma^{ij} - \frac{\mathcal{N}^i \mathcal{N}^j}{\mathcal{N}^2} \Bigr) \wedge \Bigl( g^{\mu\nu} p_\mu p_\nu = -m^2 \iff (p_0 - \mathcal{N}^i p_i)^2 = \mathcal{N}^2(m^2 + \gamma^{ij} p_i p_j) \Bigr) \wedge \Bigl( p^2 := \gamma^{ij} p_i p_j \wedge E > -\mathcal{N}^i p_i \implies E = \mathcal{N}\sqrt{m^2 + p^2} - \mathcal{N}^i p_i \wedge \mathrm{KE} = \mathcal{N}\Bigl(\frac{p^2}{2m} - \frac{p^4}{8m^3} + \frac{p^6}{16m^5}\Bigr) + O(p^8) \Bigr) \wedge \Bigl( \Delta x = \Delta x_{\mathrm{B}} \wedge \langle p_i \rangle = 0 \wedge (\Omega, \mathcal{N}^i, \gamma_{ij}) = (1, 0, \delta_{ij}) \implies \langle p^2 \rangle \ge \frac{3}{4} \mu_{\mathrm{hid}}^2 \wedge E^2 \ge \frac{7}{4} \mu_{\mathrm{hid}}^2 \wedge \mathrm{KE}_{\mathrm{NR}} \ge \frac{3}{8} \mu_{\mathrm{hid}} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 2 E_{\mathrm{bi}} \implies \Delta S_{\mathfrak{L}} = E_{\mathrm{bi}}\ln 4 = E_{\mathrm{bi}} S_0(\rho_\circ) \wedge \mu_{\mathrm{rest}} = \mu_{\mathrm{hid}} \Bigr)
Proof:
\[\begin{aligned}
\det g = \det\gamma\,(g_{00} - \mathcal{N}_i \gamma^{ij} \mathcal{N}_j) = -\mathcal{N}^2 \det\gamma &\implies g^{00} = -\frac{1}{\mathcal{N}^2} \wedge g^{0i} = \frac{\mathcal{N}^i}{\mathcal{N}^2} \wedge g^{ij} = \gamma^{ij} - \frac{\mathcal{N}^i \mathcal{N}^j}{\mathcal{N}^2} && [\text{D.HD.4.1}, \text{T.BO.0.1}, \text{M.BT.3.1}] \\
g^{\mu\nu} p_\mu p_\nu = -\frac{1}{\mathcal{N}^2}(p_0 - \mathcal{N}^i p_i)^2 + \gamma^{ij} p_i p_j = -m^2 &\iff (p_0 - \mathcal{N}^i p_i)^2 = \mathcal{N}^2(m^2 + p^2) && [\text{D.HD.4.1}, \text{M.FR.1.1}] \\
E = \mathcal{N}\sqrt{m^2 + p^2} - \mathcal{N}^i p_i &\implies \mathrm{KE} = \mathcal{N} m\Bigl(\sqrt{1 + \frac{p^2}{m^2}} - 1\Bigr) = \mathcal{N}\Bigl(\frac{p^2}{2m} - \frac{p^4}{8m^3} + \frac{p^6}{16m^5}\Bigr) + O(p^8) && [\text{D.HD.4.1}, \text{M.QB.2.2}] \\
\Delta p_i \ge \frac{1}{2\Delta x_{\mathrm{B}}} = \frac{\mu_{\mathrm{hid}}}{2} \implies \langle p^2 \rangle \ge 3\Bigl(\frac{\mu_{\mathrm{hid}}}{2}\Bigr)^2 = \frac{3}{4} \mu_{\mathrm{hid}}^2 &\implies E^2 \ge \Bigl(1 + \frac{3}{4}\Bigr) \mu_{\mathrm{hid}}^2 = \frac{7}{4} \mu_{\mathrm{hid}}^2 \wedge \frac{\langle p^2 \rangle}{2 \mu_{\mathrm{hid}}} \ge \frac{3}{8} \mu_{\mathrm{hid}} && [\text{D.HD.2.1}, \text{T.HD.1.4}] \\
\ln 4 = 2\ln 2 \wedge E_{\mathrm{int}} = 2 E_{\mathrm{bi}} &\implies \Delta S_{\mathfrak{L}} = E_{\mathrm{bi}}\ln 4 = E_{\mathrm{bi}} S_0(\rho_\circ) \wedge \mu_{\mathrm{rest}} = \mu_{\mathrm{hid}} && [\text{D.HD.4.1}, \text{T.QB.2.1}] \quad \blacksquare
\end{aligned}\]

T.HD.4.2 [m_i^2,A_0,B_0]
Stmt: \Bigl( A_0 - B_0 = \frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} \wedge A_0 + B_0 = \frac{3}{8}\Bigl(g + \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} \Bigr) \wedge \Bigl( (g, g') \neq (0, 0) \implies \forall i \in \{0,1,2\} : M_c^2(A_0 - B_0) \le m_i^2 \le M_c^2(A_0 + B_0) \wedge m_i^2 > 0 \Bigr) \wedge \Bigl( \sum_{i=0}^{2} m_i^2 = 3 M_c^2 A_0 \wedge m_i^2 - m_j^2 = M_c^2 B_0\bigl(\cos(\delta - \tfrac{2\pi j}{3}) - \cos(\delta - \tfrac{2\pi i}{3})\bigr) \Bigr) \wedge \Bigl( \sqrt{2}\, m_i^2 = M_c^2\bigl(A_0\sqrt{2} + B_0 - B_0 r_i(-\delta)\bigr) \Bigr) \wedge \Bigl( \forall c \in \mathbb{R}^4 : 0 \le c^{\mathrm{T}} M^2 c \le \frac{\mu_\star^2 (g^2 + g'^2)}{4} \|c\|^2 \Bigr)
Proof:
\[\begin{aligned}
\frac{3}{8}\Bigl(g \mp \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} &= \frac{3g^2}{8} \mp \frac{g g'}{4} + \frac{g'^2}{24} + \frac{g'^2}{48} = A_0 \mp B_0 && [\text{D.HD.4.2}, \text{M.FR.1.1}] \\
|\cos(\delta - \tfrac{2\pi i}{3})| \le 1 \wedge (g, g') \neq (0, 0) &\implies 0 < M_c^2(A_0 - B_0) \le m_i^2 \le M_c^2(A_0 + B_0) && [\text{D.HD.4.2}, \text{M.QB.2.2}] \\
\sum_{i=0}^{2} \cos(\delta - \tfrac{2\pi i}{3}) = 0 &\implies \sum_{i=0}^{2} m_i^2 = 3 M_c^2 A_0 \wedge \sqrt{2}\, m_i^2 = M_c^2\bigl(A_0\sqrt{2} + B_0 - B_0 r_i(-\delta)\bigr) && [\text{D.FR.5.1}, \text{T.FR.5.1}] \\
\operatorname{spec}(M^2) = \Bigl\{ 0, \frac{\mu_\star^2 g^2}{4}, \frac{\mu_\star^2 g^2}{4}, \frac{\mu_\star^2(g^2 + g'^2)}{4} \Bigr\} &\implies 0 \le c^{\mathrm{T}} M^2 c \le \frac{\mu_\star^2(g^2 + g'^2)}{4} \|c\|^2 && [\text{T.BO.3.3}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.HD.4.3 [E_p,Q,E_\ell^{\max}]
Stmt: \Bigl( E_p + E_\ell = m_{\mathrm{pole}} \wedge E_p^2 - \mu_{\mathrm{p}}^2 = E_\ell^2 - \mu_\ell^2 \implies E_p = \frac{m_{\mathrm{pole}}^2 + \mu_{\mathrm{p}}^2 - \mu_\ell^2}{2 m_{\mathrm{pole}}} \wedge E_\ell = \frac{m_{\mathrm{pole}}^2 + \mu_\ell^2 - \mu_{\mathrm{p}}^2}{2 m_{\mathrm{pole}}} \wedge \bigl( m_{\mathrm{pole}} = \mu_{\mathrm{p}} \wedge \mu_\ell > 0 \implies E_p - \mu_{\mathrm{p}} = -\frac{\mu_\ell^2}{2 m_{\mathrm{pole}}} < 0 \bigr) \Bigr) \wedge \Bigl( Q := m_{\mathrm{pole}} - \mu_{\mathrm{p}} - \mu_\ell - m_\nu \wedge m_{\mathrm{pole}} = \mu_{\mathrm{p}} \wedge \mu_\ell > 0 \wedge m_\nu \ge 0 \implies Q = -(\mu_\ell + m_\nu) < 0 \Bigr) \wedge \Bigl( E_p + E_\ell + E_\nu = m_{\mathrm{pole}} \wedge \vec{p}_p + \vec{p}_\ell + \vec{p}_\nu = 0 \wedge Q \ge 0 \implies s_{p\nu} := (E_p + E_\nu)^2 - \|\vec{p}_p + \vec{p}_\nu\|^2 \ge (\mu_{\mathrm{p}} + m_\nu)^2 \wedge E_\ell \le E_\ell^{\max} := \frac{m_{\mathrm{pole}}^2 + \mu_\ell^2 - (\mu_{\mathrm{p}} + m_\nu)^2}{2 m_{\mathrm{pole}}} \Bigr)
Proof:
\[\begin{aligned}
E_p^2 - \mu_{\mathrm{p}}^2 = (m_{\mathrm{pole}} - E_p)^2 - \mu_\ell^2 &\implies 2 m_{\mathrm{pole}} E_p = m_{\mathrm{pole}}^2 + \mu_{\mathrm{p}}^2 - \mu_\ell^2 \implies \bigl( m_{\mathrm{pole}} = \mu_{\mathrm{p}} \implies E_p - \mu_{\mathrm{p}} = -\frac{\mu_\ell^2}{2 m_{\mathrm{pole}}} < 0 \bigr) && [\text{M.FR.1.1}] \\
m_{\mathrm{pole}} = \mu_{\mathrm{p}} \wedge \mu_\ell > 0 \wedge m_\nu \ge 0 &\implies Q = -(\mu_\ell + m_\nu) < 0 && [\text{M.FR.1.1}] \\
\bigl(E_p E_\nu - \|\vec{p}_p\|\|\vec{p}_\nu\|\bigr)^2 - \mu_{\mathrm{p}}^2 m_\nu^2 &= \bigl(E_p\|\vec{p}_\nu\| - E_\nu\|\vec{p}_p\|\bigr)^2 \ge 0 \wedge \|\vec{p}_p\|\|\vec{p}_\nu\| \ge \vec{p}_p \cdot \vec{p}_\nu && [\text{M.FR.1.1}, \text{M.BT.3.1}] \\
&\implies s_{p\nu} = \mu_{\mathrm{p}}^2 + m_\nu^2 + 2(E_p E_\nu - \vec{p}_p \cdot \vec{p}_\nu) \ge (\mu_{\mathrm{p}} + m_\nu)^2 && [\text{M.FR.1.1}] \\
s_{p\nu} = m_{\mathrm{pole}}^2 + \mu_\ell^2 - 2 m_{\mathrm{pole}} E_\ell &\implies E_\ell = \frac{m_{\mathrm{pole}}^2 + \mu_\ell^2 - s_{p\nu}}{2 m_{\mathrm{pole}}} \le \frac{m_{\mathrm{pole}}^2 + \mu_\ell^2 - (\mu_{\mathrm{p}} + m_\nu)^2}{2 m_{\mathrm{pole}}} && [\text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.4.4 [M^{\mu\nu\lambda},L^2,\chi_\ell]
Stmt: \Bigl( \partial_\mu M^{\mu\nu\lambda} = (T^{\nu\lambda} - T^{\lambda\nu}) + x^\nu \partial_\mu T^{\mu\lambda} - x^\lambda \partial_\mu T^{\mu\nu} \wedge (T^{\nu\lambda} = T^{\lambda\nu} \wedge \partial_\mu T^{\mu\lambda} = 0 \implies \partial_\mu M^{\mu\nu\lambda} = 0) \Bigr) \wedge \Bigl( r^2 := \sum_{i=1}^{3} x_i^2 \wedge p_r := \frac{\vec{x}\cdot\vec{p}}{r} \implies r^2 p^2 = (\vec{x}\cdot\vec{p})^2 + L^2 \wedge r^2 E^2 = r^2 m^2 + r^2 p_r^2 + L^2 \Bigr) \wedge \Bigl( \frac{1}{4}\langle \cos\theta \rangle^2 \le \frac{1}{4} < \frac{3}{4} \Bigr) \wedge \Bigl( \det\bigl(x I_4 - (J_{(2)}^2)\bigr) = x(x - 2)^3 \wedge \det\bigl(x I_8 - (J_{(3)}^2)\bigr) = \bigl(x - \tfrac{15}{4}\bigr)^4 \bigl(x - \tfrac{3}{4}\bigr)^4 \wedge \det\bigl(x I_{16} - (J_{(4)}^2)\bigr) = x^2 (x - 2)^9 (x - 6)^5 \Bigr) \wedge \Bigl( \forall \ell \in \tau : \chi_\ell(\pi) := \sum_{m=-\ell}^{\ell} (-1)^m = (-1)^\ell \Bigr)
Proof:
\[\begin{aligned}
\partial_\mu(x^\nu T^{\mu\lambda} - x^\lambda T^{\mu\nu}) &= \delta_\mu^\nu T^{\mu\lambda} - \delta_\mu^\lambda T^{\mu\nu} + x^\nu \partial_\mu T^{\mu\lambda} - x^\lambda \partial_\mu T^{\mu\nu} = (T^{\nu\lambda} - T^{\lambda\nu}) + x^\nu \partial_\mu T^{\mu\lambda} - x^\lambda \partial_\mu T^{\mu\nu} && [\text{D.HD.4.2}, \text{M.QB.2.2}] \\
\sum_{i=1}^{3} x_i^2 \sum_{j=1}^{3} p_j^2 - \Bigl(\sum_{i=1}^{3} x_i p_i\Bigr)^2 &= \sum_{i < j} (x_i p_j - x_j p_i)^2 = L^2 \implies r^2 E^2 = r^2 m^2 + r^2 p_r^2 + L^2 && [\text{D.HD.4.2}, \text{T.HD.4.1}, \text{M.FR.1.1}] \\
|\langle \cos\theta \rangle| \le 1 &\implies \tfrac{1}{4}\langle \cos\theta \rangle^2 \le \tfrac{1}{4} < \tfrac{3}{4} && [\text{T.HD.1.4}, \text{T.HD.4.1}] \\
\mathbf{2}^{\otimes 2} = \mathbf{1} \oplus \mathbf{3} \wedge \mathbf{2}^{\otimes 3} = \mathbf{4} \oplus \mathbf{2} \oplus \mathbf{2} &\wedge \mathbf{2}^{\otimes 4} = 2\cdot\mathbf{1} \oplus 3\cdot\mathbf{3} \oplus \mathbf{5} && [\text{T.FR.1.3}, \text{M.BO.1.2}] \\
\sum_{m=-\ell}^{\ell} (-1)^m &= (-1)^{-\ell}\frac{1 - (-1)^{2\ell+1}}{1 - (-1)} = (-1)^\ell && [\text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.HD.5.1 [\Gamma_{\mathrm{tr}},\varepsilon_{\mathrm{EM}},E_{\mathrm{EM}}^{\mathrm{self}},\mu_{\mathrm{eff}},f_{\mathrm{EM}},V_{\mathrm{EM}}]
Type: \Gamma_{\mathrm{tr}} : [0, \tfrac{1}{4}) \to [0, \tfrac{1}{3}] \wedge \varepsilon_{\mathrm{EM}}, E_{\mathrm{EM}}^{\mathrm{self}}, \mu_{\mathrm{eff}}, V_{\mathrm{EM}} \in \mathbb{R} \wedge f_{\mathrm{EM}} : \mathbb{R}_{>0} \to \mathbb{R}
Sema:
\Gamma_{\mathrm{tr}}(\varepsilon_q) := \frac{4\varepsilon_q(1 - 4\varepsilon_q)}{1 - 4\varepsilon_q(1 - 4\varepsilon_q)} \wedge \varepsilon_{\mathrm{EM}} := \frac{e^2}{4\pi} \wedge E_{\mathrm{EM}}^{\mathrm{self}}(q, c) := \frac{c\, e^2 q^2}{4\pi \Delta x_{\mathrm{B}}} \wedge \mu_{\mathrm{eff}}(q, c) := \mu_{\mathrm{hid}} + E_{\mathrm{EM}}^{\mathrm{self}}(q, c) \wedge f_{\mathrm{EM}}(k) := 1 - \frac{1}{k} \wedge V_{\mathrm{EM}}(d) := \frac{e^2 q_1 q_2}{4\pi d}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.FR.0.2}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.2.1}, \text{D.HD.4.1}

T.HD.5.1 [\Phi,\Gamma_{\mathrm{tr}}]
Stmt: \Bigl( g_{00} = -(1 + 2\Phi) \wedge g_{ij} = (1 - 2\Phi)\delta_{ij} \wedge \partial_0 \Phi = 0 \implies G_{00}^{(1)} = 2\nabla^2 \Phi \wedge G_{0i}^{(1)} = 0 \wedge G_{ij}^{(1)} = 0 \wedge \bigl( G_{00}^{(1)} = \kappa^2 \rho \iff \nabla^2 \Phi = 4\pi G_N \rho \bigr) \Bigr) \wedge \Bigl( r := \sqrt{x^2 + y^2 + z^2} > 0 \implies \nabla^2(r^{-1}) = 0 \wedge \Bigl( \Phi(r) := -\frac{G_N \mu_{\mathrm{hid}}}{r} \implies G_N \mu_{\mathrm{hid}} = \frac{\mathfrak{h} E_{\mathrm{int}}}{4} \wedge \Phi(\Delta x_{\mathrm{B}}) = -\frac{E_{\mathrm{int}}^2 \ln 2}{4} \Bigr) \Bigr) \wedge \Bigl( \forall \varepsilon_q \in [0, \tfrac{1}{4}) : \Gamma_{\mathrm{tr}}(0) = 0 \wedge \Gamma_{\mathrm{tr}}(\tfrac{1}{8}) = \tfrac{1}{3} \wedge 0 \le \Gamma_{\mathrm{tr}}(\varepsilon_q) \le \tfrac{1}{3} \wedge \bigl( \varepsilon_q > 0 \implies \Gamma_{\mathrm{tr}}(\varepsilon_q)^{-1} \ge 3 \bigr) \Bigr)
Proof:
\[\begin{aligned}
\Gamma^i_{00} = \Gamma^0_{i0} = \partial_i \Phi \wedge \Gamma^k_{ij} = -\partial_i\Phi\,\delta^k_j - \partial_j\Phi\,\delta^k_i + \partial^k\Phi\,\delta_{ij} &\implies R_{00}^{(1)} = \nabla^2\Phi \wedge R_{ij}^{(1)} = \delta_{ij}\nabla^2\Phi \wedge R^{(1)} = 2\nabla^2\Phi && [\text{D.BO.0.1}, \text{M.BO.0.1}] \\
&\implies G_{00}^{(1)} = 2\nabla^2\Phi \wedge \frac{\kappa^2}{2} = \frac{\pi\mathfrak{h}^2}{\ln 2} = 4\pi G_N && [\text{T.BO.0.11}, \text{M.BO.0.1}] \\
r^5 \nabla^2(r^{-1}) = -3r^2 + 3(x^2 + y^2 + z^2) = 0 &\wedge G_N \mu_{\mathrm{hid}} = \frac{\mathfrak{h}^2}{4\ln 2}\cdot\frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} = \frac{\mathfrak{h} E_{\mathrm{int}}}{4} \implies \Phi(\Delta x_{\mathrm{B}}) = -\frac{E_{\mathrm{int}}^2 \ln 2}{4} && [\text{D.HD.2.1}, \text{T.BO.0.11}, \text{M.QB.2.2}] \\
4\varepsilon_q(1 - 4\varepsilon_q) = \tfrac{1}{4} - 16\bigl(\varepsilon_q - \tfrac{1}{8}\bigr)^2 \in [0, \tfrac{1}{4}] &\implies \Gamma_{\mathrm{tr}}(\varepsilon_q) \in \bigl[0, \tfrac{1/4}{3/4}\bigr] = [0, \tfrac{1}{3}] \wedge \bigl( \varepsilon_q > 0 \implies \Gamma_{\mathrm{tr}}(\varepsilon_q)^{-1} \ge 3 \bigr) && [\text{D.HD.5.1}, \text{T.HD.3.1}] \quad \blacksquare
\end{aligned}\]

T.HD.5.2 [E_{\mathrm{EM}}^{\mathrm{self}},\Delta m_{\mathrm{EM}},Q_{\mathrm{corr}}]
Stmt: \Bigl( \int_{R}^{\varTheta} \tfrac{1}{2}\Bigl(\frac{e q}{4\pi r^2}\Bigr)^2 4\pi r^2\, dr = \frac{e^2 q^2}{8\pi}\Bigl(\frac{1}{R} - \frac{1}{\varTheta}\Bigr) \wedge \int_{0}^{R} \tfrac{1}{2}\Bigl(\frac{e q r}{4\pi R^3}\Bigr)^2 4\pi r^2\, dr = \frac{e^2 q^2}{40\pi R} \implies E_{\mathrm{EM}}^{\mathrm{self}}(q, c) = c\,\varepsilon_{\mathrm{EM}}\, q^2 \mu_{\mathrm{hid}} = \frac{c\,\varepsilon_{\mathrm{EM}}\, q^2 E_{\mathrm{int}}\ln 2}{\mathfrak{h}} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \wedge c > 0 \wedge e^2 > 0 \implies \Delta m_{\mathrm{EM}} := \mu_{\mathrm{eff}}(+1, c) - \mu_{\mathrm{eff}}(0, c) = \frac{3 c e^2 \ln 2}{2\pi \mathfrak{h}} > 0 \wedge \frac{\mu_{\mathrm{eff}}(0, c)}{\mu_{\mathrm{eff}}(+1, c)} = \frac{1}{1 + c\varepsilon_{\mathrm{EM}}} = \frac{4\pi}{4\pi + c e^2} \in (0, 1) \Bigr) \wedge \Bigl( \frac{1}{2\Delta m_{\mathrm{EM}}} = \frac{\pi \mathfrak{h}}{3 c e^2 \ln 2} \wedge \Bigl(\frac{9}{16}\Bigr)^6 = \frac{531441}{16777216} \Bigr) \wedge \Bigl( Q_{\mathrm{corr}} := \mu_{\mathrm{eff}}(0, c) - \mu_{\mathrm{eff}}(+1, c) - \mu_\ell - m_\nu = -(\Delta m_{\mathrm{EM}} + \mu_\ell + m_\nu) < 0 \wedge \frac{\int_0^1 x^3(1-x)^2\, dx}{\int_0^1 x^2(1-x)^2\, dx} = \frac{1}{2} \neq \frac{3}{4} \Bigr)
Proof:
\[\begin{aligned}
\frac{1}{8\pi} + \frac{1}{40\pi} = \frac{3}{20\pi} = \frac{3/5}{4\pi} \wedge \Delta x_{\mathrm{B}}^{-1} = \mu_{\mathrm{hid}} &\implies E_{\mathrm{EM}}^{\mathrm{self}}(q, c) = c\,\varepsilon_{\mathrm{EM}}\, q^2 \mu_{\mathrm{hid}} = \frac{c\,\varepsilon_{\mathrm{EM}}\, q^2 E_{\mathrm{int}}\ln 2}{\mathfrak{h}} && [\text{D.HD.2.1}, \text{D.HD.5.1}, \text{M.QB.2.2}] \\
E_{\mathrm{int}} = 6 &\implies \Delta m_{\mathrm{EM}} = \frac{6 c e^2 \ln 2}{4\pi \mathfrak{h}} = \frac{3 c e^2 \ln 2}{2\pi \mathfrak{h}} > 0 \wedge \frac{\mu_{\mathrm{eff}}(0, c)}{\mu_{\mathrm{eff}}(+1, c)} = \frac{4\pi}{4\pi + c e^2} \in (0, 1) && [\text{D.HD.5.1}, \text{M.FR.1.1}] \\
\frac{1}{2\Delta m_{\mathrm{EM}}} = \frac{\pi \mathfrak{h}}{3 c e^2 \ln 2} &\wedge 9^6 = 531441 \wedge 16^6 = 16777216 && [\text{T.QB.2.3}, \text{T.BT.1.1}] \\
\mathrm{B}(4, 3) = \frac{3!\, 2!}{6!} = \frac{1}{60} \wedge \mathrm{B}(3, 3) = \frac{2!\, 2!}{5!} = \frac{1}{30} &\implies \frac{\mathrm{B}(4, 3)}{\mathrm{B}(3, 3)} = \frac{1}{2} \wedge Q_{\mathrm{corr}} = -(\Delta m_{\mathrm{EM}} + \mu_\ell + m_\nu) < 0 && [\text{T.HD.4.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

D.HD.6.1 [\Sigma_{\mathrm{cl}},\Sigma_{\mathrm{B}},\mu_{\mathrm{rest}}^{\mathrm{ref}},\varepsilon_{\mathrm{crit}},\Delta_g]
Type: \Sigma_{\mathrm{cl}} : \{-3,\dots,3\} \to \mathbb{R}_{\ge 0} \wedge \Sigma_{\mathrm{B}} \in \mathbb{R}_{>0} \wedge \mu_{\mathrm{rest}}^{\mathrm{ref}} : \{-3,\dots,3\} \to \mathbb{R}_{>0} \wedge \varepsilon_{\mathrm{crit}} : \mathbb{R}_{>0} \to \mathbb{R}_{>0} \wedge \Delta_g \in \mathbb{R}_{>0}
Sema:
\Sigma_{\mathrm{cl}}(Q) := \ln W_3(Q) \wedge \Sigma_{\mathrm{B}} := \Sigma_{\mathrm{cl}}(0) - \Sigma_{\mathrm{cl}}(+1) \wedge \mu_{\mathrm{rest}}^{\mathrm{ref}}(Q) := \frac{E_{\mathrm{int}}\ln 2 + \Sigma_{\mathrm{cl}}(Q)}{\mathfrak{h}} + c\,\varepsilon_{\mathrm{EM}}\, Q^2 \mu_{\mathrm{hid}} \wedge \varepsilon_{\mathrm{crit}}(c) := \frac{\Sigma_{\mathrm{B}}}{6 c \ln 2} \wedge \Delta_g := \hat{\mu}'^2\bigl(D_S(\mathcal{F}_g, +) - D_S(\mathcal{F}_g, -)\bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.2}, \text{D.QB.1.1}, \text{D.BO.0.1}, \text{D.FR.0.1}, \text{D.FR.0.2}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.5.1}

T.HD.6.1 [G(c),\aleph_v,\Sigma_{\mathrm{B}}]
Stmt: \Bigl( G(c) := \tfrac{1}{4}\bigl(g^2(c_1^2 + c_2^2 + c_3^2) - 2 g g' c_3 c_4 + g'^2 c_4^2\bigr) \implies G(c) = \tfrac{1}{4}\bigl(g^2(c_1^2 + c_2^2) + (g c_3 - g' c_4)^2\bigr) \wedge \tfrac{g^2 + g'^2}{4}\|c\|^2 - G(c) = \tfrac{1}{4}\bigl(g'^2(c_1^2 + c_2^2) + (g c_4 + g' c_3)^2\bigr) \ge 0 \Bigr) \wedge \Bigl( \forall c = (e_1, \dots, e_k) \in \mathcal{P}_{\mathcal{R}} : \sum_{i=1}^{k-1} f_{v_i} = -q_{\mathrm{EM}}(c) \wedge \sum_{i=1}^{k-1} \aleph_{v_i} \equiv |q_{\mathrm{EM}}(c)| \pmod{2} \wedge \sum_{i=1}^{k-1} \aleph_{v_i} \ge |q_{\mathrm{EM}}(c)| \Bigr) \wedge \Bigl( \Sigma_{\mathrm{B}} = \ln\frac{4}{3} = 2\ln 2 - \ln 3 > 0 \wedge \forall x \in \{g, g', e, \varepsilon_{\mathrm{EM}}, \hat{\mu}, \hat{\mu}', \ell_c\} : \frac{\partial \Sigma_{\mathrm{B}}}{\partial x} = 0 \wedge \frac{\ln 2}{3} < \Sigma_{\mathrm{B}} < \frac{\ln 2}{2} \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{4}\bigl(g^2(c_1^2 + c_2^2) + (g c_3 - g' c_4)^2\bigr) &= G(c) \wedge \tfrac{g^2 + g'^2}{4}\|c\|^2 - G(c) = \tfrac{1}{4}\bigl(g'^2(c_1^2 + c_2^2) + (g c_4 + g' c_3)^2\bigr) \ge 0 && [\text{T.BO.3.3}, \text{M.FR.1.1}] \\
\sum_{i=1}^{k-1} f_{v_i} = \tfrac{1}{2}(\sigma_{e_k} - \sigma_{e_1}) = -q_{\mathrm{EM}}(c) \wedge \aleph_{v_i} = |f_{v_i}| \in \{0, 1\} &\implies \sum_{i=1}^{k-1} \aleph_{v_i} \equiv |q_{\mathrm{EM}}(c)| \pmod{2} \wedge \sum_{i=1}^{k-1} \aleph_{v_i} \ge |q_{\mathrm{EM}}(c)| && [\text{D.QB.1.6}, \text{T.HD.1.1}] \\
\Sigma_{\mathrm{B}} = \ln 20 - \ln 15 = \ln\frac{4}{3} = 2\ln 2 - \ln 3 &\wedge 4^3 = 64 > 54 = 3^3 \cdot 2 \wedge 4^2 = 16 < 18 = 3^2 \cdot 2 \implies \frac{\ln 2}{3} < \Sigma_{\mathrm{B}} < \frac{\ln 2}{2} && [\text{D.HD.6.1}, \text{T.FR.7.2}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.6.2 [D_S,\Delta_g]
Stmt: \Bigl( \mathcal{P}_5 := \bigl\{ (4,6,3,3), (8,12,3,4), (6,12,4,3), (20,30,3,5), (12,30,5,3) \bigr\} \wedge \forall (V, E, d, L) \in \mathcal{P}_5 : \delta_v := 2\pi - \frac{d(L - 2)\pi}{L} \implies V \delta_v = 4\pi \wedge D_S := 4\sin^2\frac{\delta_v}{4} \in \Bigl\{ 2, 2 - \sqrt{2}, 1, 2 - 2\cos\frac{\pi}{10}, 2 - \sqrt{3} \Bigr\} \Bigr) \wedge \Bigl( y_5 := 2 - 2\cos\frac{\pi}{10} \implies y_5^4 - 8 y_5^3 + 19 y_5^2 - 12 y_5 + 1 = 0 \Bigr) \wedge \Bigl( 2 - 2\cos\frac{\pi}{10} < 2 - \sqrt{3} < 2 - \sqrt{2} < 1 < 2 < 4 \wedge \Delta_1 = 2\hat{\mu}'^2 > 0 \wedge \Delta_2 = (\sqrt{2} - 1)\hat{\mu}'^2 > 0 \wedge \Delta_3 = \bigl(2\cos\frac{\pi}{10} - \sqrt{3}\bigr)\hat{\mu}'^2 > 0 \Bigr)
Proof:
\[\begin{aligned}
\Bigl(\frac{\delta_v}{\pi}\Bigr)_{\mathcal{P}_5} = \Bigl(1, \frac{1}{2}, \frac{2}{3}, \frac{1}{5}, \frac{1}{3}\Bigr) &\implies V\delta_v = (4\cdot 1, 8\cdot\tfrac{1}{2}, 6\cdot\tfrac{2}{3}, 20\cdot\tfrac{1}{5}, 12\cdot\tfrac{1}{3})\pi = 4\pi && [\text{T.BT.1.1}] \\
w := 2\cos\frac{\pi}{10} = 2 - y_5 \wedge w^4 - 5 w^2 + 5 = 0 &\implies (2 - y_5)^4 - 5(2 - y_5)^2 + 5 = y_5^4 - 8 y_5^3 + 19 y_5^2 - 12 y_5 + 1 = 0 && [\text{M.FR.1.1}, \text{M.QB.2.2}] \\
4\cos^2\frac{\pi}{10} = \frac{5 + \sqrt{5}}{2} > 3 \wedge \sqrt{3} > \sqrt{2} > 1 &\implies 2 - 2\cos\frac{\pi}{10} < 2 - \sqrt{3} < 2 - \sqrt{2} < 1 < 2 < 4 \wedge \forall g \in \{1,2,3\} : \Delta_g > 0 && [\text{D.HD.6.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.6.3 [\Delta m,\varepsilon_{\mathrm{crit}},Q_\beta]
Stmt: \Bigl( E_{\mathrm{int}} = 6 \implies \mu_{\mathrm{rest}}^{\mathrm{ref}}(0)\mathfrak{h} = \ln 1280 \wedge \mu_{\mathrm{rest}}^{\mathrm{ref}}(\pm 1)\mathfrak{h} = \ln 960 + 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 \wedge \Delta m := \mu_{\mathrm{rest}}^{\mathrm{ref}}(0) - \mu_{\mathrm{rest}}^{\mathrm{ref}}(+1) = \frac{\ln(4/3) - 6 c\,\varepsilon_{\mathrm{EM}}\ln 2}{\mathfrak{h}} \Bigr) \wedge \Bigl( \varepsilon_{\mathrm{crit}}(c) = \frac{2 - \log_2 3}{6 c} \wedge \bigl( \Delta m \gtreqless 0 \iff \varepsilon_{\mathrm{EM}} \lesseqgtr \varepsilon_{\mathrm{crit}}(c) \bigr) \wedge \frac{1}{9} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{3}{5}\Bigr) < \frac{1}{8} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{1}{2}\Bigr) < \frac{1}{7} \Bigr) \wedge \Bigl( \frac{\ln(4/3)}{6\ln 2} \in \Bigl(\frac{1}{15}, \frac{1}{14}\Bigr) \wedge \frac{\ln 1280}{\ln 960} \neq \frac{4}{3} \Bigr) \wedge \Bigl( F_{\ell\nu} := (\mu_\ell + m_\nu)\mathfrak{h} \wedge Q_\beta \mathfrak{h} := \Delta m\,\mathfrak{h} - F_{\ell\nu} \wedge \varepsilon_{\mathrm{EM}} > 0 \implies \forall (k, M) \in \{(2, 3), (4, 12), (5, 24)\} : \bigl( F_{\ell\nu} \ge k\ln 2 \implies Q_\beta \mathfrak{h} < -\ln M < 0 \bigr) \Bigr)
Proof:
\[\begin{aligned}
6\ln 2 + \ln 20 = \ln(2^6 \cdot 20) = \ln 1280 \wedge 6\ln 2 + \ln 15 = \ln(2^6 \cdot 15) = \ln 960 &\implies \Delta m\,\mathfrak{h} = \ln\frac{1280}{960} - 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 = \ln\frac{4}{3} - 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 && [\text{D.HD.6.1}, \text{M.QB.2.2}] \\
2^8 = 256 > 243 = 3^5 \wedge 2^{31} = 2147483648 < 3486784401 = 3^{20} &\implies \frac{1}{9} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{3}{5}\Bigr) < \frac{1}{8} && [\text{D.HD.6.1}, \text{T.BT.1.1}, \text{M.QB.2.2}] \\
2^{13} = 8192 > 6561 = 3^8 \wedge 2^{11} = 2048 < 2187 = 3^7 &\implies \frac{1}{8} < \varepsilon_{\mathrm{crit}}\Bigl(\frac{1}{2}\Bigr) < \frac{1}{7} && [\text{D.HD.6.1}, \text{T.BT.1.1}, \text{M.QB.2.2}] \\
2^{24} = 16777216 > 14348907 = 3^{15} \wedge 2^{22} = 4194304 < 4782969 = 3^{14} &\implies \frac{\ln(4/3)}{6\ln 2} \in \Bigl(\frac{1}{15}, \frac{1}{14}\Bigr) \wedge 1280^3 \neq 960^4 \implies \frac{\ln 1280}{\ln 960} \neq \frac{4}{3} && [\text{T.BT.1.1}, \text{M.QB.2.2}] \\
\ln\frac{4}{3} - (2, 4, 5)\ln 2 = -(\ln 3, \ln 12, \ln 24) \wedge 6 c\,\varepsilon_{\mathrm{EM}}\ln 2 > 0 &\implies Q_\beta \mathfrak{h} < -(\ln 3, \ln 12, \ln 24) < 0 && [\text{D.HD.6.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

D.HD.7.1 [I_F,U(\gamma),\rho_{\mathrm{B}},\widehat{V}]
Type: I_F \in \mathbb{Q}[\widehat{Q}] \wedge U : \mathcal{P}_\circ \to \{\pm 1\} \wedge \rho_{\mathrm{B}} \in \mathbb{R}_{>0} \wedge \widehat{V} \in \mathrm{End}(\mathcal{H}_{\mathrm{ext}})
Sema:
I_F := \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})^2\bigr) - \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}^{(0)}(\mathbf{c})^2\bigr) \wedge U(\gamma) := \prod_{e \in \gamma} \sigma_e^{\operatorname{or}(e)} \wedge \rho_{\mathrm{B}} := \frac{\hat{\mu}'^2 \mathfrak{h}^2}{(\ln 2)^2} \wedge \widehat{V} := E_+ \otimes P_L
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.1.7}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.5}, \text{D.QB.1.1}, \text{D.QB.1.5}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.3.1}, \text{D.FR.6.1}, \text{D.FR.7.1}, \text{D.HD.2.1}, \text{D.HD.4.1}

T.HD.7.1 [I_F,\mathbf{F}_{\mathrm{ext}}]
Stmt: \Bigl( \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})\bigr) = 2 c_0 \wedge \mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})^2\bigr) = c_0^2 + |\mathbf{c}|^2 + 4\widehat{Q}^2 \wedge I_F = 4\widehat{Q}^2 \Bigr) \wedge \Bigl( \frac{E_{\mathrm{int}}}{4}\, c\,\varepsilon_{\mathrm{EM}}\ln 2\, I_F = c\,\varepsilon_{\mathrm{EM}}\, \widehat{Q}^2 E_{\mathrm{int}}\ln 2 = E_{\mathrm{EM}}^{\mathrm{self}}(\widehat{Q}, c)\,\mathfrak{h} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}(h(\mathbf{c}) \otimes I_2 + \widehat{Q}\, I_2 \otimes \hat{\kappa}) = 2\mathfrak{T}(h(\mathbf{c})) + 2\widehat{Q}\,\mathfrak{T}(\hat{\kappa}) &= 2 c_0 && [\text{D.FR.6.1}, \text{M.BT.3.1}] \\
\mathfrak{T}\bigl(\mathbf{F}_{\mathrm{ext}}(\mathbf{c}, \widehat{Q})^2\bigr) = 2\mathfrak{T}(h(\mathbf{c})^2) + 2\widehat{Q}\,\mathfrak{T}(h(\mathbf{c}))\mathfrak{T}(\hat{\kappa}) + \widehat{Q}^2 \mathfrak{T}(I_2)\mathfrak{T}(\hat{\kappa}^2) &= c_0^2 + |\mathbf{c}|^2 + 4\widehat{Q}^2 \implies I_F = 4\widehat{Q}^2 && [\text{D.HD.7.1}, \text{T.FR.6.1}, \text{M.BT.3.1}] \\
\frac{E_{\mathrm{int}}}{4}\, c\,\varepsilon_{\mathrm{EM}}\ln 2 \cdot 4\widehat{Q}^2 &= c\,\varepsilon_{\mathrm{EM}}\, \widehat{Q}^2 E_{\mathrm{int}}\ln 2 = E_{\mathrm{EM}}^{\mathrm{self}}(\widehat{Q}, c)\,\mathfrak{h} && [\text{T.HD.5.2}] \quad \blacksquare
\end{aligned}\]

T.HD.7.2 [U(\gamma),D_S(m)]
Stmt: \Bigl( \forall \gamma \in \mathcal{P}_\circ : U(\gamma) = (-1)^{N_\pi(\gamma)} \in \{\pm 1\} \wedge U(\gamma_1 \cdot \gamma_2) = U(\gamma_1) U(\gamma_2) \wedge U(\bar{\gamma}) = U(\gamma) \Bigr) \wedge \Bigl( Q = \sum_{j=1}^{k} q_j \implies \sum_{j=1}^{k} \sum_i \aleph_{v_i}^{(j)} \equiv |Q| \pmod{2} \wedge \sum_{j=1}^{k} \sum_i \aleph_{v_i}^{(j)} \ge |Q| \Bigr) \wedge \Bigl( \{ 2\pi n + \pi j \bmod 2\pi : n, j \in \mathbb{Z} \} = \{ 0, \pi \} \Bigr) \wedge \Bigl( \forall m \in \mathbb{Z} : D_S(m) := 2 - 2\cos\Bigl(\frac{m\delta_v}{2}\Bigr) \in \{0, 2, 4\} \iff m\delta_v \in \pi\mathbb{Z} \Bigr)
Proof:
\[\begin{aligned}
\forall \sigma \in \{\pm 1\} : \sigma^{-1} = \sigma &\implies U(\gamma) = \prod_{e \in \gamma} \sigma_e = (-1)^{N_\pi(\gamma)} \wedge U(\bar{\gamma}) = U(\gamma) && [\text{D.HD.7.1}, \text{T.QB.1.6}] \\
|q_j| \equiv q_j \pmod{2} \wedge \sum_j |q_j| \ge \Bigl|\sum_j q_j\Bigr| &\implies \sum_{j, i} \aleph_{v_i}^{(j)} \equiv |Q| \pmod{2} \wedge \sum_{j, i} \aleph_{v_i}^{(j)} \ge |Q| && [\text{T.HD.6.1}, \text{M.FR.1.1}] \\
\cos\theta \in \{-1, 0, 1\} \iff 2\theta \in \pi\mathbb{Z} &\implies \bigl( 2 - 2\cos(\tfrac{m\delta_v}{2}) \in \{0, 2, 4\} \iff m\delta_v \in \pi\mathbb{Z} \bigr) && [\text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.7.3 [\Omega_{\mathrm{geom}},\rho_{\mathrm{B}}]
Stmt: \Bigl( \mathcal{F}_{K}^{+} := \{ \kappa \in \mathbb{Z}_{\ge 1}^3 : \kappa_1 + \kappa_2 + \kappa_{12} = K \} \wedge \mathcal{F}_{K}^{0} := \{ \kappa \in \mathbb{Z}_{\ge 0}^3 : \kappa_1 + \kappa_2 + \kappa_{12} = K \} \implies |\mathcal{F}_{K}^{+}| = \binom{K - 1}{2} \wedge |\mathcal{F}_{K}^{+} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K - 1}{2} + \Bigl\lfloor\frac{K - 1}{2}\Bigr\rfloor\Bigr) \wedge |\mathcal{F}_{K}^{0}| = \binom{K + 2}{2} \wedge |\mathcal{F}_{K}^{0} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K + 2}{2} + \Bigl\lfloor\frac{K}{2}\Bigr\rfloor + 1\Bigr) \Bigr) \wedge \Bigl( \bigl(|\mathcal{F}_{K}^{+}/\mathbb{Z}_2|\bigr)_{K=3}^{6} = (1, 2, 4, 6) \wedge \bigl(|\mathcal{F}_{K}^{0}/\mathbb{Z}_2|\bigr)_{K \in \{1, 3\}} = (2, 6) \wedge \Omega_{\mathrm{geom}}^{\mathrm{stat}} = 1 \Bigr) \wedge \Bigl( \mu_{\mathrm{pole}}^2 = \hat{\mu}'^2 D_S(\Theta_R) \wedge \mu_{\mathrm{hid}} = \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} \wedge E_{\mathrm{int}} = 2 E \implies \frac{\mu_{\mathrm{pole}}^2}{\mu_{\mathrm{hid}}^2} = \rho_{\mathrm{B}}\,\frac{D_S(\Theta_R)}{E_{\mathrm{int}}^2} = \rho_{\mathrm{B}}\,\frac{D_S(\Theta_R)}{4 E^2} \wedge [\rho_{\mathrm{B}}] = 0 \Bigr)
Proof:
\[\begin{aligned}
|\mathcal{F}_{K}^{+}| = \binom{K - 1}{2} &\wedge |\{ (a, a, b) \in \mathcal{F}_{K}^{+} \}| = \Bigl\lfloor\frac{K - 1}{2}\Bigr\rfloor \implies |\mathcal{F}_{K}^{+} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K - 1}{2} + \Bigl\lfloor\frac{K - 1}{2}\Bigr\rfloor\Bigr) && [\text{M.BO.1.1}, \text{M.BO.1.2}] \\
|\mathcal{F}_{K}^{0}| = \binom{K + 2}{2} &\wedge |\{ (a, a, b) \in \mathcal{F}_{K}^{0} \}| = \Bigl\lfloor\frac{K}{2}\Bigr\rfloor + 1 \implies |\mathcal{F}_{K}^{0} / \mathbb{Z}_2| = \tfrac{1}{2}\Bigl(\binom{K + 2}{2} + \Bigl\lfloor\frac{K}{2}\Bigr\rfloor + 1\Bigr) && [\text{M.BO.1.1}, \text{M.BO.1.2}] \\
\kappa_1 = \kappa_2 = \kappa_{12} = \kappa_0 &\implies \operatorname{swap}(\kappa_0, \kappa_0, \kappa_0) = (\kappa_0, \kappa_0, \kappa_0) \implies \Omega_{\mathrm{geom}}^{\mathrm{stat}} = 1 && [\text{T.FR.1.1}] \\
\frac{\hat{\mu}'^2 D_S(\Theta_R)}{(2 E \ln 2 / \mathfrak{h})^2} &= \frac{\hat{\mu}'^2 \mathfrak{h}^2}{(\ln 2)^2}\,\frac{D_S(\Theta_R)}{4 E^2} = \rho_{\mathrm{B}}\,\frac{D_S(\Theta_R)}{4 E^2} \wedge [\rho_{\mathrm{B}}] = (+1) + 2(-\tfrac{1}{2}) = 0 && [\text{D.HD.7.1}, \text{T.BO.0.10}] \quad \blacksquare
\end{aligned}\]

T.HD.7.4 [\widehat{V},Q|_{\mathcal{H}_{\mathsf{v}}}]
Stmt: \Bigl( Q\big|_{\mathcal{H}_{\mathsf{v}}} = \tfrac{1}{2}(\sigma_3 + \sigma_0) = \operatorname{diag}(1, 0) \wedge E_+\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \end{pmatrix} \Bigr) \wedge \Bigl( \widehat{V}^2 = 0 \wedge \operatorname{rk}\widehat{V} = 1 \wedge \dim\ker\widehat{V} = 3 \wedge \widehat{V}(I_2 \otimes P_R) = 0 \wedge (I_2 \otimes P_L)\widehat{V} = \widehat{V} \Bigr) \wedge \Bigl( \bigl[W_3 \otimes I_2, \widehat{V}\bigr] = \widehat{V} \wedge (I_2 \otimes \hat{\omega})\widehat{V}(I_2 \otimes \hat{\omega}) = (I_2 \otimes \hat{\kappa})\widehat{V}(I_2 \otimes \hat{\kappa}) = E_+ \otimes P_R \Bigr)
Proof:
\[\begin{aligned}
E_+^2 = 0 \wedge P_L^2 = P_L &\implies \widehat{V}^2 = E_+^2 \otimes P_L^2 = 0 \wedge \operatorname{rk}\widehat{V} = \operatorname{rk}(E_+)\operatorname{rk}(P_L) = 1 \wedge \dim\ker\widehat{V} = 4 - 1 = 3 && [\text{D.HD.7.1}, \text{T.FR.6.1}, \text{M.BT.3.1}] \\
P_L P_R = 0 \wedge P_L^2 = P_L &\implies \widehat{V}(I_2 \otimes P_R) = E_+ \otimes P_L P_R = 0 \wedge (I_2 \otimes P_L)\widehat{V} = E_+ \otimes P_L^2 = \widehat{V} && [\text{D.HD.7.1}, \text{T.FR.6.1}] \\
[\tfrac{1}{2}\sigma_3, E_+] = E_+ &\implies [W_3 \otimes I_2, \widehat{V}] = [W_3, E_+] \otimes P_L = \widehat{V} && [\text{D.HD.7.1}, \text{T.HD.3.1}] \\
\hat{\omega} P_L \hat{\omega} = \hat{\kappa} P_L \hat{\kappa} = P_R &\implies (I_2 \otimes \hat{\omega})\widehat{V}(I_2 \otimes \hat{\omega}) = (I_2 \otimes \hat{\kappa})\widehat{V}(I_2 \otimes \hat{\kappa}) = E_+ \otimes P_R && [\text{D.HD.7.1}, \text{T.FR.6.1}] \quad \blacksquare
\end{aligned}\]

M.HD.8.1 [\mathrm{NT}]
Stmt: \forall n \in \tau_{\ge 2} : \exists!\, (k, p_1 \le \dots \le p_k) : \bigl( n = \prod_{i=1}^{k} p_i \wedge \forall i : \mathrm{prim}(p_i) \bigr) \wedge \bigl( \mathrm{prim}(p) :\iff (p \ge 2 \wedge \forall d : (d \mid p \implies d \in \{1, p\})) \bigr)
Proof: \[\begin{aligned} n = \prod_{i=1}^{k} p_i = \prod_{j=1}^{l} q_j \wedge \mathrm{prim}(p_1) \wedge \mathrm{prim}(q_{j_0}) &\implies p_1 \mid n \implies \exists j_0 : p_1 = q_{j_0} && [\text{M.HD.8.1}] \\ n/p_1 = \prod_{i=2}^{k} p_i = \prod_{j \neq j_0} q_j \wedge \bigl( \forall m < n : \exists!\, (k', p'_1 \le \dots \le p'_{k'}) : m = \prod_{i=1}^{k'} p'_i \bigr) &\implies k - 1 = l - 1 \wedge \{ p_2, \dots, p_k \} = \{ q_j : j \neq j_0 \} && [\text{A.3}, \text{M.HD.8.1}] \\ \forall n \in \tau_{\ge 2} : \exists!\, (k, p_1 \le \dots \le p_k) : n = \prod_{i=1}^{k} p_i &\wedge \forall i : \mathrm{prim}(p_i) && [\text{M.HD.8.1}] \quad \blacksquare \end{aligned}\]
DOI: 10.1093/oso/9780199219858.003.0012

D.HD.8.1 [\Delta T,Q_\beta^{\mathrm{spec}},\mathsf{c},D(m),r_{\mathrm{intra}},z_i,\gamma_{\mathrm{ch}},\mathcal{R}_s,\sigma_\ell,\sigma_\nu]
Type: \Delta T : \{0,1,2,3\} \to \mathbb{Q}_{>0} \wedge Q_\beta^{\mathrm{spec}} \in \mathbb{R} \wedge \mathsf{c} \in \mathbb{R}_{>0} \wedge D : \mathbb{Z} \to [0, 4] \wedge r_{\mathrm{intra}}, z_i^{(\mathrm{ch})}, \gamma_{\mathrm{ch}}, \mathcal{R}_s, \sigma_\ell, \sigma_\nu \in \mathbb{R}
Sema:
\Delta T(S) := 5\, m_4^2(0, S) \wedge Q_\beta^{\mathrm{spec}}\,\mathfrak{h} := \Delta T(S) - \rho_\ell\sqrt{G\bigl(c(0)\bigr)} - \rho_\nu\sqrt{G\bigl(c(i_\nu)\bigr)} \wedge \mathsf{c} := \cos\frac{\pi}{10} \wedge D_S(m) := 4\sin^2\Bigl(\frac{m\delta_v}{4}\Bigr) = 2 - 2\cos\Bigl(\frac{m\delta_v}{2}\Bigr) \wedge r_{\mathrm{intra}}(S) := \sqrt{\frac{\max_m D_S(m)}{\min_{D_S(m)>0} D_S(m)}} \wedge z_i^{(\mathrm{ch})} := \bigl(r_i(\delta_{\mathrm{ch}})\bigr)^2 \wedge \gamma_{\mathrm{ch}} := \sqrt{2}\cos(3\delta_{\mathrm{ch}}) \wedge \mathcal{R}_s := \frac{D_S(s)}{4 E(s)^2} \wedge \sigma_\ell := \frac{\mu_\ell \mathfrak{h}}{\ln 2} \wedge \sigma_\nu := \frac{\mu_\nu \mathfrak{h}}{\ln 2}
Basis: \text{D.BT.0.3}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.HD.4.1}

T.HD.8.1 [\Delta T,Q_\beta^{\mathrm{spec}},\rho^{\mathrm{crit}}]
Stmt: \Bigl( \bigl(\Delta T(S)\bigr)_{S=0}^{3} = \Bigl(\frac{4219785}{98956}, \frac{9608310}{393679}, \frac{455}{23}, \frac{68565}{3088}\Bigr) \wedge \frac{455}{23} \le \Delta T(S) \le \frac{4219785}{98956} \Bigr) \wedge \Bigl( \forall (g, g') \neq (0,0), \forall i \in \{0,1,2\} : \sqrt{A_0 - B_0} \le \sqrt{G\bigl(c(i)\bigr)} \le \sqrt{A_0 + B_0} \Bigr) \wedge \Bigl( \rho_\ell = \rho_\nu = \frac{\Delta T(S)}{4\sqrt{A_0 + B_0}} \implies Q_\beta^{\mathrm{spec}} > 0 \Bigr) \wedge \Bigl( \rho_\ell = \rho_\nu = \frac{\Delta T(S)}{\sqrt{A_0 - B_0}} \implies Q_\beta^{\mathrm{spec}} < 0 \Bigr) \wedge \Bigl( g = g' = 1 \wedge \rho_\ell = \rho_\nu = \rho \implies \rho^{\mathrm{crit}}(S, i_\nu) := \frac{\Delta T(S)}{\sqrt{G_\ell} + \sqrt{G_\nu}} \in \Bigl(\frac{273}{23}, \frac{42197850}{791648}\Bigr) \subset (11, 54) \Bigr)
Proof:
\[\begin{aligned}
\bigl(W_3(0) - W_3(+1)\bigr) m_4^2(0, S) = 5\, m_4^2(0, S) &\implies \bigl(\Delta T(S)\bigr)_{S=0}^{3} = \Bigl(\frac{4219785}{98956}, \frac{9608310}{393679}, \frac{455}{23}, \frac{68565}{3088}\Bigr) && [\text{D.HD.8.1}, \text{T.FR.7.2}, \text{T.HD.3.1}] \\
|\cos\varphi_i| \le 1 \wedge A_0 - B_0 > 0 &\implies \sqrt{A_0 - B_0} \le \sqrt{G\bigl(c(i)\bigr)} \le \sqrt{A_0 + B_0} && [\text{T.HD.4.2}, \text{M.QB.2.2}] \\
\rho = \frac{\Delta T(S)}{4\sqrt{A_0 + B_0}} \implies \rho(\sqrt{G_\ell} + \sqrt{G_\nu}) \le \frac{\Delta T(S)}{2} < \Delta T(S) &\wedge \rho = \frac{\Delta T(S)}{\sqrt{A_0 - B_0}} \implies \rho(\sqrt{G_\ell} + \sqrt{G_\nu}) \ge 2\Delta T(S) > \Delta T(S) && [\text{D.HD.8.1}, \text{M.QB.2.2}] \\
g = g' = 1 \implies A_0 \pm B_0 = \Bigl(\frac{11}{16}, \frac{3}{16}\Bigr) \wedge \sqrt{11} < \frac{10}{3} \wedge \sqrt{3} > \frac{8}{5} &\implies \frac{273}{23} < \frac{2\Delta T_{\min}}{\sqrt{11}} \le \rho^{\mathrm{crit}} \le \frac{2\Delta T_{\max}}{\sqrt{3}} < \frac{42197850}{791648} && [\text{D.HD.4.2}, \text{T.BT.1.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.8.2 [D_S(m),T_m(\mathsf{c}),r_{\mathrm{intra}}]
Stmt: \Bigl( \forall m \in \mathbb{Z} : D_S(m) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\delta_v}{2}\Bigr) \wedge 0 \le D_S(m) \le 4 \Bigr) \wedge \Bigl( T_5(\mathsf{c}) = \mathsf{c}(16\mathsf{c}^4 - 20\mathsf{c}^2 + 5) = 0 \wedge D_{\mathrm{dod}}(5) = 2 \wedge D_{\mathrm{dod}}(2) = \frac{3 - \sqrt{5}}{2} \wedge D_{\mathrm{dod}}(4) = \frac{5 - \sqrt{5}}{2} \Bigr) \wedge \Bigl( \bigl(r_{\mathrm{intra}}^{(\mathrm{A})}(S)\bigr)_{S \in \mathcal{P}_5} = \Bigl(1, 1, 2, \sqrt{\frac{2}{2 - 2\mathsf{c}}}, 1 + \sqrt{3}\Bigr) \wedge \bigl(r_{\mathrm{intra}}^{(\mathrm{B})}(S)\bigr)_{S \in \mathcal{P}_5} = \Bigl(1, 1 + \sqrt{2}, 1, \sqrt{\frac{2 - 2\cos(3\pi/10)}{2 - 2\mathsf{c}}}, 2 + \sqrt{3}\Bigr) \Bigr) \wedge \Bigl( r := \sqrt{\frac{2}{2 - 2\mathsf{c}}} \implies r^8 - 24 r^6 + 76 r^4 - 64 r^2 + 16 = 0 \wedge 1 < 2 < 1 + \sqrt{3} < r < \sqrt{2}\, r = \frac{2}{\sqrt{2 - 2\mathsf{c}}} < 7 \Bigr)
Proof:
\[\begin{aligned}
\cos\Bigl(\frac{m\delta_v}{2}\Bigr) = T_{|m|}\Bigl(\cos\frac{\delta_v}{2}\Bigr) &\implies D_S(m) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\delta_v}{2}\Bigr) \in [0, 4] && [\text{D.HD.8.1}, \text{M.QB.2.2}] \\
16\mathsf{c}^4 - 20\mathsf{c}^2 + 5 = 0 \wedge 8\mathsf{c}^2 = 5 + \sqrt{5} &\implies T_5(\mathsf{c}) = 0 \wedge D_{\mathrm{dod}}(5) = 2 \wedge D_{\mathrm{dod}}(2) = 4 - 4\mathsf{c}^2 = \frac{3 - \sqrt{5}}{2} \wedge D_{\mathrm{dod}}(4) = 5 - 4\mathsf{c}^2 = \frac{5 - \sqrt{5}}{2} && [\text{T.HD.6.2}, \text{M.FR.1.1}] \\
\frac{2}{2 - \sqrt{3}} = (1 + \sqrt{3})^2 \wedge \frac{2 + \sqrt{2}}{2 - \sqrt{2}} = (1 + \sqrt{2})^2 \wedge \frac{2 + \sqrt{3}}{2 - \sqrt{3}} = (2 + \sqrt{3})^2 &\implies \bigl(r_{\mathrm{intra}}^{(\mathrm{A})}, r_{\mathrm{intra}}^{(\mathrm{B})}\bigr) \in \mathbb{Q}^2 && [\text{D.HD.8.1}, \text{M.FR.1.1}] \\
y_5 = \frac{2}{r^2} \wedge y_5^4 - 8 y_5^3 + 19 y_5^2 - 12 y_5 + 1 = 0 &\implies r^8 - 24 r^6 + 76 r^4 - 64 r^2 + 16 = 0 && [\text{T.HD.6.2}, \text{M.FR.1.1}] \\
\mathsf{c} \in \Bigl(\frac{19}{20}, \frac{47}{49}\Bigr) \wedge \sqrt{3} < \frac{7}{4} &\implies 1 < 2 < 1 + \sqrt{3} < r < \frac{2}{\sqrt{2 - 2\mathsf{c}}} < 7 && [\text{T.BT.1.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.8.3 [z_i^{(\mathrm{ch})},\gamma_{\mathrm{ch}}]
Stmt: \Bigl( \forall \mathrm{ch} \in \{q, \nu, \ell\}, \forall i \in \{0,1,2\} : 4\bigl(z_i^{(\mathrm{ch})}\bigr)^3 - 24\bigl(z_i^{(\mathrm{ch})}\bigr)^2 + \bigl(21 - 12\gamma_{\mathrm{ch}}\bigr)z_i^{(\mathrm{ch})} - (\gamma_{\mathrm{ch}} - 1)^2 = 0 \wedge \sum_{i=0}^{2} z_i^{(\mathrm{ch})} = 6 \wedge \sum_{i<j} z_i^{(\mathrm{ch})} z_j^{(\mathrm{ch})} = \frac{21 - 12\gamma_{\mathrm{ch}}}{4} \wedge \prod_{i=0}^{2} z_i^{(\mathrm{ch})} = \frac{(\gamma_{\mathrm{ch}} - 1)^2}{4} \Bigr) \wedge \Bigl( \gamma_\ell < \gamma_\nu < \gamma_q < \sqrt{2} \wedge r_0(\delta_\ell) = 1 + \gamma_q \Bigr) \wedge \Bigl( \delta_q < \delta_\nu < \delta_\ell < \frac{\pi}{12} \implies 1 < \frac{z_2^{(q)}}{z_1^{(q)}} < \frac{z_2^{(\nu)}}{z_1^{(\nu)}} < \frac{z_2^{(\ell)}}{z_1^{(\ell)}} \wedge 1 < \frac{z_0^{(q)}}{z_1^{(q)}} < \frac{z_0^{(\nu)}}{z_1^{(\nu)}} < \frac{z_0^{(\ell)}}{z_1^{(\ell)}} \Bigr)
Proof:
\[\begin{aligned}
2(r - 1)^3 - 3(r - 1) - \gamma = 0 &\iff 2r^3 - 6r^2 + 3r + (1 - \gamma) = 0 \implies r(2z + 3) = 6z + \gamma - 1 && [\text{T.FR.5.1}, \text{M.FR.1.1}] \\
z(2z + 3)^2 - (6z + \gamma - 1)^2 &= 4z^3 - 24z^2 + (21 - 12\gamma)z - (\gamma - 1)^2 = 0 && [\text{D.HD.8.1}, \text{M.FR.1.1}] \\
3\delta_q = \delta_\ell \wedge \frac{2}{9} < \frac{3}{8} < \frac{2}{3} &\implies r_0(\delta_\ell) = 1 + \sqrt{2}\cos\delta_\ell = 1 + \gamma_q \wedge \gamma_\ell < \gamma_\nu < \gamma_q < \sqrt{2} && [\text{T.FR.5.3}, \text{M.QB.2.2}] \\
\forall \theta \in \Bigl(0, \frac{\pi}{12}\Bigr) : r_1'(\theta) < 0 \wedge r_2'(\theta) > 0 \wedge \frac{d}{d\theta}\ln\frac{r_0(\theta)}{r_1(\theta)} = \sqrt{2}\Bigl(\frac{\sin(\frac{\pi}{3}-\theta)}{r_1(\theta)} - \frac{\sin\theta}{r_0(\theta)}\Bigr) > 0 &\implies \frac{z_2^{(q)}}{z_1^{(q)}} < \frac{z_2^{(\nu)}}{z_1^{(\nu)}} < \frac{z_2^{(\ell)}}{z_1^{(\ell)}} \wedge \frac{z_0^{(q)}}{z_1^{(q)}} < \frac{z_0^{(\nu)}}{z_1^{(\nu)}} < \frac{z_0^{(\ell)}}{z_1^{(\ell)}} && [\text{T.FR.5.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.8.4 [\Delta_g,\mathcal{R}_s]
Stmt: \Bigl( \Delta_1 > \Delta_2 > \Delta_3 > 0 \wedge \frac{\Delta_2}{m_{\mathrm{up}}^2(2)} = \frac{\sqrt{2}}{2} \wedge \frac{m_{\mathrm{down}}^2(2)}{m_{\mathrm{up}}^2(2)} = \frac{2 + \sqrt{2}}{2} < 2 = \frac{m_{\mathrm{down}}^2(1)}{m_{\mathrm{up}}^2(1)} < \frac{2 - \sqrt{3}}{2 - 2\mathsf{c}} = \frac{m_{\mathrm{down}}^2(3)}{m_{\mathrm{up}}^2(3)} \Bigr) \wedge \Bigl( \neg\exists \lambda \in \mathbb{R} : \forall i \in \{0,1,2\} : z_i^{(\mathrm{ch})} = \lambda\, G\bigl(c(i)\bigr) \Bigr) \wedge \Bigl( \bigl(\mathcal{R}_s\bigr)_{s=1}^{6} = \Bigl(\frac{1}{72}, \frac{1}{36}, \frac{2 - \sqrt{2}}{576}, \frac{1}{576}, \frac{2 - 2\mathsf{c}}{3600}, \frac{2 - \sqrt{3}}{3600}\Bigr) \wedge \mathcal{R}_5 < \mathcal{R}_6 < \mathcal{R}_3 < \mathcal{R}_4 < \mathcal{R}_1 < \mathcal{R}_2 \wedge \frac{\mathcal{R}_2}{\mathcal{R}_5} = \frac{50}{1 - \mathsf{c}} = 25 \cdot \frac{4}{2 - 2\mathsf{c}} \Bigr)
Proof:
\[\begin{aligned}
\sqrt{2} + \sqrt{3} - 1 > 2\mathsf{c} \iff 7 + 4\sqrt{6} > 4\sqrt{2} + 4\sqrt{3} + \sqrt{5} \iff 15 + 6\sqrt{6} > 2\sqrt{10} + 2\sqrt{15} \iff 341 + 140\sqrt{6} > 0 &\implies \Delta_1 > \Delta_2 > \Delta_3 > 0 && [\text{T.HD.6.2}, \text{M.FR.1.1}] \\
\frac{\sqrt{2} - 1}{2 - \sqrt{2}} = \frac{\sqrt{2}}{2} \wedge 2 < \frac{2 - \sqrt{3}}{2 - 2\mathsf{c}} \iff 11 + 2\sqrt{5} > 16\mathsf{c} \iff 12\sqrt{5} > 19 \iff 720 > 361 &\implies \frac{2 + \sqrt{2}}{2} < 2 < \frac{2 - \sqrt{3}}{2 - 2\mathsf{c}} && [\text{T.HD.6.2}, \text{M.FR.1.1}] \\
z_i^{(\mathrm{ch})} = 1 + 2\sqrt{2}\cos\varphi_i + 2\cos^2\varphi_i \wedge G\bigl(c(i)\bigr) = A_0 - B_0\cos\varphi_i \wedge \bigl|\{\cos\varphi_i\}\bigr| = 3 &\implies \neg\exists \lambda : \forall i : z_i^{(\mathrm{ch})} = \lambda\, G\bigl(c(i)\bigr) && [\text{D.HD.4.2}, \text{M.FR.1.1}] \\
4 E(s)^2 = (144, 144, 576, 576, 3600, 3600) &\implies \mathcal{R}_5 < \mathcal{R}_6 < \mathcal{R}_3 < \mathcal{R}_4 < \mathcal{R}_1 < \mathcal{R}_2 \wedge \frac{\mathcal{R}_2}{\mathcal{R}_5} = \frac{100}{2 - 2\mathsf{c}} = 25 \cdot \frac{4}{2 - 2\mathsf{c}} && [\text{D.HD.8.1}, \text{T.HD.6.2}] \quad \blacksquare
\end{aligned}\]

T.HD.8.5 [\ln 1280,\ln 960,Q_\beta]
Stmt: \Bigl( \forall t \in \mathbb{Q}_{\ge 0} : \frac{\ln 1280}{\ln 960 + t\ln 2} \notin \mathbb{Q} \wedge \forall t \in \mathbb{R}_{\ge 0} : \frac{\ln 1280}{\ln 960 + t\ln 2} \neq \frac{4}{3} \Bigr) \wedge \Bigl( \forall t \in \mathbb{R}_{\ge 0} : 0 < \frac{\ln 1280}{\ln 960 + t\ln 2} \le \frac{\ln 1280}{\ln 960} \in \Bigl(\frac{26}{25}, \frac{21}{20}\Bigr) \wedge \Bigl( \frac{\ln 1280}{\ln 960 + t\ln 2} = 1 \iff t = 2 - \log_2 3 \notin \mathbb{Q} \Bigr) \Bigr) \wedge \Bigl( \frac{\ln(4/3)}{\ln 960} \in \Bigl(\frac{1}{24}, \frac{1}{23}\Bigr) \wedge -\frac{\ln 3}{\ln 1280} \in \Bigl(-\frac{2}{13}, -\frac{3}{20}\Bigr) \wedge -\frac{\ln 3}{\ln 960} \in \Bigl(-\frac{4}{25}, -\frac{3}{19}\Bigr) \Bigr) \wedge \Bigl( \frac{m_i^{(\ell)}}{\mu_{\mathrm{hid}}(s)} = \frac{\sigma_\ell z_i^{(\ell)}}{2 E(s)} \wedge \frac{m_j^{(\nu)}}{m_i^{(\ell)}} = \frac{\sigma_\nu z_j^{(\nu)}}{\sigma_\ell z_i^{(\ell)}} \wedge \frac{\mu_{\mathrm{pole}}(s)}{m_i^{(\ell)}} = \frac{2 E(s)\sqrt{\rho_{\mathrm{B}} \mathcal{R}_s}}{\sigma_\ell z_i^{(\ell)}} \Bigr)
Proof:
\[\begin{aligned}
1280 = 2^8 \cdot 5 \wedge 960 = 2^6 \cdot 3 \cdot 5 \wedge q(8\ln 2 + \ln 5) = p\bigl((6 + t)\ln 2 + \ln 3 + \ln 5\bigr) &\implies p = 0 \implies q = 0 \implies \frac{\ln 1280}{\ln 960 + t\ln 2} \notin \mathbb{Q} && [\text{M.HD.8.1}, \text{M.QB.2.2}] \\
3\ln 1280 = 4(\ln 960 + t\ln 2) \iff t = -\frac{\ln 405}{\ln 16} < 0 &\implies \forall t \ge 0 : \frac{\ln 1280}{\ln 960 + t\ln 2} \neq \frac{4}{3} && [\text{M.FR.1.1}, \text{M.QB.2.2}] \\
2^{44} > 3^{26}\cdot 5 \wedge 2^{34} < 3^{21}\cdot 5 \wedge 2^{42} > 3^{25}\cdot 5 \wedge 2^{40} < 3^{24}\cdot 5 &\implies \frac{\ln 1280}{\ln 960} \in \Bigl(\frac{26}{25}, \frac{21}{20}\Bigr) \wedge \frac{\ln(4/3)}{\ln 960} \in \Bigl(\frac{1}{24}, \frac{1}{23}\Bigr) && [\text{T.BT.1.1}, \text{M.QB.2.2}] \\
3^{13} < 2^{16}\cdot 5^2 \wedge 3^{20} > 2^{24}\cdot 5^3 \wedge 3^{21} < 2^{24}\cdot 5^4 \wedge 3^{16} > 2^{18}\cdot 5^3 &\implies -\frac{\ln 3}{\ln 1280} \in \Bigl(-\frac{2}{13}, -\frac{3}{20}\Bigr) \wedge -\frac{\ln 3}{\ln 960} \in \Bigl(-\frac{4}{25}, -\frac{3}{19}\Bigr) && [\text{T.BT.1.1}, \text{M.QB.2.2}] \\
\frac{\mu_\ell z_i^{(\ell)}}{2 E(s)\ln 2 / \mathfrak{h}} = \frac{\sigma_\ell z_i^{(\ell)}}{2 E(s)} \wedge \frac{\mu_{\mathrm{pole}}(s)}{\mu_{\mathrm{hid}}(s)} = \sqrt{\rho_{\mathrm{B}}\mathcal{R}_s} &\implies \frac{\mu_{\mathrm{pole}}(s)}{m_i^{(\ell)}} = \frac{2 E(s)\sqrt{\rho_{\mathrm{B}}\mathcal{R}_s}}{\sigma_\ell z_i^{(\ell)}} && [\text{D.HD.8.1}, \text{T.HD.7.3}] \quad \blacksquare
\end{aligned}\]

D.HD.9.1 [G_E,e_{\mathrm{run}},D_p,w_{\mathrm{mat}},P_{\mathrm{mat}},H_Q,\Delta_g^{\mathrm{crit}},\mathcal{R}_{\mathrm{mat}},\varepsilon_\ast,P_{\mathsf{g}}]
Type: G_E, e_{\mathrm{run}}, \varepsilon_{\mathrm{eff}}, \Delta_g^{\mathrm{crit}}, \mathcal{R}_{\mathrm{mat}}, \varepsilon_\ast \in \mathbb{R} \wedge D_p, w_{\mathrm{mat}} : (0, 1] \to \mathbb{R}_{>0} \wedge P_{\mathrm{mat}} : \{2,4,6\} \to [0, 1] \wedge H_Q : \{-3,\dots,3\} \to \mathbb{R}_{\ge 0} \wedge P_{\mathsf{g}} : [1, \infty) \to \mathbb{R}_{\ge 0}
Sema:
G_E := (\Delta x_{\mathrm{B}})^2 \kappa^2 \rho_{\mathrm{B}} = 2\pi E_{\mathrm{int}}^2 \ln 2 \wedge \varepsilon_{\mathrm{eff}}(r, E, \mathcal{N}) := \mathcal{N}\, f_{\mathrm{EM}}\Bigl(\frac{r}{\Delta x_{\mathrm{B}}}\Bigr)\, \mathsf{g}(G_E)\,\varepsilon_{\mathrm{EM}} \wedge e_{\mathrm{run}} := e_0\sqrt{\mathcal{N}\, f_{\mathrm{EM}}\Bigl(\frac{r}{\Delta x_{\mathrm{B}}}\Bigr)\, \mathsf{g}(G_E)} \wedge D_p := 3 - 3p + p^2 = 1 + u + u^2 \wedge w_{\mathrm{mat}} := \frac{1}{D_p} \wedge P_{\mathrm{mat}}(2j) := \frac{\binom{3}{j} p^{j-1}(1-p)^{3-j}}{D_p} \wedge P_{\mathrm{fib}}(q_1, q_2, q_3 | Q) := \frac{\prod_{i=1}^{3} m_{q_i}}{W_3(Q)} \wedge H_Q(Q) := -\sum_{\sum q_i = Q} P_{\mathrm{fib}}\ln P_{\mathrm{fib}} \wedge \Delta_g^{\mathrm{crit}} := s(2 M_0 + s) \wedge \mathcal{R}_{\mathrm{mat}} := \frac{\rho_{\mathrm{B}} D_S D_p^2}{4 E^2} \wedge \varepsilon_\ast(w) := \frac{2 - \log_2 3}{3 w} \wedge P_{\mathsf{g}}(x) := \Bigl(1 - \frac{1}{x}\Bigr)\mathsf{g}(\beta x^2)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.4}, \text{D.QB.1.6}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.2.1}, \text{D.HD.4.1}, \text{D.HD.5.1}, \text{D.HD.6.1}, \text{D.HD.7.1}

T.HD.9.1 [e_{\mathrm{run}},E_{\mathrm{EM}}^{\mathrm{path}},\varepsilon^{\mathrm{crit}}]
Stmt: \Bigl( c_{\mathrm{ext}} := \frac{1}{2} \wedge \int_{\Delta x_{\mathrm{B}}}^{\infty} \tfrac{1}{2}\Bigl(\frac{e q}{4\pi r^2}\Bigr)^2 4\pi r^2\, dr = \tfrac{1}{2}(eq)\frac{eq}{4\pi \Delta x_{\mathrm{B}}} = \frac{1}{2}\varepsilon_{\mathrm{EM}} q^2 \mu_{\mathrm{hid}} \Bigr) \wedge \Bigl( e_{\mathrm{run}}(\Delta x_{\mathrm{B}}, E, \mathcal{N}) = 0 \wedge \frac{\partial}{\partial E_{\mathrm{int}}} f_{\mathrm{EM}}\Bigl(\frac{r E_{\mathrm{int}}\ln 2}{\mathfrak{h}}\Bigr) > 0 \Bigr) \wedge \Bigl( E_{\mathrm{EM}}^{\mathrm{path}}(Q) := \frac{1}{2}\mathcal{N} w \mathsf{g}(G_E)\,\varepsilon_{\mathrm{EM}} Q^2 \frac{E_{\mathrm{int}}^{\mathrm{cryst}}\ln 2}{\mathfrak{h}} \wedge E_{\mathrm{int}}^{\mathrm{cryst}} = 6 \implies \Delta m_w\,\mathfrak{h} := (6 w\ln 2 + \ln 20) - (6 w\ln 2 + \ln 15 + 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2) = \ln\frac{4}{3} - 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 \Bigr) \wedge \Bigl( \varepsilon^{\mathrm{crit}}(\mathcal{N}, w, \mathsf{g}) := \frac{2 - \log_2 3}{3\mathcal{N} w\mathsf{g}} \implies \bigl( \mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}} \le \frac{1}{8} \implies \Delta m_w > 0 \bigr) \wedge \bigl( \Delta m_w > 0 \implies 1 < \frac{m_{\mathrm{pole}}}{\mu_{\mathrm{p}}} < \frac{\ln 20}{\ln 15} \in \Bigl(\frac{11}{10}, \frac{10}{9}\Bigr) \bigr) \wedge \forall w \in (0, 1], \forall \varepsilon_{\mathrm{EM}} \ge 0 : \frac{6 w\ln 2 + \ln 20}{6 w\ln 2 + \ln 15 + 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2} \neq \frac{4}{3} \Bigr)
Proof:
\[\begin{aligned}
\int_{\Delta x_{\mathrm{B}}}^{\infty} \frac{e^2 q^2}{8\pi r^2}\, dr = \frac{e^2 q^2}{8\pi \Delta x_{\mathrm{B}}} &= \frac{1}{2}\varepsilon_{\mathrm{EM}} q^2 \mu_{\mathrm{hid}} \wedge f_{\mathrm{EM}}(1) = 0 \wedge \frac{\partial}{\partial E_{\mathrm{int}}}\Bigl(1 - \frac{\mathfrak{h}}{r E_{\mathrm{int}}\ln 2}\Bigr) = \frac{\mathfrak{h}}{r E_{\mathrm{int}}^2\ln 2} > 0 && [\text{D.HD.5.1}, \text{D.HD.9.1}, \text{M.QB.2.2}] \\
(6 w\ln 2 + \ln 20) - (6 w\ln 2 + \ln 15 + 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2) &= \ln\frac{4}{3} - 3\mathcal{N} w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 \wedge 2^{13} > 3^8 \implies \frac{2 - \log_2 3}{3} > \frac{1}{8} && [\text{T.HD.6.3}, \text{M.FR.1.1}] \\
20^{10} > 15^{11} \wedge 20^9 < 15^{10} &\implies \frac{\ln 20}{\ln 15} \in \Bigl(\frac{11}{10}, \frac{10}{9}\Bigr) \wedge \bigl( \Delta m_w > 0 \implies 1 < \frac{m_{\mathrm{pole}}}{\mu_{\mathrm{p}}} < \frac{\ln 20}{\ln 15} \bigr) && [\text{T.BT.1.1}, \text{M.QB.2.2}] \\
\frac{m_{\mathrm{pole}}}{\mu_{\mathrm{p}}} = \frac{4}{3} \iff \varepsilon_{\mathrm{EM}} = \frac{(6 - 6w)\ln 2 - \ln 405}{12\mathcal{N} w\mathsf{g}\ln 2} &\wedge 6(1 - w)\ln 2 < 6\ln 2 = \ln 64 < \ln 405 \implies \varepsilon_{\mathrm{EM}} < 0 && [\text{T.BT.1.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.9.2 [D_p,w_{\mathrm{mat}},P_{\mathrm{mat}}]
Stmt: \Bigl( \forall p \in (0, 1] : \sum_{j=1}^{3} P_{\mathrm{mat}}(2j) = 1 \wedge \langle E \rangle_{\mathrm{mat}} = \frac{6}{D_p} = 6 w_{\mathrm{mat}} \in (2, 6] \wedge \frac{1}{3} < w_{\mathrm{mat}} \le 1 \wedge w_{\mathrm{mat}}(1) = 1 \Bigr) \wedge \Bigl( \operatorname{Var}_{\mathrm{mat}}(E) = \frac{12 p(1 - p)(3 - 2p)}{D_p^2} \wedge \frac{\operatorname{Var}_{\mathrm{mat}}(E)}{\langle E \rangle_{\mathrm{mat}}^2} = \frac{p(1 - p)(3 - 2p)}{3} \le \frac{10 + 7\sqrt{7}}{162} < \frac{1}{5} \Bigr) \wedge \Bigl( \langle E \rangle_{\mathrm{mat}} \langle E^{-1} \rangle_{\mathrm{mat}} = \frac{18 - 27p + 11p^2}{2 D_p^2} \in \Bigl[1, \frac{6}{5}\Bigr) \wedge \Bigl(\langle E \rangle_{\mathrm{mat}}\langle E^{-1} \rangle_{\mathrm{mat}} = 1 \iff p = 1\Bigr) \Bigr)
Proof:
\[\begin{aligned}
1 - (1 - p)^3 = p(3 - 3p + p^2) = p D_p &\implies \sum_{j=1}^{3} P_{\mathrm{mat}}(2j) = \frac{3(1-p)^2 + 3p(1-p) + p^2}{D_p} = 1 && [\text{D.HD.9.1}, \text{M.FR.1.1}] \\
\langle E \rangle_{\mathrm{mat}} = \frac{6(1-p)^2 + 12p(1-p) + 6p^2}{D_p} = \frac{6}{D_p} &\wedge D_p' = 2p - 3 < 0 \implies D_p \in [1, 3) \implies w_{\mathrm{mat}} \in \Bigl(\frac{1}{3}, 1\Bigr] && [\text{D.HD.9.1}, \text{M.QB.2.2}] \\
\langle E^2 \rangle_{\mathrm{mat}} = \frac{12(1 + 2p)}{D_p} &\implies \operatorname{Var}_{\mathrm{mat}}(E) = \frac{12(1 + 2p)D_p - 36}{D_p^2} = \frac{12p(1 - p)(3 - 2p)}{D_p^2} && [\text{D.HD.9.1}, \text{M.FR.1.1}] \\
\frac{d}{dp}\bigl(p(1-p)(3-2p)\bigr) = 6p^2 - 10p + 3 = 0 \iff p = p_\star \wedge p_\star = \frac{5 - \sqrt{7}}{6} &\implies \frac{\operatorname{Var}_{\mathrm{mat}}(E)}{\langle E \rangle_{\mathrm{mat}}^2} \le \frac{10 + 7\sqrt{7}}{162} < \frac{1}{5}\ (175 < 256) && [\text{M.QB.2.2}, \text{M.FR.1.1}] \\
\langle E^{-1} \rangle_{\mathrm{mat}} = \frac{18(1-p)^2 + 9p(1-p) + 2p^2}{12 D_p} = \frac{18 - 27p + 11p^2}{12 D_p} &\implies \langle E \rangle_{\mathrm{mat}}\langle E^{-1} \rangle_{\mathrm{mat}} = \frac{18 - 27p + 11p^2}{2 D_p^2} \in \Bigl[1, \frac{6}{5}\Bigr) && [\text{M.BO.4.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.9.3 [H_Q,P_{\mathrm{fib}},G(c(i))]
Stmt: \Bigl( \forall Q \in \{-3,\dots,3\} : \ln W_3(Q) = H_Q(Q) + \sum_{\sum q_i = Q} P_{\mathrm{fib}}\ln\prod_{i=1}^{3} m_{q_i} \Bigr) \wedge \Bigl( H_Q(0) = \ln 5 + \frac{1}{5}\ln 2 \wedge H_Q(\pm 1) = \ln 3 + \ln 5 - \frac{8}{5}\ln 2 \wedge \ln\frac{4}{3} = \Bigl(\frac{9}{5}\ln 2 - \ln 3\Bigr) + \frac{1}{5}\ln 2 \wedge \frac{9}{5}\ln 2 - \ln 3 > 0 \wedge \max P_{\mathrm{fib}}(\cdot | 0) = \frac{2}{5} < \frac{1}{2} \wedge \max P_{\mathrm{fib}}(\cdot | \pm 1) = \frac{4}{15} < \frac{1}{3} \Bigr) \wedge \Bigl( \delta_\nu = \frac{1}{8} \wedge g, g' > 0 \wedge G_i^{(\nu)} := A_0 - B_0\cos\Bigl(\frac{1}{8} - \frac{2\pi i}{3}\Bigr) \implies G_2^{(\nu)} > G_1^{(\nu)} > A_0 > G_0^{(\nu)} > 0 \Bigr)
Proof:
\[\begin{aligned}
-\sum P_{\mathrm{fib}}\ln\frac{\prod m_{q_i}}{W_3(Q)} + \sum P_{\mathrm{fib}}\ln\prod m_{q_i} &= \ln W_3(Q) && [\text{D.HD.9.1}, \text{M.FR.1.1}] \\
P_{\mathrm{fib}}(\cdot | 0) = \Bigl(\frac{2}{5}, \frac{1}{10}\ (\times 6)\Bigr) \wedge P_{\mathrm{fib}}(\cdot | \pm 1) = \Bigl(\frac{4}{15}\ (\times 3), \frac{1}{15}\ (\times 3)\Bigr) &\implies H_Q(0) = \ln 5 + \frac{1}{5}\ln 2 \wedge H_Q(\pm 1) = \ln 3 + \ln 5 - \frac{8}{5}\ln 2 && [\text{D.HD.9.1}, \text{T.FR.7.2}] \\
2^9 = 512 > 243 = 3^5 &\implies H_Q(0) - H_Q(+1) = \frac{9}{5}\ln 2 - \ln 3 > 0 \wedge \ln\frac{4}{3} = \Bigl(\frac{9}{5}\ln 2 - \ln 3\Bigr) + \frac{1}{5}\ln 2 && [\text{T.BT.1.1}, \text{M.QB.2.2}] \\
\cos\frac{1}{4} > 1 - \frac{1}{32} = \frac{31}{32} > \frac{1}{2} \implies \cos\frac{1}{8} > \sqrt{3}\sin\frac{1}{8} > 0 &\implies G_2^{(\nu)} > G_1^{(\nu)} > A_0 > G_0^{(\nu)} \ge A_0 - B_0 > 0 && [\text{T.HD.4.2}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.9.4 [\Delta_g^{\mathrm{crit}},\mathcal{R}_{\mathrm{mat}},G^{\mathrm{eff}}]
Stmt: \Bigl( M_0 > 0 \wedge s := \mu_\ell + m_{\bar\nu} > 0 \wedge Q_\beta^{\mathrm{pole}} := \sqrt{M_0^2 + \Delta_g} - M_0 - s \implies \bigl( Q_\beta^{\mathrm{pole}} \gtreqless 0 \iff \Delta_g \gtreqless \Delta_g^{\mathrm{crit}} = s(2 M_0 + s) \bigr) \wedge \Delta_g^{\mathrm{crit}}(\mu_\ell + m_{\bar\nu}) - \Delta_g^{\mathrm{crit}}(\mu_\ell) = 2 M_0 m_{\bar\nu} + 2 \mu_\ell m_{\bar\nu} + m_{\bar\nu}^2 > 0 \Bigr) \wedge \Bigl( \mathcal{R} := \frac{\rho_{\mathrm{B}} D_S}{4 E^2} = \frac{\pi\ln 2}{2}\frac{\rho_{\mathrm{B}} D_S}{G_E} = \frac{\hat{\mu}'^2 D_S r^2}{4}\bigl(1 - f_{\mathrm{EM}}(k)\bigr)^2 = \frac{\hat{\mu}'^2 D_S r^2}{4}\Bigl(1 - \frac{e_{\mathrm{run}}^2}{e_0^2 \mathcal{N}\mathsf{g}(G_E)}\Bigr)^2 \Bigr) \wedge \Bigl( 1 \le \frac{\mathcal{R}_{\mathrm{mat}}}{\mathcal{R}} = D_p^2 < 9 \wedge G^{\mathrm{eff}} := \frac{G_E}{D_p^2} \wedge \bigl( E = 6 \implies G^{\mathrm{eff}} \in (8\pi\ln 2, 72\pi\ln 2] \bigr) \Bigr)
Proof:
\[\begin{aligned}
m(\Sigma_{\bar{\nu}}) = m(\Sigma_{\nu}) &\implies s := \mu_\ell + m_{\bar{\nu}} = \mu_\ell + m_{\nu} && [\text{T.FR.7.3}] \\
\sqrt{M_0^2 + \Delta_g} \gtreqless M_0 + s &\iff M_0^2 + \Delta_g \gtreqless M_0^2 + 2 M_0 s + s^2 \iff \Delta_g \gtreqless s(2 M_0 + s) && [\text{D.HD.9.1}, \text{M.FR.1.1}] \\
G_E = 2\pi E^2\ln 2 \wedge 1 - f_{\mathrm{EM}}(k) = \frac{\mathfrak{h}}{r E\ln 2} = 1 - \frac{e_{\mathrm{run}}^2}{e_0^2 \mathcal{N}\mathsf{g}(G_E)} &\implies \mathcal{R} = \frac{\pi\ln 2}{2}\frac{\rho_{\mathrm{B}} D_S}{G_E} = \frac{\hat{\mu}'^2 D_S r^2}{4}\Bigl(1 - \frac{e_{\mathrm{run}}^2}{e_0^2 \mathcal{N}\mathsf{g}(G_E)}\Bigr)^2 && [\text{D.HD.7.1}, \text{D.HD.9.1}, \text{M.FR.1.1}] \\
D_p \in [1, 3) &\implies D_p^2 \in [1, 9) \wedge \bigl( G_E = 72\pi\ln 2 \implies G^{\mathrm{eff}} \in (8\pi\ln 2, 72\pi\ln 2] \bigr) && [\text{T.HD.2.2}, \text{T.HD.9.2}] \quad \blacksquare
\end{aligned}\]

T.HD.9.5 [\varepsilon_\ast,P_{\mathsf{g}}]
Stmt: \Bigl( \mathcal{N}\mathsf{g}\varepsilon_{\mathrm{EM}} \le \frac{1}{8} \implies \Delta m_{w_{\mathrm{mat}}} > 0 \Bigr) \wedge \Bigl( \mathcal{N}\mathsf{g}\varepsilon_{\mathrm{EM}} \ge \frac{5}{12} \implies \Delta m_{w_{\mathrm{mat}}} < 0 \Bigr) \wedge \Bigl( \Delta m_{w_{\mathrm{mat}}} > 0 \implies 1 < \frac{m_{\mathrm{pole}}}{\mu_{\mathrm{p}}} < \frac{\ln 80}{\ln 60} \in \Bigl(\frac{16}{15}, \frac{15}{14}\Bigr) \wedge \frac{Q_\beta}{m_{\mathrm{pole}}} < -\frac{\ln 3}{\ln 80} \in \Bigl(-\frac{1}{3}, -\frac{1}{4}\Bigr) \Bigr) \wedge \Bigl( \frac{1}{8} < \varepsilon_\ast(w_{\mathrm{mat}}) < \frac{5}{12} \wedge Q_\beta^{\mathrm{inv}}(E) = -Q_\beta^{\mathrm{fwd}}(E) \Bigr) \wedge \Bigl( \mathsf{g}(G) = \frac{1}{1 + G} \wedge h(x) := 2\beta x^3 - 3\beta x^2 - 1 \implies \exists! x_\ast(\beta) > 1 : h(x_\ast) = 0 \wedge P_{\max}(\beta) := P_{\mathsf{g}}(x_\ast) = 1 - \frac{3}{2 x_\ast} \wedge \Bigl( \beta \gtreqless \frac{1}{4} \iff x_\ast \lesseqgtr 2 \iff P_{\max}(\beta) \lesseqgtr \frac{1}{4} \Bigr) \wedge \bigl( P_{\mathsf{g}}(x) = c_0 \iff c_0 \beta x^3 + (c_0 - 1) x + 1 = 0 \bigr) \Bigr)
Proof:
\[\begin{aligned}
w_{\mathrm{mat}} \in \Bigl(\frac{1}{3}, 1\Bigr] \wedge 2^{13} > 3^8 \wedge 3^{12} > 2^{19} &\implies \frac{1}{8} < \frac{2 - \log_2 3}{3} \le \varepsilon_\ast(w_{\mathrm{mat}}) < 2 - \log_2 3 < \frac{5}{12} && [\text{T.HD.9.2}, \text{T.BT.1.1}, \text{M.QB.2.2}] \\
2^{28} > 3^{16}\cdot 5 \wedge 2^{26} < 3^{15}\cdot 5 \wedge 3^4 = 81 > 80 > 27 = 3^3 &\implies \frac{\ln 80}{\ln 60} \in \Bigl(\frac{16}{15}, \frac{15}{14}\Bigr) \wedge -\frac{\ln 3}{\ln 80} \in \Bigl(-\frac{1}{3}, -\frac{1}{4}\Bigr) && [\text{T.BT.1.1}, \text{M.QB.2.2}] \\
P_{\mathsf{g}}'(x) = \frac{-h(x)}{x^2(1 + \beta x^2)^2} \wedge h'(x) = 6\beta x(x - 1) \ge 0 \wedge h(1) = -\beta - 1 < 0 &\implies \exists! x_\ast > 1 : h(x_\ast) = 0 && [\text{D.HD.9.1}, \text{M.QB.2.2}] \\
2\beta x_\ast^3 - 3\beta x_\ast^2 = 1 \implies 1 + \beta x_\ast^2 = \frac{2(x_\ast - 1)}{2 x_\ast - 3} &\implies P_{\mathsf{g}}(x_\ast) = \frac{x_\ast - 1}{x_\ast(1 + \beta x_\ast^2)} = 1 - \frac{3}{2 x_\ast} && [\text{D.HD.9.1}, \text{M.FR.1.1}] \\
h(2) = 4\beta - 1 \wedge \forall x, y \in [1, \infty) : x < y \implies h(x) < h(y) &\implies \Bigl( \beta \gtreqless \frac{1}{4} \iff x_\ast \lesseqgtr 2 \iff P_{\max}(\beta) \lesseqgtr \frac{1}{4} \Bigr) && [\text{M.FR.1.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.9.6 [\widehat{V},P_L,P_R,\hat{\omega},\hat{\kappa},F_{LR},\widehat{Q}]
Stmt: \Bigl( \hat{\omega} P_L \hat{\omega} = P_R \wedge P_L P_R = 0 \wedge P_L + P_R = I_2 \implies \hat{\omega}\bigl( \operatorname{ran}(P_L^{\mathrm{ext}}) \bigr) = \operatorname{ran}(P_R^{\mathrm{ext}}) \Bigr) \wedge \Bigl( q_{\mathrm{core}}(c) = 0 \wedge F_{LR} = F_{RL} = q I_2 \implies F_{LR} = F_{RL} = 0 \wedge \ker\widehat{Q} = \mathcal{H}_\omega(c) \Bigr) \wedge \Bigl( P_L^{\mathrm{ext}} \mathbf{F}_{\mathrm{ext}}^{(0)} P_R^{\mathrm{ext}} = 0 \wedge \widehat{V} = E_+ \otimes P_L \implies \widehat{V}(I_2 \otimes P_R) = 0 \wedge (I_2 \otimes P_L)\widehat{V} = \widehat{V} \Bigr) \wedge \Bigl( (I_2 \otimes \hat{\omega})\widehat{V}(I_2 \otimes \hat{\omega}) = E_+ \otimes P_R \wedge \operatorname{ran}(P_R^{\mathrm{ext}}) \cap \ker\widehat{Q} = \hat{\omega}\bigl( \operatorname{ran}(P_L^{\mathrm{ext}}) \cap \ker\widehat{Q} \bigr) \Bigr) \wedge \Bigl( \omega = \bigl( (p,q) \mapsto (q,p) \wedge q_{\mathrm{EM}} \mapsto -q_{\mathrm{EM}} \wedge W^+ \leftrightarrow W^- \bigr) \implies \omega\bigl( (J^+J^-)^m \bigr) = (J^-J^+)^m \notin \mathcal{A}_{2m} \Bigr) \wedge \Bigl( \Theta_{\mathfrak{L}}\bigl( (J^+J^-)^m \bigr) = (J^+J^-)^m \wedge \Sigma_{\bar{A}} = \omega(\Sigma_A) \wedge m(\Sigma_{\bar{A}}) = m(\Sigma_A) \Bigr)
Proof:
\[\begin{aligned}
\hat{\omega} P_L \hat{\omega} = \tfrac{1}{2}(I_2 - \hat{\chi}) = P_R \wedge P_L P_R = 0 &\implies \hat{\omega}\bigl( \operatorname{ran}(P_L^{\mathrm{ext}}) \bigr) = \operatorname{ran}(P_R^{\mathrm{ext}}) && [\text{T.FR.6.1}] \\
q_{\mathrm{core}}(c) = 0 \wedge F_{LR} = F_{RL} = q I_2 &\implies F_{LR} = F_{RL} = 0 \wedge \ker\widehat{Q} = \mathcal{H}_\omega(c) && [\text{T.FR.6.2}, \text{D.FR.6.1}] \\
\widehat{V} = E_+ \otimes P_L \wedge P_L P_R = 0 &\implies \widehat{V}(I_2 \otimes P_R) = E_+ \otimes P_L P_R = 0 \wedge (I_2 \otimes P_L)\widehat{V} = E_+ \otimes P_L^2 = \widehat{V} && [\text{D.HD.7.1}, \text{T.FR.6.1}] \\
(I_2 \otimes \hat{\omega})(E_+ \otimes P_L)(I_2 \otimes \hat{\omega}) = E_+ \otimes P_R &\implies \widehat{V}(I_2 \otimes P_R) = 0 \wedge (I_2 \otimes \hat{\omega})\widehat{V}(I_2 \otimes \hat{\omega}) = E_+ \otimes P_R && [\text{D.HD.7.1}, \text{T.HD.7.1}] \\
\omega : (p,q) \mapsto (q,p) \wedge \omega : q_{\mathrm{EM}} \mapsto -q_{\mathrm{EM}} &\implies \omega\bigl( (s_1,\dots,s_{2m}) \bigr) = (s_{2m},\dots,s_1) \wedge q_{\mathrm{EM}}(\omega C) = -q_{\mathrm{EM}}(C) && [\text{D.QB.1.8}] \\
\omega\bigl( (J^+J^-)^m \bigr) = (J^-J^+)^m \wedge (J^-J^+)^m \notin \mathcal{A}_{2m} &\implies \omega\bigl( (J^+J^-)^m \bigr) \notin \mathcal{A}_{2m} && [\text{T.FR.6.9}] \\
\Theta_{\mathfrak{L}}\bigl( (J^+J^-)^m \bigr) = (J^+J^-)^m \wedge \Sigma_{\bar{A}} = \omega(\Sigma_A) &\implies m(\Sigma_{\bar{A}}) = m(\Sigma_A) \wedge \Theta_{\mathfrak{L}} \neq \omega && [\text{T.FR.6.4}, \text{T.FR.7.3}] \quad \blacksquare
\end{aligned}

T.HD.9.7 [\delta_\nu,\delta_\ell,\delta_q,z_i^{(\nu)},\mathfrak{I}_{\mathbf{F}}]
Stmt: \Bigl( \mathfrak{I}_{\mathbf{F}} = \{ J^+, J^-, G, W, H, D^+, \mathrm{EM}, \mathrm{S}, D^- \} \wedge \forall a \in \mathfrak{I}_{\mathbf{F}} : a \notin \{ q, \nu, \ell \} \Bigr) \wedge \Bigl( \delta_\nu = \frac{2}{\dim\mathcal{K}_1} = \frac{1}{8} \wedge \delta_\ell = \frac{2}{9} \wedge \delta_q = \frac{2}{27} \Bigr) \wedge \Bigl( 16\delta_\nu = 9\delta_\ell = 27\delta_q = 2 \wedge \delta_q < \delta_\nu < \delta_\ell < \frac{\pi}{12} \Bigr) \wedge \Bigl( \forall \mathrm{ch} \in \{q,\nu,\ell\}, \forall i \in \{0,1,2\} : 4\bigl(z_i^{(\mathrm{ch})}\bigr)^3 - 24\bigl(z_i^{(\mathrm{ch})}\bigr)^2 + \bigl(21 - 12\gamma_{\mathrm{ch}}\bigr)z_i^{(\mathrm{ch})} - (\gamma_{\mathrm{ch}} - 1)^2 = 0 \wedge \sum_{i=0}^{2} z_i^{(\mathrm{ch})} = 6 \Bigr) \wedge \Bigl( \gamma_\ell < \gamma_\nu < \gamma_q < \sqrt{2} \Bigr) \wedge \Bigl( \bigl\{ \mathcal{K}^{(a)} : a \in \mathfrak{I}_{\mathbf{F}} \bigr\} \cap \bigl\{ \mathcal{K}^{(\nu)}, \mathcal{K}^{(\bar\nu)} \bigr\} = \varnothing \wedge \dim\mathcal{K}_1 = \dim\mathcal{K}_{\mathrm{core}} = 16 \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{I}_{\mathbf{F}} = \{ J^+, J^-, G, W, H, D^+, \mathrm{EM}, \mathrm{S}, D^- \} &\implies \forall a \in \mathfrak{I}_{\mathbf{F}} : a \notin \{ q, \nu, \ell \} \wedge \mathcal{K}_A = \bigoplus_{a \in \mathfrak{I}_{\mathbf{F}}} \mathcal{K}^{(a)} && [\text{D.QB.1.5}] \\
\dim\mathcal{K}_1 = 16 \wedge \delta_\nu := \frac{2}{\dim\mathcal{K}_1} &\implies \delta_\nu = \frac{2}{16} = \frac{1}{8} && [\text{T.FR.5.3}, \text{T.QB.1.5}] \\
\dim\mathcal{K}_{\mathrm{core}} = \dim\mathcal{K}_1 = 16 &\implies \delta_\nu = \frac{2}{\dim\mathcal{K}_{\mathrm{core}}} && [\text{T.BO.6.1}] \\
16\cdot\frac{1}{8} = 9\cdot\frac{2}{9} = 27\cdot\frac{2}{27} = 2 \wedge \frac{2}{27} < \frac{1}{8} < \frac{2}{9} < \frac{\pi}{12} &\implies 16\delta_\nu = 9\delta_\ell = 27\delta_q = 2 \wedge \delta_q < \delta_\nu < \delta_\ell < \frac{\pi}{12} && [\text{T.FR.5.3}, \text{M.FR.1.1}] \\
4z^3 - 24z^2 + \bigl(21 - 12\gamma\bigr)z - (\gamma - 1)^2 = 0 \implies \sum_{i=0}^{2} z_i = \frac{24}{4} = 6 &\implies \forall \mathrm{ch} \in \{q,\nu,\ell\} : \sum_{i=0}^{2} z_i^{(\mathrm{ch})} = 6 && [\text{T.HD.8.3}, \text{M.FR.1.1}] \\
\mathcal{K}^{(\nu)} \subseteq \mathcal{K}_A \implies \exists a \in \mathfrak{I}_{\mathbf{F}} : \mathcal{K}^{(\nu)} = \mathcal{K}^{(a)} &\implies \bigl\{ \mathcal{K}^{(a)} \bigr\} \cap \bigl\{ \mathcal{K}^{(\nu)}, \mathcal{K}^{(\bar\nu)} \bigr\} = \varnothing && [\text{D.QB.1.5}] \quad \blacksquare
\end{aligned}

T.HD.9.8 [\delta_\nu,\delta_\ell,\delta_q,z_i^{(\mathrm{ch})},\mathcal{C}(\Sigma;C),\mathcal{Q}_{\mathrm{c}}(\Sigma)]
Stmt: \Bigl( \bigl( \mathrm{EM} \in \mathcal{A}(n) \iff n \ge 2 \bigr) \wedge \bigl( \mathrm{S} \in \mathcal{A}(n) \iff n \ge 3 \bigr) \wedge \bigl( D^- \in \mathcal{A}(n) \iff n \ge 4 \bigr) \Bigr) \wedge \Bigl( \delta_\nu = \frac{2}{\dim\mathcal{K}_n} \iff n = 1 \Bigr) \wedge \Bigl( \forall \mathrm{ch} \in \{q,\nu,\ell\} : \bigl| \{ z_i^{(\mathrm{ch})} : i \in \{0,1,2\} \} \bigr| = 3 \wedge \sum_{i=0}^{2} z_i^{(\mathrm{ch})} = 6 \Bigr) \wedge \Bigl( \dim\mathcal{H}_{\mathfrak{s}}^{(3)} = 3 \wedge \dim\mathcal{K}^{(\mathrm{EM})} = 1 \wedge \dim\mathcal{K}^{(J^+)} = \dim\mathcal{K}^{(J^-)} = 3 \Bigr) \wedge \Bigl( \bigl| \mathcal{Q}_{\mathrm{c}}(\Sigma) \bigr| = 1 \implies \mathcal{C}(\Sigma; C) = 0 \wedge F_{\mathrm{S}}^\Sigma(C) = 0 \Bigr) \wedge \Bigl( \mathcal{Q}_{\mathrm{c}}(\Sigma) = \emptyset \implies \mathcal{C}(\Sigma; C) = 1 \Bigr) \wedge \Bigl( 3 + 3 = 6 = \bigl| \{ \mathrm{ch} \in \{q,\nu,\ell\} \} \bigr| \cdot \bigl| \{0,1,2\} \bigr| - 3 \Bigr)
Proof:
\[\begin{aligned}
\mathcal{A}(1) = \mathcal{A}(0) \cup \{G,W,H,D^+\} \wedge \mathrm{EM} \notin \mathcal{A}(1) \wedge \mathcal{A}(2) = \mathcal{A}(1) \cup \{\mathrm{EM}\} &\implies \mathrm{EM} \in \mathcal{A}(n) \iff n \ge 2 && [\text{T.QB.1.5}] \\
\mathrm{S} \in \mathcal{A}(3) \setminus \mathcal{A}(2) \wedge \mathcal{A}(3) = \mathcal{A}(2) \cup \{\mathrm{S}\} &\implies \mathrm{S} \in \mathcal{A}(n) \iff n \ge 3 && [\text{T.QB.1.5}] \\
\forall n \ge 4 : \mathcal{A}(n) = \mathcal{A}(3) \cup \{D^-\} \wedge D^- \notin \mathcal{A}(3) &\implies D^- \in \mathcal{A}(n) \iff n \ge 4 && [\text{T.QB.1.5}] \\
\bigl( \dim\mathcal{K}_n \bigr)_{n=0}^{3} = (6,16,17,25) \wedge \delta_\nu = \frac{2}{16} &\implies \delta_\nu = \frac{2}{\dim\mathcal{K}_1} \wedge \forall n \neq 1 : \frac{2}{\dim\mathcal{K}_n} \neq \delta_\nu && [\text{T.FR.5.3}, \text{T.QB.1.5}] \\
\forall \mathrm{ch} \in \{q,\nu,\ell\}, \forall i \in \{0,1,2\} : \sum_{i=0}^{2} z_i^{(\mathrm{ch})} = 6 &\implies \bigl| \{ z_i^{(\mathrm{ch})} \} \bigr| = 3 && [\text{T.HD.8.3}, \text{M.FR.1.1}] \\
\bigl( \dim\mathcal{H}_{\mathfrak{s}}^{(3)}, \dim\mathcal{K}^{(\mathrm{EM})}, \dim\mathcal{K}^{(J^+)} \bigr) = (3, 1, 3) &\implies \dim\mathcal{H}_{\mathfrak{s}}^{(3)} = \dim\mathcal{K}^{(J^+)} = 3 \wedge \dim\mathcal{K}^{(\mathrm{EM})} = 1 && [\text{T.BO.1.1}, \text{T.BO.6.1}] \\
\bigl| \mathcal{Q}_{\mathrm{c}}(\Sigma) \bigr| = 1 &\implies \partial_{\mathrm{c}}(\Sigma; C) \neq \emptyset \implies \mathcal{C}(\Sigma; C) = 0 \implies F_{\mathrm{S}}^\Sigma(C) = 0 && [\text{T.BO.1.5}] \\
\partial_{\mathrm{c}}(\Sigma; C) = \emptyset &\implies \mathcal{C}(\Sigma; C) = 1 && [\text{T.FR.7.1}] \quad \blacksquare
\end{aligned}

T.HD.9.9 [c,\Sigma_{\mathrm{B}},\varepsilon_{\mathrm{crit}},\varepsilon^{\mathrm{crit}}]
Stmt: \Bigl( \Sigma_{\mathrm{B}} = \ln 20 - \ln 15 \wedge \varepsilon_{\mathrm{crit}}(c) := \frac{\Sigma_{\mathrm{B}}}{6c\ln 2} \wedge \varepsilon^{\mathrm{crit}}(\mathcal{N},w,\mathsf{g}) := \frac{2 - \log_2 3}{3\mathcal{N}w\mathsf{g}} \Bigr) \implies \Bigl( \varepsilon_{\mathrm{crit}}(c) = \varepsilon^{\mathrm{crit}}(\mathcal{N},w,\mathsf{g}) \iff \mathcal{N}w\mathsf{g} = 2c \Bigr) \wedge \Bigl( \dim\mathcal{H}_c = 9 \wedge \mathcal{N}w\mathsf{g} = 2\dim\mathcal{H}_c \implies \mathcal{N}w\mathsf{g} = 18 \wedge \frac{1}{8\mathcal{N}w\mathsf{g}} = \frac{1}{144} = \frac{1}{24 E_{\mathrm{int}}^{\mathrm{cryst}}} \wedge \varepsilon^{\mathrm{crit}} = \frac{8(2 - \log_2 3)}{3}\cdot\frac{1}{8\mathcal{N}w\mathsf{g}} \Bigr) \wedge \Bigl( \varepsilon_q^{\mathrm{amb}} < \varepsilon^{\mathrm{crit}}(\mathcal{N},w,\mathsf{g}) \iff \mathcal{N}w\mathsf{g}\,\varepsilon_q^{\mathrm{amb}} < \frac{2 - \log_2 3}{3} \Bigr)
Proof:
\[\begin{aligned}
\ln 20 - \ln 15 = \ln\frac{4}{3} \wedge \log_2\frac{4}{3} = 2 - \log_2 3 &\implies \varepsilon_{\mathrm{crit}}(c) = \frac{2 - \log_2 3}{6c} && [\text{D.HD.6.1}, \text{T.HD.9.1}] \\
\frac{2 - \log_2 3}{6c} = \frac{2 - \log_2 3}{3\mathcal{N}w\mathsf{g}} &\iff 3\mathcal{N}w\mathsf{g} = 6c \iff \mathcal{N}w\mathsf{g} = 2c && [\text{D.HD.6.1}, \text{T.HD.9.1}] \\
\dim\mathcal{H}_c = 9 \wedge \mathcal{N}w\mathsf{g} = 2\cdot 9 = 18 &\implies 8\mathcal{N}w\mathsf{g} = 144 = 24\cdot 6 = 24 E_{\mathrm{int}}^{\mathrm{cryst}} && [\text{T.FR.5.1}, \text{T.HD.9.1}] \\
\varepsilon^{\mathrm{crit}} = \frac{2 - \log_2 3}{3\mathcal{N}w\mathsf{g}} &\implies \Bigl( \varepsilon_q^{\mathrm{amb}} < \varepsilon^{\mathrm{crit}} \iff \mathcal{N}w\mathsf{g}\,\varepsilon_q^{\mathrm{amb}} < \frac{2 - \log_2 3}{3} \Bigr) && [\text{D.FR.8.5}] \\
\varepsilon^{\mathrm{crit}} = \frac{2 - \log_2 3}{3\mathcal{N}w\mathsf{g}} &= \frac{8(2 - \log_2 3)}{3}\cdot\frac{1}{8\mathcal{N}w\mathsf{g}} && [\text{T.HD.9.1}] \quad \blacksquare
\end{aligned}
\]

T.HD.9.10 [\Delta m_w,\varepsilon_q^{\mathrm{amb}},\varepsilon^{\mathrm{crit}}]
Stmt: \Bigl( \Delta m_w\mathfrak{h} = \ln\frac{4}{3} - 3\mathcal{N}w\mathsf{g}\,\varepsilon_q^{\mathrm{amb}}\ln 2 \Bigr) \implies \Bigl( \Delta m_w > 0 \iff \mathcal{N}w\mathsf{g}\,\varepsilon_q^{\mathrm{amb}} < \frac{2 - \log_2 3}{3} \Bigr) \wedge \Bigl( \frac{1}{8} < \frac{2 - \log_2 3}{3} < \frac{5}{12} \Bigr) \wedge \Bigl( \mathcal{N}w\mathsf{g} = 18 \implies \frac{1}{8\mathcal{N}w\mathsf{g}} = \frac{1}{144} < \frac{2 - \log_2 3}{3\mathcal{N}w\mathsf{g}} = \frac{2 - \log_2 3}{54} \Bigr)
Proof:
\[\begin{aligned}
\Delta m_w > 0 \iff \ln\frac{4}{3} > 3\mathcal{N}w\mathsf{g}\varepsilon_q^{\mathrm{amb}}\ln 2 &\iff \mathcal{N}w\mathsf{g}\varepsilon_q^{\mathrm{amb}} < \frac{\log_2\frac{4}{3}}{3} = \frac{2 - \log_2 3}{3} && [\text{T.HD.9.1}] \\
8\log_2\frac{4}{3} > 3 \iff \Bigl(\frac{4}{3}\Bigr)^{8} = \frac{65536}{6561} > 8 \wedge 4\log_2\frac{4}{3} < 5 \iff \Bigl(\frac{4}{3}\Bigr)^{4} = \frac{256}{81} < 32 &\implies \frac{1}{8} < \frac{2 - \log_2 3}{3} < \frac{5}{12} && [\text{T.HD.9.1}, \text{T.HD.9.5}] \\
3^8 = 6561 < 8192 = 2^{13} \iff \log_2 3 < \frac{13}{8} \iff \frac{1}{144} < \frac{2 - \log_2 3}{54} && [\text{T.HD.9.9}] \\
\mathcal{N}w\mathsf{g} = 18 \wedge \frac{1}{144} < \frac{2 - \log_2 3}{54} \wedge \varepsilon_q^{\mathrm{amb}} \in \Bigl[ \frac{1}{144}, \frac{2 - \log_2 3}{54} \Bigr) &\implies \Delta m_w > 0 && [\text{T.HD.9.9}, \text{D.FR.8.5}] \quad \blacksquare \\
\end{aligned}

T.HD.9.11 [m_{\mathrm{pole}},\mu_{\mathrm{rest}}^{\mathrm{ref}},\Sigma_{\mathrm{cl}},v^r,v^\theta,L_z,\Phi_{\mathrm{N}},m_{|\mathbb{C}|},E]
Stmt: \Bigl( m_{\mathrm{pole}} := \frac{\ln 1280}{\mathfrak{h}} \wedge \bigl( m_{\mathrm{pole}} = \frac{\ln 1280}{\mathfrak{h}} \implies \partial_{v^r} m_{\mathrm{pole}} = \partial_{v^\theta} m_{\mathrm{pole}} = \partial_{L_z} m_{\mathrm{pole}} = 0 \bigr) \wedge \bigl( \mu_{\mathrm{rest}}^{\mathrm{ref}}(Q) := \frac{E_{\mathrm{int}}\ln 2 + \Sigma_{\mathrm{cl}}(Q)}{\mathfrak{h}} + c\,\varepsilon_{\mathrm{EM}} Q^2 \mu_{\mathrm{hid}} \wedge \Sigma_{\mathrm{cl}}(Q) := \ln W_3(Q) \implies \partial_{v^r} \mu_{\mathrm{rest}}^{\mathrm{ref}} = \partial_{v^\theta} \mu_{\mathrm{rest}}^{\mathrm{ref}} = \partial_{L_z} \mu_{\mathrm{rest}}^{\mathrm{ref}} = 0 \bigr) \Bigr) \wedge \Bigl( v^r = v^\theta = 0 \wedge L_z = 0 \wedge \Phi_{\mathrm{N}} = 0 \implies E = m_{|\mathbb{C}|} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \implies \mu_{\mathrm{rest}}^{\mathrm{ref}}(0) = \frac{\ln 1280}{\mathfrak{h}} = m_{\mathrm{pole}} \Bigr) \wedge \Bigl( m_{\mathrm{pole}} = m^{\mathrm{pole}}(1280) \Bigr)
Proof:
\[\begin{aligned}
m_{\mathrm{pole}} = \frac{\ln 1280}{\mathfrak{h}} \wedge \mu_{\mathrm{rest}}^{\mathrm{ref}}(Q) = \frac{E_{\mathrm{int}}\ln 2 + \Sigma_{\mathrm{cl}}(Q)}{\mathfrak{h}} + c\,\varepsilon_{\mathrm{EM}} Q^2 \mu_{\mathrm{hid}} \wedge \Sigma_{\mathrm{cl}}(Q) = \ln W_3(Q) &\implies \partial_{v^r} m_{\mathrm{pole}} = \partial_{v^\theta} m_{\mathrm{pole}} = \partial_{L_z} m_{\mathrm{pole}} = \partial_{v^r} \mu_{\mathrm{rest}}^{\mathrm{ref}} = \partial_{v^\theta} \mu_{\mathrm{rest}}^{\mathrm{ref}} = \partial_{L_z} \mu_{\mathrm{rest}}^{\mathrm{ref}} = 0 && [\text{D.HD.6.1}, \text{M.QB.2.2}] \\
\frac{g_{rr}(p^r)^2}{2m_{|\mathbb{C}|}} = 0 = \tfrac{1}{2}m_{|\mathbb{C}|}(v^r)^2 \wedge \frac{L_z^2}{2I_\phi} = 0 \wedge \omega_{\mathrm{drag}} L_z = 0 \wedge m_{|\mathbb{C}|}\Phi_{\mathrm{N}} = 0 = \tfrac{1}{2}m_{|\mathbb{C}|}\Phi_{\mathrm{N}}^2 &\implies E = m_{|\mathbb{C}|} && [\text{T.BO.7.2}, \text{D.BO.7.4}] \\
\mathfrak{n} = 1280 &\implies m^{\mathrm{pole}}(1280) = \frac{\ln 1280}{\mathfrak{h}} = m_{\mathrm{pole}} && [\text{D.FR.8.3}] \\
E_{\mathrm{int}} = 6 \implies \mu_{\mathrm{rest}}^{\mathrm{ref}}(0)\,\mathfrak{h} = \ln 1280 &\implies \mu_{\mathrm{rest}}^{\mathrm{ref}}(0) = \frac{\ln 1280}{\mathfrak{h}} = m_{\mathrm{pole}} && [\text{T.HD.6.3}, \text{D.HD.6.1}] \quad \blacksquare
\end{aligned}

D.HD.10.1 [G_{\mathrm{corr}},w_{\mathrm{mat}}^{\mathrm{fam}}]
Type: a, G_{\mathrm{corr}}, p_i, u_i, R_u, S_p, w_{\mathrm{mat}}^{\mathrm{fam}} \in \mathbb{R}
Sema:
a := \tfrac{1}{2}\mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 \wedge G_{\mathrm{corr}} := G_E(1 + a\mathsf{g}) \wedge \forall i \in \{1,2,3\} : \bigl( p_i := 1 - 4\varepsilon_i \wedge u_i := 4\varepsilon_i \bigr) \wedge R_u := \prod_{i=1}^{3} u_i \wedge S_p := \sum_{i=1}^{3} p_i \wedge w_{\mathrm{mat}}^{\mathrm{fam}} := \frac{S_p}{3(1 - R_u)}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.1.6}, \text{D.BO.0.1}, \text{D.HD.4.1}, \text{D.HD.5.1}, \text{D.HD.9.1}

T.HD.10.1 [\rho_{\mathrm{B}},J_Q^\nu,W_3]
Stmt: \Bigl( [\mathfrak{h}] = -\tfrac{1}{2} \wedge [\rho_{\mathrm{B}}] = 0 \wedge [\mathfrak{h}] \neq [\rho_{\mathrm{B}}] \wedge \bigl( [E_r^2 V] = +\tfrac{1}{2} \wedge \partial_\mu F^{\mu\nu} = e J_Q^\nu \wedge [e] = 0 \implies [F^{\mu\nu}] = +1 \wedge [J_Q^\nu] = +\tfrac{3}{2} \wedge [J_Q^\nu A] = +\tfrac{1}{2} \bigr) \Bigr) \wedge \Bigl( (2 + z + z^{-1})^3 = \frac{(z + 1)^6}{z^3} \wedge \forall Q \in \{-3,\dots,3\} : W_3(Q) = \binom{6}{Q + 3} \wedge \sum_{Q=-3}^{3} W_3(Q) = 2^6 = 64 \Bigr)
Proof:
\[\begin{aligned}
[E_r^2] = [E] - [V] = \tfrac{1}{2} - (-\tfrac{3}{2}) = +2 \implies [F^{\mu\nu}] = +1 &\implies [J_Q^\nu] = [\partial_\mu] + [F^{\mu\nu}] = \tfrac{1}{2} + 1 = +\tfrac{3}{2} \wedge [J_Q^\nu A] = \tfrac{3}{2} - 1 = +\tfrac{1}{2} && [\text{T.BO.0.10}, \text{D.HD.7.1}, \text{M.FR.1.1}] \\
[\mathfrak{h}] = -\tfrac{1}{2} \neq 0 = [\rho_{\mathrm{B}}] &\wedge (2 + z + z^{-1})^3 = \bigl(z^{-1}(z + 1)^2\bigr)^3 = \frac{(z + 1)^6}{z^3} && [\text{T.HD.7.3}, \text{M.FR.1.1}] \\
\bigl[z^Q\bigr]\frac{(z + 1)^6}{z^3} = \bigl[z^{Q+3}\bigr](z + 1)^6 = \binom{6}{Q + 3} &\implies \sum_{Q=-3}^{3} W_3(Q) = \sum_{k=0}^{6}\binom{6}{k} = 2^6 = 64 && [\text{D.FR.7.1}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.10.2 [\mathsf{g}_{\mathrm{fp}},a G_E]
Stmt: \Bigl( a G_E = \pi \mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 E_{\mathrm{int}}^2 \ln 2 \wedge (Q = 0 \implies a G_E = 0 \neq 1) \wedge \bigl( Q = \pm 1 \wedge E_{\mathrm{int}} = 6 \implies (a G_E = 1 \iff \varepsilon_{\mathrm{EM}} = \frac{1}{36\pi \mathcal{N} w \ln 2}) \bigr) \Bigr) \wedge \Bigl( \mathsf{g}_{\mathrm{fp}} = 1 + G_E(1 + a \mathsf{g}_{\mathrm{fp}}) \wedge a G_E < 1 \iff \mathsf{g}_{\mathrm{fp}} = \frac{1 + G_E}{1 - a G_E} > 1 + G_E \Bigr) \wedge \Bigl( \mathsf{g}_{\mathrm{fp}} > 0 \wedge \mathsf{g}_{\mathrm{fp}} = \bigl(1 + G_E(1 + a\mathsf{g}_{\mathrm{fp}})\bigr)^{-1} \iff a G_E \mathsf{g}_{\mathrm{fp}}^2 + (1 + G_E)\mathsf{g}_{\mathrm{fp}} - 1 = 0 \iff \mathsf{g}_{\mathrm{fp}} = \frac{\sqrt{(1 + G_E)^2 + 4 a G_E} - (1 + G_E)}{2 a G_E} \wedge \lim_{a \to 0^+} \mathsf{g}_{\mathrm{fp}} = \frac{1}{1 + G_E} \Bigr)
Proof:
\[\begin{aligned}
a G_E = \tfrac{1}{2}\mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 \cdot 2\pi E_{\mathrm{int}}^2 \ln 2 &= \pi \mathcal{N} w \varepsilon_{\mathrm{EM}} Q^2 E_{\mathrm{int}}^2 \ln 2 && [\text{D.HD.9.1}, \text{D.HD.10.1}] \\
\mathsf{g}_{\mathrm{fp}} = 1 + G_E + a G_E \mathsf{g}_{\mathrm{fp}} &\iff \mathsf{g}_{\mathrm{fp}}(1 - a G_E) = 1 + G_E \iff \mathsf{g}_{\mathrm{fp}} = \frac{1 + G_E}{1 - a G_E} && [\text{D.HD.10.1}, \text{M.FR.1.1}] \\
\mathsf{g}_{\mathrm{fp}}\bigl(1 + G_E + a G_E \mathsf{g}_{\mathrm{fp}}\bigr) = 1 &\iff a G_E \mathsf{g}_{\mathrm{fp}}^2 + (1 + G_E)\mathsf{g}_{\mathrm{fp}} - 1 = 0 && [\text{M.FR.1.1}] \\
\mathsf{g}_{\mathrm{fp}} > 0 \implies \mathsf{g}_{\mathrm{fp}} = \frac{\sqrt{(1 + G_E)^2 + 4 a G_E} - (1 + G_E)}{2 a G_E} &= \frac{2}{\sqrt{(1 + G_E)^2 + 4 a G_E} + (1 + G_E)} \xrightarrow{a \to 0^+} \frac{1}{1 + G_E} && [\text{M.FR.1.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.10.3 [w_{\mathrm{mat}},w_{\mathrm{mat}}^{\mathrm{fam}},j]
Stmt: \Bigl( \forall \mu \in \mathcal{P}(\{1,2,3\}) : \bigl( a_i := \mu(i \in S) \wedge w_{\mathrm{mat}} := \tfrac{1}{3}\sum_{i=1}^{3} a_i \implies \tfrac{1}{3} \le w_{\mathrm{mat}} \le 1 \wedge \langle E \rangle_{\mathrm{mat}} = 6 w_{\mathrm{mat}} \in [2, 6] \bigr) \Bigr) \wedge \Bigl( \forall \varepsilon_1, \varepsilon_2, \varepsilon_3 \in [0, \tfrac{1}{4}) : 3(1 - R_u) - S_p = \sum_{i=1}^{3} u_i - 3\prod_{i=1}^{3} u_i \ge 0 \implies \tfrac{1}{3} < w_{\mathrm{mat}}^{\mathrm{fam}} \le 1 \wedge \bigl( w_{\mathrm{mat}}^{\mathrm{fam}} = 1 \iff p_1 = p_2 = p_3 = 1 \bigr) \wedge \bigl( p_1 = p_2 = p_3 = p \implies w_{\mathrm{mat}}^{\mathrm{fam}} = \frac{1}{D_p} \bigr) \Bigr) \wedge \Bigl( \Theta_{\mathrm{int}} = 2\kappa \wedge j = \frac{|\kappa|}{2} \implies (\kappa = 1 \implies j = \tfrac{1}{2}) \wedge (\kappa = 2 \implies j = 1) \Bigr)
Proof:
\[\begin{aligned}
\forall S \neq \emptyset, S \subseteq \{1,2,3\} : 1 \le |S| \le 3 &\implies 1 \le \sum_{i=1}^{3} a_i \le 3 \implies \tfrac{1}{3} \le w_{\mathrm{mat}} \le 1 \wedge 6 w_{\mathrm{mat}} \in [2, 6] && [\text{M.BO.4.1}] \\
3(1 - R_u) - S_p = 3 - 3\prod_{i=1}^{3} u_i - \sum_{i=1}^{3}(1 - u_i) &= \sum_{i=1}^{3} u_i - 3\prod_{i=1}^{3} u_i \ge 3\Bigl(\prod_{i=1}^{3} u_i\Bigr)^{1/3} - 3\prod_{i=1}^{3} u_i \ge 0 && [\text{D.HD.10.1}, \text{M.QB.2.2}] \\
p_1 = p_2 = p_3 = p \implies S_p = 3p \wedge 1 - R_u = 1 - (1 - p)^3 = p D_p &\implies w_{\mathrm{mat}}^{\mathrm{fam}} = \frac{3p}{3p D_p} = \frac{1}{D_p} && [\text{D.HD.9.1}, \text{D.HD.10.1}] \\
\Theta_{\mathrm{int}} = 2\kappa \wedge k = \frac{\Theta_{\mathrm{int}}}{2} = \kappa \wedge j = \frac{|k|}{2} &\implies (\kappa = 1 \implies j = \tfrac{1}{2}) \wedge (\kappa = 2 \implies j = 1) && [\text{T.FR.1.3}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.HD.11.1 [\mathrm{CP},\mu_{\mathrm{CP}},\mathcal{W}_{\mathrm{pair}},\mathcal{H}_2,\hat{P}_{12},\varepsilon]
Type: \mathrm{CP} : \mathfrak{C}(\mathcal{R}) \to \mathfrak{C}(\mathcal{R}) \wedge \mu_{\mathrm{CP}} : \mathcal{P}_\circ \to \mathbb{T} \wedge \mathcal{W}_{\mathrm{pair}} : [0, \tfrac{1}{4}) \to [0, \tfrac{1}{4}] \wedge \mathcal{H}_2, \mathcal{H}_{\mathrm{mes}} : \mathbf{Set} \wedge \hat{P}_{12} \in \mathrm{U}(\mathcal{H}_{\mathrm{mes}}) \wedge \varepsilon : \mathcal{P}_\circ \to \{\pm 1\}
Sema:
\mathrm{CP} := C_{\mathrm{op}} \circ P_{\mathrm{op}} \wedge c^{\mathrm{CP}} := \mathrm{CP}(c) \wedge \mu_{\mathrm{CP}}(c) := e^{i\pi\Theta(c)} \wedge \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) := x_+ x_- = 4\varepsilon_q(1 - 4\varepsilon_q) \wedge \mathcal{H}_2(c_1, c_2) := \mathcal{H}_\omega(c_1) \otimes \Psi(c_1) \otimes \mathcal{H}_\omega(c_2) \otimes \Psi(c_2) \wedge \mathcal{H}_{\mathrm{mes}}(c) := \mathcal{H}_2(c, c^{\mathrm{CP}}) \wedge \hat{P}_{12} := \hat{\mu}_{\mathrm{CP}} \circ \hat{S}_{12} \wedge \hat{P}_{12}^{\mathrm{orient}} := \hat{S}_{12} \circ (\hat{\omega} \otimes \hat{\omega}) \wedge \varepsilon(c) := i^{\Theta(c)}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.7}, \text{D.BT.3.2}, \text{D.QB.0.4}, \text{D.QB.1.2}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.0.5}, \text{D.BO.2.4}, \text{D.BO.3.1}, \text{D.FR.1.2}, \text{D.FR.6.1}

D.HD.11.2 [\upsilon,\mathbb{M},\lambda^{(n)},W_n,\mathcal{T}_0,\Gamma_{\mathrm{res}}]
Type: \upsilon \in \mathbb{R}_{>0} \wedge \mathbb{M} : \mathbf{Set} \wedge \lambda^{(n)} : \mathcal{S}^n \to \mathbb{M} \wedge W_n : \mathbb{Z} \to \tau \wedge \mathcal{T}_0, \mathcal{T}, \Gamma_{\mathrm{res}} \in \mathbb{R}_{\ge 0}
Sema:
\upsilon := 2\cos\frac{\pi}{10} \wedge \mathbb{M} := \mathbb{Q}(\sqrt{2}, \sqrt{3}, \upsilon) \wedge \lambda^{(n)}(\mathbf{s}) := \sum_{a=1}^{n} D_S(s_a) \wedge W_n(Q) := \bigl[z^Q\bigr](2 + z + z^{-1})^n \wedge \mathcal{T}_0(\mathcal{R}) := \mu_{\mathrm{hid}}(\mathcal{R}) = \frac{E_{\mathrm{int}}(\mathcal{R})\ln 2}{\mathfrak{h}} \wedge \mathcal{T}(\mathcal{R}; \mathcal{N}) := \frac{\mathcal{T}_0(\mathcal{R})}{\mathcal{N}} \wedge N_{\mathrm{ch}}(\mathcal{R}) := \bigl|\{ \mathcal{R}' \in [\mathcal{R}]_{n,\sigma,Q} : \lambda^{(n)}(\mathcal{R}') < \lambda^{(n)}(\mathcal{R}) \}\bigr| \wedge \Gamma_{\mathrm{res}}(\mathcal{R}) := \Gamma_{\mathrm{tr}}(\varepsilon_q)\, f_{\mathrm{EM}}(k)\, \mathcal{N}\, \mathsf{g}(G_E)\, N_{\mathrm{ch}}(\mathcal{R})\, \chi_{\{\mathcal{N} E \ge \mathcal{T}_0(\mathcal{R})\}}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.0.4}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.2}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.5.1}, \text{D.HD.9.1}, \text{D.HD.11.1}

T.HD.11.1 [\mathrm{CP},\mu_{\mathrm{CP}},\mathcal{W}_{\mathrm{pair}},W_2]
Stmt: \Bigl( \mathrm{CP}^2 = \mathrm{id} \wedge |\mu_{\mathrm{CP}}(c)| = 1 \wedge \bigl(\Theta(c) \in 2\mathbb{Z} \implies \mu_{\mathrm{CP}}(c) = 1\bigr) \wedge Q(c) + Q(c^{\mathrm{CP}}) = 0 \Bigr) \wedge \Bigl( \forall \varepsilon_q \in [0, \tfrac{1}{4}) : \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) = \tfrac{1}{4} - 16\bigl(\varepsilon_q - \tfrac{1}{8}\bigr)^2 \le \tfrac{1}{4} \wedge \bigl( \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) = \tfrac{1}{4} \iff \varepsilon_q = \tfrac{1}{8} \bigr) \wedge \mathcal{W}_{\mathrm{pair}}(0) = 0 \Bigr) \wedge \Bigl( g(2) = 1 \wedge g(1) = 0 \wedge \forall Q \in \{-2,\dots,2\} : W_2(Q) = \binom{4}{Q + 2} \wedge \sum_{q \in \{-1,0,+1\}} m_q m_{-q} = 6 = W_2(0) \Bigr)
Proof:
\[\begin{aligned}
C_{\mathrm{op}}^2 = P_{\mathrm{op}}^2 = \mathrm{id} \wedge [C_{\mathrm{op}}, P_{\mathrm{op}}] = 0 &\implies \mathrm{CP}^2 = \mathrm{id} \wedge \bigl(\Theta(c) \in 2\mathbb{Z} \implies e^{i\pi\Theta(c)} = 1\bigr) && [\text{D.HD.11.1}, \text{T.FR.6.3}] \\
4\varepsilon_q(1 - 4\varepsilon_q) = \tfrac{1}{4} - 16\bigl(\varepsilon_q - \tfrac{1}{8}\bigr)^2 &\implies \mathcal{W}_{\mathrm{pair}}(\varepsilon_q) \le \tfrac{1}{4} \wedge \bigl(\mathcal{W}_{\mathrm{pair}}(\varepsilon_q) = \tfrac{1}{4} \iff \varepsilon_q = \tfrac{1}{8}\bigr) && [\text{D.HD.11.1}, \text{T.HD.3.1}] \\
(2 + z + z^{-1})^2 = \frac{(z + 1)^4}{z^2} \implies W_2(Q) = \binom{4}{Q + 2} &\wedge m_{-1}m_{+1} + m_0^2 + m_{+1}m_{-1} = 1 + 4 + 1 = 6 = \binom{4}{2} && [\text{T.BO.1.4}, \text{T.FR.4.2}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.11.2 [\hat{P}_{12},\hat{P}_{12}^{\mathrm{orient}},\varepsilon]
Stmt: \Bigl( \dim \mathcal{H}_2(c_1, c_2) = 4(|k_1| + 1)(|k_2| + 1) \wedge \hat{P}_{12}^2 = \mathrm{id} \wedge \operatorname{spec}(\hat{P}_{12}) \subseteq \{\pm 1\} \wedge \operatorname{Tr}\bigl(\hat{P}_{12}\big|_{\Psi \otimes \Psi}\bigr) = (|k| + 1)\mu_{\mathrm{CP}}(c) \Bigr) \wedge \Bigl( (\hat{P}_{12}^{\mathrm{orient}})^2 = I_4 \wedge \dim\ker(\hat{P}_{12}^{\mathrm{orient}} - I_4) = 3 \wedge \dim\ker(\hat{P}_{12}^{\mathrm{orient}} + I_4) = 1 \wedge \operatorname{Tr}(\hat{P}_{12}^{\mathrm{orient}}) = 2 \wedge [\hat{S}_{12}, \hat{\chi} \otimes \hat{\chi}] = [\hat{S}_{12}, \hat{\omega} \otimes \hat{\omega}] = 0 \Bigr) \wedge \Bigl( \Theta(c) = 2|k(c)| = 4 j(c) \implies \varepsilon(c) = (-1)^{|k(c)|} = (-1)^{2 j(c)} \Bigr)
Proof:
\[\begin{aligned}
\dim\mathcal{H}_\omega = 2 \wedge \dim\Psi(c) = |k(c)| + 1 &\implies \dim\mathcal{H}_2(c_1, c_2) = 4(|k_1| + 1)(|k_2| + 1) && [\text{D.FR.6.1}, \text{D.HD.11.1}] \\
|\mu_{\mathrm{CP}}|^2 = 1 \wedge \hat{S}_{12}^2 = \mathrm{id} &\implies \hat{P}_{12}^2 = \mathrm{id} \wedge \operatorname{Tr}\bigl(\hat{P}_{12}\big|_{\Psi\otimes\Psi}\bigr) = \Bigl(\binom{d+1}{2} - \binom{d}{2}\Bigr)\mu_{\mathrm{CP}} = d\,\mu_{\mathrm{CP}} && [\text{D.HD.11.1}, \text{M.BT.3.1}] \\
\operatorname{spec}\bigl(\hat{\omega}\otimes\hat{\omega}\big|_{\vee^2}\bigr) = \{+1, +1, -1\} \wedge \operatorname{spec}\bigl(\hat{\omega}\otimes\hat{\omega}\big|_{\wedge^2}\bigr) = \{-1\} &\implies \operatorname{spec}(\hat{P}_{12}^{\mathrm{orient}}) = \{+1, +1, +1, -1\} \wedge \operatorname{Tr}(\hat{P}_{12}^{\mathrm{orient}}) = 2 && [\text{T.FR.6.1}, \text{M.BT.3.1}] \\
\Theta(c) = 2|k(c)| = 4 j(c) &\implies \varepsilon(c) = i^{2|k(c)|} = (-1)^{|k(c)|} = (-1)^{2 j(c)} && [\text{D.HD.11.1}, \text{T.FR.1.3}] \quad \blacksquare
\end{aligned}\]

T.HD.11.3 [W_n,\mathbb{M},\lambda^{(n)}]
Stmt: \Bigl( \forall n \in \tau_+ : (2 + z + z^{-1})^n = \frac{(z + 1)^{2n}}{z^n} \wedge \forall Q \in \{-n,\dots,n\} : W_n(Q) = \binom{2n}{Q + n} \wedge \sum_{Q=-n}^{n} W_n(Q) = 4^n \Bigr) \wedge \Bigl( \upsilon^4 - 5\upsilon^2 + 5 = 0 \wedge 2\upsilon^2 - 5 = \sqrt{5} \wedge [\mathbb{M} : \mathbb{Q}] = 16 = C_{\mathfrak q} \Bigr) \wedge \Bigl( \bigl|\mathcal{S}^n / S_n\bigr| = \binom{n + 5}{n} \in \{6, 21, 56\}_{n=1}^{3} \wedge \bigl|\operatorname{im}(\lambda^{(3)})\bigr| = 55 \wedge \lambda^{(3)}(s_1, s_1, s_1) = 6 = \lambda^{(3)}(s_2, s_4, s_4) \Bigr) \wedge \Bigl( \max_{\mathbf{s} \in \mathcal{S}^n} \lambda^{(n)}(\mathbf{s}) = 4n \wedge x_n := n(2 - \upsilon) \implies x_n^4 - 8n x_n^3 + 19n^2 x_n^2 - 12n^3 x_n + n^4 = 0 \Bigr)
Proof:
\[\begin{aligned}
\bigl(z^{-1}(z + 1)^2\bigr)^n = \frac{(z + 1)^{2n}}{z^n} &\implies W_n(Q) = \binom{2n}{Q + n} \wedge \sum_{Q=-n}^{n} W_n(Q) = 2^{2n} = 4^n && [\text{D.HD.11.2}, \text{M.BO.1.1}] \\
\upsilon^2 = 4\cos^2\frac{\pi}{10} = \frac{5 + \sqrt{5}}{2} &\implies 2\upsilon^2 - 5 = \sqrt{5} \wedge \upsilon^4 - 5\upsilon^2 + 5 = 0 \wedge [\mathbb{M} : \mathbb{Q}] = 2\cdot 2\cdot 4 = 16 = C_{\mathfrak q} && [\text{T.BT.3.2}, \text{T.HD.6.2}, \text{M.FR.1.1}] \\
\lambda^{(3)}(s_1, s_1, s_1) = 2 + 2 + 2 = 6 = 4 + 1 + 1 = \lambda^{(3)}(s_2, s_4, s_4) &\wedge \bigl|\mathcal{S}^3 / S_3\bigr| = \binom{8}{3} = 56 \implies \bigl|\operatorname{im}(\lambda^{(3)})\bigr| = 55 && [\text{T.HD.6.2}, \text{M.BO.1.1}] \\
\max_{s \in \mathcal{S}} D_S(s) = 4 \implies \max_{\mathbf{s} \in \mathcal{S}^n} \lambda^{(n)}(\mathbf{s}) = 4n &\wedge y_5 = \frac{x_n}{n} \implies x_n^4 - 8n x_n^3 + 19n^2 x_n^2 - 12n^3 x_n + n^4 = 0 && [\text{T.HD.6.2}, \text{M.FR.1.1}] \quad \blacksquare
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
Sema:
\mathcal{J} := \operatorname{span}_{\mathbb{C}}\{|\mathcal{V}\rangle, |\mathcal{R}\rangle\} \wedge P_{\mathcal{V}} := \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \wedge P_{\mathcal{R}} := \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} \wedge \hat{J}_+ := \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} \wedge \hat{J}_- := \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} \wedge \mathcal{T}_{\mathcal{J}}(c) := \mathcal{J} \otimes \mathcal{H}_\omega(c) \otimes \Psi(c) \wedge \mathcal{W}_{\mathrm{ch}} := x_+^2 \chi_{\{\mathcal{N} E \ge \mathcal{T}_0\}} \wedge \mathcal{W}_{\mathrm{ann}} := x_-^2 \chi_{\{\mathcal{N} E \ge \mathcal{T}_0\}} \wedge \Delta(m) := 4\sin^2\Bigl(\frac{m\Theta_R}{4}\Bigr) = 2 - 2\cos\Bigl(\frac{m\Theta_R}{2}\Bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.0.4}, \text{D.QB.1.4}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.FR.1.2}, \text{D.FR.6.1}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.11.2}

T.HD.12.1 [v,Q_J,\hat{J}_\pm]
Stmt: \Bigl( E = \sqrt{m^2 + p^2} \wedge m > 0 \wedge p \ge 0 \wedge v := \frac{p}{E} \implies 1 - v = \frac{m^2}{E(E + p)} > 0 \Bigr) \wedge \Bigl( \hat{J}_+^2 = \hat{J}_-^2 = 0 \wedge \hat{J}_+\hat{J}_- = P_{\mathcal{V}} \wedge \hat{J}_-\hat{J}_+ = P_{\mathcal{R}} \wedge \{\hat{J}_+, \hat{J}_-\} = I_2 \Bigr) \wedge \Bigl( Q_J = x_+(\hat{J}_+ - P_{\mathcal{V}}) + x_-(\hat{J}_- - P_{\mathcal{R}}) \wedge \operatorname{spec}(Q_J) = \{0, -(x_+ + x_-)\} \wedge p_{\mathcal{V}} x_+ = p_{\mathcal{R}} x_- \wedge \dim \mathcal{T}_{\mathcal{J}}(c) = 4(|k(c)| + 1) \Bigr)
Proof:
\[\begin{aligned}
(E - p)(E + p) = E^2 - p^2 = m^2 &\implies 1 - v = \frac{E - p}{E} = \frac{m^2}{E(E + p)} > 0 && [\text{T.HD.4.1}, \text{M.FR.1.1}] \\
\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}^2 = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}^2 = 0 &\wedge \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} = P_{\mathcal{V}} \wedge \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} = P_{\mathcal{R}} && [\text{D.HD.12.1}, \text{M.BT.3.1}] \\
x_+(\hat{J}_+ - P_{\mathcal{V}}) + x_-(\hat{J}_- - P_{\mathcal{R}}) = \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} = Q_J &\implies \det(\lambda I_2 - Q_J) = \lambda(\lambda + x_+ + x_-) \wedge \frac{x_-}{x_+ + x_-} x_+ = \frac{x_+}{x_+ + x_-} x_- && [\text{D.FR.4.2}, \text{T.FR.4.3}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.HD.12.2 [\hat{U}_{\mathrm{pair}},\mathcal{W}_{\mathrm{ch}},\mathcal{W}_{\mathrm{ann}}]
Stmt: \Bigl( \forall m \in \tau : \langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m} | \varnothing \rangle = (x_+ x_-)^m \le 4^{-m} \wedge \langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m+1} | \varnothing \rangle = 0 \wedge \Bigl( |w|^2 x_+ x_- = 1 \implies |w| \ge 2 \Bigr) \Bigr) \wedge \Bigl( \mathcal{N} E \ge \mathcal{T}_0 \wedge \varepsilon_q \in [0, \tfrac{1}{4}) \implies \frac{\mathcal{W}_{\mathrm{ann}}}{\mathcal{W}_{\mathrm{ch}}} = \Bigl(\frac{4\varepsilon_q}{1 - 4\varepsilon_q}\Bigr)^2 \wedge \Bigl( \frac{\mathcal{W}_{\mathrm{ann}}}{\mathcal{W}_{\mathrm{ch}}} \lesseqgtr 1 \iff \varepsilon_q \lesseqgtr \frac{1}{8} \Bigr) \Bigr) \wedge \Bigl( \bigl|\{ (q_1, q_2) \in \{-1, 0, +1\}^2 : q_1 + q_2 = 0 \}\bigr| = 3 \Bigr)
Proof:
\[\begin{aligned}
\langle \varnothing | \hat{U}_{\mathrm{pair}}^{2m} | \varnothing \rangle = (x_+ x_-)^m \wedge x_+ x_- \le \tfrac{1}{4} &\implies (x_+ x_-)^m \le 4^{-m} \wedge \bigl(|w|^2 x_+ x_- = 1 \implies |w| \ge 2\bigr) && [\text{T.FR.4.3}, \text{T.HD.11.1}] \\
\frac{x_-^2}{x_+^2} = \Bigl(\frac{4\varepsilon_q}{1 - 4\varepsilon_q}\Bigr)^2 &\implies \Bigl( \frac{\mathcal{W}_{\mathrm{ann}}}{\mathcal{W}_{\mathrm{ch}}} \lesseqgtr 1 \iff 4\varepsilon_q \lesseqgtr 1 - 4\varepsilon_q \iff \varepsilon_q \lesseqgtr \frac{1}{8} \Bigr) && [\text{D.HD.12.1}, \text{M.FR.1.1}] \\
\{(q_1, q_2) \in \{-1,0,+1\}^2 : q_1 + q_2 = 0\} &= \{(-1, +1), (0, 0), (+1, -1)\} && [\text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.12.3 [\Theta,\Delta(m),\mu_{\mathrm{pole}}^2]
Stmt: \Bigl( \Theta = 2k = 4j \wedge \bigl|\{k, k - 2, \dots, -k\}\bigr| = 2j + 1 \wedge \forall m \in \{k, k - 2, \dots, -k\} : \Delta(m) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\Theta_R}{2}\Bigr) \in [0, 4] \wedge 0 \le \hat{\mu}'^2 \Delta(m) \le 4\hat{\mu}'^2 \Bigr) \wedge \Bigl( \bigl(0 \in \{k, k - 2, \dots, -k\} \iff k \in 2\mathbb{Z} \iff \varepsilon(c) = +1\bigr) \wedge \Delta(0) = 0 \Bigr) \wedge \Bigl( \bigl(\mathfrak{h} \mapsto \lambda\mathfrak{h}\ ds^2 \mapsto ds^2 \implies k \mapsto \lambda^{-2} k \wedge \Theta_R \mapsto \Theta_R\bigr) \wedge \Bigl(\hat{\mu}'^2 \frac{\Theta_R^2}{4} = \hat{\mu}^2 \ell_c^2 G(c) \wedge [\hat{\mu}'^2] = +1 \wedge [\hat{\mu}^2] = +2 \wedge [\Theta_R] = 0 \implies [\ell_c^2 G(c)] = -1\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\Theta = 2k \wedge j = \frac{k}{2} \implies \Theta = 4j \wedge \bigl|\{k, k-2, \dots, -k\}\bigr| = k + 1 = 2j + 1 && [\text{T.FR.1.3}, \text{M.FR.1.1}] \\
\Delta(m) = 2 - 2\cos\Bigl(\frac{m\Theta_R}{2}\Bigr) = 2 - 2 T_{|m|}\Bigl(\cos\frac{\Theta_R}{2}\Bigr) \in [0, 4] &\implies 0 \le \hat{\mu}'^2 \Delta(m) \le 4\hat{\mu}'^2 && [\text{D.HD.12.1}, \text{T.HD.8.2}] \\
\bigl(\exists r \in \tau : k - 2r = 0 \iff k \in 2\mathbb{Z} \iff (-1)^k = +1\bigr) &\wedge \Delta(0) = 2 - 2 T_0 = 0 && [\text{T.HD.11.2}, \text{M.FR.1.1}] \\
\Theta \mathfrak{h}^2 = \oint ds^2 \implies (\mathfrak{h} \mapsto \lambda\mathfrak{h} \implies k \mapsto \lambda^{-2} k) &\wedge [\ell_c^2 G(c)] = [\hat{\mu}'^2] + 2[\Theta_R] - [\hat{\mu}^2] = 1 + 0 - 2 = -1 && [\text{T.BO.0.10}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.HD.13.1 [\mathcal{H}_n,\hat{P}_\sigma,\Pi_k]
Type: \mathcal{H}_n : \mathbf{Set} \wedge \hat{P}_\sigma \in \mathrm{U}\bigl((\mathbb{C}^d)^{\otimes n}\bigr) \wedge \Pi_k \in \mathfrak{H}\bigl((\mathbb{C}^2)^{\otimes k}\bigr)
Sema:
\mathcal{H}_n(c_1, \dots, c_n) := \bigotimes_{a=1}^{n}\bigl(\mathcal{H}_\omega(c_a) \otimes \Psi(c_a)\bigr) \wedge \hat{P}_\sigma(v_1 \otimes \dots \otimes v_n) := v_{\sigma^{-1}(1)} \otimes \dots \otimes v_{\sigma^{-1}(n)} \wedge \Pi_k := \frac{1}{k!}\sum_{\sigma \in S_k} \hat{P}_\sigma
Basis: \text{D.BT.0.3}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.1.8}, \text{D.BO.3.1}, \text{D.FR.0.6}, \text{D.FR.1.2}, \text{D.FR.6.1}

T.HD.13.1 [\mathcal{H}_n,\hat{P}_\sigma,\varepsilon]
Stmt: \Bigl( \dim \mathcal{H}_n(c_1, \dots, c_n) = 2^n \prod_{a=1}^{n}(|k_a| + 1) \wedge \forall \sigma, \tau \in S_n : \hat{P}_\sigma \hat{P}_\tau = \hat{P}_{\sigma\tau} \wedge \operatorname{Tr}\bigl(\hat{P}_\sigma\big|_{(\mathbb{C}^d)^{\otimes n}}\bigr) = d^{c(\sigma)} \Bigr) \wedge \Bigl( \dim\wedge^3(\mathbb{C}^2) = 0 \wedge \dim\wedge^3(\mathbb{C}^3) = 1 \wedge \dim\bigl((\mathbb{C}^3)^{\otimes 4}\bigr)^{\mathfrak{sl}(3)} = 0 \wedge \forall \sigma \in S_3 : D_{\mathrm{col}}(\sigma)|\varepsilon\rangle = \operatorname{sgn}(\sigma)|\varepsilon\rangle \Bigr) \wedge \Bigl( \forall k_1, \dots, k_n \in \tau : k_\Gamma := \sum_{a=1}^{n} k_a \implies \varepsilon(\Gamma) := (-1)^{|k_\Gamma|} = \prod_{a=1}^{n}(-1)^{|k_a|} = \prod_{a=1}^{n}\varepsilon(c_a) \Bigr)
Proof:
\[\begin{aligned}
\dim \mathcal{H}_\omega = 2 \wedge \dim \Psi(c_a) = |k_a| + 1 &\implies \dim \mathcal{H}_n = 2^n \prod_{a=1}^{n}(|k_a| + 1) && [\text{D.HD.13.1}, \text{T.HD.11.2}] \\
\hat{P}_\sigma\bigl(e_{i_1} \otimes \dots \otimes e_{i_n}\bigr) = e_{i_1} \otimes \dots \otimes e_{i_n} &\iff \forall j : i_{\sigma(j)} = i_j \implies \operatorname{Tr}\bigl(\hat{P}_\sigma\big|_{(\mathbb{C}^d)^{\otimes n}}\bigr) = d^{c(\sigma)} && [\text{D.HD.13.1}, \text{M.BO.1.1}, \text{M.BT.3.1}] \\
\dim\wedge^3(\mathbb{C}^d) = \binom{d}{3} \wedge \bigl(a + b + c = 4 \wedge a = b = c \implies \bot\bigr) &\implies \dim\wedge^3(\mathbb{C}^2) = 0 \wedge \dim\wedge^3(\mathbb{C}^3) = 1 \wedge \dim\bigl((\mathbb{C}^3)^{\otimes 4}\bigr)^{\mathfrak{sl}(3)} = 0 && [\text{M.BO.1.2}, \text{M.BO.1.1}] \\
\varepsilon_{\sigma(i)\sigma(j)\sigma(k)} = \operatorname{sgn}(\sigma)\varepsilon_{ijk} &\wedge (-1)^{\sum_{a=1}^{n} k_a} = \prod_{a=1}^{n}(-1)^{k_a} && [\text{T.BO.1.4}, \text{T.HD.11.2}] \quad \blacksquare
\end{aligned}\]

T.HD.13.2 [\varepsilon_M,\varepsilon_B,\Pi_k]
Stmt: \Bigl( \forall k \in \tau, \forall d_P \in \tau : k_M := 2k + d_P \implies \varepsilon_M = (-1)^{d_P} \wedge \bigl(d_P = 0 \implies \varepsilon_M = +1 \wedge j_M = k \in \tau\bigr) \wedge \bigl(k_M' := k - k = 0 \implies \varepsilon_M' = +1\bigr) \Bigr) \wedge \Bigl( k_B := k_1 + k_2 + k_3 \implies \bigl(\varepsilon_B = -1 \iff \bigl|\{a \in \{1,2,3\} : k_a \in 2\mathbb{Z} + 1\}\bigr| \in \{1, 3\}\bigr) \wedge \bigl(k_1 = k_2 = k_3 = 1 \implies k_B = 3 \wedge j_B = \tfrac{3}{2} \wedge \varepsilon_B = -1\bigr) \Bigr) \wedge \Bigl( \Pi_k^2 = \Pi_k \wedge \operatorname{rk}\Pi_k = k + 1 \wedge \operatorname{im}\Pi_k = \mathrm{Sym}^k(\mathbb{C}^2) \wedge \forall U \in \mathrm{SU}(2) : [U^{\otimes k}, \Pi_k] = 0 \wedge \operatorname{Tr}\bigl(\Pi_k\,\mathrm{diag}(z, z^{-1})^{\otimes k}\bigr) = \sum_{r=0}^{k} z^{k - 2r} \Bigr)
Proof:
\[\begin{aligned}
(-1)^{2k + d_P} = (-1)^{2k}(-1)^{d_P} = (-1)^{d_P} &\wedge (-1)^0 = +1 && [\text{T.HD.13.1}, \text{M.FR.1.1}] \\
(-1)^{k_1 + k_2 + k_3} = -1 &\iff k_1 + k_2 + k_3 \in 2\mathbb{Z} + 1 \iff \bigl|\{a : k_a \in 2\mathbb{Z} + 1\}\bigr| \in \{1, 3\} && [\text{T.HD.13.1}, \text{M.HD.8.1}] \\
\Pi_k^2 = \frac{1}{(k!)^2}\sum_{\sigma, \tau \in S_k} \hat{P}_{\sigma\tau} = \Pi_k &\wedge \operatorname{im}\Pi_k = \mathrm{Sym}^k(\mathbb{C}^2) \implies \operatorname{rk}\Pi_k = k + 1 && [\text{D.HD.13.1}, \text{M.BO.1.2}, \text{M.BT.3.1}] \\
\forall \sigma \in S_k : [U^{\otimes k}, \hat{P}_\sigma] = 0 &\implies [U^{\otimes k}, \Pi_k] = 0 \wedge \operatorname{Tr}\bigl(\Pi_k\,\mathrm{diag}(z, z^{-1})^{\otimes k}\bigr) = \sum_{r=0}^{k} z^{k - 2r} && [\text{D.HD.13.1}, \text{M.BO.1.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

D.HD.14.1 [\mathrm{tw},\mathcal{N}_{k,E},R_{\mathrm{mom}},\Phi_2,\widehat{\mathcal{V}}_{\mathrm{sup}},\mathcal{M}_{\mathrm{pair}},\sigma_{\mathrm{pair}},\sigma_{\mathrm{ann}}]
Type: \mathrm{tw} : \mathcal{D}_1(\mathbb{C}^4) \to \mathcal{D}_1(\mathbb{C}^4) \wedge \mathcal{N}_{k,E}, \Phi_2, F_{\gamma\gamma}, F_{\mathrm{pair}}, \mathcal{M}_{\mathrm{pair}}, \mathcal{M}_{\mathrm{ann}}, \sigma_{\mathrm{pair}}, \sigma_{\mathrm{ann}} \in \mathbb{R} \wedge R_{\mathrm{mom}} : \mathbb{C} \times \mathbb{R}^3 \rightharpoonup \mathbb{C} \wedge \widehat{\mathcal{V}}_{\mathrm{sup}} \in M_4(\mathbb{R})
Sema:
\mathrm{tw}(\rho) := \int_{\mathrm{SU}(2)} (U \otimes U)\rho(U \otimes U)^\dagger\, d\mu_\star(U) \wedge \mathcal{N}_{k,E} := \sqrt{1 - \frac{G_E}{4\pi k}} \wedge R_{\mathrm{mom}}(z; \mathbf{p}) := \Bigl[(p_0 - \mathcal{N}^i p_i)^2 - \mathcal{N}^2(m^2 + \gamma^{ij} p_i p_j)\Bigr]^{-1}\Big|_{p_0 = -z} \wedge \Phi_2(z; m, \mathcal{N}) := \frac{\sqrt{z^2 - 4\mathcal{N}^2 m^2}}{8\pi \mathcal{N}^3 z} \wedge F_{\gamma\gamma} := \frac{2 z^2}{\mathcal{N}^2} \wedge F_{\mathrm{pair}} := \frac{2 z\sqrt{z^2 - 4\mathcal{N}^2 m^2}}{\mathcal{N}^2} \wedge \widehat{\mathcal{V}}_{\mathrm{sup}} := e_{\mathrm{run}}^2(\hat{J}_+ \otimes \hat{J}_+) \wedge \mathcal{M}_{\mathrm{pair}} := e_{\mathrm{run}}^2 q^2 x_+^2 \chi \wedge \mathcal{M}_{\mathrm{ann}} := e_{\mathrm{run}}^2 q^2 x_-^2 \chi \wedge \sigma_{\mathrm{pair}} := \frac{|\mathcal{M}_{\mathrm{pair}}|^2 \Phi_2(z; 2\mu_{\mathrm{hid}}, \mathcal{N})}{F_{\gamma\gamma}} \wedge \sigma_{\mathrm{ann}} := \frac{|\mathcal{M}_{\mathrm{ann}}|^2 \Phi_2(z; 0, \mathcal{N})}{F_{\mathrm{pair}}(z; 2\mu_{\mathrm{hid}}, \mathcal{N})}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.1}, \text{D.BT.3.3}, \text{D.QB.0.4}, \text{D.QB.0.5}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.FR.0.2}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.9.1}

T.HD.14.1 [\mathrm{tw},\delta K,\mathcal{N}_{k,E}]
Stmt: \Bigl( \forall \rho \in \mathcal{D}_1^+(\mathbb{C}^4) : \delta K := -\ln\tilde{\mathcal{T}}_\gamma(\rho) + \ln\rho = \gamma\rho + (\ln Z_\gamma(\rho)) I_4 \wedge \bigl(\delta K = 0 \iff \rho = \rho_\circ\bigr) \Bigr) \wedge \Bigl( \mathrm{tw}(\rho) = \frac{\mathfrak{T}(\Pi_{\mathcal{R}}\rho)}{3}\Pi_{\mathcal{R}} + \mathfrak{T}(\Pi_{\mathcal{V}}\rho)\Pi_{\mathcal{V}} \wedge \bigl\{ \rho \in \mathcal{D}_1^+(\mathbb{C}^4) : \tilde{\mathcal{T}}_\gamma(\rho) = \rho \wedge \mathrm{tw}(\rho) = \rho \bigr\} = \{\rho_\circ\} \Bigr) \wedge \Bigl( \mathcal{N}_{k,E}^2 = 1 - \frac{G_E}{4\pi k} = 1 - \frac{\mathfrak{h} E_{\mathrm{int}}}{2r} = 1 - \frac{r_s}{r} \wedge \Bigl(\mathcal{N}_{k,E}^2 \ge 0 \iff k \ge \frac{E_{\mathrm{int}}^2 \ln 2}{2}\Bigr) \wedge \Bigl(\forall E_{\mathrm{int}} \ge 2 : 1 - \frac{E_{\mathrm{int}}^2 \ln 2}{2} < 0 \wedge 1 - \frac{3 E_{\mathrm{int}}^2 \ln 2}{4} < 0\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\ln\frac{\lambda_i e^{-\gamma\lambda_i}}{Z_\gamma} = \ln\lambda_i - \gamma\lambda_i - \ln Z_\gamma &\implies \delta K = \gamma\rho + (\ln Z_\gamma) I_4 \wedge \bigl(\delta K = 0 \iff \forall i,j : \lambda_i = \lambda_j \iff \rho = \tfrac{1}{4} I_4\bigr) && [\text{D.QB.2.1}, \text{T.QB.2.2}, \text{M.QB.2.2}] \\
\mathbb{C}^2 \otimes \mathbb{C}^2 = \vee^2(\mathbb{C}^2) \oplus \wedge^2(\mathbb{C}^2) \wedge \vee^2(\mathbb{C}^2) \cong \mathbf{3} \wedge \wedge^2(\mathbb{C}^2) \cong \mathbf{1} &\implies \mathrm{tw}(\rho) = \frac{\mathfrak{T}(\Pi_{\mathcal{R}}\rho)}{3}\Pi_{\mathcal{R}} + \mathfrak{T}(\Pi_{\mathcal{V}}\rho)\Pi_{\mathcal{V}} && [\text{T.QB.0.4}, \text{M.BT.3.3}] \\
\frac{x}{3} = 1 - x \iff x = \frac{3}{4} &\implies \bigl\{\rho : \tilde{\mathcal{T}}_\gamma(\rho) = \rho \wedge \mathrm{tw}(\rho) = \rho\bigr\} = \{\rho_\circ\} && [\text{D.HD.14.1}, \text{M.FR.1.1}] \\
\frac{G_E}{4\pi k} = \frac{2\pi E_{\mathrm{int}}^2\ln 2}{4\pi(r E_{\mathrm{int}}\ln 2 / \mathfrak{h})} = \frac{\mathfrak{h} E_{\mathrm{int}}}{2r} = \frac{r_s}{r} &\wedge \forall E_{\mathrm{int}} \ge 2 : \frac{E_{\mathrm{int}}^2 \ln 2}{2} \ge 2\ln 2 = \ln 4 > 1 && [\text{D.HD.2.1}, \text{D.HD.9.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.14.2 [F_{(\mathrm{iii})},\mathsf{g}]
Stmt: \Bigl( F_{(\mathrm{iii})}(\mathsf{g}) := \frac{1}{1 + G_E + a G_E \mathsf{g}} \wedge a > 0 \wedge G_E > 0 \wedge \mathsf{g}_{\mathrm{fp}} = F_{(\mathrm{iii})}(\mathsf{g}_{\mathrm{fp}}) > 0 \implies 0 < \mathsf{g}_{\mathrm{fp}} < \frac{1}{1 + G_E} \wedge \bigl|F_{(\mathrm{iii})}'(\mathsf{g}_{\mathrm{fp}})\bigr| = a G_E \mathsf{g}_{\mathrm{fp}}^2 = 1 - (1 + G_E)\mathsf{g}_{\mathrm{fp}} \in (0, 1) \Bigr) \wedge \Bigl( a \mathsf{g}_{\mathrm{fp}} < \frac{a}{1 + G_E} < a < a(1 + G_E) \Bigr) \wedge \Bigl( \mathsf{g}(G_E) = \frac{1}{1 + G_E} \implies e_{\mathrm{run}}(r, E) = e_0\Bigl[\frac{\mathcal{N}_{k,E}\, f_{\mathrm{EM}}(k)}{1 + G_E}\Bigr]^{1/2} \wedge \lim_{k \to \infty} e_{\mathrm{run}}(r, E) = \frac{e_0}{\sqrt{1 + G_E}} \Bigr)
Proof:
\[\begin{aligned}
(1 + G_E)^2\bigl((1 + G_E)^2 + 4 a G_E\bigr) < \bigl((1 + G_E)^2 + 2 a G_E\bigr)^2 \iff 0 < 4 a^2 G_E^2 &\implies 0 < \mathsf{g}_{\mathrm{fp}} < \frac{1}{1 + G_E} && [\text{T.HD.10.2}, \text{M.FR.1.1}] \\
1 + G_E + a G_E \mathsf{g}_{\mathrm{fp}} = \frac{1}{\mathsf{g}_{\mathrm{fp}}} &\implies \bigl|F_{(\mathrm{iii})}'(\mathsf{g}_{\mathrm{fp}})\bigr| = a G_E \mathsf{g}_{\mathrm{fp}}^2 = 1 - (1 + G_E)\mathsf{g}_{\mathrm{fp}} \in (0, 1) && [\text{T.HD.10.2}, \text{M.QB.2.2}] \\
0 < \mathsf{g}_{\mathrm{fp}} < \frac{1}{1 + G_E} < 1 < 1 + G_E &\implies a\mathsf{g}_{\mathrm{fp}} < \frac{a}{1 + G_E} < a < a(1 + G_E) && [\text{M.FR.1.1}] \\
\lim_{k \to \infty} \mathcal{N}_{k,E} = \lim_{k \to \infty} f_{\mathrm{EM}}(k) = 1 &\implies \lim_{k \to \infty} e_{\mathrm{run}}(r, E) = \frac{e_0}{\sqrt{1 + G_E}} && [\text{D.HD.9.1}, \text{T.HD.14.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.HD.14.3 [R_{\mathrm{mom}},\sigma_{\mathrm{pair}},\sigma_{\mathrm{ann}}]
Stmt: \Bigl( R_{\mathrm{mom}}(z; \mathbf{p})^{-1} = 0 \iff g^{\mu\nu} p_\mu p_\nu = -m^2 \wedge \bigl(\alpha(p_0 - \mathcal{N}^i p_i)^2 + \beta \mathcal{N}^2(m^2 + p^2) + \delta = 0 \iff g^{\mu\nu} p_\mu p_\nu = -m^2\bigr) \wedge \bigl(\mathcal{N} = 1 \wedge \mathcal{N}^i = 0 \implies \alpha = 1\bigr) \implies (\alpha, \beta, \delta) = (1, -1, 0) \Bigr) \wedge \Bigl( \widehat{\mathcal{V}}_{\mathrm{sup}}^2 = 0 \wedge \sigma_{\mathrm{pair}} = \frac{e_0^4 q^4 x_+^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z^3 (1 + G_E)^2}\sqrt{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2} \wedge \sigma_{\mathrm{ann}} = \frac{e_0^4 q^4 x_-^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z (1 + G_E)^2 \sqrt{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2}} \Bigr) \wedge \Bigl( \frac{\sigma_{\mathrm{ann}}}{\sigma_{\mathrm{pair}}} = \Bigl(\frac{x_-}{x_+}\Bigr)^4 \frac{z^2}{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2} \wedge \bigl([\sigma_{\mathrm{pair}}] = [\sigma_{\mathrm{ann}}] = -1\bigr) \Bigr)
Proof:
\[\begin{aligned}
(p_0 - \mathcal{N}^i p_i)^2 = \mathcal{N}^2(m^2 + p^2) \iff g^{\mu\nu} p_\mu p_\nu = -m^2 &\implies (\alpha, \beta, \delta) = (1, -1, 0) && [\text{D.HD.14.1}, \text{T.HD.4.1}] \\
\hat{J}_+^2 = 0 &\implies \widehat{\mathcal{V}}_{\mathrm{sup}}^2 = e_{\mathrm{run}}^4 (\hat{J}_+^2 \otimes \hat{J}_+^2) = 0 && [\text{D.HD.14.1}, \text{T.HD.12.1}] \\
\frac{\Phi_2(z; 2\mu_{\mathrm{hid}}, \mathcal{N})}{F_{\gamma\gamma}} = \frac{\sqrt{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2}}{16\pi \mathcal{N} z^3} \wedge |\mathcal{M}_{\mathrm{pair}}|^2 = \frac{e_0^4 q^4 x_+^4 \chi \mathcal{N}^2 f_{\mathrm{EM}}^2}{(1 + G_E)^2} &\implies \sigma_{\mathrm{pair}} = \frac{e_0^4 q^4 x_+^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z^3 (1 + G_E)^2}\sqrt{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2} && [\text{D.HD.14.1}, \text{T.HD.14.2}] \\
\frac{\Phi_2(z; 0, \mathcal{N})}{F_{\mathrm{pair}}(z; 2\mu_{\mathrm{hid}}, \mathcal{N})} = \frac{1}{16\pi \mathcal{N} z\sqrt{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2}} &\implies \sigma_{\mathrm{ann}} = \frac{e_0^4 q^4 x_-^4 \chi \mathcal{N} f_{\mathrm{EM}}^2}{16\pi z (1 + G_E)^2 \sqrt{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2}} && [\text{D.HD.14.1}, \text{T.HD.14.2}] \\
\frac{\sigma_{\mathrm{ann}}}{\sigma_{\mathrm{pair}}} = \Bigl(\frac{x_-}{x_+}\Bigr)^4 \frac{z^2}{z^2 - 16\mathcal{N}^2 \mu_{\mathrm{hid}}^2} &\wedge [\sigma] = [z^{-2}] = -1 && [\text{T.BO.0.10}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.14.4 [\mathcal{N}_{k,E},\varpi_A,\varepsilon_q,r_s]
Stmt: \Bigl( \mathcal{N}_{k,E}^2 = 1 - \frac{r_s}{r} \wedge \varpi_A = 1 - 4\varepsilon_q \implies \Bigl( \mathcal{N}_{k,E}^2 = \varpi_A \iff \frac{r_s}{r} = 4\varepsilon_q \Bigr) \Bigr) \wedge \Bigl( \mathcal{N}_{k,E}^2 \ge 0 \iff \varepsilon_q \le \tfrac{1}{4} \iff r \ge r_s \Bigr) \wedge \Bigl( \forall A \in \mathfrak{I}_{\mathbf{F}} : \bigl( \mathcal{N}_{k,E}^2 < 0 \iff \varpi_A < 0 \iff \varrho_A = 1 \bigr) \Bigr) \wedge \Bigl( \mathcal{N}_{k,E}^2 = 0 \iff \varepsilon_q = \tfrac{1}{4} \Bigr)
Proof:
\[\begin{aligned}
\mathcal{N}_{k,E}^2 = 1 - \frac{G_E}{4\pi k} = 1 - \frac{\mathfrak{h} E_{\mathrm{int}}}{2r} &\implies \mathcal{N}_{k,E}^2 = 1 - \frac{r_s}{r} && [\text{D.HD.2.1}, \text{T.HD.14.1}] \\
\varpi_A := \cos\theta_A = 1 - 4\varepsilon_q &\implies \bigl( \mathcal{N}_{k,E}^2 = \varpi_A \iff 1 - \frac{r_s}{r} = 1 - 4\varepsilon_q \iff \frac{r_s}{r} = 4\varepsilon_q \bigr) && [\text{D.FR.8.1}] \\
\mathcal{N}_{k,E}^2 \ge 0 \iff k \ge \frac{E_{\mathrm{int}}^2 \ln 2}{2} \wedge k = \frac{r E_{\mathrm{int}} \ln 2}{\mathfrak{h}} &\implies \bigl( \mathcal{N}_{k,E}^2 \ge 0 \iff r \ge \frac{\mathfrak{h} E_{\mathrm{int}}}{2} = r_s \iff 1 - 4\varepsilon_q \ge 0 \iff \varepsilon_q \le \tfrac{1}{4} \bigr) && [\text{T.HD.14.1}, \text{D.HD.2.1}, \text{D.FR.8.1}] \\
\varpi_A < 0 \iff \varrho_A = 1 \wedge \mathcal{N}_{k,E}^2 = \varpi_A &\implies \bigl( \mathcal{N}_{k,E}^2 < 0 \iff \varrho_A = 1 \bigr) && [\text{T.FR.8.3}, \text{T.HD.14.1}] \\
\mathcal{N}_{k,E}^2 = 0 \iff r = r_s \wedge \mathcal{N}_{k,E}^2 = 1 - 4\varepsilon_q &\implies \bigl( \mathcal{N}_{k,E}^2 = 0 \iff \varepsilon_q = \tfrac{1}{4} \bigr) && [\text{T.HD.14.1}, \text{D.FR.8.1}] \quad \blacksquare
\end{aligned}

T.HD.14.5 [m_{|\mathbb{C}|},\Omega,\mathfrak{h},E_{\mathcal{R}}]
Stmt: \Bigl( m_{|\mathbb{C}|} = \frac{\ln 2}{\mathfrak{h}}\sum_{e \in E_{\mathcal{R}}} \Omega(e)^2 \Bigr) \wedge \Bigl( 1 - \frac{1}{|E_{\mathcal{R}}|}\sum_{e \in E_{\mathcal{R}}} \Omega(e)^2 = 4\varepsilon_q = \frac{r_s}{r} \Bigr) \wedge \Bigl( \forall e \in E_{\mathcal{R}} : \Omega(e)^2 = \varpi_A \implies \Bigl( \frac{1}{|E_{\mathcal{R}}|}\sum_{e \in E_{\mathcal{R}}} \Omega(e)^p = \varpi_A \implies p = 2 \Bigr) \Bigr) \wedge \Bigl( \forall e \in E_{\mathcal{R}} : \varepsilon_q(e) \in \{ \varepsilon_q^{\mathrm{fam}}, \varepsilon_q^{\mathrm{amb}}(e) \} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{h}(e) := \Omega(e)\,\mathfrak{h} \wedge [\Omega] = 0 &\implies \Bigl[ \frac{\ln 2}{\mathfrak{h}}\sum_{e \in E_{\mathcal{R}}} \Omega(e)^2 \Bigr] = \tfrac{1}{2} = [m_{|\mathbb{C}|}] && [\text{D.QB.1.1}, \text{D.BO.7.3}] \\
\Omega^2 = \varpi_A = 1 - 4\varepsilon_q \wedge \frac{r_s}{r} = 4\varepsilon_q &\implies 1 - \frac{1}{|E_{\mathcal{R}}|}\sum_{e \in E_{\mathcal{R}}} \Omega(e)^2 = 4\varepsilon_q = \frac{r_s}{r} && [\text{T.HD.14.4}, \text{D.FR.8.1}] \\
\varepsilon_q^{\mathrm{fam}} := \varepsilon_q \wedge \varepsilon_q^{\mathrm{real}} := \varepsilon_q^{\mathrm{amb}} &\implies \varepsilon_q(e) \in \{ \varepsilon_q^{\mathrm{fam}}, \varepsilon_q^{\mathrm{amb}}(e) \} && [\text{D.FR.8.3}, \text{D.FR.8.5}] \\
\forall e \in E_{\mathcal{R}} : \Omega(e)^2 = \varpi_A &\implies \frac{1}{|E_{\mathcal{R}}|}\sum_{e \in E_{\mathcal{R}}} \Omega(e)^p = \varpi_A^{p/2} \implies \bigl( \varpi_A^{p/2} = \varpi_A \wedge \varpi_A \notin \{0, 1\} \implies p = 2 \bigr) && [\text{T.HD.14.4}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}

T.HD.14.6 [E_{\mathrm{int}},E_{\mathrm{int}}^{\mathrm{cryst}},C_{\mathfrak{q}},\varrho_{J^\pm},V(K_4)]
Stmt: \Bigl( \varrho_{J^+} + \varrho_{J^-} = 3 + 3 = 6 = E_{\mathrm{int}} \Bigr) \wedge \Bigl( \frac{1}{24\,E_{\mathrm{int}}^{\mathrm{cryst}}} = \frac{1}{144} \Bigr) \wedge \Bigl( C_{\mathfrak{q}} = 2^{|V(K_4)|} = 2^4 = 4^2 = \dim_{\mathbb{R}}\mathfrak{H}(\mathcal{H}_{pq}) = \mathsf{n}^{(\varepsilon)} = \dim\mathcal{K}_1 = 16 \Bigr) \wedge \Bigl( \bigl( 2^n = n^2 \wedge n \ge 3 \bigr) \implies n = 4 \Bigr)
Proof:
\[\begin{aligned}
\varrho_{J^+} = 3 \wedge \varrho_{J^-} = 3 &\implies \varrho_{J^+} + \varrho_{J^-} = 3 + 3 = 6 = E_{\mathrm{int}} && [\text{T.BO.8.1}] \\
\frac{1}{8\mathcal{N}w\mathsf{g}} = \frac{1}{144} = \frac{1}{24 E_{\mathrm{int}}^{\mathrm{cryst}}} \wedge \mathcal{N}w\mathsf{g} = 18 &\implies \frac{1}{24\,E_{\mathrm{int}}^{\mathrm{cryst}}} = \frac{1}{144} && [\text{T.HD.9.9}] \\
|V(K_4)| = 4 \wedge C_{\mathfrak{q}} = \dim_{\mathbb{R}}\mathfrak{H}(\mathcal{H}_{pq}) &\implies C_{\mathfrak{q}} = 2^{|V(K_4)|} = 2^4 = 4^2 = \dim_{\mathbb{R}}\mathfrak{H}(\mathcal{H}_{pq}) = \mathsf{n}^{(\varepsilon)} = 16 && [\text{T.BT.3.2}, \text{T.FR.7.4}, \text{T.FR.7.5}, \text{D.BT.3.5}] \\
n \ge 3 \wedge 2^n = n^2 \implies n = 4 && [\text{M.QB.2.2}] \quad \blacksquare
\end{aligned}

T.HD.14.7 [\varTheta_\star,\Omega,\varepsilon_q,\varTheta_\star^{(0)}]
Stmt: \Bigl( \varTheta_\star(x) := \Omega(x)^2\,\varTheta_\star^{(0)} \wedge \Omega^2 = \varpi_A = 1 - 4\varepsilon_q \implies \varTheta_\star = \bigl(1 - 4\varepsilon_q\bigr)\varTheta_\star^{(0)} \Bigr) \wedge \Bigl( \varepsilon_q = 0 \implies \varTheta_\star = \varTheta_\star^{(0)} \wedge \Omega = 1 \Bigr) \wedge \Bigl( 0 \le \varepsilon_q \le \tfrac{1}{4} \implies \varTheta_\star^{(0)} \ge \varTheta_\star \ge 0 \Bigr)
Proof:
\[\begin{aligned}
\varTheta_\star(x) := \Omega(x)^2\,\varTheta_\star^{(0)} \wedge \Omega^2 = \varpi_A := 1 - 4\varepsilon_q &\implies \varTheta_\star = \bigl(1 - 4\varepsilon_q\bigr)\varTheta_\star^{(0)} && [\text{D.QB.1.5}, \text{T.HD.14.5}, \text{D.FR.8.1}] \\
\varepsilon_q = 0 \implies \varpi_A = 1 \implies \Omega^2 = 1 &\implies \varTheta_\star = \varTheta_\star^{(0)} && [\text{T.HD.14.5}, \text{D.FR.8.1}, \text{D.QB.1.5}] \\
\varTheta_\star = \bigl(1 - 4\varepsilon_q\bigr)\varTheta_\star^{(0)} \wedge 0 \le \varepsilon_q \le \tfrac{1}{4} &\implies \bigl(1 - 4\varepsilon_q\bigr) \in [0, 1] \implies \varTheta_\star^{(0)} \ge \varTheta_\star \ge 0 && [\text{D.QB.1.5}, \text{T.HD.14.5}, \text{D.FR.8.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}

T.HD.14.8 [G_N,\Omega,\mathfrak{h}]
Stmt: \Bigl( G_N := \frac{\mathfrak{h}^2}{4\ln 2} \wedge G(e) := \frac{\mathfrak{h}(e)^2}{4\ln 2} \implies G(e) = \Omega(e)^2\,G_N \Bigr) \wedge \Bigl( \varTheta_\star(x) = \Omega(x)^2\,\varTheta_\star^{(0)} \wedge G(e) = \Omega(e)^2\,G_N \implies \frac{G(e)}{G_N} = \frac{\varTheta_\star(x)}{\varTheta_\star^{(0)}} \Bigr) \wedge \bigl( [G(e)] = [G_N] = [\kappa^2] = -1 \bigr) \wedge \Bigl( \Omega(e)^2 = 1 - 4\varepsilon_q^{\mathrm{amb}}(e) \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{h}(e) := \Omega(e)\,\mathfrak{h} &\implies G(e) := \frac{\mathfrak{h}(e)^2}{4\ln 2} = \frac{\Omega(e)^2\,\mathfrak{h}^2}{4\ln 2} = \Omega(e)^2\,G_N && [\text{D.QB.1.1}] \\
\varTheta_\star(x) := \Omega(x)^2\,\varTheta_\star^{(0)} \wedge G(e) = \Omega(e)^2\,G_N &\implies \frac{G(e)}{G_N} = \Omega(e)^2 = \frac{\varTheta_\star(x)}{\varTheta_\star^{(0)}} && [\text{D.QB.1.5}, \text{T.HD.14.7}] \\
\Omega(e)^2 = 1 - 4\varepsilon_q^{\mathrm{amb}}(e) \wedge \varTheta_\star = \bigl(1 - 4\varepsilon_q^{\mathrm{amb}}(e)\bigr)\varTheta_\star^{(0)} &\implies G(e) = \Bigl( 1 - 4\varepsilon_q^{\mathrm{amb}}(e) \Bigr)G_N && [\text{D.FR.8.5}, \text{T.HD.14.7}] \\
[\mathfrak{h}(e)] = -\tfrac{1}{2} \wedge [\Omega] = 0 &\implies [G(e)] = [\mathfrak{h}(e)^2] = -1 = [G_N] = [\kappa^2] && [\text{D.QB.1.1}] \quad \blacksquare
\end{aligned}

T.HD.14.9 [\mathfrak{h},\Omega,\varepsilon_q]
Stmt: \Bigl( \mathfrak{h}(e) := \Omega(e)\,\mathfrak{h} \wedge \Omega^2 = 1 - 4\varepsilon_q \implies \mathfrak{h}(e) = \sqrt{1 - 4\varepsilon_q(e)}\,\mathfrak{h} \Bigr) \wedge \Bigl( \varepsilon_q = 0 \implies \mathfrak{h}(e) = \mathfrak{h} \wedge \varepsilon_q \to \tfrac{1}{4} \implies \mathfrak{h}(e) \to 0 \Bigr) \wedge \Bigl( \varepsilon_q(e) = \varepsilon_q^{\mathrm{amb}}(e) \Bigr) \wedge \Bigl( \delta_\ell = \frac{2}{9} \implies \varpi_A(\mathrm{Or}(0)) > 0 \wedge \varpi_A(\mathrm{Or}(1)) < 0 \wedge \varpi_A(\mathrm{Or}(2)) < 0 \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{h}(e) := \Omega(e)\,\mathfrak{h} \wedge \Omega^2 = \varpi_A := 1 - 4\varepsilon_q &\implies \mathfrak{h}(e) = \sqrt{1 - 4\varepsilon_q(e)}\,\mathfrak{h} && [\text{D.QB.1.1}, \text{T.HD.14.5}] \\
\varepsilon_q = 0 \implies \Omega = 1 &\implies \mathfrak{h}(e) = \mathfrak{h} && [\text{T.HD.14.7}, \text{T.HD.14.5}] \\
\varpi_A = 1 - 4\varepsilon_q \wedge \varepsilon_q = \varepsilon_q^{(j)} = \frac{1 - \cos\Theta_j}{4} &\implies \varpi_A(\mathrm{Or}(j)) = \cos\Theta_j && [\text{D.FR.8.1}, \text{D.FR.8.3}, \text{D.FR.8.4}] \\
\Theta_j := \arccos\bigl( \cos\theta_j(\delta_\ell) \bigr) \wedge \theta_0(\delta_\ell) \in \Bigl( 0, \frac{\pi}{2} \Bigr) \wedge \theta_1(\delta_\ell) \in \Bigl( \frac{\pi}{2}, \frac{3\pi}{2} \Bigr) \wedge \theta_2(\delta_\ell) \in \Bigl( \pi, \frac{3\pi}{2} \Bigr) &\implies \varpi_A(\mathrm{Or}(0)) > 0 \wedge \varpi_A(\mathrm{Or}(1)) < 0 \wedge \varpi_A(\mathrm{Or}(2)) < 0 && [\text{D.FR.8.4}, \text{D.FR.8.1}, \text{T.FR.5.3}] \\
\varepsilon_q(e) = \varepsilon_q^{\mathrm{amb}}(e) &\implies \mathfrak{h}(e) = \sqrt{1 - 4\varepsilon_q^{\mathrm{amb}}(e)}\,\mathfrak{h} && [\text{D.FR.8.5}] \\
\varepsilon_q \to \tfrac{1}{4} \implies \Omega^2 \to 0 &\implies \mathfrak{h}(e) \to 0 && [\text{T.HD.14.5}] \quad \blacksquare
\end{aligned}

D.HD.15.1 [D_n,w_{\mathrm{mat}}^{(n)},\mathcal{B}_{\mathrm{ens}}^{(n)},J_3,J_2]
Type: D_n, w_{\mathrm{mat}}^{(n)}, \mathcal{B}_{\mathrm{ens}}^{(n)}, J_3, J_2 : (0, 1] \to \mathbb{R}
Sema:
D_n(u) := \frac{1 - u^n}{1 - u} = \sum_{r=0}^{n-1} u^r \wedge w_{\mathrm{mat}}^{(n)} := \frac{1}{D_n(u)} \wedge \mathcal{B}_{\mathrm{ens}}^{(n)} := \Bigl(\frac{2n}{D_n(u)} - 2n\Bigr)\frac{\ln 2}{\mathfrak{h}} \wedge J_3(p) := \langle E \rangle_{\mathrm{mat}}^{(3)}\langle E^{-1} \rangle_{\mathrm{mat}}^{(3)} - 1 \wedge J_2(p) := \langle E \rangle_{\mathrm{mat}}^{(2)}\langle E^{-1} \rangle_{\mathrm{mat}}^{(2)} - 1
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.QB.1.1}, \text{D.QB.1.6}, \text{D.BO.0.1}, \text{D.FR.7.1}, \text{D.HD.3.1}, \text{D.HD.4.1}, \text{D.HD.9.1}

T.HD.15.1 [w_{\mathrm{mat}}^{(n)},\mathcal{B}_{\mathrm{ens}}^{(n)},m_2^2,J_3,J_2]
Stmt: \Bigl( \forall n \in \tau_+, \forall p \in (0, 1], u := 1 - p : \langle E \rangle_{\mathrm{mat}}^{(n)} = \frac{2n}{D_n(u)} \in (2, 2n] \wedge \operatorname{Var}_{\mathrm{mat}}^{(n)}(E) = \frac{4n\bigl[(1 + (n-1)p)D_n(u) - n\bigr]}{D_n(u)^2} \wedge \mathcal{B}_{\mathrm{ens}}^{(n)} = -\frac{2n u D_{n-1}(u)}{D_n(u)}\frac{\ln 2}{\mathfrak{h}} \wedge \mathcal{B}_{\mathrm{ens}}^{(2)} = -\frac{4u\ln 2}{(1 + u)\mathfrak{h}} \Bigr) \wedge \Bigl( \forall q \in \{-1, 0, +1\} : Z_2^{\mathrm{N}}(q, 1) = 2 m_q \wedge m_2^2(q, 1) = 0 \Bigr) \wedge \Bigl( J_3(p) = \frac{p(1 - p)(9 - 10p + 2p^2)}{2 D_3(u)^2} \in \Bigl[0, \frac{3}{16}\Bigr) \wedge \bigl(J_3(p) = 0 \iff p = 1\bigr) \wedge J_2(p) = \frac{p(1 - p)}{(2 - p)^2} = \frac{u(1 - u)}{(1 + u)^2} \le \frac{1}{8} \wedge \Bigl(J_2(p) = \frac{1}{8} \iff p = \frac{2}{3}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{j=1}^{n} 2j \binom{n}{j} p^j u^{n-j} = 2n p = \frac{2n(1 - u^n)}{D_n(u)} &\implies \langle E \rangle_{\mathrm{mat}}^{(n)} = \frac{2n}{D_n(u)} \wedge D_n(u) - 1 = u D_{n-1}(u) \implies \mathcal{B}_{\mathrm{ens}}^{(n)} = -\frac{2n u D_{n-1}(u)}{D_n(u)}\frac{\ln 2}{\mathfrak{h}} && [\text{D.HD.15.1}, \text{M.BO.4.1}, \text{M.FR.1.1}] \\
\Gamma \in \mathcal{G}_2 \wedge |R| \ge 2 \implies \Gamma = K_2 \wedge |R| = 2E(K_2) = 2 &\implies n_{\mathcal{V}} = 0 \implies \Delta S = 0 \implies m_2^2(q, 1) = 0 \wedge Z_2^{\mathrm{N}}(q, 1) = 2 m_q && [\text{D.FR.4.2}, \text{T.FR.4.2}] \\
18 - 27p + 11p^2 - 2(3 - 3p + p^2)^2 = p(1 - p)(9 - 10p + 2p^2) &\wedge 3 D_3^2 - 8p(1 - p)(9 - 10p + 2p^2) = 27 - 126p + 197p^2 - 114p^3 + 19p^4 > 0 && [\text{T.HD.9.2}, \text{M.FR.1.1}, \text{M.QB.2.2}] \\
\frac{4}{1 + u}\cdot\frac{3u + 1}{4(1 + u)} - 1 = \frac{u(1 - u)}{(1 + u)^2} &\wedge \frac{(1 + u)^2}{8} - u(1 - u) = \frac{(3u - 1)^2}{8} \ge 0 && [\text{D.HD.15.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.15.2 [\delta_v^{\mathrm{dod}},E_{\mathrm{crit}},\rho_{D^-}]
Stmt: \Bigl( \bigl\{ (p, q) \in \mathbb{Z}_{\ge 3}^2 : (p - 2)(q - 2) < 4 \bigr\} = \bigl\{ (3,3), (4,3), (3,4), (5,3), (3,5) \bigr\} \wedge \min_{(p,q)} \Bigl(2 - \frac{q(p - 2)}{p}\Bigr) = \frac{1}{5} \wedge \Bigl(2 - \frac{q(p - 2)}{p} = \frac{1}{5} \iff (p, q) = (5, 3)\Bigr) \Bigr) \wedge \Bigl( x_{\mathrm{dod}} := \frac{4}{2 - \upsilon} \implies x_{\mathrm{dod}}^4 - 48 x_{\mathrm{dod}}^3 + 304 x_{\mathrm{dod}}^2 - 512 x_{\mathrm{dod}} + 256 = 0 \wedge \sqrt{x_{\mathrm{dod}}} < 7 \Bigr) \wedge \Bigl( \mathcal{N}_{k,E}^2 \ge 0 \iff E_{\mathrm{int}} \le E_{\mathrm{crit}}(r) \iff S_{\mathfrak{L}} \le S_{\mathrm{crit}}(r) \iff k \ge k_{\mathrm{crit}}(E_{\mathrm{int}}) \Bigr) \wedge \Bigl( E_{\mathrm{crit}}(\mathfrak{h}) = 2 \wedge \forall E_{\mathrm{int}} \ge 2 : E_{\mathrm{int}} > E_{\mathrm{crit}}(\Delta x_{\mathrm{B}}) \Bigr) \wedge \Bigl( \bigl( V\cdot O(2d) \bigr)_{\mathcal{P}_5} = (448, 896, 2976, 2240, 24384) \Bigr)
Proof:
\[\begin{aligned}
(p - 2)(q - 2) \in \{1, 2, 3\} &\implies (p, q) \in \{(3,3), (4,3), (3,4), (5,3), (3,5)\} \wedge \min\Bigl(1, \frac{1}{2}, \frac{2}{3}, \frac{1}{5}, \frac{1}{3}\Bigr) = \frac{1}{5} && [\text{M.HD.8.1}, \text{T.BT.1.1}] \\
\upsilon = 2 - \frac{4}{x_{\mathrm{dod}}} \wedge \upsilon^4 - 5\upsilon^2 + 5 = 0 &\implies x_{\mathrm{dod}}^4 - 48 x_{\mathrm{dod}}^3 + 304 x_{\mathrm{dod}}^2 - 512 x_{\mathrm{dod}} + 256 = 0 \wedge \sqrt{x_{\mathrm{dod}}} < 7 && [\text{T.HD.8.2}, \text{T.HD.11.3}] \\
1 - \frac{\mathfrak{h} E_{\mathrm{int}}}{2r} \ge 0 \iff E_{\mathrm{int}} \le \frac{2r}{\mathfrak{h}} &\wedge E_{\mathrm{crit}}(\Delta x_{\mathrm{B}}) = \frac{2}{E_{\mathrm{int}}\ln 2} < E_{\mathrm{int}} \iff E_{\mathrm{int}}^2 \ln 2 > 2 && [\text{D.HD.15.1}, \text{T.HD.14.1}] \\
O(6) = 112 \wedge O(8) = 496 \wedge O(10) = 2032 &\implies \bigl(4\cdot 112, 8\cdot 112, 6\cdot 496, 20\cdot 112, 12\cdot 2032\bigr) = (448, 896, 2976, 2240, 24384) && [\text{D.QB.1.5}, \text{T.BO.4.1}, \text{T.BT.1.1}] \quad \blacksquare
\end{aligned}\]

T.HD.15.3 [\Sigma_L,r_a]
Stmt: \Bigl( \forall L \in \tau_{\ge 2} : E_{\mathrm{int}}(\Sigma_L) = L \Bigr) \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : \delta\rho := \rho - \tfrac{1}{4} I_4 = \tfrac{1}{4}\sum_{a=1}^{15} r_a G_a \implies \operatorname{spec}(\delta\rho) \subset \bigl[-\tfrac{1}{4}, \tfrac{3}{4}\bigr] \wedge \mathfrak{T}(\delta\rho^2) \le \tfrac{3}{4} \wedge |r|^2 := \sum_{a=1}^{15} r_a^2 \le 3 \wedge \forall a \in \{1,\dots,15\} : |r_a| \le \sqrt{3} \Bigr) \wedge \Bigl( \forall \rho, \rho' \in \mathcal{D}_1(\mathbb{C}^4), \forall a : |r_a(\rho) - r_a(\rho')| \le 2\sqrt{3} \wedge \forall \mu, \nu \in \{0,1,2,3\} : \bigl|\mathfrak{T}\bigl(\rho(\sigma_\mu \otimes \sigma_\nu)\bigr)\bigr| \le 1 \Bigr)
Proof:
\[\begin{aligned}
\forall L \in \tau_{\ge 2} : |E_{\mathrm{dir}}(\Sigma_L)| = L \wedge E_{\mathrm{int}} > 0 &\implies E_{\mathrm{int}}(\Sigma_L) = L && [\text{T.FR.1.1}] \\
\mathcal{P} := \Bigl\{ \mu \in \bigl[-\tfrac{1}{4}, \tfrac{3}{4}\bigr]^4 : \sum_{i=1}^{4} \mu_i = 0 \Bigr\} \implies \operatorname{Ext}(\mathcal{P}) = S_4\cdot\bigl(\tfrac{3}{4}, -\tfrac{1}{4}, -\tfrac{1}{4}, -\tfrac{1}{4}\bigr) &\implies \max_{\mu \in \mathcal{P}} \sum_{i=1}^{4} \mu_i^2 = \frac{9}{16} + \frac{3}{16} = \frac{3}{4} && [\text{M.QB.2.2}, \text{M.BO.1.1}] \\
\mathfrak{T}(G_a G_b) = 4\delta_{ab} \implies |r|^2 = 4\mathfrak{T}(\delta\rho^2) \le 4\cdot\tfrac{3}{4} = 3 &\implies \forall a : |r_a| \le |r| \le \sqrt{3} \implies |r_a(\rho) - r_a(\rho')| \le 2\sqrt{3} && [\text{T.QB.0.2}, \text{T.QB.2.6}, \text{M.BT.3.1}] \\
\|\sigma_\mu \otimes \sigma_\nu\|_{\mathrm{op}} = 1 \wedge \rho \succeq 0 \wedge \mathfrak{T}(\rho) = 1 &\implies \bigl|\mathfrak{T}\bigl(\rho(\sigma_\mu \otimes \sigma_\nu)\bigr)\bigr| \le 1 && [\text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

D.HD.16.1 [\mathfrak{A}_B,\mathfrak{A}_\ell,\mathrm{Form},\mu,\mathcal{L}_{\mathrm{mix}}]
Type: \mathfrak{A}_B, \mathfrak{A}_\ell, \mathcal{L}_{\mathrm{mix}} : \mathbf{Set} \wedge \mathrm{Form} : \mathbf{Set} \to \mathbf{Set} \wedge \mu : \mathbb{R}_{>0} \times \mathbb{R}_{>0} \to \mathbb{R}_{>0}
Sema:
\mathfrak{A}_B := \{ E_{\mathrm{int}}, \rho_{\mathrm{B}}, D_S, \hat{\mu}'^2 \} \wedge \mathfrak{A}_\ell := \{ \varepsilon_q, x_\pm, w_c, \sigma_\ell, z^{(\ell)} \} \wedge \mu(m_1, m_2) := \frac{m_1 m_2}{m_1 + m_2} \wedge \mathcal{L}_{\mathrm{mix}} := \{ \mathcal{B}_{\mathrm{ens}}^{(n)}, \mathcal{W}_{\mathrm{channel}}, \chi_{\{\mathcal{N} E \ge \mathcal{T}_0\}} \}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.3.1}, \text{D.HD.4.1}, \text{D.HD.7.1}, \text{D.HD.8.1}, \text{D.HD.11.1}, \text{D.HD.11.2}, \text{D.HD.15.1}

D.HD.16.2 [\mathfrak{w}_{\mathrm{dec}},\Delta n_{\mathrm{dec}},n_{\mathrm{dec}}]
Type: n_{\mathrm{dec}}, \Delta n_{\mathrm{dec}} : \mathcal{M} \to \mathbb{Z} \wedge \mathfrak{w}_{\mathrm{dec}} : \mathcal{M} \times \mathcal{M} \to (0,1]
Sema:
\Delta n_{\mathrm{dec}}(c, c') := n_{\mathrm{dec}}(c) - n_{\mathrm{dec}}(c') \wedge \mathfrak{w}_{\mathrm{dec}}(c, c') := \exp\Bigl( -\Delta n_{\mathrm{dec}}(c,c')\, \tfrac{\delta_\nu^2}{3} \Bigr) \wedge 0 < \mathfrak{w}_{\mathrm{dec}} \le 1 \wedge \Delta n_{\mathrm{dec}} = C_{\mathfrak{q}}\, E_{\mathrm{int}} = 16 \cdot 6 = 96
Basis: \text{D.FR.7.1}, \text{T.FR.5.3}, \text{T.FR.7.4}, \text{T.HD.14.6}

T.HD.16.1 [\mathfrak{A}_B,\mathfrak{A}_\ell,\mathrm{Form},\mu]
Stmt: \Bigl( \mathfrak{A}_B \cap \mathfrak{A}_\ell = \emptyset \wedge |\mathfrak{A}_B| = 4 \wedge |\mathfrak{A}_\ell| = 5 \Bigr) \wedge \Bigl( \mu(m_1, m_2)^{-1} = m_1^{-1} + m_2^{-1} \wedge \mu(m, m) = \tfrac{1}{2}m \Bigr) \wedge \Bigl( \mathrm{Form}(\mathfrak{A}_B) \cap \mathrm{Form}(\mathfrak{A}_\ell) = \emptyset \Bigr) \wedge \Bigl( \mu_{\mathrm{hid}} = \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} \wedge E_{\mathrm{int}} \in \mathfrak{A}_B \implies \mu_{\mathrm{hid}} \in \mathrm{Form}(\mathfrak{A}_B) \Bigr) \wedge \Bigl( \mu \notin \mathrm{Form}(\mathfrak{A}_B) \cup \mathrm{Form}(\mathfrak{A}_\ell) \Bigr) \wedge \Bigl( |\mathcal{L}_{\mathrm{mix}}| = 3 \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{A}_B = \{E_{\mathrm{int}}, \rho_{\mathrm{B}}, D_S, \hat{\mu}'^2\} \wedge \mathfrak{A}_\ell = \{\varepsilon_q, x_\pm, w_c, \sigma_\ell, z^{(\ell)}\} &\implies \mathfrak{A}_B \cap \mathfrak{A}_\ell = \emptyset \wedge \mathrm{Form}(\mathfrak{A}_B) \cap \mathrm{Form}(\mathfrak{A}_\ell) = \emptyset && [\text{D.HD.16.1}] \\
\mu(m_1, m_2)^{-1} = \frac{m_1 + m_2}{m_1 m_2} = m_1^{-1} + m_2^{-1} &\implies \mu(m, m) = \tfrac{1}{2}m \wedge \mu \notin \mathrm{Form}(\mathfrak{A}_B) \cup \mathrm{Form}(\mathfrak{A}_\ell) && [\text{D.HD.16.1}, \text{M.QB.2.2}] \\
\mu_{\mathrm{hid}} = E_{\mathrm{int}}\ln 2/\mathfrak{h} \wedge E_{\mathrm{int}} \in \mathfrak{A}_B &\implies \mu_{\mathrm{hid}} \in \mathrm{Form}(\mathfrak{A}_B) \implies \neg\exists\, \Sigma \in \mathcal{E}_\varepsilon \cup \mathcal{E}_\delta : \mu \in \mathrm{Form}(\mathrm{alph}(\Sigma)) && [\text{D.FR.0.2}, \text{D.FR.7.2}, \text{D.HD.16.1}] \quad \blacksquare
\end{aligned}

T.HD.16.2 [\Sigma_L,\mathcal{E}_\varepsilon,\mathcal{E}_\delta,q_{\mathrm{EM}},\mathcal{K}_\Sigma]
Stmt: \Bigl( \mathrm{S} \notin \mathcal{A}(2) \wedge \bigl( \mathcal{C}(\Sigma; C) = 1 \implies \Sigma \in \mathcal{E}_\varepsilon \cup \mathcal{E}_\delta \bigr) \Bigr) \wedge \Bigl( \forall L \in \tau_{\ge 2} : E_{\mathrm{int}}(\Sigma_L) = L \wedge \bigl| E_{\mathrm{dir}}(\Sigma_L) \bigr| = L \Bigr) \wedge \Bigl( \bigl| \{ \Sigma_L : L \in \tau_{\ge 2} \} \bigr| = \aleph_0 \wedge \bigl| \{ K_4, Q_3, O_6 \} \bigr| = 3 \Bigr) \wedge \Bigl( q_{\mathrm{EM}}(c) = \tfrac{1}{2}\bigl( \sigma_{s(c)} - \sigma_{t(c)} \bigr) \wedge q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) = \{-1, 0, +1\} \Bigr) \wedge \Bigl( \dim\mathcal{K}_\Sigma = 5 + 3 + 1 + \chi_{\mathrm{EM}} + 8\chi_{\mathrm{strong}} \in \{9, 10, 17, 18\} \Bigr) \wedge \Bigl( \forall f : \{ \Sigma_L : L \in \tau_{\ge 2} \} \to \{-1, 0, +1\}, \exists L \neq L' : f(\Sigma_L) = f(\Sigma_{L'}) \Bigr) \wedge \Bigl( \forall f : \{ \Sigma_L : L \in \tau_{\ge 2} \} \to \{9, 10\}, \exists L \neq L' : f(\Sigma_L) = f(\Sigma_{L'}) \Bigr)
Proof:
\[\begin{aligned}
\mathcal{A}(2) = \mathcal{A}(1) \cup \{\mathrm{EM}\} \wedge \mathrm{S} \notin \mathcal{A}(2) &\implies \mathcal{A}(2) \setminus \mathcal{A}(1) = \{\mathrm{EM}\} \wedge \mathrm{S} \notin \mathcal{A}(2) && [\text{T.QB.1.5}] \\
\partial_{\mathrm{c}}(\Sigma; C) = \emptyset \implies \mathcal{C}(\Sigma; C) = 1 &\implies \Sigma \in \mathcal{E}_\varepsilon \cup \mathcal{E}_\delta && [\text{T.FR.7.1}, \text{T.FR.7.4}] \\
\Sigma \in \mathcal{E}_\varepsilon \implies |V(\Sigma)| \ge 4 \wedge d \le n_{\max} = 3 &\implies \bigl( |V|, |E|, d \bigr) \in \{(4,6,3), (8,12,3), (6,12,4)\} && [\text{T.FR.7.5}] \\
\forall L \in \tau_{\ge 2} : |E_{\mathrm{dir}}(\Sigma_L)| = L &\implies E_{\mathrm{int}}(\Sigma_L) = L && [\text{T.HD.15.3}, \text{T.FR.1.1}] \\
\bigl| \tau_{\ge 2} \bigr| = \aleph_0 \wedge L \mapsto \Sigma_L &\implies \bigl| \{ \Sigma_L \} \bigr| = \aleph_0 \wedge \bigl| \{ K_4, Q_3, O_6 \} \bigr| = 3 && [\text{T.FR.7.5}, \text{A.3}] \\
\sigma_s, \sigma_t \in \{+1, -1\} &\implies q_{\mathrm{EM}}(c) = \tfrac{1}{2}(\sigma_s - \sigma_t) \in \{-1, 0, +1\} \wedge q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) = \{-1,0,+1\} && [\text{T.BO.2.3}] \\
\dim\mathcal{K}_1 = 6 + 5 + 3 + 1 + 1 &\implies \dim(G \oplus W \oplus H) = 5 + 3 + 1 = 9 \wedge \dim\mathcal{K}^{(\mathrm{EM})} = 1 \wedge \dim\mathcal{K}^{(\mathrm{S})} = 8 && [\text{T.QB.1.5}, \text{T.BO.6.1}] \\
\mathcal{A}_\Sigma \subseteq \{G, W, H, \mathrm{EM}, \mathrm{S}\} &\implies \dim\mathcal{K}_\Sigma = 9 + \chi_{\mathrm{EM}} + 8\chi_{\mathrm{strong}} \in \{9, 10, 17, 18\} && [\text{D.FR.0.3}, \text{T.BO.6.1}] \\
\bigl| \{\Sigma_L\} \bigr| = \aleph_0 > 3 = \bigl| \{-1,0,+1\} \bigr| &\implies \forall f : \{\Sigma_L\} \to \{-1,0,+1\}, \exists L \neq L' : f(\Sigma_L) = f(\Sigma_{L'}) && [\text{M.BO.1.1}] \\
\bigl| \{\Sigma_L\} \bigr| = \aleph_0 > 2 = \bigl| \{9,10\} \bigr| &\implies \forall f : \{\Sigma_L\} \to \{9,10\}, \exists L \neq L' : f(\Sigma_L) = f(\Sigma_{L'}) && [\text{M.BO.1.1}] \quad \blacksquare
\end{aligned}

T.HD.16.3 [M_A,M_W,M_Z,\mathcal{K}^{(\mathrm{EM})},\mathbf{F}_{\mathrm{full}}]
Stmt: \Bigl( \mathcal{A}(2) = \{ J^+, J^-, G, W, H, D^+, \mathrm{EM} \} \wedge \{ G, \mathrm{EM} \} \subseteq \mathcal{A}(2) \Bigr) \wedge \Bigl( M_A^2 = 0 \wedge M_W^2 > 0 \wedge M_Z^2 > 0 \Bigr) \wedge \Bigl( \dim\mathcal{K}^{(\mathrm{EM})} = \dim Z(\mathfrak{u}(2)) = 1 \Bigr) \wedge \Bigl( \mathfrak{T}\bigl( \mathcal{P}_M^{(n)}\big|_{\mathcal{K}^{(\mathrm{EM})}} \bigr) = \chi_{\mathrm{EM} \in \mathcal{A}(n)} \le 1 \Bigr) \wedge \Bigl( q_{\mathrm{EM}}(\mathcal{P}_{\mathcal{R}}) = \{-1,0,+1\} \wedge \operatorname{rk}\bigl( \mathbf{F}_M^{(n)}\big|_{\mathcal{K}^{(\mathrm{EM})}} \bigr) \le 1 \Bigr)
Proof:
\[\begin{aligned}
\mathcal{A}(2) = \mathcal{A}(1) \cup \{\mathrm{EM}\} \wedge \mathrm{S} \notin \mathcal{A}(2) &\implies \mathcal{A}(2) = \{ J^+, J^-, G, W, H, D^+, \mathrm{EM} \} && [\text{T.QB.1.5}] \\
\det M^2_{\mathrm{neut}} = 0 &\implies M_A^2 = 0 \wedge M_W^2 > 0 \wedge M_Z^2 > 0 && [\text{T.BO.3.3}] \\
\iota_2(Z(\mathfrak{u}(2))) = \mathcal{K}^{(\mathrm{EM})} \wedge \dim Z(\mathfrak{u}(2)) = 1 &\implies \dim\mathcal{K}^{(\mathrm{EM})} = 1 && [\text{D.QB.1.5}, \text{T.QB.0.5}] \\
\mathrm{EM} \in \mathcal{A}(n) \iff n \ge 2 &\implies \mathfrak{T}\bigl( \mathcal{P}_M^{(n)}\big|_{\mathcal{K}^{(\mathrm{EM})}} \bigr) = \chi_{\mathrm{EM} \in \mathcal{A}(n)} && [\text{T.QB.1.5}, \text{T.HD.9.8}] \\
\dim\mathcal{K}^{(\mathrm{EM})} = 1 &\implies \operatorname{rk}\bigl( \mathbf{F}_M^{(n)}\big|_{\mathcal{K}^{(\mathrm{EM})}} \bigr) \le 1 \wedge q_{\mathrm{EM}} \in \{-1,0,+1\} && [\text{T.BO.2.3}, \text{T.HD.16.2}] \quad \blacksquare
\end{aligned}

T.HD.16.4 [\mu_{\mathrm{hid}},\mu_{\mathrm{rest}}^{\mathrm{ref}},\Delta x_{\mathrm{B}},k_{\mathrm{crit}},\Sigma_{\mathrm{cl}},z_i^{(\mathrm{ch})},r_s]
Stmt: \Bigl( \Delta x_{\mathrm{B}} = \frac{\mathfrak{h}}{E_{\mathrm{int}}\ln 2} = \frac{1}{\mu_{\mathrm{hid}}} \wedge V_{\mathrm{eff}} = (\Delta x_{\mathrm{B}})^3 \wedge \rho_{\mathrm{B}} = \frac{\mu_{\mathrm{hid}}}{V_{\mathrm{eff}}} \Bigr) \wedge \Bigl( r_s = \frac{\mathfrak{h} E_{\mathrm{int}}}{2} \wedge \frac{r_s}{\Delta x_{\mathrm{B}}} = \frac{E_{\mathrm{int}}^2 \ln 2}{2} = k_{\mathrm{crit}}(E_{\mathrm{int}}) \wedge \Delta x_{\mathrm{B}}\, r_s = 2 G_N \Bigr) \wedge \Bigl( \Sigma_{\mathrm{cl}}(Q) = \ln W_3(Q) \wedge \Sigma_{\mathrm{cl}}(0) - \Sigma_{\mathrm{cl}}(+1) = \ln\frac{W_3(0)}{W_3(+1)} = \ln\frac{4}{3} > 0 \Bigr) \wedge \Bigl( \mu_{\mathrm{rest}}^{\mathrm{ref}}(Q) = \frac{E_{\mathrm{int}}\ln 2 + \Sigma_{\mathrm{cl}}(Q)}{\mathfrak{h}} + c\,\varepsilon_{\mathrm{EM}}Q^2 \mu_{\mathrm{hid}} \wedge \nexists\, \lambda : \forall Q \in \{-1,0,+1\} : \mu_{\mathrm{rest}}^{\mathrm{ref}}(Q) = \lambda\, \mu_{\mathrm{hid}} \Bigr) \wedge \Bigl( \bigl| \{ z_i^{(\mathrm{ch})} : i \in \{0,1,2\} \} \bigr| = 3 \wedge \frac{m_j^{(\nu)}}{m_i^{(\ell)}} = \frac{\sigma_\nu z_j^{(\nu)}}{\sigma_\ell z_i^{(\ell)}} \Bigr) \wedge \Bigl( \forall L \in \tau_{\ge 2} : E_{\mathrm{int}}(\Sigma_L) = L \wedge \mu_{\mathrm{hid}}(\Sigma_L) = \frac{L\ln 2}{\mathfrak{h}} \Bigr)
Proof:
\[\begin{aligned}
\Delta x_{\mathrm{B}} := \frac{\mathfrak{h}}{E_{\mathrm{int}}\ln 2} = \frac{1}{\mu_{\mathrm{hid}}} &\implies V_{\mathrm{eff}} = (\Delta x_{\mathrm{B}})^3 \wedge \rho_{\mathrm{B}} = \frac{\mu_{\mathrm{hid}}}{V_{\mathrm{eff}}} && [\text{D.HD.2.1}] \\
r_s = 2 G_N \mu_{\mathrm{hid}} &\implies r_s = \frac{\mathfrak{h} E_{\mathrm{int}}}{2} \wedge \Delta x_{\mathrm{B}}\, r_s = \frac{\mathfrak{h}^2}{2\ln 2} = 2 G_N && [\text{D.HD.2.1}, \text{T.BO.0.11}] \\
\frac{r_s}{\Delta x_{\mathrm{B}}} = \frac{E_{\mathrm{int}}^2 \ln 2}{2} &\implies \frac{r_s}{\Delta x_{\mathrm{B}}} = k_{\mathrm{crit}}(E_{\mathrm{int}}) && [\text{T.HD.2.2}, \text{D.BO.5.1}] \\
W_3(0) = 20 \wedge W_3(+1) = 15 &\implies \Sigma_{\mathrm{cl}}(0) - \Sigma_{\mathrm{cl}}(+1) = \ln\frac{20}{15} = \ln\frac{4}{3} > 0 && [\text{T.HD.9.3}] \\
\Sigma_{\mathrm{cl}}(Q) = \ln W_3(Q) &\implies \mu_{\mathrm{rest}}^{\mathrm{ref}}(Q) = \frac{E_{\mathrm{int}}\ln 2 + \Sigma_{\mathrm{cl}}(Q)}{\mathfrak{h}} + c\,\varepsilon_{\mathrm{EM}}Q^2 \mu_{\mathrm{hid}} && [\text{D.HD.6.1}] \\
\mu_{\mathrm{rest}}^{\mathrm{ref}}(0) - \mu_{\mathrm{rest}}^{\mathrm{ref}}(+1) = \frac{1}{\mathfrak{h}}\ln\frac{4}{3} - c\,\varepsilon_{\mathrm{EM}} \mu_{\mathrm{hid}} \neq 0 &\implies \nexists\, \lambda : \forall Q : \mu_{\mathrm{rest}}^{\mathrm{ref}}(Q) = \lambda\, \mu_{\mathrm{hid}} && [\text{D.HD.6.1}, \text{T.HD.9.3}] \\
\bigl| \{ z_i^{(\mathrm{ch})} \} \bigr| = 3 \wedge \frac{m_j^{(\nu)}}{m_i^{(\ell)}} = \frac{\sigma_\nu z_j^{(\nu)}}{\sigma_\ell z_i^{(\ell)}} &\implies \bigl| \{ z_i^{(\mathrm{ch})} \} \bigr| = 3 \wedge \frac{m_j}{m_i} = \frac{z_j^{(\mathrm{ch})}}{z_i^{(\mathrm{ch})}} && [\text{T.HD.8.3}, \text{T.HD.8.5}] \\
E_{\mathrm{int}}(\Sigma_L) = L \wedge \mu_{\mathrm{hid}} = \frac{E_{\mathrm{int}}\ln 2}{\mathfrak{h}} &\implies \mu_{\mathrm{hid}}(\Sigma_L) = \frac{L\ln 2}{\mathfrak{h}} && [\text{T.HD.15.3}, \text{D.HD.11.2}] \quad \blacksquare
\end{aligned}

T.HD.16.5 [z_i^{(\mathrm{ch})},r_i,Q_r,m_j^{(\nu)},m_i^{(\ell)}]
Stmt: \Bigl( r_i(\delta) = 1 + \sqrt{2}\cos\Bigl( \delta + \frac{2\pi i}{3} \Bigr) \wedge \sum_{i=0}^{2} r_i(\delta) = 3 \wedge \sum_{i=0}^{2} r_i(\delta)^2 = 6 \Bigr) \wedge \Bigl( z_i^{(\mathrm{ch})} = \bigl( r_i(\delta_{\mathrm{ch}}) \bigr)^2 \Bigr) \wedge \Bigl( Q_r(\delta) := \frac{\sum_{i=0}^{2} z_i^{(\mathrm{ch})}}{\bigl( \sum_{i=0}^{2} \sqrt{z_i^{(\mathrm{ch})}} \bigr)^2} = \frac{6}{9} = \frac{2}{3} \Bigr) \wedge \Bigl( \forall \mathrm{ch} \in \{q,\nu,\ell\} : Q_r(\delta_{\mathrm{ch}}) = \frac{2}{3} \Bigr) \wedge \Bigl( \frac{m_j}{m_i} = \frac{z_j^{(\mathrm{ch})}}{z_i^{(\mathrm{ch})}} \implies \frac{m_0 + m_1 + m_2}{\bigl( \sqrt{m_0} + \sqrt{m_1} + \sqrt{m_2} \bigr)^2} = Q_r(\delta_{\mathrm{ch}}) = \frac{2}{3} \Bigr) \wedge \Bigl( 16\delta_\nu = 9\delta_\ell = 27\delta_q = 2 \wedge \delta_q < \delta_\nu < \delta_\ell \Bigr) \wedge \Bigl( \delta_{\mathrm{ch}} \in \{ \delta_q, \delta_\nu, \delta_\ell \} \wedge \varepsilon_q^{(j)} = \frac{1 - \cos\Theta_j}{4} \wedge \Theta_j := \arccos\bigl( \cos\theta_j(\delta_{\mathrm{ch}}) \bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{j=0}^{2} \cos\Bigl( \delta + \frac{2\pi j}{3} \Bigr) = 0 \wedge \sum_{j=0}^{2} \cos^2\Bigl( \delta + \frac{2\pi j}{3} \Bigr) = \frac{3}{2} &\implies \sum_{i=0}^{2} r_i(\delta) = 3 \wedge \sum_{i=0}^{2} r_i(\delta)^2 = 3 + 2\cdot\frac{3}{2} = 6 && [\text{T.FR.5.1}, \text{M.QB.2.2}] \\
z_i^{(\mathrm{ch})} = \bigl( r_i(\delta_{\mathrm{ch}}) \bigr)^2 &\implies \sum_{i=0}^{2} z_i^{(\mathrm{ch})} = 6 \wedge \sum_{i=0}^{2} \sqrt{z_i^{(\mathrm{ch})}} = 3 \implies Q_r(\delta) = \frac{6}{9} = \frac{2}{3} && [\text{D.HD.8.1}, \text{T.FR.5.1}] \\
\forall \mathrm{ch} \in \{q,\nu,\ell\} : \delta_{\mathrm{ch}} \in \Bigl(0, \frac{\pi}{12}\Bigr) &\implies Q_r(\delta_{\mathrm{ch}}) = \frac{2}{3} && [\text{T.FR.5.3}] \\
\sum_{j} m_j = \lambda \sum_{j} z_j \wedge \sum_{j} \sqrt{m_j} = \sqrt{\lambda}\sum_{j} \sqrt{z_j} &\implies \frac{\sum_j m_j}{\bigl( \sum_j \sqrt{m_j} \bigr)^2} = \frac{\sum_j z_j}{\bigl( \sum_j \sqrt{z_j} \bigr)^2} = Q_r(\delta_{\mathrm{ch}}) && [\text{T.HD.8.5}, \text{T.HD.16.4}] \\
\delta_{\mathrm{ch}} \in \{ \delta_q, \delta_\nu, \delta_\ell \} \wedge \Theta_j := \arccos\bigl( \cos\theta_j(\delta_{\mathrm{ch}}) \bigr) &\implies \varepsilon_q^{(j)} = \frac{1 - \cos\Theta_j}{4} && [\text{D.FR.8.4}, \text{T.FR.5.3}] \\
16\delta_\nu = 9\delta_\ell = 27\delta_q = 2 \wedge \delta_q < \delta_\nu < \delta_\ell &\implies Q_r(\delta_\nu) = Q_r(\delta_\ell) = Q_r(\delta_q) = \frac{2}{3} && [\text{T.FR.5.3}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}

T.HD.16.6 [r_i,z_i^{(\mathrm{ch})},\delta_{\mathrm{ch}},m_i^{(\mathrm{ch})}]
Stmt: \Bigl( m_i^{(\mathrm{ch})} = \lambda(\mathrm{ch})\, z_i^{(\mathrm{ch})} \wedge z_i^{(\mathrm{ch})} = \bigl( r_i(\delta_{\mathrm{ch}}) \bigr)^2 \wedge r_i(\delta) = 1 + \sqrt{2}\cos\Bigl( \delta + \frac{2\pi i}{3} \Bigr) \Bigr) \wedge \Bigl( \frac{m_i^{(\mathrm{ch})}}{m_j^{(\mathrm{ch})}} = \frac{z_i^{(\mathrm{ch})}}{z_j^{(\mathrm{ch})}} = \Bigl( \frac{r_i(\delta_{\mathrm{ch}})}{r_j(\delta_{\mathrm{ch}})} \Bigr)^2 \Bigr) \wedge \Bigl( \forall \mathrm{ch}, \mathrm{ch}' \in \{q,\nu,\ell\} : \delta_{\mathrm{ch}} = \delta_{\mathrm{ch}'} \implies \frac{m_i^{(\mathrm{ch})}}{m_j^{(\mathrm{ch})}} = \frac{m_i^{(\mathrm{ch}')}}{m_j^{(\mathrm{ch}')}} \Bigr) \wedge \Bigl( \frac{m_0^{(\mathrm{ch})} + m_1^{(\mathrm{ch})} + m_2^{(\mathrm{ch})}}{\bigl( \sqrt{m_0^{(\mathrm{ch})}} + \sqrt{m_1^{(\mathrm{ch})}} + \sqrt{m_2^{(\mathrm{ch})}} \bigr)^2} = \frac{2}{3} \Bigr) \wedge \Bigl( \bigl| \{ \delta_{\mathrm{ch}} : \mathrm{ch} \in \{q,\nu,\ell\} \} \bigr| = 3 \wedge \bigl| \{ \lambda(\mathrm{ch}) \} \bigr| = 3 \Bigr) \wedge \Bigl( \varepsilon_q^{(j)} = \frac{1 - \cos\Theta_j}{4} \wedge \delta_{\mathrm{ch}} \in \{ \delta_q, \delta_\nu, \delta_\ell \} \Bigr)
Proof:
\[\begin{aligned}
z_i^{(\mathrm{ch})} = \bigl( r_i(\delta_{\mathrm{ch}}) \bigr)^2 &\implies \frac{z_i^{(\mathrm{ch})}}{z_j^{(\mathrm{ch})}} = \Bigl( \frac{r_i(\delta_{\mathrm{ch}})}{r_j(\delta_{\mathrm{ch}})} \Bigr)^2 && [\text{D.HD.8.1}] \\
\frac{m_j^{(\nu)}}{m_i^{(\ell)}} = \frac{\sigma_\nu z_j^{(\nu)}}{\sigma_\ell z_i^{(\ell)}} &\implies m_i^{(\mathrm{ch})} = \lambda(\mathrm{ch})\, z_i^{(\mathrm{ch})} \implies \frac{m_i^{(\mathrm{ch})}}{m_j^{(\mathrm{ch})}} = \frac{z_i^{(\mathrm{ch})}}{z_j^{(\mathrm{ch})}} && [\text{T.HD.8.5}, \text{T.HD.16.4}] \\
\delta_{\mathrm{ch}} = \delta_{\mathrm{ch}'} \wedge r_i(\delta) = 1 + \sqrt{2}\cos\Bigl( \delta + \frac{2\pi i}{3} \Bigr) &\implies r_i(\delta_{\mathrm{ch}}) = r_i(\delta_{\mathrm{ch}'}) \implies \frac{m_i^{(\mathrm{ch})}}{m_j^{(\mathrm{ch})}} = \frac{m_i^{(\mathrm{ch}')}}{m_j^{(\mathrm{ch}')}} && [\text{T.FR.5.1}] \\
Q_r(\delta_{\mathrm{ch}}) = \frac{2}{3} \wedge m_i = \lambda z_i &\implies \frac{m_0 + m_1 + m_2}{\bigl( \sqrt{m_0} + \sqrt{m_1} + \sqrt{m_2} \bigr)^2} = Q_r(\delta_{\mathrm{ch}}) = \frac{2}{3} && [\text{T.HD.16.5}] \\
\delta_{\mathrm{ch}} \in \{ \delta_q, \delta_\nu, \delta_\ell \} \wedge \Theta_j := \arccos\bigl( \cos\theta_j(\delta_{\mathrm{ch}}) \bigr) &\implies \varepsilon_q^{(j)} = \frac{1 - \cos\Theta_j}{4} && [\text{D.FR.8.4}, \text{T.FR.5.3}] \\
16\delta_\nu = 9\delta_\ell = 27\delta_q = 2 &\implies \bigl| \{ \delta_{\mathrm{ch}} \} \bigr| = 3 \wedge \delta_{\mathrm{ch}} \ne \delta_{\mathrm{ch}'}\ (\mathrm{ch} \ne \mathrm{ch}') && [\text{T.FR.5.3}] \quad \blacksquare
\end{aligned}

T.HD.16.7 [\mathfrak{w}_{\mathrm{dec}},\Delta n_{\mathrm{dec}},\delta_\nu,C_{\mathfrak{q}},E_{\mathrm{int}}]
Stmt: \Bigl( \delta_\nu = \tfrac{1}{8} \wedge \Delta n_{\mathrm{dec}} = C_{\mathfrak{q}} E_{\mathrm{int}} = 96 \Bigr) \implies \Bigl( \tfrac{\delta_\nu^2}{3} = \tfrac{1}{192} \wedge \Delta n_{\mathrm{dec}} \tfrac{\delta_\nu^2}{3} = \tfrac{96}{192} = \tfrac{1}{2} \wedge \mathfrak{w}_{\mathrm{dec}} = \exp\bigl(-\tfrac{1}{2}\bigr) = 0.6065306597 \Bigr)
Proof:
\[\begin{aligned}
\delta_\nu = \tfrac{2}{\dim \mathcal{K}_1} = \tfrac{1}{8} &\implies \tfrac{\delta_\nu^2}{3} = \tfrac{1}{192} && [\text{T.FR.5.3}, \text{T.QB.1.5}] \\
C_{\mathfrak{q}} = 16 \wedge E_{\mathrm{int}} = 6 &\implies \Delta n_{\mathrm{dec}} = C_{\mathfrak{q}} E_{\mathrm{int}} = 16 \cdot 6 = 96 && [\text{T.HD.14.6}] \\
\Delta n_{\mathrm{dec}} = 96 \wedge \tfrac{\delta_\nu^2}{3} = \tfrac{1}{192} &\implies \Delta n_{\mathrm{dec}} \tfrac{\delta_\nu^2}{3} = \tfrac{96}{192} = \tfrac{1}{2} \implies \mathfrak{w}_{\mathrm{dec}} = e^{-1/2} = 0.6065306597 && [\text{D.HD.16.2}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}
\]

D.AT.0.1 [G_\varepsilon,M,\mu_\ell,\mu_{\mathrm{r}},\mu_{\mathrm{r}}^{(A,Z)}]
Type: G_\varepsilon : \tau_+ \to \tau_+ \wedge M : \tau_+ \times \tau \to \mathbb{R}_{>0} \wedge \mu_\ell, \mu_{\mathrm{r}}, \mu_{\mathrm{r}}^{(A,Z)}, \mu_{\mathrm{r}}^{(A)} \in \mathbb{R}_{>0}
Sema:
G_\varepsilon(A) := \frac{(3A)!}{A!\, 6^A} \wedge \Delta m_{\mathrm{EM}} := \frac{6 c \varepsilon_{\mathrm{EM}}\ln 2}{\mathfrak{h}} \wedge M(A, Z) := \frac{6A\ln 2}{\mathfrak{h}} + Z\Delta m_{\mathrm{EM}} \wedge \mu_\ell := \frac{2\ln 2}{\mathfrak{h}} \wedge \mu_{\mathrm{r}} := \frac{\mu_{\mathrm{p}} \mu_\ell}{\mu_{\mathrm{p}} + \mu_\ell} \wedge \mu_{\mathrm{r}}^{(A,Z)} := \frac{M(A, Z)\, \mu_\ell}{M(A, Z) + \mu_\ell} \wedge \mu_{\mathrm{r}}^{(A)} := \mu_{\mathrm{r}}^{(A, 0)}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.5.1}, \text{D.HD.11.1}, \text{D.HD.16.1}

T.AT.0.1 [G_\varepsilon,M,\mu_{\mathrm{r}}]
Stmt: \Bigl( \bigl(G_\varepsilon(A)\bigr)_{A=1}^{4} = (1, 10, 280, 15400) \wedge \forall A \in \tau_+, \forall Z \in \{0,\dots,A\} : \varepsilon(\Sigma_A) = (-1)^A \wedge \Theta_{\mathrm{int}}(\Sigma_A) \in 4\mathbb{Z} \wedge M(A, Z+1) - M(A, Z) = \Delta m_{\mathrm{EM}} > 0 \wedge r_s(\Sigma_A) = 3A\mathfrak{h} \Bigr) \wedge \Bigl( \mu_{\mathrm{r}} = \frac{6\ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{\mathfrak{h}(4 + 3c\varepsilon_{\mathrm{EM}})} = \frac{\mu_{\mathrm{p}}}{4 + 3c\varepsilon_{\mathrm{EM}}} \in \Bigl(0, \tfrac{1}{4} \mu_{\mathrm{p}}\Bigr] \wedge \frac{\mu_\ell}{\mu_{\mathrm{p}}} = \frac{1}{3(1 + c\varepsilon_{\mathrm{EM}})} \wedge \frac{\mu_{\mathrm{r}}}{\mu_{\mathrm{p}} + \mu_\ell} = \frac{3(1 + c\varepsilon_{\mathrm{EM}})}{(4 + 3c\varepsilon_{\mathrm{EM}})^2} \wedge \mu_{\mathrm{r}}^{(A)} = \frac{6A\ln 2}{\mathfrak{h}(3A + 1)} \Bigr)
Proof:
\[\begin{aligned}
\frac{(3A)!}{A!\, 6^A}\Big|_{A=1}^{4} = \Bigl(\frac{6}{6}, \frac{720}{72}, \frac{362880}{1296}, \frac{479001600}{31104}\Bigr) &= (1, 10, 280, 15400) && [\text{D.AT.0.1}, \text{T.BO.1.4}, \text{M.BO.1.1}] \\
\forall a \in \{1,\dots,A\} : \varepsilon_B = -1 \wedge \Theta_{\mathrm{int}}(B) \in 4\mathbb{Z} &\implies \varepsilon(\Sigma_A) = (-1)^A \wedge \Theta_{\mathrm{int}}(\Sigma_A) \in 4\mathbb{Z} && [\text{T.FR.7.1}, \text{T.HD.13.2}] \\
\mu_{\mathrm{p}} = \frac{6\ln 2}{\mathfrak{h}}(1 + c\varepsilon_{\mathrm{EM}}) \wedge \mu_\ell = \frac{2\ln 2}{\mathfrak{h}} &\implies \mu_{\mathrm{r}} = \frac{6\ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{\mathfrak{h}(4 + 3c\varepsilon_{\mathrm{EM}})} = \frac{\mu_{\mathrm{p}}}{4 + 3c\varepsilon_{\mathrm{EM}}} && [\text{D.AT.0.1}, \text{T.HD.5.2}, \text{M.FR.1.1}] \\
\mu_{\mathrm{p}} + \mu_\ell = \frac{2\ln 2}{\mathfrak{h}}(4 + 3c\varepsilon_{\mathrm{EM}}) &\implies \frac{\mu_{\mathrm{r}}}{\mu_{\mathrm{p}} + \mu_\ell} = \frac{3(1 + c\varepsilon_{\mathrm{EM}})}{(4 + 3c\varepsilon_{\mathrm{EM}})^2} \wedge \mu_{\mathrm{r}}^{(A)} = \frac{6A\ln 2}{\mathfrak{h}(3A + 1)} && [\text{D.AT.0.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.AT.1.1 [E_n,\Delta E_{n\to m},a_{\mathrm{B}},\mathrm{cap},\mathrm{Cum}]
Type: E_n : \tau_+ \to \mathbb{R}_{<0} \wedge \Delta E_{n\to m}, a_{\mathrm{B}} \in \mathbb{R}_{>0} \wedge \mathrm{cap}, \mathrm{Cum} : \tau_+ \to \tau_+ \wedge \mathcal{C}_{\mathrm{cl}} \subseteq \tau_+ \wedge \mathcal{G}_{\mathrm{cl}} \subseteq \tau_+
Sema:
E_n(Z; \mu) := -\frac{Z^2 \varepsilon_{\mathrm{EM}}^2 \mu}{2 n^2} \wedge E_n := E_n(1; \mu_{\mathrm{r}}) \wedge \Delta E_{n\to m} := E_n - E_m \wedge a_{\mathrm{B}} := \frac{1}{\varepsilon_{\mathrm{EM}} \mu_{\mathrm{r}}} \wedge \mathrm{cap}(n) := 2 n^2 \wedge \mathrm{Cum}(n) := \sum_{j=1}^{n} \mathrm{cap}(j) \wedge \mathcal{C}_{\mathrm{cl}} := \{ 2, 8, 20, 28, 50, 82, 126 \} \wedge \mathcal{G}_{\mathrm{cl}} := \{ 2, 6, 12, 8, 22, 32, 44 \}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.3.2}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.5.1}, \text{D.HD.11.1}, \text{D.HD.16.1}, \text{D.AT.0.1}

T.AT.1.1 [E_n,\Delta E_{n\to m},a_{\mathrm{B}},\mathrm{cap},\mathrm{Cum}]
Stmt: \Bigl( E_1 = -\frac{3 e^4 \ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{16\pi^2\mathfrak{h}(4 + 3c\varepsilon_{\mathrm{EM}})} \wedge \frac{E_n}{E_1} = \frac{1}{n^2} \wedge \forall n > m \ge 1 : \Delta E_{n\to m} = \frac{\varepsilon_{\mathrm{EM}}^2 \mu_{\mathrm{r}}}{2}\Bigl(\frac{1}{m^2} - \frac{1}{n^2}\Bigr) > 0 \wedge \frac{\Delta E_{3\to 2}}{\Delta E_{2\to 1}} = \frac{5}{27} \Bigr) \wedge \Bigl( \frac{a_{\mathrm{B}}}{\mathfrak{h}} = \frac{4\pi(4 + 3c\varepsilon_{\mathrm{EM}})}{6 e^2 \ln 2\,(1 + c\varepsilon_{\mathrm{EM}})} \wedge \frac{a_{\mathrm{B}}}{\Delta x_{\mathrm{B}}^{(\ell)}} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3\varepsilon_{\mathrm{EM}}(1 + c\varepsilon_{\mathrm{EM}})} \wedge [a_{\mathrm{B}}] = -\tfrac{1}{2} \Bigr) \wedge \Bigl( \sum_{\ell=0}^{n-1}(2\ell + 1) = n^2 \wedge \dim\wedge^2(\mathbb{C}^1) = 0 \wedge \mathrm{Cum}(n) = \frac{n(n + 1)(2n + 1)}{3} \wedge \bigl(\mathrm{Cum}(n)\bigr)_{n=1}^{6} = (2, 10, 28, 60, 110, 182) \wedge \mathrm{Cum}(\{1, 2, 3, 4, 5, 6\}) \cap \mathcal{C}_{\mathrm{cl}} = \{2, 28\} \Bigr) \wedge \Bigl( \mathcal{G}_{\mathrm{cl}} = \{ 2, 6, 12, 8, 22, 32, 44 \} \implies 2 + 6 = 8 \wedge 2 + 6 + 12 = 20 \wedge 2 + 6 + 12 + 8 = 28 \wedge 2 + 6 + 12 + 8 + 22 = 50 \wedge 2 + 6 + 12 + 8 + 22 + 32 = 82 \wedge 2 + 6 + 12 + 8 + 22 + 32 + 44 = 126 \wedge \{ 2, 8, 20, 28, 50, 82, 126 \} = \mathcal{C}_{\mathrm{cl}} \Bigr) \wedge \Bigl( 2 = 0^2 + 0 + 2 \wedge 8 = 2^2 + 2 + 2 \wedge 22 = 4^2 + 4 + 2 \wedge 32 = 5^2 + 5 + 2 \wedge 44 = 6^2 + 6 + 2 \wedge 6 = 2\cdot 3 \wedge 12 = 3\cdot 4 \Bigr) \wedge \Bigl( \forall l \ge 1 : \bigl( 2(l + 1) : 2l \bigr) = \bigl( 2(l + \tfrac{1}{2}) + 1 : 2(l - \tfrac{1}{2}) + 1 \bigr) = \bigl( (l + 1) : l \bigr) \Bigr) \wedge \Bigl( Q\bigl(\mathrm{atom}(A, Z)\bigr) = Z - Z = 0 \wedge \varepsilon\bigl(\mathrm{atom}(A, Z)\bigr) = (-1)^{A + Z} \Bigr)
Proof:
\[\begin{aligned}
\varepsilon_{\mathrm{EM}} = \frac{e^2}{4\pi} \wedge E_1 = -\frac{\varepsilon_{\mathrm{EM}}^2 \mu_{\mathrm{r}}}{2} &\implies E_1 = -\frac{3 e^4 \ln 2\,(1 + c\varepsilon_{\mathrm{EM}})}{16\pi^2\mathfrak{h}(4 + 3c\varepsilon_{\mathrm{EM}})} \wedge \frac{\Delta E_{3\to 2}}{\Delta E_{2\to 1}} = \frac{5/36}{3/4} = \frac{5}{27} && [\text{D.AT.1.1}, \text{T.AT.0.1}, \text{M.FR.1.1}] \\
\Delta x_{\mathrm{B}}^{(\ell)} = \frac{\mathfrak{h}}{2\ln 2} \wedge a_{\mathrm{B}} = \frac{1}{\varepsilon_{\mathrm{EM}} \mu_{\mathrm{r}}} &\implies \frac{a_{\mathrm{B}}}{\Delta x_{\mathrm{B}}^{(\ell)}} = \frac{2\ln 2}{\mathfrak{h}\varepsilon_{\mathrm{EM}} \mu_{\mathrm{r}}} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3\varepsilon_{\mathrm{EM}}(1 + c\varepsilon_{\mathrm{EM}})} && [\text{D.HD.2.1}, \text{T.AT.0.1}, \text{M.FR.1.1}] \\
\sum_{\ell=0}^{n-1}(2\ell + 1) = n^2 \wedge \sum_{j=1}^{n} 2 j^2 &= \frac{n(n + 1)(2n + 1)}{3} \implies \bigl(\mathrm{Cum}(n)\bigr)_{n=1}^{6} = (2, 10, 28, 60, 110, 182) && [\text{D.AT.1.1}, \text{M.BO.1.1}] \\
\{2, 10, 28, 60, 110, 182\} \cap \{2, 8, 20, 28, 50, 82, 126\} = \{2, 28\} &\implies \mathrm{Cum}(\{1, 2, 3, 4, 5, 6\}) \cap \mathcal{C}_{\mathrm{cl}} = \{2, 28\} && [\text{D.AT.1.1}, \text{M.BO.1.1}] \\
2 + 6 = 8 \wedge 2 + 6 + 12 = 20 \wedge 2 + 6 + 12 + 8 = 28 \wedge 2 + 6 + 12 + 8 + 22 = 50 &\wedge 2 + 6 + 12 + 8 + 22 + 32 = 82 \wedge 2 + 6 + 12 + 8 + 22 + 32 + 44 = 126 = \max\mathcal{C}_{\mathrm{cl}} && [\text{D.AT.1.1}, \text{M.BO.1.1}] \\
\varepsilon(\Sigma_A) = (-1)^A \wedge \varepsilon_\ell = -1 &\implies \varepsilon\bigl(\mathrm{atom}(A, Z)\bigr) = (-1)^A (-1)^Z = (-1)^{A + Z} && [\text{T.HD.13.1}, \text{T.AT.0.1}] \quad \blacksquare
\end{aligned}\]

D.AT.2.1 [\kappa_{\mathrm{B}},\mathfrak{M}_n,\Delta_n]
Type: \kappa_{\mathrm{B}}, \mathfrak{M}_n, \Delta_n \in \mathbb{R}
Sema:
\kappa_{\mathrm{B}} := \varepsilon_{\mathrm{EM}}^2 \mu_{\mathrm{r}} \wedge \mathfrak{M}_n(A, Z) := M(A, Z) + \mu_\ell + E_n\bigl(Z; \mu_{\mathrm{r}}^{(A,Z)}\bigr) \wedge \Delta_n := E_{n+1} - E_n
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.5.1}, \text{D.HD.11.1}, \text{D.HD.16.1}, \text{D.AT.0.1}, \text{D.AT.1.1}

T.AT.2.1 [E_1,\Delta x_{n\ell},\Delta p_n,\Delta_n]
Stmt: \Bigl( \frac{|E_1|}{\mu_{\mathrm{p}} + \mu_\ell} = \frac{3\varepsilon_{\mathrm{EM}}^2(1 + c\varepsilon_{\mathrm{EM}})}{2(4 + 3c\varepsilon_{\mathrm{EM}})^2} \le \frac{3}{32}\varepsilon_{\mathrm{EM}}^2 \wedge \frac{|E_1(1; \mu_{\mathrm{r}}^{(A)})|}{M(A, 0) + \mu_\ell} = \frac{3A}{(3A + 1)^2}\frac{\varepsilon_{\mathrm{EM}}^2}{2} \Bigr) \wedge \Bigl( (\Delta x_{n\ell})^2 := \frac{a_{\mathrm{B}}^2 n^2\bigl(5n^2 + 1 - 3\ell(\ell + 1)\bigr)}{6} \wedge (\Delta p_n)^2 := 2 \mu_{\mathrm{r}} |E_n| \implies \forall \ell \in \{0,\dots,n-1\} : 1 \le \frac{(n + 1)(2n + 1)}{6} \le (\Delta x_{n\ell}\Delta p_n)^2 = \frac{5n^2 + 1 - 3\ell(\ell + 1)}{6} \le \frac{5n^2 + 1}{6} \Bigr) \wedge \Bigl( \tau_n \ge 3 \implies \Bigl(\Bigl[\frac{1}{2\tau_n}, |E_n|\Bigr] \neq \emptyset \iff \tau_n \ge \frac{n^2}{\kappa_{\mathrm{B}}}\Bigr) \wedge \Bigl(|E_n| \ge \frac{1}{6} \iff \kappa_{\mathrm{B}} \ge \frac{n^2}{3}\Bigr) \wedge \Delta_n = \frac{\kappa_{\mathrm{B}}(2n + 1)}{2 n^2(n + 1)^2} \wedge \Bigl(\Delta_n \ge \frac{1}{6} \iff \kappa_{\mathrm{B}} \ge \frac{n^2(n + 1)^2}{3(2n + 1)}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
f(x) := \frac{3(1 + x)}{2(4 + 3x)^2} \implies f'(x) = \frac{-3(2 + 3x)}{2(4 + 3x)^3} < 0\ (x \ge 0) &\implies \frac{|E_1|}{\mu_{\mathrm{p}} + \mu_\ell} \le f(0)\,\varepsilon_{\mathrm{EM}}^2 = \frac{3}{32}\varepsilon_{\mathrm{EM}}^2 && [\text{T.AT.0.1}, \text{M.QB.2.2}] \\
2 \mu_{\mathrm{r}} |E_n| = \frac{\varepsilon_{\mathrm{EM}}^2 \mu_{\mathrm{r}}^2}{n^2} = \frac{1}{a_{\mathrm{B}}^2 n^2} &\implies (\Delta x_{n\ell}\Delta p_n)^2 = \frac{5n^2 + 1 - 3\ell(\ell + 1)}{6} && [\text{D.AT.1.1}, \text{M.FR.1.1}] \\
0 \le \ell \le n - 1 \implies 0 \le \ell(\ell + 1) \le n(n - 1) &\implies 2n^2 + 3n + 1 \le 5n^2 + 1 - 3\ell(\ell + 1) \le 5n^2 + 1 && [\text{M.FR.1.1}] \\
\frac{1}{2\tau_n} \le \frac{\kappa_{\mathrm{B}}}{2n^2} \iff \tau_n \ge \frac{n^2}{\kappa_{\mathrm{B}}} &\wedge \frac{\kappa_{\mathrm{B}}(2n + 1)}{2n^2(n + 1)^2} \ge \frac{1}{6} \iff \kappa_{\mathrm{B}} \ge \frac{n^2(n + 1)^2}{3(2n + 1)} && [\text{D.AT.2.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.AT.3.1 [\mathfrak{m}_{[2]},\mathcal{E}_A,\mathcal{F}_A,\eta_A,G_A,b_A,\xi]
Type: \mathfrak{m}_{[2]}, b_A^{\mathrm{ens}}, b_A^{\mathrm{col}}, b_A, \xi \in \mathbb{R}_{\ge 0} \wedge \mathcal{E}_A, \mathcal{F}_A, \eta_A, G_A \in \tau
Sema:
\mathfrak{m}_{[2]} := \frac{2\ln 2}{\mathfrak{h}} \wedge \mathcal{E}_A := \binom{A}{2} \wedge \mathcal{F}_A := \binom{A}{3} \wedge \eta_A := A - \mathcal{E}_A + \mathcal{F}_A \wedge G_A := \mathcal{E}_A + 3\mathcal{F}_A \wedge b_A^{\mathrm{ens}} := A\mathcal{B}_{\mathrm{ens}}^{(3)} - \mathcal{B}_{\mathrm{ens}}^{(3A)} \wedge b_A^{\mathrm{col}} := \varepsilon_{\mathrm{col}} G_A \mathfrak{m}_{[2]} \wedge b_A := b_A^{\mathrm{ens}} + b_A^{\mathrm{col}} \wedge \xi := \frac{\mu_\ell^{\mathrm{pole}}}{\mu_\ell} \wedge f_A(\xi) := \frac{\xi(3A + 1)}{3A + \xi}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.1}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.3.1}, \text{D.HD.4.1}, \text{D.HD.11.1}, \text{D.HD.16.1}, \text{D.AT.0.1}

T.AT.3.1 [\mathfrak{m}_{[2]},G_A,b_A,\xi]
Stmt: \Bigl( \frac{M(A, 0)}{\mathfrak{m}_{[2]}} = 3A \wedge 2\Delta x_{\mathrm{B}}^{\mathrm{N}} = \frac{\mathfrak{h}}{3\ln 2} < \mathfrak{h} \wedge \bigl(\mathcal{E}_A, \mathcal{F}_A, \eta_A, G_A\bigr)_{A=2}^{4} = \bigl((1,0,1,1), (3,1,1,6), (6,4,2,18)\bigr) \Bigr) \wedge \Bigl( \forall A \in \{2,3,4\}, \forall u \in [0, 1) : b_A^{\mathrm{ens}} = 6A\Bigl(\frac{1}{D_3(u)} - \frac{1}{D_{3A}(u)}\Bigr)\frac{\ln 2}{\mathfrak{h}} \ge 0 \wedge \bigl(b_A^{\mathrm{ens}} = 0 \iff u = 0\bigr) \wedge \frac{b_3^{\mathrm{col}}}{b_2^{\mathrm{col}}} = 6 \wedge \frac{b_4^{\mathrm{col}}}{b_2^{\mathrm{col}}} = 18 \wedge \frac{b_A^{\mathrm{col}}}{\mathcal{E}_A} = \varepsilon_{\mathrm{col}}(A - 1)\mathfrak{m}_{[2]} \Bigr) \wedge \Bigl( \Bigl(\frac{\mu_{\mathrm{pole}}}{\mu_{\mathrm{hid}}}\Bigr)^2 = \rho_{\mathrm{B}}\frac{\lambda}{E_{\mathrm{int}}^2} \wedge \xi^2 = \frac{\rho_{\mathrm{B}}\lambda_\ell}{4} \wedge \mu_{\mathrm{r}}^{(A,\times)} := \frac{M(A, 0)\,(\xi \mu_\ell)}{M(A, 0) + \xi \mu_\ell} = \mu_{\mathrm{r}}^{(A)}\, f_A(\xi) \wedge f_A(1) = 1 \wedge \forall \xi > 0 : f_A'(\xi) = \frac{3A(3A + 1)}{(3A + \xi)^2} > 0 \Bigr)
Proof:
\[\begin{aligned}
\ln 2 > \tfrac{1}{2} > \tfrac{1}{3} \implies 2\Delta x_{\mathrm{B}}^{\mathrm{N}} = \frac{\mathfrak{h}}{3\ln 2} < \mathfrak{h} &\wedge \frac{G_A}{\mathcal{E}_A} = 1 + \frac{3\binom{A}{3}}{\binom{A}{2}} = 1 + (A - 2) = A - 1 && [\text{D.AT.3.1}, \text{T.BT.1.1}, \text{M.BO.1.1}] \\
A\Bigl(\frac{6}{D_3} - 6\Bigr) - \Bigl(\frac{6A}{D_{3A}} - 6A\Bigr) = 6A\Bigl(\frac{1}{D_3} - \frac{1}{D_{3A}}\Bigr) &\wedge \bigl(u \in (0, 1) \implies D_{3A}(u) > D_3(u) > 0\bigr) && [\text{D.AT.3.1}, \text{T.HD.15.1}, \text{M.FR.1.1}] \\
\frac{\hat{\mu}'^2\lambda}{(E_{\mathrm{int}}\ln 2/\mathfrak{h})^2} = \rho_{\mathrm{B}}\frac{\lambda}{E_{\mathrm{int}}^2} &\wedge M(A, 0) = 3A \mu_\ell \implies \frac{3A\xi \mu_\ell}{3A + \xi} = \frac{3A \mu_\ell}{3A + 1}\cdot\frac{\xi(3A + 1)}{3A + \xi} && [\text{D.AT.3.1}, \text{T.HD.7.3}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.AT.4.1 [\mathfrak{d}_n,\eta]
Type: \mathfrak{d}_n, \eta \in \mathbb{R}_{\ge 0}
Sema:
\mathfrak{d}_n := \frac{1}{6} - \frac{1}{2\tau_n} \wedge \eta := c\varepsilon_{\mathrm{EM}}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.HD.5.1}, \text{D.HD.11.1}

T.AT.4.1 [\mathfrak{d}_n,\kappa_{\mathrm{B}},\mu_\ell]
Stmt: \Bigl( \log_2 C_{\mathfrak q} = \log_2 16 = 4 \wedge \tau_n \ge 3 \implies \mathfrak{d}_n \ge 0 \wedge \mathfrak{d}_{n_i} - \mathfrak{d}_{n_f} = \frac{1}{2\tau_{n_f}} - \frac{1}{2\tau_{n_i}} \wedge \frac{|E_1|}{\mu_\ell} = \frac{3\varepsilon_{\mathrm{EM}}^2(1 + c\varepsilon_{\mathrm{EM}})}{2(4 + 3c\varepsilon_{\mathrm{EM}})} \Bigr) \wedge \Bigl( \forall n_i > n_f \ge 1 : \mathfrak{M}_{n_i}(1, 1) = \mathfrak{M}_{n_f}(1, 1) + \Delta E_{n_i\to n_f} \wedge \frac{\Delta E_{n_i\to n_f}}{n_f^{-2} - n_i^{-2}} = \frac{\kappa_{\mathrm{B}}}{2} \wedge \kappa_{\mathrm{B}} = 2\Delta E_{n_i\to n_f}\frac{n_i^2 n_f^2}{n_i^2 - n_f^2} \Bigr) \wedge \Bigl( \mu_\ell = \frac{3A + 1}{3A}\, \mu_{\mathrm{r}}^{(A)} \wedge \frac{\mu_\ell}{\mu_{\mathrm{r}}} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3(1 + c\varepsilon_{\mathrm{EM}})} \wedge \Bigl( \kappa_{\mathrm{B}} = \varepsilon_{\mathrm{EM}}^2 \mu_{\mathrm{r}} \iff 6 c\ln 2\,\varepsilon_{\mathrm{EM}}^3 + 6\ln 2\,\varepsilon_{\mathrm{EM}}^2 - 3 c \kappa_{\mathrm{B}}\mathfrak{h}\,\varepsilon_{\mathrm{EM}} - 4\kappa_{\mathrm{B}}\mathfrak{h} = 0 \Bigr) \wedge \Bigl( c = 0 \implies \varepsilon_{\mathrm{EM}}^2 = \frac{\kappa_{\mathrm{B}}\mathfrak{h}(3A + 1)}{6A\ln 2} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{|E_1|}{\mu_\ell} = \frac{\varepsilon_{\mathrm{EM}}^2 \mu_{\mathrm{r}}}{2 \mu_\ell} = \frac{\varepsilon_{\mathrm{EM}}^2}{2}\cdot\frac{3(1 + c\varepsilon_{\mathrm{EM}})}{4 + 3c\varepsilon_{\mathrm{EM}}} &\wedge \mathfrak{M}_{n_i}(1,1) - \mathfrak{M}_{n_f}(1,1) = E_{n_i} - E_{n_f} = \Delta E_{n_i\to n_f} && [\text{D.AT.2.1}, \text{T.AT.0.1}, \text{M.FR.1.1}] \\
\Delta E_{n_i\to n_f} = \frac{\kappa_{\mathrm{B}}}{2}\frac{n_i^2 - n_f^2}{n_i^2 n_f^2} &\implies \kappa_{\mathrm{B}} = 2\Delta E_{n_i\to n_f}\frac{n_i^2 n_f^2}{n_i^2 - n_f^2} && [\text{D.AT.1.1}, \text{D.AT.2.1}, \text{M.FR.1.1}] \\
\frac{\mu_\ell}{\mu_{\mathrm{r}}} = \frac{2\ln 2/\mathfrak{h}}{6\ln 2(1 + c\varepsilon_{\mathrm{EM}})/(\mathfrak{h}(4 + 3c\varepsilon_{\mathrm{EM}}))} = \frac{4 + 3c\varepsilon_{\mathrm{EM}}}{3(1 + c\varepsilon_{\mathrm{EM}})} &\wedge \varepsilon_{\mathrm{EM}}^2\frac{6\ln 2(1 + c\varepsilon_{\mathrm{EM}})}{\mathfrak{h}(4 + 3c\varepsilon_{\mathrm{EM}})} = \kappa_{\mathrm{B}} \iff 6c\ln 2\,\varepsilon_{\mathrm{EM}}^3 + 6\ln 2\,\varepsilon_{\mathrm{EM}}^2 - 3c\kappa_{\mathrm{B}}\mathfrak{h}\,\varepsilon_{\mathrm{EM}} - 4\kappa_{\mathrm{B}}\mathfrak{h} = 0 && [\text{T.AT.0.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.AT.4.2 [\eta,M,\mu_{\mathrm{r}}^{(A,Z)}]
Stmt: \Bigl( \frac{M(A, Z)}{m_{\mathrm{pole}}} = A + Z\eta \wedge \frac{M(A, Z) + Z \mu_\ell}{m_{\mathrm{pole}}} = A + Z\eta + \frac{Z}{3} \wedge \frac{\mu_{\mathrm{r}}^{(A,Z)}}{m_{\mathrm{pole}}} = \frac{A + Z\eta}{3A + 3Z\eta + 1} \wedge \frac{\mathfrak{M}_n(A, Z)}{m_{\mathrm{pole}}} = A + Z\eta + \frac{1}{3} - \frac{Z^2 \varepsilon_{\mathrm{EM}}^2}{2n^2}\cdot\frac{A + Z\eta}{3A + 3Z\eta + 1} \Bigr) \wedge \Bigl( \forall m_{\mathrm{nuc}}, \mu_{\mathrm{p}}', m_{\mathrm{pole}}' \in \mathbb{R}_{>0} : \bigl( \eta_{\mathrm{meas}} := \frac{\mu_{\mathrm{p}}'}{m_{\mathrm{pole}}'} - 1 \wedge B := Z \mu_{\mathrm{p}}' + (A - Z) m_{\mathrm{pole}}' - m_{\mathrm{nuc}} \implies m_{\mathrm{nuc}} - (A + Z\eta) m_{\mathrm{pole}}' = Z m_{\mathrm{pole}}'(\eta_{\mathrm{meas}} - \eta) - B \bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{\Delta m_{\mathrm{EM}}}{m_{\mathrm{pole}}} = \frac{6 c\varepsilon_{\mathrm{EM}}\ln 2/\mathfrak{h}}{6\ln 2/\mathfrak{h}} = \eta \wedge \frac{\mu_\ell}{m_{\mathrm{pole}}} = \frac{1}{3} &\implies \frac{M(A,Z)}{m_{\mathrm{pole}}} = A + Z\eta \wedge \frac{M(A,Z) + Z \mu_\ell}{m_{\mathrm{pole}}} = A + Z\eta + \frac{Z}{3} && [\text{D.AT.0.1}, \text{D.AT.4.1}, \text{M.FR.1.1}] \\
\frac{(A + Z\eta)\cdot\frac{1}{3}}{(A + Z\eta) + \frac{1}{3}} = \frac{A + Z\eta}{3A + 3Z\eta + 1} &\implies \frac{\mathfrak{M}_n(A, Z)}{m_{\mathrm{pole}}} = A + Z\eta + \frac{1}{3} - \frac{Z^2\varepsilon_{\mathrm{EM}}^2}{2n^2}\cdot\frac{A + Z\eta}{3A + 3Z\eta + 1} && [\text{D.AT.2.1}, \text{M.FR.1.1}] \\
m_{\mathrm{nuc}} = Z(1 + \eta_{\mathrm{meas}})m_{\mathrm{pole}}' + (A - Z)m_{\mathrm{pole}}' - B &= (A + Z\eta_{\mathrm{meas}})m_{\mathrm{pole}}' - B \implies m_{\mathrm{nuc}} - (A + Z\eta)m_{\mathrm{pole}}' = Z m_{\mathrm{pole}}'(\eta_{\mathrm{meas}} - \eta) - B && [\text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.AT.5.1 [\rho_{\mathcal{V}},\rho_{\mathcal{R}},E_\mu,B^\mu,u^\mu(s),M_{ij},\psi]
Type: \rho_{\mathcal{V}}, \rho_{\mathcal{R}} \in \mathcal{D}_1(\mathbb{C}^4) \wedge E_\mu, B^\mu, I_1, I_2, \Phi_i, c_\omega \in \mathbb{R} \wedge u^\mu : (-1, 1) \to \mathbb{R}^4 \wedge M_{ij} \in M_3(\mathbb{R}) \wedge \psi : \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}
Sema:
\rho_{\mathcal{V}} := \Pi_{\mathcal{V}} \wedge \rho_{\mathcal{R}} := \tfrac{1}{3}\Pi_{\mathcal{R}} \wedge E_\mu := F_{\mu\nu} u^\nu \wedge B^\mu := \tfrac{1}{2}\epsilon^{\mu\nu\rho\sigma} u_\nu F_{\rho\sigma} \wedge I_1 := F_{\mu\nu} F^{\mu\nu} \wedge I_2 := F_{\mu\nu}({}^*F)^{\mu\nu} \wedge u^\mu(s) := \Bigl(\frac{1 + s^2}{1 - s^2}, \frac{2s}{1 - s^2}, 0, 0\Bigr) \wedge M_{ij} := \delta_{ij} + \varkappa q_{ij} \wedge c_\omega := \varkappa\beta\|\omega\|_M \wedge \psi(E) := \frac{E}{\sqrt{1 + c_\omega^2 E^2}} \wedge \Phi_i := \omega^j F_{ij}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.1}, \text{D.BT.3.4}, \text{D.QB.0.4}, \text{D.QB.0.5}, \text{D.QB.1.8}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.2.3}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.16.1}, \text{D.AT.0.1}

T.AT.5.1 [\rho_{\mathcal{V}},\rho_{\mathcal{R}},\mathcal{E}_{++},\mathcal{E}_{+-},\upsilon]
Stmt: \Bigl( \mathfrak{T}(\rho_{\mathcal{V}} - \rho_\circ)^2 = \tfrac{3}{4} \wedge \mathfrak{T}(\rho_{\mathcal{R}} - \rho_\circ)^2 = \tfrac{1}{12} \wedge S(\rho_{\mathcal{V}} \| \rho_\circ) = \ln 4 = 2\ln 2 \wedge S(\rho_{\mathcal{R}} \| \rho_\circ) = \ln\tfrac{4}{3} \wedge [\mu_{\mathrm{hid}}\mathfrak{h}] = 0 \Bigr) \wedge \Bigl( \dim(\mathcal{E}_{++}, \mathcal{E}_{+-}, \mathcal{E}_{-+}, \mathcal{E}_{--}) = (7, 3, 3, 3) \wedge \{g_{00}, g_{ij}\} \subset \mathcal{E}_{++} \wedge \{g_{0i}\} \subset \mathcal{E}_{+-} \wedge \dim\mathcal{E}_{++} + \dim\mathcal{E}_{+-} = 10 \Bigr) \wedge \Bigl( \upsilon = 2\cos\frac{\pi}{10} > 1 \implies \frac{50}{1 - \upsilon} < 0 < \frac{100}{2 - \upsilon} = \frac{50}{1 - \mathsf{c}} = \frac{\mathcal{R}_2}{\mathcal{R}_5} \Bigr)
Proof:
\[\begin{aligned}
\operatorname{spec}(\rho_{\mathcal{V}}) = (1, 0, 0, 0) \wedge \operatorname{spec}(\rho_{\mathcal{R}}) = (\tfrac{1}{3}, \tfrac{1}{3}, \tfrac{1}{3}, 0) &\implies \mathfrak{T}(\rho_{\mathcal{V}} - \rho_\circ)^2 = \tfrac{3}{4} \wedge \mathfrak{T}(\rho_{\mathcal{R}} - \rho_\circ)^2 = \tfrac{1}{12} && [\text{D.AT.5.1}, \text{M.BT.3.1}] \\
S(\rho \| \rho_\circ) = \mathfrak{T}(\rho\ln\rho) + \ln 4 &\implies S(\rho_{\mathcal{V}} \| \rho_\circ) = \ln 4 = 2\ln 2 \wedge S(\rho_{\mathcal{R}} \| \rho_\circ) = \ln\tfrac{4}{3} && [\text{D.AT.5.1}, \text{M.QB.2.2}] \\
\eta = (-, +, +, +) \wedge g_{\mu\nu} = g_{\nu\mu} &\implies \eta^0\eta^0 = \eta^i\eta^j = +1 \wedge \eta^0\eta^i = -1 \implies (7, 3) \in (\mathcal{E}_{++}, \mathcal{E}_{+-}) && [\text{T.QB.0.4}, \text{M.BT.3.1}] \\
\frac{\pi}{10} < \frac{\pi}{3} \implies \cos\frac{\pi}{10} > \frac{1}{2} \implies \upsilon > 1 &\implies \frac{50}{1 - \upsilon} < 0 < \frac{100}{2 - \upsilon} = \frac{50}{1 - \mathsf{c}} = \frac{\mathcal{R}_2}{\mathcal{R}_5} && [\text{T.HD.8.4}, \text{T.HD.11.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.AT.5.2 [E_\mu,B^\mu,u^\mu(s),w]
Stmt: \Bigl( E_\mu u^\mu = B^\mu u_\mu = 0 \wedge I_1 = 2(B^2 - E^2) \wedge I_2 = -4 E\cdot B \wedge \forall s \in (-1, 1) : \eta_{\mu\nu} u^\mu(s) u^\nu(s) = -1 \Bigr) \wedge \Bigl( n^\mu = (\mathcal{N}^{-1}, -\mathcal{N}^i \mathcal{N}^{-1}) \implies E_i = \frac{1}{\mathcal{N}}(F_{i0} - \mathcal{N}^j F_{ij}) \wedge E_i(\mathcal{N}) - E_i(-\mathcal{N}) = -\frac{2}{\mathcal{N}}\mathcal{N}^j F_{ij} \Bigr) \wedge \Bigl( \Delta x^0(e) \neq 0 \wedge \widehat{ds}^{\,2}(e) = \kappa_e \in \mathbb{Z}_{\ge 1} \wedge \Omega > 0 \implies ds^2(e) = \kappa_e\,\mathfrak{h}^2 \wedge \bigl(q = 0 \wedge w = 0 \implies |\Delta x|^2 = (\Delta x^0)^2 + \frac{\kappa_e \mathfrak{h}^2}{\Omega^2} > (\Delta x^0)^2 > 0\bigr) \wedge \frac{\partial\widehat{ds}^{\,2}(e)}{\partial w_i} = \frac{2\varkappa\beta\Omega^2}{\mathfrak{h}^2}\Delta x^0\Delta x^i \wedge (w\cdot\Delta x)(e) = \frac{\mathfrak{h}^2\kappa_e/\Omega^2 + (\Delta x^0)^2 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta\Delta x^0} \Bigr)
Proof:
\[\begin{aligned}
F_{\mu\nu} = -F_{\nu\mu} \implies F_{\mu\nu} u^\mu u^\nu = 0 &\wedge -\Bigl(\frac{1 + s^2}{1 - s^2}\Bigr)^2 + \Bigl(\frac{2s}{1 - s^2}\Bigr)^2 = \frac{-(1 - s^2)^2}{(1 - s^2)^2} = -1 && [\text{D.AT.5.1}, \text{M.FR.1.1}] \\
E_i = F_{i0} n^0 + F_{ij} n^j = \frac{1}{\mathcal{N}}(F_{i0} - \mathcal{N}^j F_{ij}) &\implies E_i(\mathcal{N}) - E_i(-\mathcal{N}) = -\frac{2}{\mathcal{N}}\mathcal{N}^j F_{ij} && [\text{T.HD.4.1}, \text{M.FR.1.1}] \\
\kappa_e \mathfrak{h}^2 = \Omega^2\bigl(-(\Delta x^0)^2 + 2\varkappa\beta (w\cdot\Delta x)\Delta x^0 + M_{ij}\Delta x^i\Delta x^j\bigr) &\implies (w\cdot\Delta x)(e) = \frac{\mathfrak{h}^2\kappa_e/\Omega^2 + (\Delta x^0)^2 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta\Delta x^0} && [\text{D.AT.5.1}, \text{T.HD.4.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.AT.5.3 [\psi,E_i^{\mathrm{mix}}]
Stmt: \Bigl( w_i(R) = \omega_i E_{\mathrm{int}}(R) \implies \mathcal{N}^2 = \Omega^2(1 + c_\omega^2 E_{\mathrm{int}}^2) \wedge \mathcal{N}^i = \varkappa\beta E_{\mathrm{int}} M^{ij}\omega_j \wedge \langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}} = -\frac{\varkappa\beta}{\Omega}\langle\psi(E_{\mathrm{int}})\rangle_{\mathcal{E}}\,\Phi_i \Bigr) \wedge \Bigl( \forall E \ge 0 : \psi'(E) = (1 + c_\omega^2 E^2)^{-3/2} > 0 \wedge \psi(E) < \frac{1}{c_\omega} \wedge c_\omega\psi(2n) = \frac{2n c_\omega}{\sqrt{1 + 4c_\omega^2 n^2}} \Bigr) \wedge \Bigl( \forall n \in \tau_+, \forall \varepsilon_q \in [0, \tfrac{1}{4}) : \bigl|\langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}}\bigr| \le \bigl|\langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}}\bigr|_{\varepsilon_q = 0} < \frac{|\Phi_i|}{\Omega\|\omega\|_M} \wedge \bigl(n = 1 \implies \langle\psi\rangle_{\mathcal{E}} = \psi(2)\bigr) \Bigr)
Proof:
\[\begin{aligned}
\gamma_{ij} = \Omega^2 M_{ij} \wedge \mathcal{N}_i = \Omega^2\varkappa\beta\omega_i E &\implies \mathcal{N}^i = \varkappa\beta E M^{ij}\omega_j \wedge \mathcal{N}^2 = \Omega^2 + \gamma^{ij}\mathcal{N}_i\mathcal{N}_j = \Omega^2(1 + c_\omega^2 E^2) && [\text{D.AT.5.1}, \text{T.HD.4.1}, \text{M.FR.1.1}] \\
-\frac{\mathcal{N}^j F_{ij}}{\mathcal{N}} = -\frac{\varkappa\beta}{\Omega}\frac{E}{\sqrt{1 + c_\omega^2 E^2}}\omega^j F_{ij} &\implies \langle E_i^{\mathrm{mix}}\rangle_{\mathcal{E}} = -\frac{\varkappa\beta}{\Omega}\langle\psi\rangle_{\mathcal{E}}\Phi_i && [\text{D.AT.5.1}, \text{T.AT.5.2}, \text{M.FR.1.1}] \\
\psi'(E) = (1 + c_\omega^2 E^2)^{-3/2} > 0 \wedge \psi(E) < \frac{1}{c_\omega} &\wedge \forall j \in \{1,\dots,n\} : \psi(2j) \le \psi(2n) \implies \langle\psi\rangle_{\mathcal{E}} \le \psi(2n) < \frac{1}{c_\omega} && [\text{T.HD.15.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

D.AT.6.1 [2T,\mathcal{W},b,\Sigma]
Type: 2T \subset \mathrm{SU}(2) \wedge \mathcal{W} \in M_{16}(\mathbb{Q}) \wedge b : \mathcal{D}_1(\mathbb{C}^4) \to [0, 1] \wedge \Sigma \in \mathfrak{H}(\mathbb{C}^4)
Sema:
2T := \Bigl\{ \pm I_2, \pm i\sigma_1, \pm i\sigma_2, \pm i\sigma_3, \frac{\pm I_2 \pm i\sigma_1 \pm i\sigma_2 \pm i\sigma_3}{2} \Bigr\} \wedge \mathcal{W}_{ab}{}^{cd} := \frac{(\Pi_{\mathcal{R}})_{ab}(\Pi_{\mathcal{R}})^{cd}}{3} + (\Pi_{\mathcal{V}})_{ab}(\Pi_{\mathcal{V}})^{cd} \wedge b(\rho) := \mathfrak{T}(\Pi_{\mathcal{R}}\rho) \wedge \Sigma := \sum_{i=1}^{3} \sigma_i \otimes \sigma_i
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.4}, \text{D.BT.3.1}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.BT.3.4}, \text{D.QB.0.2}, \text{D.QB.0.4}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.AT.0.1}

T.AT.6.1 [2T,\mathcal{W},b]
Stmt: \Bigl( |2T| = 24 \wedge 2T / \{\pm I_2\} \cong A_4 \wedge \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : \mathrm{tw}(\rho) = \frac{1}{24}\sum_{U \in 2T} (U \otimes U)\rho(U \otimes U)^\dagger \Bigr) \wedge \Bigl( \mathcal{W}^2 = \mathcal{W} \wedge \operatorname{rk}\mathcal{W} = 2 \wedge \operatorname{im}\mathcal{W} = \operatorname{span}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} \Bigr) \wedge \Bigl( \operatorname{End}_{\mathrm{SU}(2)}(\mathbb{C}^4) = \{ X \in M_4(\mathbb{C}) : \forall i \in \{1,2,3\}, [X, W_i] = 0 \} = \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} \wedge \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : \mathfrak{T}(\Pi_{\mathcal{V}}\rho) = 1 - b(\rho) \Bigr) \wedge \Bigl( \bigl(\mathfrak{T}(\Pi_{\mathcal{V}}\rho) \le \varepsilon_q \vee \mathfrak{T}(\Pi_{\mathcal{V}}\rho) \ge 1 - \varepsilon_q\bigr) \iff \bigl(b(\rho) \ge 1 - \varepsilon_q \vee b(\rho) \le \varepsilon_q\bigr) \Bigr)
Proof:
\[\begin{aligned}
\vee^2(\mathbb{C}^2) \wedge \neg\exists W : \bigl(0 \subsetneq W \subsetneq \vee^2(\mathbb{C}^2) \wedge \forall \pi \in A_4 : P_\pi W = W\bigr) \wedge \dim \vee^2(\mathbb{C}^2) = 3 \wedge \wedge^2(\mathbb{C}^2) \wedge \forall \pi \in A_4 : P_\pi\big|_{\wedge^2(\mathbb{C}^2)} = I_2 \wedge \dim \wedge^2(\mathbb{C}^2) = 1 &\implies \operatorname{End}_{2T}(\mathbb{C}^4) = \operatorname{End}_{\mathrm{SU}(2)}(\mathbb{C}^4) = \operatorname{span}_{\mathbb{C}}\{\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}\} && [\text{D.AT.6.1}, \text{T.HD.14.1}, \text{M.BO.1.2}, \text{M.BT.3.3}] \\
\mathrm{tw}(\rho) \in \operatorname{End}_{\mathrm{SU}(2)}(\mathbb{C}^4) \wedge \mathrm{tw}^2 = \mathrm{tw} \wedge \mathrm{tw}\big|_{\operatorname{End}_{\mathrm{SU}(2)}(\mathbb{C}^4)} = \mathrm{id} &\implies \mathrm{tw}(\rho) = \frac{1}{24}\sum_{U \in 2T} (U\otimes U)\rho(U\otimes U)^\dagger && [\text{M.BT.3.3}, \text{M.BT.3.1}] \\
\Pi_{\mathcal{R}}^2 = \Pi_{\mathcal{R}} \wedge \Pi_{\mathcal{V}}^2 = \Pi_{\mathcal{V}} \wedge \Pi_{\mathcal{R}}\Pi_{\mathcal{V}} = 0 \wedge \mathfrak{T}(\Pi_{\mathcal{R}}, \Pi_{\mathcal{V}}) = (3, 1) &\implies \mathcal{W}^2 = \mathcal{W} \wedge \operatorname{rk}\mathcal{W} = 2 && [\text{D.AT.6.1}, \text{M.BT.3.1}] \\
\Pi_{\mathcal{R}} + \Pi_{\mathcal{V}} = I_4 \wedge \mathfrak{T}\rho = 1 &\implies \mathfrak{T}(\Pi_{\mathcal{V}}\rho) = 1 - b(\rho) && [\text{D.AT.6.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.AT.6.2 [F,\Sigma,b]
Stmt: \Bigl( F = \tfrac{1}{2}(E_0 + \Sigma) \wedge \Pi_{\mathcal{R}} = \tfrac{3}{4} E_0 + \tfrac{1}{4}\Sigma \wedge \Pi_{\mathcal{V}} = \tfrac{1}{4} E_0 - \tfrac{1}{4}\Sigma \Bigr) \wedge \Bigl( \forall \rho \in \mathcal{D}_1(\mathbb{C}^4) : b(\rho) = \tfrac{3}{4} + \tfrac{1}{4}\mathfrak{T}(\Sigma\rho) \wedge \mathfrak{T}(\Sigma\rho) = 4 b(\rho) - 3 \in [-3, 1] \Bigr) \wedge \Bigl( E_0, \Sigma \in \mathcal{E}_{++} \wedge W_i \in \mathcal{E}_{+-} \wedge \det(I_3 + \varkappa q) = 1 + \varkappa\operatorname{tr}(q) + O(\varkappa^2) \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{2}\Bigl(I_4 + \sum_{i=1}^{3}\sigma_i \otimes \sigma_i\Bigr) = F &\implies \Pi_{\mathcal{R}} = \tfrac{1}{2}(E_0 + F) = \tfrac{3}{4}E_0 + \tfrac{1}{4}\Sigma \wedge \Pi_{\mathcal{V}} = \tfrac{1}{4}E_0 - \tfrac{1}{4}\Sigma && [\text{D.AT.6.1}, \text{M.BT.3.1}] \\
\mathfrak{T}(E_0\rho) = \mathfrak{T}\rho = 1 &\implies b(\rho) = \tfrac{3}{4} + \tfrac{1}{4}\mathfrak{T}(\Sigma\rho) \implies \mathfrak{T}(\Sigma\rho) = 4b(\rho) - 3 \in [-3, 1] && [\text{D.AT.6.1}, \text{M.FR.1.1}] \\
\eta^0\eta^0 = \eta^i\eta^j = +1 \wedge \eta^0\eta^i = -1 &\implies E_0, \Sigma \in \mathcal{E}_{++} \wedge W_i \in \mathcal{E}_{+-} \wedge \det(I_3 + \varkappa q) = 1 + \varkappa\operatorname{tr}(q) + O(\varkappa^2) && [\text{T.AT.5.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

D.AT.7.1 [\mathcal{T}_{\mathcal{J}}^2,f_{\mathrm{adm}}]
Type: \mathcal{T}_{\mathcal{J}}^2(c) : \mathbf{Set} \wedge f_{\mathrm{adm}} : \tau \times [0, 1] \to [0, 1]
Sema:
\mathcal{T}_{\mathcal{J}}^2(c) := \mathcal{T}_{\mathcal{J}}(c) \otimes \mathcal{T}_{\mathcal{J}}(c^{\mathrm{CP}}) \wedge f_{\mathrm{adm}}(n, p) := \sum_{k=0}^{\min(3, n)} \binom{n}{k} p^k (1 - p)^{n - k}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.BO.4.1}, \text{D.HD.11.1}, \text{D.HD.12.1}

T.AT.7.1 [C_{\mathfrak q},N_{\mathrm{col}},\Pi_k]
Stmt: \Bigl( \bigl(\forall n \in \tau : D_\tau(n) = 2^{n+1} \le C_{\mathfrak q} = 16 \iff n \le 3\bigr) \wedge N_{\mathrm{col}} = \lfloor\log_2 C_{\mathfrak q}\rfloor - 1 = 3 \Bigr) \wedge \Bigl( \forall k \in \tau_+ : j\bigl(\mathrm{Sym}^k(\mathbb{C}^2)\bigr) = \frac{k}{2} > 0 \wedge \forall k \ge 3 : \dim\wedge^k(\mathbb{C}^2) = 0 \wedge \forall n \le 3 : \operatorname{rk}\bigl(\mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)}\bigr) = 0 \Bigr) \wedge \Bigl( g_{\mu\nu} = \eta_{\mu\nu} + \frac{\mathfrak{h} E_{\mathrm{int}}}{2r}\mathbb{1}_4 \wedge \Omega > 0 \implies \mathcal{N}_i \mathcal{N}^i = 0 \implies \varkappa\beta w_i = 0 \Bigr)
Proof:
\[\begin{aligned}
2^{n+1} \le 16 \iff n + 1 \le 4 \iff n \le 3 &\wedge \lfloor\log_2 16\rfloor - 1 = 4 - 1 = 3 && [\text{T.BT.0.4}, \text{T.BT.1.2}, \text{T.BT.3.2}] \\
\operatorname{Tr}\bigl(\Pi_k\,\mathrm{diag}(z, z^{-1})^{\otimes k}\bigr) = \sum_{r=0}^{k} z^{k - 2r} \implies j = \frac{k}{2} > 0 &\wedge \binom{2}{k} = 0\ (k \ge 3) \wedge \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0\ (n \le 3) && [\text{T.BO.4.1}, \text{T.HD.13.2}, \text{M.BO.1.1}] \\
g_{00} = -\Bigl(1 - \frac{\mathfrak{h} E_{\mathrm{int}}}{2r}\Bigr) = -\mathcal{N}^2 \wedge g_{0i} = 0 &\implies \mathcal{N}_i = 0 \implies \Omega^2 \varkappa\beta w_i = 0 \implies \varkappa\beta w_i = 0 && [\text{T.HD.4.1}, \text{T.HD.14.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.AT.7.2 [\mathcal{T}_{\mathcal{J}}^2,f_{\mathrm{adm}}]
Stmt: \Bigl( (\hat{J}_+ \otimes \hat{J}_+)^2 = (\hat{J}_- \otimes \hat{J}_-)^2 = 0 \wedge \mathcal{T}_{\mathcal{J}}^2(c) \cong (\mathcal{J} \otimes \mathcal{J}) \otimes \mathcal{H}_{\mathrm{mes}}(c) \wedge \dim \mathcal{T}_{\mathcal{J}}^2(c) = 16(|k(c)| + 1)^2 \Bigr) \wedge \Bigl( \forall n \in \tau, \forall p \in [0, 1] : 1 - f_{\mathrm{adm}}(n, p) = \sum_{k=4}^{n} \binom{n}{k} p^k (1 - p)^{n - k} \wedge \Bigl(n \ge 4 \implies \frac{\partial}{\partial p}\bigl(1 - f_{\mathrm{adm}}(n, p)\bigr) = 4\binom{n}{4} p^3 (1 - p)^{n - 4} > 0 \wedge \forall p \in (0, 1) : \frac{\partial}{\partial p}\bigl(1 - f_{\mathrm{adm}}(n, p)\bigr) > 0\Bigr) \Bigr) \wedge \Bigl( O(8) = 496 \wedge 1 - f_{\mathrm{adm}}\bigl(8, \tfrac{1}{2}\bigr) = \frac{163}{256} \wedge O(8)\bigl(1 - f_{\mathrm{adm}}(8, \tfrac{1}{2})\bigr) = \frac{5053}{16} \Bigr)
Proof:
\[\begin{aligned}
\hat{J}_\pm^2 = 0 \implies (\hat{J}_\pm \otimes \hat{J}_\pm)^2 = \hat{J}_\pm^2 \otimes \hat{J}_\pm^2 = 0 &\wedge |k(c^{\mathrm{CP}})| = |k(c)| \implies \dim\mathcal{T}_{\mathcal{J}}^2(c) = 4\cdot 4(|k(c)| + 1)^2 && [\text{D.AT.7.1}, \text{T.HD.11.2}, \text{T.HD.12.1}] \\
\sum_{k=0}^{n} \binom{n}{k} p^k (1 - p)^{n - k} = (p + 1 - p)^n = 1 &\implies 1 - f_{\mathrm{adm}}(n, p) = \sum_{k=4}^{n} \binom{n}{k} p^k (1 - p)^{n - k} && [\text{D.AT.7.1}, \text{M.BO.1.1}] \\
\frac{d}{dp}\sum_{k=4}^{n} \binom{n}{k} p^k (1 - p)^{n - k} = n\binom{n-1}{3} p^3 (1 - p)^{n - 4} &= 4\binom{n}{4} p^3 (1 - p)^{n - 4} && [\text{M.FR.1.1}, \text{M.QB.2.2}] \\
O(8) = 2^9 - 16 = 496 \wedge \sum_{k=4}^{8} \binom{8}{k} = 70 + 56 + 28 + 8 + 1 = 163 &\implies 496\cdot\frac{163}{256} = \frac{5053}{16} && [\text{T.BT.1.1}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

D.AT.8.1 [\sigma_{\mathrm{shell}},S_{\mathrm{hor}},C_n,\mathfrak{Q}_B]
Type: \sigma_{\mathrm{shell}} : (1, k_{\mathrm{crit}}) \to \mathbb{R}_{>0} \wedge S_{\mathrm{hor}} : \tau_{\ge 2} \to \mathbb{R}_{>0} \wedge C_n \in \tau_+ \wedge \mathfrak{Q}_B : \mathbf{Set}
Sema:
\sigma_{\mathrm{shell}}(k) := -\mathcal{N}_{k,E}^2 \wedge S_{\mathrm{hor}}(E_{\mathrm{int}}) := \frac{4\pi r_s^2 \ln 2}{\mathfrak{h}^2} \wedge C_n := \frac{1}{n + 1}\binom{2n}{n} \wedge \mathfrak{Q}_B := \Bigl(\bigcup_{n=1}^{B} \{\pm 1\}^n\Bigr) \Big/\! \sim_{\mathrm{end}} \wedge \bigl(\sigma \sim_{\mathrm{end}} \sigma' \iff |\sigma| = |\sigma'| \wedge \sigma_1 = \sigma'_1 \wedge \sigma_{|\sigma|} = \sigma'_{|\sigma'|}\bigr)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.1.1}, \text{D.BO.0.1}, \text{D.BO.5.1}, \text{D.FR.0.6}, \text{D.FR.7.1}, \text{D.HD.2.1}, \text{D.HD.4.1}, \text{D.HD.14.1}

T.AT.8.1 [f_{v_i},\mathfrak{Q}_B,\sigma_{\mathrm{shell}},S_{\mathrm{hor}}]
Stmt: \Bigl( \forall n \in \tau_{\ge 2}, \forall \sigma \in \{\pm 1\}^n : \sum_{i=1}^{n-1} f_{v_i} = \frac{\sigma_n - \sigma_1}{2} = -q_{\mathrm{EM}}(\sigma) \wedge \bigl|\{\sigma \in \{\pm 1\}^n : q_{\mathrm{EM}}(\sigma) = 0\}\bigr| = 2^{n-1} \wedge \bigl|\{\sigma \in \{\pm 1\}^n : q_{\mathrm{EM}}(\sigma) = 0 \wedge \exists i : f_{v_i} \neq 0\}\bigr| = 2^{n-1} - 2 \Bigr) \wedge \Bigl( \forall B \in \tau_{\ge 2} : \Bigl|\bigcup_{n=1}^{B} \{\pm 1\}^n\Bigr| = 2^{B+1} - 2 \wedge |\mathfrak{Q}_B| = 4B - 2 \Bigr) \wedge \Bigl( \forall E_{\mathrm{int}} \in \tau_{\ge 2} : \Delta x_{\mathrm{B}} < \mathfrak{h} \le r_s \wedge k_{\mathrm{crit}} > 1 \wedge \frac{r_s - \Delta x_{\mathrm{B}}}{\Delta x_{\mathrm{B}}} = k_{\mathrm{crit}} - 1 = \frac{G_E}{4\pi} - 1 \wedge \forall k \in (1, k_{\mathrm{crit}}) : \sigma_{\mathrm{shell}}(k) = \frac{k_{\mathrm{crit}}}{k} - 1 \in (0, k_{\mathrm{crit}} - 1) \wedge S_{\mathrm{hor}}(E_{\mathrm{int}}) = \pi E_{\mathrm{int}}^2 \ln 2 = \frac{G_E}{2} = \frac{4\pi r_s^2}{4 G_N} \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{n-1} \frac{\sigma_{i+1} - \sigma_i}{2} = \frac{\sigma_n - \sigma_1}{2} = -q_{\mathrm{EM}}(\sigma) &\wedge \bigl(\forall i : f_{v_i} = 0 \iff \sigma_1 = \dots = \sigma_n\bigr) \implies \bigl|\{q_{\mathrm{EM}} = 0 \wedge \exists i : f_{v_i} \neq 0\}\bigr| = 2^{n-1} - 2 && [\text{D.QB.1.4}, \text{M.BO.1.1}] \\
\sum_{n=1}^{B} 2^n = 2^{B+1} - 2 &\wedge |\mathfrak{Q}_B| = 2 + \sum_{n=2}^{B} 4 = 4B - 2 && [\text{D.AT.8.1}, \text{M.BO.1.1}] \\
E_{\mathrm{int}} \ge 2 \implies E_{\mathrm{int}}^2 \ln 2 \ge \ln 16 > 2 &\implies \Delta x_{\mathrm{B}} = \frac{\mathfrak{h}}{E_{\mathrm{int}}\ln 2} < \mathfrak{h} \le \frac{\mathfrak{h} E_{\mathrm{int}}}{2} = r_s \wedge k_{\mathrm{crit}} = \frac{E_{\mathrm{int}}^2\ln 2}{2} = \frac{G_E}{4\pi} > 1 && [\text{D.HD.2.1}, \text{T.HD.15.2}, \text{M.QB.2.2}] \\
\sigma_{\mathrm{shell}}(k) = -\Bigl(1 - \frac{k_{\mathrm{crit}}}{k}\Bigr) = \frac{k_{\mathrm{crit}}}{k} - 1 &\wedge S_{\mathrm{hor}} = \frac{4\pi(\mathfrak{h}E_{\mathrm{int}}/2)^2\ln 2}{\mathfrak{h}^2} = \pi E_{\mathrm{int}}^2 \ln 2 = \frac{G_E}{2} = \frac{4\pi r_s^2}{4 G_N} && [\text{D.AT.8.1}, \text{T.BO.0.10}, \text{T.HD.14.1}] \quad \blacksquare
\end{aligned}\]

T.AT.8.2 [\varTheta_c,\mathrm{Rot},\mathrm{Aut}]
Stmt: \Bigl( \forall L \in \tau_+, \forall \kappa_1, \dots, \kappa_L \in \mathbb{R}_{\ge 0} : \Bigl(\sum_{e=1}^{L} \sqrt{\kappa_e}\Bigr)^2 \le L \sum_{e=1}^{L} \kappa_e \wedge \Bigl(\Bigl(\sum_{e=1}^{L} \sqrt{\kappa_e}\Bigr)^2 = L \sum_{e=1}^{L} \kappa_e \iff \forall e, e' : \kappa_e = \kappa_{e'}\Bigr) \wedge \Bigl(\kappa_e = 1 \wedge \Delta x^0 = 1 \implies (w\cdot\Delta x)(e) = \frac{\mathfrak{h}^2/\Omega^2 + 1 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta}\Bigr) \Bigr) \wedge \Bigl( \forall S \in \mathcal{P}_5 : |\mathrm{Rot}(\Gamma_S)| = 2 E(S) \wedge |\mathrm{Aut}(\Gamma_S)| = 4 E(S) \wedge \bigl|\mathrm{Stab}_{\mathrm{Rot}}(\vec{e})\bigr| = 1 \wedge \bigl|\mathrm{Stab}_{\mathrm{Aut}}(\vec{e})\bigr| = 2 \wedge \bigl(h \in \mathrm{Stab}_{\mathrm{Aut}}(\vec{e}) \setminus \{\mathrm{id}\} \implies \det h = -1 \wedge \operatorname{tr} h = +1 \wedge \dim(\mathbb{R}^3)^{\langle h \rangle} = 2\bigr) \Bigr)
Proof:
\[\begin{aligned}
\Bigl(\sum_{e=1}^{L} 1\cdot\sqrt{\kappa_e}\Bigr)^2 \le \Bigl(\sum_{e=1}^{L} 1^2\Bigr)\Bigl(\sum_{e=1}^{L} \kappa_e\Bigr) = L\sum_{e=1}^{L}\kappa_e &\wedge \Bigl(\kappa_e = 1 \wedge \Delta x^0 = 1 \implies (w\cdot\Delta x)(e) = \frac{\mathfrak{h}^2/\Omega^2 + 1 - M_{ij}\Delta x^i\Delta x^j}{2\varkappa\beta}\Bigr) && [\text{T.AT.5.2}, \text{M.QB.2.2}] \\
\bigl(|\mathrm{Rot}(\Gamma_S)|\bigr)_{\mathcal{P}_5} = (12, 24, 24, 60, 60) = \bigl(2E(S)\bigr)_{\mathcal{P}_5} &\wedge \bigl|\mathrm{Stab}_{\mathrm{Rot}}(\vec{e})\bigr| = 1 \implies |\mathrm{Rot}\cdot\vec{e}| = 2E(S) \wedge \bigl|\mathrm{Stab}_{\mathrm{Aut}}(\vec{e})\bigr| = 2 && [\text{M.BO.1.2}, \text{M.BO.1.1}] \\
h^2 = I_3 \wedge h \notin \mathrm{Rot} \implies \operatorname{spec}(h) = \{+1, +1, -1\} &\implies \det h = -1 \wedge \operatorname{tr} h = +1 \wedge \dim(\mathbb{R}^3)^{\langle h \rangle} = \frac{3 + 1}{2} = 2 && [\text{M.BO.1.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.AT.8.3 [Q_J,\delta K,C_n]
Stmt: \Bigl( \frac{d}{dp}\bigl(p(1 - p)\bigr) = (1 - p)^2 - p^2 = 1 - 2p \wedge \bigl(\varepsilon_q = \tfrac{1}{8} \iff p = \tfrac{1}{2} \iff x_+ = x_- \iff Q_J = Q_J^T\bigr) \wedge \operatorname{spec}\bigl(Q_J\big|_{x_+ = x_-}\bigr) = \{0, -2x_+\} \Bigr) \wedge \Bigl( \exists (E_{\mathrm{int}}, r, n_v) : E_{\mathrm{int}} > E_{\mathrm{crit}}(r) \wedge n_v \le 3 \Bigr) \wedge \Bigl( \exists (E_{\mathrm{int}}, r, n_v) : E_{\mathrm{int}} \le E_{\mathrm{crit}}(r) \wedge n_v \ge 4 \Bigr) \wedge \Bigl( \forall \gamma > 0 : \neg\exists \mathcal{L} \in \mathrm{End}(M_4(\mathbb{C})) : \forall \rho \in \mathcal{D}_1^+(\mathbb{C}^4) : \delta K(\rho) = \mathcal{L}(\rho) \Bigr) \wedge \Bigl( \forall n \in \tau_+ : m_{n, j} := \binom{n}{(n - 2j)/2} - \binom{n}{(n - 2j)/2 - 1} \implies \dim\operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \sum_{j} m_{n, j}^2 = C_n \wedge (C_n)_{n=1}^{8} = (1, 2, 5, 14, 42, 132, 429, 1430) \Bigr)
Proof:
\[\begin{aligned}
(1 - p)^2 - p^2 = 1 - 2p = \frac{d}{dp}\bigl(p - p^2\bigr) &\wedge \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix}^T = \begin{pmatrix} -x_+ & x_+ \\ x_- & -x_- \end{pmatrix} \iff x_+ = x_- \iff \varepsilon_q = \frac{1}{8} && [\text{T.HD.12.1}, \text{M.FR.1.1}] \\
(E_{\mathrm{int}}, r, n_v) = (6, \mathfrak{h}, 2) \implies 6 > 2 = E_{\mathrm{crit}}(\mathfrak{h}) \wedge 2 \le 3 &\wedge (E_{\mathrm{int}}, r, n_v) = (2, 100\mathfrak{h}, 8) \implies 2 \le 200 = E_{\mathrm{crit}}(100\mathfrak{h}) \wedge 8 \ge 4 && [\text{D.BO.5.1}, \text{T.AT.7.1}] \\
\rho_1 := \mathrm{diag}(1,0,0,0) \wedge \rho_2 := \rho_\circ \wedge \bar{\rho} := \tfrac{1}{2}(\rho_1 + \rho_2) &\implies \ln Z_\gamma(\bar{\rho}) > -\tfrac{7}{16}\gamma > -\tfrac{5}{8}\gamma = \tfrac{1}{2}\bigl(\ln Z_\gamma(\rho_1) + \ln Z_\gamma(\rho_2)\bigr) && [\text{T.HD.14.1}, \text{M.QB.2.2}] \\
(\mathbb{C}^2)^{\otimes n} \cong \bigoplus_{j} V_j^{\oplus m_{n,j}} &\implies \dim\operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \sum_{j} m_{n,j}^2 = \frac{1}{n + 1}\binom{2n}{n} = C_n && [\text{D.AT.8.1}, \text{M.BO.1.2}, \text{M.BT.3.3}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

D.AT.9.1 [N_k,R_k,W_d,w_c]
Type: N_k : \tau \to \tau \wedge R_k : \mathbb{C} \rightharpoonup \mathbb{C} \wedge W_d, w_c \in \mathbb{R}_{>0}
Sema:
N_k(2m) := \frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m} \wedge R_k(w) := \sum_{m=0}^{\infty} N_k(2m)(w^2 x_+ x_-)^m \wedge W_d := \frac{1}{d^2 x_+ x_-} \wedge w_c := \frac{1}{\sqrt{x_+ x_-}}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.QB.1.6}, \text{D.BO.0.1}, \text{D.FR.0.6}

T.AT.9.1 [W_k,\mathcal{B}_{\mathrm{ens}}^{(n)},\mathsf{g}]
Stmt: \Bigl( W_2(+1) = 4 \wedge W_3(+1) = 15 \wedge W_3(0) = 20 \wedge \frac{W_3(0)}{W_3(\pm 1)} = \frac{4}{3} \wedge \forall n \in \tau_+ : G_E(\Delta x_{\mathrm{B}})^2 = \frac{2\pi\mathfrak{h}^2}{\ln 2} \wedge \Bigl(\frac{\Delta x_{\mathrm{B}}(2n)}{\Delta x_{\mathrm{B}}(2)}\Bigr)^2 = \frac{1}{n^2} \Bigr) \wedge \Bigl( \forall u \in (0, 1), \forall n \in \tau_+ : \bigl|\mathcal{B}_{\mathrm{ens}}^{(n+1)}\bigr| > \bigl|\mathcal{B}_{\mathrm{ens}}^{(n)}\bigr| \Bigr) \wedge \Bigl( \forall G_1 > 0, \forall n \in \tau_{\ge 2} : G_n := n^2 G_1 \wedge \mathsf{g}(G) = \frac{1}{1 + G} \implies \frac{\mathsf{g}(G_n)}{\mathsf{g}(G_1)} = \frac{1}{n^2} + \frac{n^2 - 1}{n^2(1 + n^2 G_1)} > \frac{1}{n^2} \Bigr)
Proof:
\[\begin{aligned}
W_k(Q) = \binom{2k}{Q + k} \wedge G_E(\Delta x_{\mathrm{B}})^2 = (2\pi E_{\mathrm{int}}^2\ln 2)\frac{\mathfrak{h}^2}{E_{\mathrm{int}}^2(\ln 2)^2} = \frac{2\pi\mathfrak{h}^2}{\ln 2} &\wedge \Bigl(\frac{\mathfrak{h}/(2n\ln 2)}{\mathfrak{h}/(2\ln 2)}\Bigr)^2 = \frac{1}{n^2} && [\text{D.HD.2.1}, \text{D.HD.9.1}, \text{T.HD.11.3}] \\
u \in (0, 1) \implies \frac{D_n(u)}{D_{n+1}(u)} - \frac{D_{n-1}(u)}{D_n(u)} = \frac{u^{n-1}(1 - u)^2}{(1 - u^n)(1 - u^{n+1})} > 0 &\implies (n + 1)\frac{D_n(u)}{D_{n+1}(u)} > n\frac{D_{n-1}(u)}{D_n(u)} \implies \bigl|\mathcal{B}_{\mathrm{ens}}^{(n+1)}\bigr| > \bigl|\mathcal{B}_{\mathrm{ens}}^{(n)}\bigr| && [\text{T.HD.15.1}, \text{M.FR.1.1}] \\
\frac{1 + G_1}{1 + n^2 G_1} - \frac{1}{n^2} = \frac{n^2(1 + G_1) - (1 + n^2 G_1)}{n^2(1 + n^2 G_1)} &= \frac{n^2 - 1}{n^2(1 + n^2 G_1)} > 0 && [\text{T.HD.14.2}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.AT.9.2 [N_k,R_k,W_d,w_c]
Stmt: \Bigl( \forall k \in \tau_+, \forall m \in \tau : N_k(2m) \in \tau \wedge N_1(2m) = 1 \wedge \bigl(m \ge 1 \implies N_2(2m) = 2^{2m-1}\bigr) \Bigr) \wedge \Bigl( R_k(w) = \frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}\frac{1}{1 - (2j - k)^2 w^2 x_+ x_-} \wedge \mathrm{rad}(R_k) = \frac{1}{k\sqrt{x_+ x_-}} \ge \frac{2}{k} \Bigr) \wedge \Bigl( \forall \varepsilon_q \in (0, \tfrac{1}{4}) : \frac{1}{4} - x_+ x_- = \frac{(8\varepsilon_q - 1)^2}{4} \ge 0 \implies w_c \ge 2 \wedge \bigl(w_c = 2 \iff \varepsilon_q = \tfrac{1}{8}\bigr) \Bigr) \wedge \Bigl( \forall d \in \tau_+ : \frac{W_d}{W_1} = \frac{1}{d^2} = \Bigl(\frac{\Delta x_{\mathrm{B}}(2d)}{\Delta x_{\mathrm{B}}(2)}\Bigr)^2 \wedge \Bigl(E_{\mathrm{int}} = 2k \implies W_k = \frac{4}{E_{\mathrm{int}}^2 x_+ x_-}\Bigr) \wedge \Bigl(\varepsilon_q = \tfrac{1}{8} \implies w_d := \sqrt{W_d} = \frac{2}{d} \wedge W_d = \frac{4}{d^2}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\frac{1}{2^k}\sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m} = \bigl[t^{2m}\bigr](2m)!\,\cosh^k(t) \in \tau &\wedge N_1(2m) = 1 \wedge N_2(2m) = \frac{2^{2m} + 2^{2m}}{4} = 2^{2m-1}\ (m \ge 1) && [\text{D.AT.9.1}, \text{M.BO.1.1}] \\
\sum_{m=0}^{\infty} \bigl((2j - k)^2 w^2 x_+ x_-\bigr)^m = \frac{1}{1 - (2j - k)^2 w^2 x_+ x_-} &\wedge \max_{0 \le j \le k} |2j - k| = k \implies \mathrm{rad}(R_k) = \frac{1}{k\sqrt{x_+ x_-}} \ge \frac{2}{k} && [\text{D.AT.9.1}, \text{T.HD.11.1}, \text{M.QB.2.2}] \\
\frac{1}{4} - 4\varepsilon_q(1 - 4\varepsilon_q) = \frac{(8\varepsilon_q - 1)^2}{4} \ge 0 &\implies x_+ x_- \le \frac{1}{4} \implies w_c = \frac{1}{\sqrt{x_+ x_-}} \ge 2 && [\text{D.AT.9.1}, \text{M.FR.1.1}] \\
\frac{W_d}{W_1} = \frac{1/(d^2 x_+ x_-)}{1/(x_+ x_-)} = \frac{1}{d^2} &\wedge \Bigl(\varepsilon_q = \tfrac{1}{8} \implies x_+ x_- = \tfrac{1}{4} \implies W_d = \frac{4}{d^2} \wedge w_d = \frac{2}{d}\Bigr) && [\text{D.AT.9.1}, \text{T.AT.9.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.AT.10.1 [\mathrm{Hol}_w,\Theta_{\mathrm{drag}},\widehat{D}_{\mathrm{drag}},W_i^{\mathrm{ext}},\mathcal{F}_0,\widehat{M}]
Type: \mathrm{Hol}_w, \Theta_{\mathrm{drag}} \in \mathbb{R} \wedge \widehat{D}_{\mathrm{drag}} \in \mathrm{U}(\mathcal{H}_\omega) \wedge W_i^{\mathrm{ext}}, \gamma_a, \gamma_{\mathcal{F}_0}, \widehat{M} \in \mathfrak{H}(\mathcal{H}_{\mathrm{ext}})
Sema:
\mathrm{Hol}_w(c) := \sum_{e \in c} (w \cdot \Delta x)(e) \wedge \Theta_{\mathrm{drag}}(c) := \frac{2\varkappa\beta\Omega^2}{\mathfrak{h}^2}\sum_{e \in c}\Delta x^0(e)(w \cdot \Delta x)(e) \wedge \bigl( \widehat{ds}^{\,2}(e) = \kappa_e \in \mathbb{Z}_{\ge 1} \implies ds^2(e) = \kappa_e\,\mathfrak{h}^2 \bigr) \wedge \widehat{D}_{\mathrm{drag}} := \mathrm{diag}\bigl(i^{+\Theta_{\mathrm{drag}}}, i^{-\Theta_{\mathrm{drag}}}\bigr) \wedge W_i^{\mathrm{ext}} := \tfrac{1}{2}\sigma_i \otimes I_2 \wedge (\hat{\omega}, \hat{\chi}, \hat{\kappa}) := (I_2 \otimes \sigma_1, -I_2 \otimes \sigma_2, I_2 \otimes \sigma_3) \wedge \mathcal{F}_0 := (\sigma_1 \otimes \sigma_2, \sigma_2 \otimes \sigma_2, \sigma_3 \otimes \sigma_2, I_2 \otimes \sigma_1) \wedge \gamma_{\mathcal{F}_0} := \gamma_1\gamma_2\gamma_3\gamma_4 \wedge \widehat{M}(c) := \Bigl(\sum_{v \in \mathrm{int}(c)} f_v\Bigr)\gamma_{\mathcal{F}_0}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.QB.0.2}, \text{D.QB.1.1}, \text{D.QB.1.3}, \text{D.QB.1.4}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.FR.0.1}, \text{D.FR.0.6}, \text{D.FR.6.1}, \text{D.AT.0.1}

T.AT.10.1 [\mathrm{Hol}_w,\Theta_{\mathrm{drag}},\widehat{D}_{\mathrm{drag}}]
Stmt: \Bigl( \bigl(\forall e \in c : w(e) = w_0 \wedge \sum_{e \in c}\Delta x(e) = 0 \implies \mathrm{Hol}_w(c) = 0\bigr) \wedge \bigl(\forall e \in c : g_e \in \mathrm{SO}(3) \wedge w(e) = g_e w_0 \wedge \Delta x(e) = g_e \Delta x_0 \implies \mathrm{Hol}_w(c) = L\,(w_0\cdot\Delta x_0)\bigr) \wedge \mathrm{Hol}_w(\omega(c)) = -\mathrm{Hol}_w(c) \Bigr) \wedge \Bigl( \Theta_\pm := \Theta_{\mathrm{flat}} \pm \Theta_{\mathrm{drag}} \in 2\mathbb{Z} \implies k_+ - k_- = \Theta_{\mathrm{drag}} \wedge \bigl(\varepsilon_+ \neq \varepsilon_- \iff \Theta_{\mathrm{drag}} \in 2\mathbb{Z} + 1\bigr) \wedge \widehat{D}_{\mathrm{drag}} = \exp\Bigl(i\frac{\pi}{2}\Theta_{\mathrm{drag}}\,\hat{\kappa}\Bigr) \wedge \hat{\chi}\widehat{D}_{\mathrm{drag}}\hat{\chi} = \hat{\omega}\widehat{D}_{\mathrm{drag}}\hat{\omega} = \widehat{D}_{\mathrm{drag}}^{-1} \Bigr) \wedge \Bigl( k_{\min}(L) := \begin{cases} L & L \in 2\mathbb{Z}+1 \\ L/2 & L \in 2\mathbb{Z} \end{cases} \implies \bigl((-1)^{k_{\min}(L)} = -1 \iff L \notin 4\mathbb{Z}\bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{e \in c} (g_e w_0)\cdot(g_e \Delta x_0) = \sum_{e \in c} w_0\cdot\Delta x_0 = L\,(w_0\cdot\Delta x_0) &\wedge \Delta x(\omega(e)) = -\Delta x(e) \implies \mathrm{Hol}_w(\omega(c)) = -\mathrm{Hol}_w(c) && [\text{D.AT.10.1}, \text{M.BT.3.1}] \\
\Theta_+ - \Theta_- = 2\Theta_{\mathrm{drag}} \implies k_+ - k_- = \Theta_{\mathrm{drag}} &\implies \frac{\varepsilon_+}{\varepsilon_-} = (-1)^{k_+ - k_-} = (-1)^{\Theta_{\mathrm{drag}}} && [\text{D.AT.10.1}, \text{T.HD.11.2}, \text{M.FR.1.1}] \\
\exp\Bigl(i\frac{\pi}{2}\Theta_{\mathrm{drag}}\sigma_3\Bigr) = \mathrm{diag}\bigl(i^{+\Theta_{\mathrm{drag}}}, i^{-\Theta_{\mathrm{drag}}}\bigr) &\wedge \hat{\chi}\hat{\kappa}\hat{\chi} = \hat{\omega}\hat{\kappa}\hat{\omega} = -\hat{\kappa} \implies \hat{\chi}\widehat{D}_{\mathrm{drag}}\hat{\chi} = \hat{\omega}\widehat{D}_{\mathrm{drag}}\hat{\omega} = \widehat{D}_{\mathrm{drag}}^{-1} && [\text{D.AT.10.1}, \text{M.BT.3.1}] \\
k_{\min}(L) \in 2\mathbb{Z} &\iff L \in 2\mathbb{Z} \wedge \tfrac{L}{2} \in 2\mathbb{Z} \iff L \in 4\mathbb{Z} && [\text{M.HD.8.1}] \quad \blacksquare
\end{aligned}\]

T.AT.10.2 [\mathcal{F}_0,\gamma_{\mathcal{F}_0},\widehat{M}]
Stmt: \Bigl( \{M \in M_4(\mathbb{C}) : \forall i \in \{1,2,3\}, [M, W_i^{\mathrm{ext}}] = 0\} = I_2 \otimes M_2(\mathbb{C}) \wedge \{A \in M_2(\mathbb{C}) : \forall i \in \{1,2,3\}, \{A, \sigma_i\} = 0\} = \{0\} \Bigr) \wedge \Bigl( \gamma_{\mathcal{F}_0} = I_2 \otimes \sigma_3 = \hat{\kappa} \wedge \forall a \in \{1..4\} : \{\gamma_a, \gamma_{\mathcal{F}_0}\} = 0 \wedge \forall \mathcal{D} := \sum_{a=1}^{4} \gamma_a \otimes T_a : \{\mathcal{D}, \gamma_{\mathcal{F}_0} \otimes I_2\} = 0 \Bigr) \wedge \Bigl( \forall \phi \in \mathbb{R}, \forall \hat{n} \in S^2, \forall L \in \tau_+ : U(\phi, \hat{n})^L = \cos(L\phi)I_2 + i\sin(L\phi)(\hat{n}\cdot\vec{\sigma}) \Bigr) \wedge \Bigl( \forall G = (V, E), \forall \sigma \in \{\pm 1\}^E : \sum_{v \in V} f_v = 0 \Bigr) \wedge \Bigl( \forall c \in \mathcal{P}_\to : \widehat{M}(c) = -q_{\mathrm{EM}}(c)\hat{\kappa} \wedge [\widehat{M}, W_i^{\mathrm{ext}}] = 0 \wedge \{\widehat{M}, \hat{\chi}\} = \{\widehat{M}, \hat{\omega}\} = 0 \wedge \operatorname{spec}(\widehat{M}) = \{-q, -q, +q, +q\} \Bigr)
Proof:
\[\begin{aligned}
A = a_0 I_2 + \vec{a}\cdot\vec{\sigma} \wedge \forall i : \{A, \sigma_i\} = 2 a_0 \sigma_i + 2 a_i I_2 = 0 &\implies a_0 = a_1 = a_2 = a_3 = 0 && [\text{M.BT.3.1}] \\
\gamma_1\gamma_2\gamma_3\gamma_4 = (\sigma_1\sigma_2\sigma_3)\otimes(\sigma_2^3\sigma_1) = (i I_2)\otimes(-i\sigma_3) = I_2\otimes\sigma_3 = \hat{\kappa} &\wedge \forall a \neq b : \{\gamma_a, \gamma_b\} = 0 \implies \forall a : \{\gamma_a, \gamma_{\mathcal{F}_0}\} = 0 && [\text{D.AT.10.1}, \text{M.BT.3.1}] \\
\sum_{v \in V} f_v = \frac{1}{2}\sum_{v \in V}\Bigl(\sum_{e \in \delta^+(v)} \sigma_e - \sum_{e \in \delta^-(v)} \sigma_e\Bigr) &= \frac{1}{2}\sum_{e \in E}(\sigma_e - \sigma_e) = 0 && [\text{D.QB.1.4}, \text{M.BO.1.1}] \\
\sum_{v \in \mathrm{int}(c)} f_v = -q_{\mathrm{EM}}(c) \implies \widehat{M}(c) = -q_{\mathrm{EM}}(c)\hat{\kappa} &\wedge \{\hat{\kappa}, \hat{\chi}\} = \{\hat{\kappa}, \hat{\omega}\} = 0 \wedge \operatorname{spec}(\hat{\kappa}) = \{-1, -1, +1, +1\} && [\text{D.AT.10.1}, \text{T.AT.8.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

D.AT.11.1 [a_{k,d},c_k,B_{\min},\langle\aleph\rangle^{(n)}]
Type: a_{k,d}, c_k \in \mathbb{Q}_{\ge 0} \wedge B_{\min} : \tau_+ \to \tau_+ \wedge g_q : 2\tau_+ \to \mathbb{Q}_{\ge 0} \wedge \langle\aleph\rangle^{(n)} : [0, 1) \to \mathbb{R}_{\ge 0}
Sema:
a_{k,d} := 2^{1 - k}\binom{k}{(k + d)/2} \wedge c_k := \begin{cases} 2^{-k}\binom{k}{k/2} & k \in 2\mathbb{Z} \\ 0 & k \in 2\mathbb{Z} + 1 \end{cases} \wedge B_{\min}(m) := 2m + \lceil m/2 \rceil \wedge g_q(2) := |q| \wedge \forall j \ge 2 : g_q(2j) := \frac{2j - 1}{2} \wedge \langle\aleph\rangle^{(n)}(u) := \frac{\sum_{j=1}^{n} \binom{n}{j}(1 - u)^j u^{n - j} g_q(2j)}{1 - u^n}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.QB.1.4}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.7.1}

T.AT.11.1 [\mathcal{K}_n,N_{\mathrm{EW}},M_{\mathrm{EW}}]
Stmt: \Bigl( \dim\mathcal{K}_3 = 25 \wedge \mathcal{K}_3 \subsetneq \mathcal{K}_{n\ge 4} \wedge \dim\mathcal{K}^{(D^-)} \le 1 \implies \forall n \ge 4 : \dim\mathcal{K}_n = 26 \wedge \bigl(D^- \in \mathcal{A}(n) \iff n \ge 4 \iff 2^{n+1} > C_{\mathfrak q}\bigr) \Bigr) \wedge \Bigl( \dim\mathcal{K}^{(\mathrm{EM})} + \dim F_W = 1 + 3 = 4 = \dim\mathfrak{u}(2) \wedge \sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} \wedge \forall i : W_i\Pi_{\mathcal{V}} = 0 \Bigr) \wedge \Bigl( N_{\mathrm{EW}} := \begin{pmatrix} g & 0 & 0 & 0 \\ 0 & g & 0 & 0 \\ 0 & 0 & g & g' \end{pmatrix} \wedge M_{\mathrm{EW}} := \tfrac{1}{4} N_{\mathrm{EW}}^T N_{\mathrm{EW}} \implies \operatorname{spec}(M_{\mathrm{EW}}) = \Bigl\{\frac{g^2}{4}, \frac{g^2}{4}, 0, \frac{g^2 + g'^2}{4}\Bigr\} \wedge \ker M_{\mathrm{EW}} = \mathrm{span}\{(0, 0, g', -g)\} \wedge A_0 - B_0 = \frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} \Bigr)
Proof:
\[\begin{aligned}
1 \le \dim\mathcal{K}^{(D^-)} \le 1 \implies \dim\mathcal{K}^{(D^-)} = 1 &\implies \forall n \ge 4 : \dim\mathcal{K}_n = 25 + 1 = 26 && [\text{T.QB.1.5}, \text{T.AT.7.1}, \text{M.FR.1.1}] \\
\sum_{i=1}^{3} W_i^2 = 2\Pi_{\mathcal{R}} \wedge W_i\Pi_{\mathcal{V}} = 0 &\wedge N_{\mathrm{EW}}(0, 0, g', -g)^T = 0 \implies \ker M_{\mathrm{EW}} = \ker N_{\mathrm{EW}} = \mathrm{span}\{(0, 0, g', -g)\} && [\text{T.HD.4.2}, \text{M.BT.3.1}] \\
\frac{3}{8}\Bigl(g - \frac{g'}{3}\Bigr)^2 + \frac{g'^2}{48} = \frac{3g^2}{8} - \frac{gg'}{4} + \frac{g'^2}{16} &= \frac{6g^2 + g'^2}{16} - \frac{gg'}{4} = A_0 - B_0 && [\text{D.HD.4.2}, \text{T.HD.4.2}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.AT.11.2 [R_k,B_{\min},R_\theta]
Stmt: \Bigl( \forall k \in \tau_+ : R_k(z) = c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} \frac{a_{k,d}}{1 - d^2 z} \wedge c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} a_{k,d} = 1 \wedge a_{k,k} = 2^{1 - k} \Bigr) \wedge \Bigl( \forall m \in \tau_+ : \bigl(\exists c \in \mathcal{P}_\circ : E(c) \subseteq R \wedge \delta h(c) = 2m \implies |V(R)| \ge B_{\min}(m)\bigr) \wedge \bigl(|V(R)| = B_{\min}(m) \wedge m \in 2\mathbb{Z} + 1 \implies \exists v \in V(R) : k_v \ge 4\bigr) \Bigr) \wedge \Bigl( R_\theta := \{(0,1),(1,2),(2,3),(3,0),(1,4),(4,3)\} \implies \forall e \in R_\theta : \operatorname{cov}(e) = 1 \wedge |V(R_\theta)| = 5 = B_{\min}(2) \wedge v(R_\theta) = 4^3 = 64 \wedge \max_{v} d_{R_\theta}(v) = 3 \Bigr)
Proof:
\[\begin{aligned}
\binom{k}{j} = \binom{k}{k - j} \implies \frac{1}{2^k}\sum_{j=0}^{k} \frac{\binom{k}{j}}{1 - (2j - k)^2 z} &= c_k + \sum_{\substack{0 < d \le k \\ d \equiv k \pmod 2}} \frac{2^{1 - k}\binom{k}{(k + d)/2}}{1 - d^2 z} \wedge c_k + \sum_d a_{k,d} = \frac{2^k}{2^k} = 1 && [\text{D.AT.11.1}, \text{T.AT.9.2}, \text{M.BO.1.1}] \\
|\{v \in V(R) : d_R(v) = 2\}| = m \wedge |\{v \in V(R) : d_R(v) = 3\}| = m \wedge \forall v \in V(R) : d_R(v) \le 3 &\implies |V(R)| \ge 2m + \lceil m/2\rceil = B_{\min}(m) && [\text{D.AT.11.1}, \text{T.FR.3.2}, \text{M.BO.1.1}] \\
m \in 2\mathbb{Z} + 1 \implies 2\lceil m/2\rceil = m + 1 > m &\implies \exists v \in V(R) : d_R(v) \ge 2 + 2 = 4 && [\text{M.BO.1.1}] \\
\{v \in V(R_\theta) : d_{R_\theta}(v) = 2\} = \{0, 2, 4\} \wedge \{v \in V(R_\theta) : d_{R_\theta}(v) = 3\} = \{1, 3\} &\implies \operatorname{cov} \equiv 1 \wedge v(R_\theta) = 4^3 = 64 && [\text{T.FR.3.1}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.AT.11.3 [\widehat{M},\aleph,\langle\aleph\rangle^{(n)}]
Stmt: \Bigl( \forall (q, S) \in \{-1, 0, +1\} \times \{0, 1, 2, 3\}, \forall w_i > 0 : \langle\widehat{M}\rangle_{q, S} := \frac{\sum_i w_i \widehat{M}(q)}{\sum_i w_i} = -q\hat{\kappa} \implies \delta := \langle\widehat{M}\rangle_{q, S} - \widehat{M}_{\mathrm{tree}}(q) = 0 \Bigr) \wedge \Bigl( w(R, -\sigma) = (-1)^{|R|} w(R, \sigma) \wedge q(c, -\sigma) = -q(c, \sigma) \implies Z_{\mathrm{ncO}}^{\mathrm{amp}}(0, S) = 0 \Bigr) \wedge \Bigl( \forall (R, \sigma) : (-1)^{\aleph(R, \sigma)} = \prod_{\substack{e \in R \\ \operatorname{cov}(e) \in 2\mathbb{Z} + 1}} \sigma_e \wedge \bigl(c \in \mathcal{P}_\to \implies (-1)^{\aleph(c, \sigma)} = (-1)^{|q_{\mathrm{EM}}(c)|}\bigr) \wedge \bigl(c \in \mathcal{P}_\circ \implies (-1)^{\aleph(c, \sigma)} = +1\bigr) \Bigr) \wedge \Bigl( \forall L \ge 3, \forall q : \mathbb{E}_{\sigma | q}[\aleph] = \frac{L - 1}{2} \wedge \langle\aleph\rangle^{(2)}\bigl(\tfrac{1}{2}\bigr)\big|_{|q|=1} = \frac{7}{6} \wedge \langle\aleph\rangle^{(3)}\bigl(\tfrac{1}{2}\bigr)\big|_{|q|=1} = \frac{10}{7} \Bigr)
Proof:
\[\begin{aligned}
\frac{\sum_i w_i (-q\hat{\kappa})}{\sum_i w_i} = -q\hat{\kappa} &\wedge \bigl(|R| \in 2\mathbb{Z} + 1 \implies \operatorname{contrib}_R(0, -\sigma) = -\operatorname{contrib}_R(0, \sigma) \implies Z_{\mathrm{ncO}}^{\mathrm{amp}}(0, S) = 0\bigr) && [\text{D.FR.4.2}, \text{T.AT.10.2}, \text{M.FR.1.1}] \\
(-1)^{\aleph} = \prod_{v \in \mathcal{C}} (-1)^{|f_v|} = \prod_{v \in \mathcal{C}} \sigma_{e_\leftarrow(v)}\sigma_{e_\rightarrow(v)} &= \prod_{e \in R} \sigma_e^{\operatorname{cov}(e)} = \prod_{\operatorname{cov}(e) \in 2\mathbb{Z}+1} \sigma_e && [\text{T.FR.3.1}, \text{M.FR.1.1}] \\
c \in \mathcal{P}_\to \wedge \delta h(c) = L \ge 2 : \operatorname{cov}(e_1) = \operatorname{cov}(e_L) = 1,\ \operatorname{cov}(e_{\mathrm{int}}) = 2 &\implies (-1)^{\aleph} = \sigma_{e_1}\sigma_{e_L} = (-1)^{|q_{\mathrm{EM}}|} && [\text{D.QB.1.4}, \text{M.FR.1.1}] \\
L \ge 3 \implies \forall i \in \{1,\dots,L-1\} : \mathbb{P}(\sigma_{i+1} \neq \sigma_i \mid q) = \tfrac{1}{2} &\implies \mathbb{E}_{\sigma|q}[\aleph] = \frac{L - 1}{2} \implies \langle\aleph\rangle^{(2)}\bigl(\tfrac{1}{2}\bigr) = \frac{7/8}{3/4} = \frac{7}{6} \wedge \langle\aleph\rangle^{(3)}\bigl(\tfrac{1}{2}\bigr) = \frac{5/4}{7/8} = \frac{10}{7} && [\text{D.AT.11.1}, \text{M.BO.4.1}] \quad \blacksquare
\end{aligned}\]

D.AT.12.1 [\sigma^{\mu\nu},P_\pm,\mathsf{S}_i^\pm,\mathcal{D},\mathfrak{F}_{ab},\Sigma_{(ij)},\mathfrak{D}_{\mathrm{floor}},E_{vw}]
Type: \sigma^{\mu\nu}, P_\pm, \mathsf{S}_i^\pm \in \mathfrak{H}(\mathcal{H}_{\mathrm{ext}}) \wedge \mathcal{D} \in \mathrm{End}(\mathcal{H}_{\mathrm{ext}} \otimes \mathbb{C}^2) \wedge \mathfrak{F}_{ab}, \mathfrak{B}_c, \mathfrak{E}_a \in M_2(\mathbb{C}) \wedge \Sigma_{(ij)} \in \mathfrak{H}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) \wedge E_{vw} \in M_4(\mathbb{C}) \wedge \mathfrak{D}_{\mathrm{floor}} \in \mathfrak{H}(\mathbb{C}^4 \otimes \mathcal{H}_{\mathrm{ext}} \otimes \mathbb{C}^2)
Sema:
\sigma^{\mu\nu} := \tfrac{i}{2}[\gamma_\mu, \gamma_\nu] \wedge (*\sigma)^{\mu\nu} := \tfrac{1}{2}\varepsilon_{\mu\nu\rho\sigma}\sigma^{\rho\sigma} \wedge P_\pm := \tfrac{1}{2}(I_4 \mp \gamma_{\mathcal{F}_0}) \wedge \mathsf{S}_i^\pm := \tfrac{1}{2}\bigl(\sigma^{i4} \pm (*\sigma)^{i4}\bigr) \wedge \mathcal{D} := \sum_{a=1}^{4} \gamma_a \otimes T_a \wedge \mathfrak{F}_{ab} := [T_a, T_b] \wedge \mathfrak{B}_c := \tfrac{1}{2}\varepsilon_{cab}\mathfrak{F}_{ab} \wedge \mathfrak{E}_a := \mathfrak{F}_{a4} \wedge \Sigma_{(ij)} := \sum_{a=1}^{3} \sigma_a^{(i)}\sigma_a^{(j)} \wedge S_a := \tfrac{1}{2}\sum_{i=1}^{n}\sigma_a^{(i)} \wedge E_{vw} e_z := \delta_{wz} e_v \wedge \mathfrak{D}_{\mathrm{floor}} := \sum_{\{v,w\}\in E(K_4)}\bigl(E_{vw}\otimes\gamma_{a(e)}(\mathcal{F}_e)\otimes T_e + E_{wv}\otimes\gamma_{a(e)}(\mathcal{F}_e)\otimes T_e^\dagger\bigr)
Basis: \text{A.1}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.1.6}, \text{D.QB.2.1}, \text{D.BO.1.2}, \text{D.BO.3.1}, \text{D.BO.9.1}, \text{D.FR.0.1}, \text{D.FR.6.1}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.11.1}, \text{D.HD.16.1}, \text{D.AT.0.1}, \text{D.AT.6.1}, \text{D.AT.10.1}

T.AT.12.1 [\sigma^{\mu\nu},\mathsf{S}_i^\pm]
Stmt: \Bigl( \forall a, b \in \{1,2,3\} : \sigma^{ab} = -2\varepsilon_{abc} W_c^{\mathrm{ext}} \wedge \sigma^{a4} = \sigma_a \otimes \hat{\kappa} = -\tfrac{1}{2}\varepsilon_{abc}\sigma^{bc}\gamma_{\mathcal{F}_0} \wedge \forall F_{\mu\nu} = -F_{\nu\mu} : \sigma^{\mu\nu} F_{\mu\nu} = -4\bigl(\tfrac{1}{2}\varepsilon_{cab} F_{ab}\bigr) W_c^{\mathrm{ext}} + 2 F_{a4}(\sigma_a \otimes \hat{\kappa}) \wedge \mathfrak{T}\bigl(\sigma^{\mu\nu} F_{\mu\nu}\gamma_{\mathcal{F}_0}\bigr) = 0 \Bigr) \wedge \Bigl( \sigma^{\mu\nu}\gamma_{\mathcal{F}_0} = -(*\sigma)^{\mu\nu} \wedge (\sigma^{\mu\nu} F_{\mu\nu})\widehat{M}(c) = q_{\mathrm{EM}}(c)\,\sigma^{\mu\nu}(*F)_{\mu\nu} \Bigr) \wedge \Bigl( \mathsf{S}_i^\pm = \mp(\sigma_i \otimes I_2) P_\pm \wedge [\mathsf{S}_i^\pm, \mathsf{S}_j^\pm] = \mp 2i\varepsilon_{ijk}\mathsf{S}_k^\pm \wedge [\mathsf{S}_i^+, \mathsf{S}_j^-] = 0 \wedge \sum_{i=1}^{3}(\mathsf{S}_i^\pm)^2 = 3 P_\pm \Bigr) \wedge \Bigl( P_\pm W_c^{\mathrm{ext}} P_\pm = W_c^{\mathrm{ext}} P_\pm \wedge P_\pm (\sigma_a \otimes \hat{\kappa}) P_\pm = \mp(\sigma_a \otimes I_2) P_\pm \wedge \hat{\omega}\bigl(P_+ W_c^{\mathrm{ext}} P_+\bigr)\hat{\omega} = +P_- W_c^{\mathrm{ext}} P_- \wedge \hat{\omega}\bigl(P_+ (\sigma_a \otimes \hat{\kappa}) P_+\bigr)\hat{\omega} = -P_- (\sigma_a \otimes \hat{\kappa}) P_- \Bigr)
Proof:
\[\begin{aligned}
\gamma_a\gamma_b = i\varepsilon_{abc}(\sigma_c\otimes I_2) \wedge \gamma_a\gamma_4 = -i(\sigma_a\otimes\sigma_3) &\implies \sigma^{ab} = -2\varepsilon_{abc} W_c^{\mathrm{ext}} \wedge \sigma^{a4} = \sigma_a\otimes\hat{\kappa} = -\tfrac{1}{2}\varepsilon_{abc}\sigma^{bc}\gamma_{\mathcal{F}_0} && [\text{D.AT.10.1}, \text{D.AT.12.1}, \text{M.BT.3.1}] \\
\sigma^{\mu\nu}\gamma_{\mathcal{F}_0} = -(*\sigma)^{\mu\nu} \wedge \widehat{M} = -q_{\mathrm{EM}}\gamma_{\mathcal{F}_0} &\implies (\sigma^{\mu\nu} F_{\mu\nu})\widehat{M} = q_{\mathrm{EM}}\,\sigma^{\mu\nu}(*F)_{\mu\nu} \wedge \mathfrak{T}(\sigma^{\mu\nu} F_{\mu\nu}\gamma_{\mathcal{F}_0}) = 0 && [\text{T.AT.10.2}, \text{M.BT.3.1}] \\
\tfrac{1}{2}\bigl(\sigma_i\otimes\sigma_3 \mp \sigma_i\otimes I_2\bigr) = \mp(\sigma_i\otimes I_2) P_\pm &\implies [\mathsf{S}_i^\pm, \mathsf{S}_j^\pm] = \mp 2i\varepsilon_{ijk}\mathsf{S}_k^\pm \wedge \sum_{i=1}^{3}(\mathsf{S}_i^\pm)^2 = 3 P_\pm && [\text{D.AT.12.1}, \text{M.BT.3.1}] \\
\hat{\omega}\gamma_{\mathcal{F}_0}\hat{\omega} = -\gamma_{\mathcal{F}_0} \implies \hat{\omega} P_+ \hat{\omega} = P_- &\implies \hat{\omega}(P_+ W_c^{\mathrm{ext}} P_+)\hat{\omega} = +P_- W_c^{\mathrm{ext}} P_- \wedge \hat{\omega}(P_+ (\sigma_a\otimes\hat{\kappa}) P_+)\hat{\omega} = -P_- (\sigma_a\otimes\hat{\kappa}) P_- && [\text{D.AT.10.1}, \text{D.AT.12.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.AT.12.2 [\mathcal{D},\mathfrak{F}_{ab},U(\phi,\hat{n})]
Stmt: \Bigl( \forall T_1, \dots, T_4 \in M_2(\mathbb{C}) : \mathcal{D}^2 = I_4 \otimes \Bigl(\sum_{a=1}^{4} T_a^2\Bigr) - \frac{i}{2}\sigma^{\mu\nu}\otimes\mathfrak{F}_{\mu\nu} = I_4\otimes\Bigl(\sum_{a=1}^{4} T_a^2\Bigr) + 2i W_c^{\mathrm{ext}}\otimes\mathfrak{B}_c - i(\sigma_a\otimes\hat{\kappa})\otimes\mathfrak{E}_a \wedge [\mathcal{D}^2, \gamma_{\mathcal{F}_0}\otimes I_2] = 0 \Bigr) \wedge \Bigl( \forall \Theta_1, \Theta_2 \in \mathbb{Z} : \widehat{D}_{\mathrm{drag}}(\Theta) = U\Bigl(\frac{\pi\Theta}{2}, \hat{z}\Bigr) \implies \bigl[\widehat{D}_{\mathrm{drag}}(\Theta_1), \widehat{D}_{\mathrm{drag}}(\Theta_2)\bigr] = 0 \Bigr) \wedge \Bigl( \forall \phi_a, \phi_b \in \mathbb{R}, \forall \hat{n}_a, \hat{n}_b \in S^2 : \bigl[U(\phi_a, \hat{n}_a), U(\phi_b, \hat{n}_b)\bigr] = -2i\sin\phi_a\sin\phi_b\,\bigl((\hat{n}_a\times\hat{n}_b)\cdot\vec{\sigma}\bigr) \Bigr)
Proof:
\[\begin{aligned}
\gamma_a^2 = I_4 \wedge \bigl(a \neq b \implies \gamma_a\gamma_b = -i\sigma^{ab} = -\gamma_b\gamma_a\bigr) &\implies \mathcal{D}^2 = I_4\otimes\sum_{a=1}^{4} T_a^2 + \sum_{a < b}(-i\sigma^{ab})\otimes[T_a, T_b] = I_4\otimes\sum_{a=1}^{4} T_a^2 - \frac{i}{2}\sigma^{\mu\nu}\otimes\mathfrak{F}_{\mu\nu} && [\text{D.AT.12.1}, \text{M.BT.3.1}] \\
-\frac{i}{2}\bigl(-4\mathfrak{B}_c W_c^{\mathrm{ext}} + 2\mathfrak{E}_a(\sigma_a\otimes\hat{\kappa})\bigr) &= 2i W_c^{\mathrm{ext}}\otimes\mathfrak{B}_c - i(\sigma_a\otimes\hat{\kappa})\otimes\mathfrak{E}_a && [\text{T.AT.12.1}, \text{M.FR.1.1}] \\
\bigl[\cos\phi_a I_2 + i\sin\phi_a(\hat{n}_a\cdot\vec{\sigma}),\, \cos\phi_b I_2 + i\sin\phi_b(\hat{n}_b\cdot\vec{\sigma})\bigr] &= -\sin\phi_a\sin\phi_b\bigl(2i(\hat{n}_a\times\hat{n}_b)\cdot\vec{\sigma}\bigr) = -2i\sin\phi_a\sin\phi_b\,\bigl((\hat{n}_a\times\hat{n}_b)\cdot\vec{\sigma}\bigr) && [\text{T.AT.10.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.AT.12.3 [\Sigma_{(ij)},\Pi_k,\mathfrak{D}_{\mathrm{floor}}]
Stmt: \Bigl( \forall n \in \tau_{\ge 2} : \operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \mathrm{span}_{\mathbb{C}}\{\hat{P}_\sigma : \sigma \in S_n\} \wedge \Pi_n = \Pi_{j = n/2} \wedge \forall 1 \le i < j \le n : [\Sigma_{(ij)}, S_a] = 0 \wedge (\Pi_{\mathcal{R}}^{(ij)})^2 = \Pi_{\mathcal{R}}^{(ij)} \wedge \mathfrak{T}\bigl(\Pi_{\mathcal{R}}^{(ij)}\bigr) = 3\cdot 2^{n-2} \wedge \sum_{1 \le i < j \le n} \Sigma_{(ij)} = 2 S_{\mathrm{tot}}^2 - \frac{3n}{2} I_{2^n} \Bigr) \wedge \Bigl( V := I_2 \otimes \begin{pmatrix} 1 & 1 \\ -i & i \end{pmatrix} \wedge \Phi(M) := V M V^{-1} \implies (V\otimes I_2)\mathcal{D}(\mathcal{F}, T)(V^{-1}\otimes I_2) = \mathcal{D}(\Phi\mathcal{F}, T) \Bigr) \wedge \Bigl( \forall T_e \in \mathrm{U}(2) : \mathfrak{D}_{\mathrm{floor}}^\dagger = \mathfrak{D}_{\mathrm{floor}} \wedge \bigl(\forall e \in E(K_4) : \{\gamma_{a(e)}, \gamma_{\mathcal{F}_0}\} = 0 \implies \Gamma := I_4\otimes\gamma_{\mathcal{F}_0}\otimes I_2 \wedge \{\mathfrak{D}_{\mathrm{floor}}, \Gamma\} = 0 \wedge \Gamma^2 = I_{32}\bigr) \wedge \mathfrak{D}_{\mathrm{floor}}^2 = 3 I_{32} + \sum_{v \neq z} E_{vz}\otimes\sum_{w \notin \{v, z\}} \gamma_{a(vw)}\gamma_{a(wz)}\otimes T_{vw} T_{wz} \Bigr)
Proof:
\[\begin{aligned}
\dim\mathrm{span}\{\hat{P}_\sigma : \sigma \in S_n\} = C_n = \dim\operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) &\implies \operatorname{End}_{\mathrm{SU}(2)}\bigl((\mathbb{C}^2)^{\otimes n}\bigr) = \mathrm{span}\{\hat{P}_\sigma\} \wedge \Pi_n = \Pi_{j=n/2} && [\text{T.HD.13.2}, \text{T.AT.8.3}, \text{M.BT.3.3}] \\
S_{\mathrm{tot}}^2 = \frac{1}{4}\sum_{a=1}^{3}\Bigl(n I_{2^n} + 2\sum_{i < j} \sigma_a^{(i)}\sigma_a^{(j)}\Bigr) = \frac{3n}{4} I_{2^n} + \frac{1}{2}\sum_{i < j}\Sigma_{(ij)} &\implies \sum_{i < j}\Sigma_{(ij)} = 2 S_{\mathrm{tot}}^2 - \frac{3n}{2} I_{2^n} && [\text{D.AT.12.1}, \text{M.BT.3.1}] \\
\forall \{v, w\} \in E(K_4) : \gamma_{a(e)}^2 = I_4 \wedge T_e T_e^\dagger = I_2 \wedge \deg_{K_4}(v) = 3 &\implies \mathfrak{D}_{\mathrm{floor}}^2 = 3 I_{32} + \sum_{v \neq z} E_{vz}\otimes\sum_{w \notin \{v, z\}}\gamma_{a(vw)}\gamma_{a(wz)}\otimes T_{vw} T_{wz} && [\text{D.AT.12.1}, \text{T.AT.10.2}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

D.IT.0.1 [S_{\mathrm{inv}},g,g_\varepsilon,g_\delta,\delta_{\mathrm{sh}},E_{\mathrm{int}}^{\mathrm{disj}},E_{\mathrm{int}}^{\mathrm{tree}}]
Type: S_{\mathrm{inv}} : [0, 1] \to \mathbb{R}_{\ge 0} \wedge g, g_\varepsilon, g_\delta, E_{\mathrm{int}}^{\mathrm{disj}}, E_{\mathrm{int}}^{\mathrm{tree}} : \tau \to \tau \wedge \delta_{\mathrm{sh}} : \tau_{\ge 2} \to \mathbb{Q}
Sema:
S_{\mathrm{inv}}(p) := S_{\mathrm{raw}}\Bigl(p\frac{\Pi_{\mathcal{R}}}{3} + (1 - p)\Pi_{\mathcal{V}}\Bigr) \wedge g(N) := \sum_{\substack{a, b \in \tau \\ 2a + 3b = N}} \frac{N!}{a!\, 2^a\, b!\, 6^b} \wedge g_\varepsilon(N) := \begin{cases} G_\varepsilon(N/3) & 3 \mid N \\ 0 & 3 \nmid N \end{cases} \wedge g_\delta(N) := g(N) - g_\varepsilon(N) \wedge \delta_{\mathrm{sh}}(N) := \frac{g_\delta(N)}{g(N)} \wedge E_{\mathrm{int}}^{\mathrm{disj}}(k) := 6(k + 1) \wedge E_{\mathrm{int}}^{\mathrm{tree}}(k) := 8k + 6
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.BT.3.4}, \text{D.QB.0.4}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.1.3}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.11.1}, \text{D.AT.0.1}, \text{D.AT.6.1}

T.IT.0.1 [S_{\mathrm{inv}},N_4,N_2,\ln 1280]
Stmt: \Bigl( \forall L \in \tau_{\ge 2} : \bigl|\{\sigma \in \{\pm 1\}^L : \forall v \in \mathrm{int}, f_v = 0\}\bigr| = 2 \wedge k_{\mathrm{crit}}(2) = 2\ln 2 = \ln 4 > 1 \Bigr) \wedge \Bigl( \forall p \in (0, 1) : S_{\mathrm{inv}}(p) = p\ln 3 - p\ln p - (1 - p)\ln(1 - p) \le \ln 4 \wedge \bigl(S_{\mathrm{inv}}(p) = \ln 4 \iff p = \tfrac{3}{4}\bigr) \Bigr) \wedge \Bigl( \forall m \in \tau_+ : \frac{N_4(2m)}{N_2(2m)} = 4^{m - 1} + 1 \wedge N_4(4) = 40 \neq 4 = N_2(2)^2 \Bigr) \wedge \Bigl( \forall t \in \mathbb{Q}_{\ge 0} : \frac{\ln 1280}{\ln 960 + t\ln 2} \notin \mathbb{Q} \Bigr)
Proof:
\[\begin{aligned}
\forall v \in \mathrm{int} : f_v = 0 \iff \sigma_1 = \dots = \sigma_L &\wedge 4 > e \implies k_{\mathrm{crit}}(2) = 2\ln 2 = \ln 4 > 1 && [\text{T.AT.8.1}, \text{T.HD.15.2}, \text{M.QB.2.2}] \\
S_{\mathrm{inv}}'(p) = \ln\frac{3(1 - p)}{p} \wedge S_{\mathrm{inv}}''(p) = -\frac{1}{p(1 - p)} < 0 &\implies \arg\max_{p \in [0, 1]} S_{\mathrm{inv}}(p) = \Bigl\{\frac{3}{4}\Bigr\} \wedge S_{\mathrm{inv}}\Bigl(\frac{3}{4}\Bigr) = \ln 4 && [\text{D.IT.0.1}, \text{M.QB.2.2}] \\
N_4(2m) = \frac{2\cdot 4^{2m} + 8\cdot 2^{2m}}{16} = 2^{2m - 1}(4^{m - 1} + 1) &\wedge N_2(2m) = 2^{2m - 1} \implies \frac{N_4(2m)}{N_2(2m)} = 4^{m - 1} + 1 && [\text{D.AT.9.1}, \text{T.AT.9.2}, \text{M.FR.1.1}] \\
\frac{\ln 1280}{\ln 960 + (r/s)\ln 2} = \frac{p}{q} \implies 2^{8sq - (6s + r)p} 3^{-sp} 5^{s(q - p)} = 1 &\implies p = 0 \wedge q = 0 \implies \bot && [\text{T.HD.8.4}, \text{M.HD.8.1}] \quad \blacksquare
\end{aligned}\]

T.IT.0.2 [g,g_\varepsilon,g_\delta,\delta_{\mathrm{sh}}]
Stmt: \Bigl( g(0) = 1 \wedge g(1) = 0 \wedge g(2) = 1 \wedge \forall N \ge 3 : g(N) = (N - 1) g(N - 2) + \binom{N - 1}{2} g(N - 3) \Bigr) \wedge \Bigl( \bigl(g(N)\bigr)_{N=2}^{9} = (1, 1, 3, 10, 25, 105, 385, 1540) \wedge g(12) = 164395 \wedge \bigl(\forall N \ge 2 : g_\varepsilon(N) > 0 \iff 3 \mid N\bigr) \Bigr) \wedge \Bigl( g_\delta(3) = 0 \wedge g_\delta(4) = 3 \wedge g_\delta(5) = 10 \wedge \bigl(\delta_{\mathrm{sh}}(3(k + 1))\bigr)_{k=0}^{3} = \Bigl(0, \frac{3}{5}, \frac{9}{11}, \frac{387}{427}\Bigr) \Bigr) \wedge \Bigl( \forall k \in \tau, \forall Q \in \{-3(k+1),\dots,3(k+1)\} : \bigl(W_3^{*(k+1)}\bigr)(Q) = \binom{6(k + 1)}{Q + 3(k + 1)} = W_{3(k+1)}(Q) \Bigr)
Proof:
\[\begin{aligned}
\bigl|\{B \subseteq \tau : N \in B \wedge |B| = 2\}\bigr| = N - 1 \wedge \bigl|\{B \subseteq \tau : N \in B \wedge |B| = 3\}\bigr| = \binom{N-1}{2} &\implies g(N) = (N - 1)g(N - 2) + \binom{N - 1}{2} g(N - 3) && [\text{D.IT.0.1}, \text{M.BO.1.1}] \\
\bigl(G_\varepsilon(m)\bigr)_{m=1}^{4} = (1, 10, 280, 15400) &\implies \Bigl(\frac{0}{1}, \frac{15}{25}, \frac{1260}{1540}, \frac{148995}{164395}\Bigr) = \Bigl(0, \frac{3}{5}, \frac{9}{11}, \frac{387}{427}\Bigr) && [\text{D.IT.0.1}, \text{T.AT.0.1}, \text{M.FR.1.1}] \\
\bigl((2 + z + z^{-1})^3\bigr)^{k + 1} = (2 + z + z^{-1})^{3(k + 1)} = \frac{(z + 1)^{6(k + 1)}}{z^{3(k + 1)}} &\implies \bigl(W_3^{*(k+1)}\bigr)(Q) = \binom{6(k + 1)}{Q + 3(k + 1)} = W_{3(k+1)}(Q) && [\text{T.HD.11.3}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.0.3 [W_5,W_6,\mathcal{K}_\Sigma]
Stmt: \Bigl( W_5(0) = 252 \wedge \sum_{Q=-5}^{5} W_5(Q) = 4^5 = 1024 \wedge W_6(0) = 924 \wedge \sum_{Q=-6}^{6} W_6(Q) = 4^6 = 4096 \Bigr) \wedge \Bigl( \forall N \in \tau_+, \forall Q \in \{-N,\dots,N\} : W_{N+1}(Q) = W_N(Q - 1) + 2 W_N(Q) + W_N(Q + 1) > W_N(Q) \Bigr) \wedge \Bigl( \dim\mathcal{K}_\Sigma = 9 + \chi_{\mathrm{EM}} + 8\chi_{\mathrm{strong}} \in \{9, 10, 17, 18\} \wedge \bigl(\mathcal{C}(\Sigma; C) = 1 \wedge \mathrm{EM} \in \mathcal{A}_\Sigma(\Sigma; C) \implies \dim\mathcal{K}_\Sigma = 18\bigr) \wedge D_\tau(2) = 8 \wedge D_\tau(3) = 16 = C_{\mathfrak q} < 32 = D_\tau(4) \Bigr)
Proof:
\[\begin{aligned}
W_5(0) = \binom{10}{5} = 252 \wedge W_6(0) = \binom{12}{6} = 924 &\wedge \sum_{Q=-N}^{N} W_N(Q) = 4^N && [\text{T.HD.11.3}, \text{M.BO.1.1}] \\
(2 + z + z^{-1})^{N+1} = (z^{-1} + 2 + z)(2 + z + z^{-1})^N &\implies W_{N+1}(Q) = W_N(Q-1) + 2W_N(Q) + W_N(Q+1) \ge 2W_N(Q) > W_N(Q) && [\text{D.HD.11.2}, \text{M.FR.1.1}] \\
\dim(G \oplus W \oplus H) = 5 + 3 + 1 = 9 \wedge \dim\mathcal{K}^{(\mathrm{EM})} = 1 \wedge \dim\mathcal{K}^{(\mathrm{strong})} = 8 &\implies \dim\mathcal{K}_\Sigma = 9 + \chi_{\mathrm{EM}} + 8\chi_{\mathrm{strong}} \le 18 && [\text{T.QB.1.5}, \text{T.AT.7.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.IT.1.1 [W_9^{\mathrm{nuc}},\lambda_{\mathrm{K}},Q_\beta,E_\ell^{\max},\Delta M_{\mathrm{tree}}]
Type: W_9^{\mathrm{nuc}} : \{0, 1, 2, 3\} \to \tau_+ \wedge \lambda_{\mathrm{K}} : \mathbb{R}^3 \to \mathbb{R} \wedge Q_\beta, E_\ell^{\max}, \Delta M_{\mathrm{tree}} \in \mathbb{R}
Sema:
W_9^{\mathrm{nuc}}(Q) := \binom{3}{Q}\, W_3(+1)^Q W_3(0)^{3 - Q} \wedge \lambda_{\mathrm{K}}(x, y, z) := x^2 + y^2 + z^2 - 2xy - 2xz - 2yz \wedge Q_\beta := m_T - m_{\mathrm{He}} - \mu_\ell - m_\nu \wedge E_\ell^{\max} := \frac{m_T^2 + \mu_\ell^2 - (m_{\mathrm{He}} + m_\nu)^2}{2 m_T} \wedge \Delta M_{\mathrm{tree}}(k) := \bigl(E_{\mathrm{int}}^{\mathrm{tree}}(k) - E_{\mathrm{int}}^{\mathrm{disj}}(k)\bigr)\frac{\ln 2}{\mathfrak{h}}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.1.1}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.5.1}, \text{D.HD.4.1}, \text{D.HD.16.1}, \text{D.AT.0.1}, \text{D.IT.0.1}

T.IT.1.1 [W_9,W_9^{\mathrm{nuc}},W_{12},\lambda_{\mathrm{K}},Q_\beta]
Stmt: \Bigl( W_9(+1) = \binom{18}{10} = 43758 \wedge W_9(+2) = \binom{18}{11} = 31824 \wedge \frac{W_9(+1)}{W_9(+2)} = \frac{11}{8} \wedge W_9(0) = 48620 \wedge \sum_{Q=-9}^{9} W_9(Q) = 4^9 = 262144 \Bigr) \wedge \Bigl( \bigl(W_9^{\mathrm{nuc}}(Q)\bigr)_{Q=0}^{3} = (8000, 18000, 13500, 3375) \wedge \frac{W_9^{\mathrm{nuc}}(+1)}{W_9(+1)} = \frac{1000}{2431} < \frac{1}{2} \wedge \frac{W_9^{\mathrm{nuc}}(+2)}{W_9(+2)} = \frac{375}{884} < \frac{1}{2} \Bigr) \wedge \Bigl( \Bigl(\frac{g_\delta(3(k+1))}{g_\varepsilon(3(k+1))}\Bigr)_{k=0}^{3} = \Bigl(0, \frac{3}{2}, \frac{9}{2}, \frac{387}{40}\Bigr) \wedge W_{12}(0) = \binom{24}{12} = 2704156 \wedge \sum_{Q=-12}^{12} W_{12}(Q) = 4^{12} = 16777216 \wedge \frac{g_\varepsilon(12)}{g(12)} = \frac{40}{427} \Bigr) \wedge \Bigl( \forall m_T, \mu_\ell > 0 : E_d := \frac{2 m_T^2 - \mu_\ell^2}{2 m_T} \implies E_d - m_T = -\frac{\mu_\ell^2}{2 m_T} < 0 \wedge \lambda_{\mathrm{K}}(m_T^2, m_T^2, \mu_\ell^2) = \mu_\ell^2(\mu_\ell^2 - 4 m_T^2) \wedge \bigl(\mu_\ell \ge 2 m_T \implies E_d \le -m_T < 0\bigr) \Bigr) \wedge \Bigl( m_T = m_{\mathrm{He}} \wedge \mu_\ell \ge \frac{2\ln 2}{\mathfrak{h}} \wedge m_\nu \ge 0 \implies Q_\beta \le -\frac{2\ln 2}{\mathfrak{h}} < 0 \wedge \Bigl(m_T = \frac{18\ln 2}{\mathfrak{h}} \implies \frac{7}{4} m_T^2 = 567\Bigl(\frac{\ln 2}{\mathfrak{h}}\Bigr)^2 \wedge \frac{3}{8} m_T = \frac{27\ln 2}{4\mathfrak{h}}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\binom{18}{10} = 43758 = 11\cdot 3978 \wedge \binom{18}{11} = 31824 = 8\cdot 3978 &\implies \frac{W_9(+1)}{W_9(+2)} = \frac{11}{8} \wedge \sum_{Q=-9}^{9} W_9(Q) = 4^9 = 262144 && [\text{T.HD.11.3}, \text{M.BO.1.1}] \\
W_3(0) = 20 \wedge W_3(+1) = 15 \implies \bigl(W_9^{\mathrm{nuc}}(Q)\bigr)_{Q=0}^{3} = (8000, 18000, 13500, 3375) &\implies \frac{18000}{43758} = \frac{1000}{2431} < \frac{1}{2} \wedge \frac{13500}{31824} = \frac{375}{884} < \frac{1}{2} && [\text{D.IT.1.1}, \text{T.AT.9.1}, \text{M.FR.1.1}] \\
\Bigl(\frac{0}{1}, \frac{15}{10}, \frac{1260}{280}, \frac{148995}{15400}\Bigr) = \Bigl(0, \frac{3}{2}, \frac{9}{2}, \frac{387}{40}\Bigr) &\wedge \frac{15400}{164395} = \frac{40}{427} \wedge W_{12}(0) = \binom{24}{12} = 2704156 && [\text{T.IT.0.2}, \text{T.HD.11.3}, \text{M.BO.1.1}] \\
E_d = m_T - \frac{\mu_\ell^2}{2 m_T} \implies E_d - m_T = -\frac{\mu_\ell^2}{2 m_T} < 0 &\wedge \lambda_{\mathrm{K}}(m_T^2, m_T^2, \mu_\ell^2) = \mu_\ell^4 - 4 m_T^2 \mu_\ell^2 = \mu_\ell^2(\mu_\ell^2 - 4 m_T^2) && [\text{D.IT.1.1}, \text{T.HD.5.1}, \text{M.FR.1.1}] \\
m_T = m_{\mathrm{He}} \implies Q_\beta = -(\mu_\ell + m_\nu) \le -\frac{2\ln 2}{\mathfrak{h}} < 0 &\wedge \frac{7}{4}\cdot 18^2 = 567 \wedge \frac{3}{8}\cdot 18 = \frac{27}{4} && [\text{D.IT.1.1}, \text{T.HD.4.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.1.2 [E_{\mathrm{int}}^{\mathrm{disj}},E_{\mathrm{int}}^{\mathrm{tree}},\Delta M_{\mathrm{tree}}]
Stmt: \Bigl( \forall \sigma_{q_1}, \sigma_{p_2} \in \{\pm 1\} : q(e_{12}) + q(\bar{e}_{12}) = \frac{\sigma_{q_1} - \sigma_{p_2}}{2} + \frac{\sigma_{p_2} - \sigma_{q_1}}{2} = 0 \wedge d_{12} = 0 \implies \varepsilon(e_{12}, \bar{e}_{12}) = (-1)^{d_{12}} = +1 \Bigr) \wedge \Bigl( \forall k \in \tau : E_{\mathrm{int}}^{\mathrm{disj}}(k) - 6(k + 1) = 0 \wedge E_{\mathrm{int}}^{\mathrm{tree}}(k) - E_{\mathrm{int}}^{\mathrm{disj}}(k) = 2k \wedge \Delta M_{\mathrm{tree}}(k) = \frac{2k\ln 2}{\mathfrak{h}} \wedge \bigl(k \ge 1 \implies \Delta M_{\mathrm{tree}}(k) > 0\bigr) \Bigr) \wedge \Bigl( \forall \varepsilon_q \in (0, \tfrac{1}{4}) : \mathcal{B}_{\mathrm{ens}}^{(2)} = -\frac{16\varepsilon_q\ln 2}{(1 + 4\varepsilon_q)\mathfrak{h}} < 0 \wedge D_\tau(4) = 32 > 16 = C_{\mathfrak q} \wedge O(4) = 16 \Bigr)
Proof:
\[\begin{aligned}
\frac{\sigma_{q_1} - \sigma_{p_2}}{2} + \frac{\sigma_{p_2} - \sigma_{q_1}}{2} = 0 &\wedge (-1)^0 = +1 && [\text{D.QB.1.4}, \text{T.HD.13.2}, \text{M.FR.1.1}] \\
(8k + 6) - 6(k + 1) = 2k &\implies \Delta M_{\mathrm{tree}}(k) = \frac{2k\ln 2}{\mathfrak{h}} > 0\ (k \ge 1) && [\text{D.IT.0.1}, \text{D.IT.1.1}, \text{M.FR.1.1}] \\
u = 4\varepsilon_q \in (0, 1) \implies \mathcal{B}_{\mathrm{ens}}^{(2)} = -\frac{4u\ln 2}{(1 + u)\mathfrak{h}} = -\frac{16\varepsilon_q\ln 2}{(1 + 4\varepsilon_q)\mathfrak{h}} < 0 &\wedge 2^{4 + 1} = 32 > 16 \implies O(4) = 16 && [\text{T.HD.15.1}, \text{T.AT.7.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.IT.2.1 [T_3,E_{\mathrm{int}}^{\mathrm{glue}}]
Type: T_3 : \{-3,\dots,3\} \to \tau_+ \wedge E_{\mathrm{int}}^{\mathrm{glue}} : \tau^3 \to \mathbb{Z}
Sema:
T_3(Q) := \bigl|\{(q_1, q_2, q_3) \in \{-1, 0, +1\}^3 : q_1 + q_2 + q_3 = Q\}\bigr| \wedge E_{\mathrm{int}}^{\mathrm{glue}}(E_1, E_2, E_G) := E_1 + E_2 - E_G
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.3.2}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.HD.4.1}

T.IT.2.1 [g,T_3,E_{\mathrm{int}}^{\mathrm{glue}},Z^{\mathrm{amp}}]
Stmt: \Bigl( \bigl\{(a, b) \in \tau^2 : 2a + 3b = 4\bigr\} = \{(2, 0)\} \wedge g(4) = g_\delta(4) = 3 \wedge g_\varepsilon(4) = 0 \Bigr) \wedge \Bigl( \bigl\{(a, b) \in \tau^2 : 2a + 3b = 5\bigr\} = \{(1, 1)\} \wedge g(5) = g_\delta(5) = 10 \wedge g_\varepsilon(5) = 0 \Bigr) \wedge \Bigl( \bigl\{(a, b) \in \tau^2 : 2a + 3b = 6\bigr\} = \{(3, 0), (0, 2)\} \wedge g_\delta(6) = 15 \wedge g_\varepsilon(6) = 10 \wedge g(6) = 25 \Bigr) \wedge \Bigl( \bigl(T_3(Q)\bigr)_{Q=-3}^{3} = (1, 3, 6, 7, 6, 3, 1) \wedge \sum_{Q=-3}^{3} T_3(Q) = 27 \wedge T_3(+1) = 3 + 3 = 6 \Bigr) \wedge \Bigl( E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, 0) = 12 \wedge E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, 2) = 10 \wedge \frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} \Bigr)
Proof:
\[\begin{aligned}
2a + 3b = 4 \implies (a, b) = (2, 0) \implies g(4) = \frac{4!}{2!\, 2^2} = 3 &\wedge 2a + 3b = 5 \implies (a, b) = (1, 1) \implies g(5) = \frac{5!}{1!\, 2\cdot 1!\, 6} = 10 && [\text{D.IT.0.1}, \text{M.BO.1.1}] \\
2a + 3b = 6 \implies (a, b) \in \{(3, 0), (0, 2)\} &\implies g_\delta(6) = \frac{6!}{3!\, 2^3} = 15 \wedge g_\varepsilon(6) = \frac{6!}{2!\, 6^2} = 10 && [\text{D.IT.0.1}, \text{M.BO.1.1}] \\
(z^{-1} + 1 + z)^3 = z^{-3} + 3 z^{-2} + 6 z^{-1} + 7 + 6 z + 3 z^2 + z^3 &\implies T_3(+1) = \bigl|\{(+1,0,0)_{\mathrm{perm}}\}\bigr| + \bigl|\{(+1,+1,-1)_{\mathrm{perm}}\}\bigr| = 3 + 3 = 6 && [\text{D.IT.2.1}, \text{M.BO.1.1}] \\
\gcd(5336, 1196) = 92 \wedge \gcd(4796, 802) = 2 &\implies \frac{5336}{1196} = \frac{58}{13} \wedge \frac{4796}{802} = \frac{2398}{401} && [\text{M.HD.8.1}] \quad \blacksquare
\end{aligned}\]

T.IT.2.2 [Q_{\mathrm{corr}},\Delta x_{\mathrm{B}},\varepsilon,\ln 1280]
Stmt: \Bigl( m_{\mathrm{pole}} = \mu_{\mathrm{p}} = \frac{6\ln 2}{\mathfrak{h}} \wedge \mu_\ell \ge \frac{2\ln 2}{\mathfrak{h}} \wedge m_\nu \ge 0 \wedge \Delta m_{\mathrm{EM}} > 0 \implies Q_{\mathrm{corr}} := -(\Delta m_{\mathrm{EM}} + \mu_\ell + m_\nu) < -(\mu_\ell + m_\nu) \le -\frac{2\ln 2}{\mathfrak{h}} < 0 \Bigr) \wedge \Bigl( \forall E_{\mathrm{int}} \in \tau_+ : \Delta x_{\mathrm{B}}(E_{\mathrm{int}})\cdot r_s(E_{\mathrm{int}}) = \frac{\mathfrak{h}^2}{2\ln 2} \Bigr) \wedge \Bigl( \forall A \in \tau_+ : \bigl(\varepsilon(\Sigma_A) = (-1)^A = +1 \iff A \in 2\mathbb{Z}\bigr) \wedge \bigl(\varepsilon(\Sigma_2) = +1 \wedge 3\cdot 2 = 6 \not\equiv 0 \pmod{4}\bigr) \wedge g_\varepsilon(12) = 15400 < 148995 = g_\delta(12) \Bigr) \wedge \Bigl( \forall a, b, c \in \mathbb{Z} : \bigl(2^a 3^b 5^c = 1 \iff a = b = c = 0\bigr) \wedge \frac{1280}{960} = \frac{4}{3} \in \mathbb{Q} \wedge \frac{\ln 1280}{\ln 960} \notin \mathbb{Q} \Bigr)
Proof:
\[\begin{aligned}
\Delta m_{\mathrm{EM}} > 0 \wedge \mu_\ell \ge \frac{2\ln 2}{\mathfrak{h}} \wedge m_\nu \ge 0 &\implies -(\Delta m_{\mathrm{EM}} + \mu_\ell + m_\nu) < -(\mu_\ell + m_\nu) \le -\frac{2\ln 2}{\mathfrak{h}} < 0 && [\text{T.HD.5.2}, \text{T.IT.1.1}, \text{M.FR.1.1}] \\
\Delta x_{\mathrm{B}}(E_{\mathrm{int}})\cdot r_s(E_{\mathrm{int}}) = \frac{\mathfrak{h}}{E_{\mathrm{int}}\ln 2}\cdot\frac{\mathfrak{h} E_{\mathrm{int}}}{2} &= \frac{\mathfrak{h}^2}{2\ln 2} && [\text{D.HD.2.1}, \text{M.FR.1.1}] \\
\varepsilon(\Sigma_A) = (-1)^A \wedge 6 \bmod 4 = 2 &\wedge g_\varepsilon(12) = 15400 < 148995 = g_\delta(12) && [\text{T.AT.0.1}, \text{T.IT.0.2}, \text{M.HD.8.1}] \\
1280 = 2^8\cdot 5 \wedge 960 = 2^6\cdot 3\cdot 5 &\implies \frac{1280}{960} = \frac{4}{3} \wedge \frac{\ln 1280}{\ln 960} \notin \mathbb{Q} && [\text{T.IT.0.1}, \text{M.HD.8.1}] \quad \blacksquare
\end{aligned}\]

T.IT.2.3 [q_{\mathrm{EM}},T_3,W_9,\Pi_v]
Stmt: \Bigl( \forall C \in \mathcal{P}_{\mathcal{R}}, \forall \sigma \in \{\pm 1\}^{E_{\mathcal{R}}(C)} : \sum_{v \in C} f_v(\sigma) = \frac{\sigma_{t(C)} - \sigma_{s(C)}}{2} = -q_{\mathrm{EM}}(C) \Bigr) \wedge \Bigl( \forall C, C' \in \mathcal{P}_{\mathcal{R}}, \forall \sigma, \sigma' \in \{\pm 1\}^{E_{\mathcal{R}}(C)} : \Bigl( \sum_{v \in C} f_v(\sigma) = \sum_{v \in C'} f_v(\sigma') \Bigr) \implies q_{\mathrm{EM}}(C) = q_{\mathrm{EM}}(C') \Bigr) \wedge \Bigl( T_3(+1) = 6 = 3 + 3 \wedge \forall \sigma \in \{\pm 1\}^4 : \Bigl( \sum_{i=1}^{3} f_{v_i}(\sigma) = +1 \Bigr) \implies q_{\mathrm{EM}}(\sigma) = -1 \Bigr) \wedge \Bigl( W_9(+1) = \binom{18}{10} = 43758 \wedge \forall \sigma \in \{\pm 1\}^{10} : \Bigl( \sum_{i=1}^{9} f_{v_i}(\sigma) = +1 \Bigr) \implies q_{\mathrm{EM}}(\sigma) = -1 \Bigr) \wedge \Bigl( \frac{W_9^{\mathrm{nuc}}(+1)}{W_9(+1)} = \frac{18000}{43758} = \frac{1000}{2431} < \frac{1}{2} \wedge \bigl( E_{\mathrm{tot}}(C) := |E_{\mathcal{R}}(C)| \ln 2 \wedge E_{\mathrm{vis}}(C) := |\partial\Sigma \cap \gamma| \ln 2 \wedge \mu_{\mathrm{hid}}(C) := \frac{E_{\mathrm{tot}}(C) - E_{\mathrm{vis}}(C)}{\mathfrak{h}} \bigr) \implies \Bigl( \forall C, C' \in \mathcal{P}_{\mathcal{R}} : \Bigl( |E_{\mathcal{R}}(C)| = |E_{\mathcal{R}}(C')| \wedge |\partial\Sigma_C \cap \gamma| = |\partial\Sigma_{C'} \cap \gamma| \wedge \sum_{v \in C} f_v = \sum_{v \in C'} f_v \Bigr) \implies \Pi_v(C) = \Pi_v(C') \Bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{i=1}^{n-1} \frac{\sigma_{i+1} - \sigma_i}{2} = \frac{\sigma_n - \sigma_1}{2} &\implies \sum_{v \in C} f_v(\sigma) = -q_{\mathrm{EM}}(C) \wedge \Bigl(\sum f = \sum f'\Bigr) \implies q_{\mathrm{EM}}(C) = - \sum f = - \sum f' = q_{\mathrm{EM}}(C') && [\text{T.AT.8.1}, \text{D.QB.1.4}, \text{M.FR.1.1}] \\
T_3(+1) = \bigl|\{(+1,0,0)_\mathrm{perm}\}\bigr| + \bigl|\{(+1,+1,-1)_\mathrm{perm}\}\bigr| = 3 + 3 = 6 &\wedge \sum_{i=1}^{3} f_{v_i}(\sigma) = +1 \implies q_{\mathrm{EM}}(\sigma) = -1 && [\text{T.IT.2.1}, \text{D.IT.2.1}, \text{T.AT.8.1}, \text{M.FR.1.1}] \\
W_9(+1) = \binom{18}{10} = 43758 = 11 \cdot 3978 &\wedge \frac{18000}{43758} = \frac{1000}{2431} \wedge 2 \cdot 1000 = 2000 < 2431 && [\text{T.IT.1.1}, \text{T.IT.0.2}, \text{M.BO.1.1}] \\
\Pi_v(C) = \bigl( q_{\mathrm{EM}}(C), \mathbf{S}(C), \mu_{\mathrm{hid}}(C) \bigr) \wedge \mu_{\mathrm{hid}}(C) = \frac{|E_{\mathcal{R}}(C)| \ln 2 - |\partial\Sigma \cap \gamma| \ln 2}{\mathfrak{h}} &\implies \Bigl( |E_{\mathcal{R}}| = |E_{\mathcal{R}}'| \wedge |\partial\Sigma \cap \gamma| = |\partial\Sigma' \cap \gamma| \implies \mu_{\mathrm{hid}}(C) = \mu_{\mathrm{hid}}(C') \Bigr) \wedge \Bigl( \sum f = \sum f' \implies q_{\mathrm{EM}}(C) = q_{\mathrm{EM}}(C') \Bigr) && [\text{D.FR.0.2}, \text{T.AT.8.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.IT.3.1 [M_H,v_\mu,C_{\mu\nu},M_\times,S_\times,T_\times,M_{\mathrm{ion}}]
Type: M_H, M_\times, M_{\mathrm{ion}} \in M_2(\mathbb{C}) \wedge v_\mu, C_{\mu\nu} \in \mathbb{C} \wedge S_\times, T_\times \in M_4(\mathbb{C})
Sema:
M_H := \begin{pmatrix} m_L & w \\ \bar{w} & m_S \end{pmatrix}\ (w = a + bi = m_{\mathrm{off}} e^{i\Delta\theta}) \wedge v_\mu(M) := \mathfrak{T}(M\sigma_\mu) \wedge C_{\mu\nu}(M) := \mathfrak{T}\bigl((M \otimes M)(\sigma_\mu \otimes \sigma_\nu)\bigr) \wedge M_\times := \begin{pmatrix} m_L & \rho_{\mathrm{B}} \\ \varepsilon_q & m_S \end{pmatrix} \wedge S_\times := \tfrac{1}{2}\bigl(M_\times^{\otimes 2} + (M_\times^{\otimes 2})^T\bigr) \wedge T_\times := \tfrac{1}{2}\bigl(M_\times^{\otimes 2} - (M_\times^{\otimes 2})^T\bigr) \wedge M_{\mathrm{ion}}(N, n_e) := \begin{pmatrix} 8N\varepsilon_0 n_e & \rho_0 N \\ \varepsilon_0 n_e & m_0 n_e \end{pmatrix}
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.1.6}, \text{D.BO.3.1}, \text{D.FR.7.1}, \text{D.HD.7.1}, \text{D.HD.8.1}, \text{D.HD.11.1}, \text{D.HD.16.1}, \text{D.AT.0.1}

T.IT.3.1 [\nu_\Gamma,W_i^{\mathrm{ext}},M_H,C_{\mu\nu}]
Stmt: \Bigl( \forall (R, \sigma) : |G(e)| = 1 \wedge |\mathcal{J}(C)| = 1 \implies |w(R, \sigma)|^2 = 1 \wedge \nu_\Gamma(R) := \sum_{\sigma \in \{\pm 1\}^{|R|}} |w(R, \sigma)|^2 = 2^{|R|} \Bigr) \wedge \Bigl( P_{L/R} := \tfrac{1}{2}(I_2 \mp \sigma_3) \implies \forall i \in \{1,2,3\} : \bigl[W_i^{\mathrm{ext}}, I_2 \otimes P_{L/R}\bigr] = 0 \Bigr) \wedge \Bigl( M_H = M_H^\dagger \wedge \bigl(v_\mu(M_H)\bigr)_{\mu=0}^{3} = (m_L + m_S, 2a, -2b, m_L - m_S) \in \mathbb{R}^4 \wedge M_H = \tfrac{1}{2}\sum_{\mu=0}^{3} v_\mu(M_H)\sigma_\mu \wedge \det(\lambda I_2 - M_H) = \lambda^2 - (m_L + m_S)\lambda + (m_L m_S - |w|^2) \Bigr) \wedge \Bigl( \forall \mu, \nu \in \{0..3\} : C_{\mu\nu}(M_H) = v_\mu(M_H) v_\nu(M_H) \wedge C_{11}(M_H) + C_{22}(M_H) = 4|w|^2 \wedge C_{03}(M_H) = m_L^2 - m_S^2 \wedge C_{12}(M_H) = -2 m_{\mathrm{off}}^2 \sin(2\Delta\theta) \Bigr)
Proof:
\[\begin{aligned}
\bigl|(-1)^{\aleph(\sigma, C)}\bigr|^2 = 1 &\implies \nu_\Gamma(R) = \sum_{\sigma \in \{\pm 1\}^{|R|}} 1 = 2^{|R|} && [\text{D.FR.4.2}, \text{M.FR.1.1}] \\
\bigl[\tfrac{1}{2}\sigma_i \otimes I_2,\, I_2 \otimes P_{L/R}\bigr] &= \tfrac{1}{2}[\sigma_i, I_2] \otimes P_{L/R} = 0 && [\text{D.AT.10.1}, \text{M.BT.3.1}] \\
\mathfrak{T}(M_H \sigma_1) = w + \bar{w} = 2a \wedge \mathfrak{T}(M_H \sigma_2) = i(w - \bar{w}) = -2b &\implies M_H = \tfrac{1}{2}\sum_{\mu=0}^{3} v_\mu(M_H)\sigma_\mu && [\text{D.IT.3.1}, \text{M.BT.3.1}] \\
\mathfrak{T}\bigl((M_H \sigma_\mu) \otimes (M_H \sigma_\nu)\bigr) = \mathfrak{T}(M_H \sigma_\mu)\mathfrak{T}(M_H \sigma_\nu) = v_\mu v_\nu &\implies C_{11} + C_{22} = 4(a^2 + b^2) = 4|w|^2 \wedge C_{12} = -4ab = -2 m_{\mathrm{off}}^2\sin(2\Delta\theta) && [\text{D.IT.3.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.IT.3.2 [M_\times,S_\times,T_\times,F]
Stmt: \Bigl( [m_L] = [m_S] = +\tfrac{1}{2} \wedge [\rho_{\mathrm{B}}] = [\varepsilon_q] = 0 \implies [m_L m_S] = +1 \neq 0 = [\rho_{\mathrm{B}}\varepsilon_q] \wedge \Bigl[\frac{\rho_{\mathrm{B}}\varepsilon_q}{m_L m_S}\Bigr] = -1 \Bigr) \wedge \Bigl( \iota(\rho_{\mathrm{B}}) := \varepsilon_q \wedge \iota(\varepsilon_q) := \rho_{\mathrm{B}} \implies \iota(M_\times) = M_\times^T \wedge \iota(S_\times) = +S_\times \wedge \iota(T_\times) = -T_\times \wedge \bigl(v_\mu(M_\times)\bigr)_{\mu=0}^{3} = \bigl(m_L + m_S,\, \rho_{\mathrm{B}} + \varepsilon_q,\, i(\rho_{\mathrm{B}} - \varepsilon_q),\, m_L - m_S\bigr) \wedge C_{11}(M_\times) + C_{22}(M_\times) = 4\rho_{\mathrm{B}}\varepsilon_q \Bigr) \wedge \Bigl( J_2^T = +J_2 \wedge K_1^T = +K_1 \wedge K_3^T = +K_3 \wedge W_2^T = -W_2 \wedge \bigl\{\sigma^{\mu\nu} : (\sigma^{\mu\nu})^T = -\sigma^{\mu\nu}\bigr\} = \{\sigma^{13}, \sigma^{24}\} \wedge F\sigma^{12} F = -(I_2 \otimes \sigma_3) \notin \mathrm{span}\{\sigma^{\mu\nu}\} \Bigr)
Proof:
\[\begin{aligned}
[m_L m_S] = \tfrac{1}{2} + \tfrac{1}{2} = +1 \neq 0 = [\rho_{\mathrm{B}}\varepsilon_q] &\implies \Bigl[\frac{\rho_{\mathrm{B}}\varepsilon_q}{m_L m_S}\Bigr] = 0 - 1 = -1 && [\text{T.BO.0.10}, \text{T.HD.7.3}, \text{M.FR.1.1}] \\
\iota(M_\times) = M_\times^T \implies \iota(M_\times^{\otimes 2}) = (M_\times^{\otimes 2})^T &\implies \iota(S_\times) = +S_\times \wedge \iota(T_\times) = -T_\times && [\text{D.IT.3.1}, \text{M.BT.3.1}] \\
v_1(M_\times)^2 + v_2(M_\times)^2 = (\rho_{\mathrm{B}} + \varepsilon_q)^2 - (\rho_{\mathrm{B}} - \varepsilon_q)^2 &= 4\rho_{\mathrm{B}}\varepsilon_q && [\text{D.IT.3.1}, \text{T.IT.3.1}, \text{M.FR.1.1}] \\
\sigma_0^T = \sigma_0 \wedge \sigma_1^T = \sigma_1 \wedge \sigma_2^T = -\sigma_2 \wedge \sigma_3^T = \sigma_3 &\implies J_2^T = J_2 \wedge K_1^T = K_1 \wedge K_3^T = K_3 \wedge W_2^T = -W_2 \wedge F(-\sigma_3\otimes I_2)F = -(I_2\otimes\sigma_3) && [\text{T.AT.5.1}, \text{T.AT.12.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.IT.3.3 [E_{\mathrm{int}}^{\mathrm{disj}},M_{\mathrm{ion}},S_\times,T_\times]
Stmt: \Bigl( \forall k \in \tau : N := 3(k + 1) \implies E_{\mathrm{int}}^{\mathrm{disj}}(k) = 6(k + 1) = 2N \Bigr) \wedge \Bigl( M_{\mathrm{ion}}(N, 0)^2 = 0 \wedge \det\bigl(\lambda I_4 - M_{\mathrm{ion}}(N, 0)^{\otimes 2}\bigr) = \lambda^4 \wedge \operatorname{tr}\bigl(M_{\mathrm{ion}}(N, 1)\bigr) = 8N\varepsilon_0 + m_0 \wedge \det\bigl(M_{\mathrm{ion}}(N, 1)\bigr) = N\varepsilon_0(8m_0 - \rho_0) \wedge \operatorname{tr}\bigl(M_{\mathrm{ion}}^{\otimes 2}\bigr) = (\operatorname{tr} M_{\mathrm{ion}})^2 \wedge \det\bigl(M_{\mathrm{ion}}^{\otimes 2}\bigr) = (\det M_{\mathrm{ion}})^4 \Bigr) \wedge \Bigl( \bigl(\varepsilon_0\cdot 2 < \tfrac{1}{4} \iff \varepsilon_0 < \tfrac{1}{8}\bigr) \wedge \Sigma_\times := \rho_{\mathrm{B}} + \varepsilon_q \wedge \Delta_\times := \rho_{\mathrm{B}} - \varepsilon_q \implies (S_\times)_{1, 4} = \frac{\Sigma_\times^2 + \Delta_\times^2}{4} \wedge (T_\times)_{1, 4} = \frac{\Sigma_\times \Delta_\times}{2} \wedge \frac{\partial^2 (S_\times)_{1, 4}}{\partial\Delta_\times^2} = \frac{1}{2} \wedge \frac{\partial^2 (T_\times)_{1, 4}}{\partial\Delta_\times^2} = 0 \Bigr)
Proof:
\[\begin{aligned}
M_{\mathrm{ion}}(N, 0) = \begin{pmatrix} 0 & \rho_0 N \\ 0 & 0 \end{pmatrix} \implies M_{\mathrm{ion}}(N, 0)^2 = 0 &\implies \bigl(M_{\mathrm{ion}}(N, 0)^{\otimes 2}\bigr)^2 = 0 \implies \det\bigl(\lambda I_4 - M_{\mathrm{ion}}(N, 0)^{\otimes 2}\bigr) = \lambda^4 && [\text{D.IT.3.1}, \text{M.BT.3.1}] \\
(8N\varepsilon_0)m_0 - (\rho_0 N)\varepsilon_0 = N\varepsilon_0(8m_0 - \rho_0) &\wedge \forall A \in M_2(\mathbb{C}) : \operatorname{tr}(A^{\otimes 2}) = (\operatorname{tr} A)^2 \wedge \det(A^{\otimes 2}) = (\det A)^4 && [\text{D.IT.3.1}, \text{M.BT.3.1}] \\
\rho_{\mathrm{B}} = \tfrac{1}{2}(\Sigma_\times + \Delta_\times) \wedge \varepsilon_q = \tfrac{1}{2}(\Sigma_\times - \Delta_\times) &\implies \tfrac{1}{2}(\rho_{\mathrm{B}}^2 + \varepsilon_q^2) = \tfrac{1}{4}(\Sigma_\times^2 + \Delta_\times^2) \wedge \tfrac{1}{2}(\rho_{\mathrm{B}}^2 - \varepsilon_q^2) = \tfrac{1}{2}\Sigma_\times\Delta_\times && [\text{D.IT.3.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.IT.4.1 [\mathcal{K},R_W,A_i,B_i,R_{\mathrm{ref}},\mathcal{S},\mathcal{T},N_{\min}]
Type: \mathcal{K} : \tau_{\ge 3} \to \mathbb{Q}_{>0} \wedge R_W : \tau_+ \to \mathbb{Q}_{>0} \wedge A_i, B_i, R_{\mathrm{ref}} \in M_4(\mathbb{C}) \wedge \mathcal{S}, \mathcal{T} \in \mathbb{C} \wedge N_{\min} : \tau_+ \times \mathbb{Q}_{>0} \to \tau_+
Sema:
\mathcal{K}(N) := \frac{\sum_{k=0}^{N-1} \lambda_k^2}{\bigl(\sum_{k=0}^{N-1} \lambda_k\bigr)^2}\Big|_{\lambda_k = 1 + \sqrt{2}\cos(\theta + 2\pi k/N)} \wedge R_W(n) := \frac{W_n(0)}{W_n(1)} \wedge A_i := \tfrac{1}{2}(J_i + i K_i) \wedge B_i := A_i^\dagger = \tfrac{1}{2}(J_i - i K_i) \wedge R_{\mathrm{ref}} := e^{i\pi\Sigma/8} \wedge \mathcal{S}(M) := \tfrac{1}{2}\mathfrak{T}(M^2) \wedge \mathcal{T}(M) := -\det M \wedge N_{\min}(E_{\mathrm{int}}, \xi) := \Bigl\lceil\frac{2 E_{\mathrm{int}}}{\xi}\Bigr\rceil
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.BT.3.3}, \text{D.QB.0.2}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.2}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.HD.11.2}, \text{D.AT.0.1}, \text{D.AT.3.1}, \text{D.AT.6.1}

T.IT.4.1 [\mathcal{K},R_W,A_i,B_i,R_{\mathrm{ref}}]
Stmt: \Bigl( \forall N \ge 3 : \mathcal{K}(N) = \frac{2}{N} \wedge \forall n \in \tau_+ : R_W(n) = \frac{n + 1}{n} \wedge \Bigl(\frac{R_W(k)}{\mathcal{K}(k)} = \frac{k + 1}{2} = 2 \iff k = 3\Bigr) \Bigr) \wedge \Bigl( \gamma_\ell = 2\gamma_q^3 - 3\gamma_q \wedge z_\ell = 2 z_q^3 \wedge \forall k \in \mathbb{Z} : \frac{2}{9\cdot 3^k} \neq \frac{1}{8} \Bigr) \wedge \Bigl( \operatorname{Lie}\langle J_i, K_i \rangle = \mathfrak{su}(4) \wedge E_0 \notin \operatorname{Lie}\langle J_i, K_i \rangle \wedge \forall i, j : A_i A_j = B_i B_j = 0 \wedge \sum_{i=1}^{3} A_i B_i = \Pi_{\mathcal{R}} \wedge \sum_{i=1}^{3} B_i A_i = 3\Pi_{\mathcal{V}} \wedge \sum_{i=1}^{3} [A_i, B_i] = \Sigma \wedge \forall i : J_i\Pi_{\mathcal{R}} = \Pi_{\mathcal{V}} J_i \wedge K_i\Pi_{\mathcal{R}} = \Pi_{\mathcal{V}} K_i \Bigr) \wedge \Bigl( \operatorname{Ad}(R_{\mathrm{ref}})(J_i, K_i, W_i) = (-K_i, J_i, W_i) \wedge \operatorname{Ad}(R_{\mathrm{ref}})^4 = \mathrm{id} \wedge R_{\mathrm{ref}}^4 = i E_0 \Bigr) \wedge \Bigl( \forall M \in M_2(\mathbb{C}), X := M \otimes M : X_{J_i} = X_{K_i} = 0 \wedge X_{E_0} = \tfrac{1}{2}(\mathcal{S} - \mathcal{T}) \wedge X_\Sigma = \tfrac{1}{6}(\mathcal{S} + \mathcal{T}) \Bigr)
Proof:
\[\begin{aligned}
\sum_{k=0}^{N-1} \lambda_k = N \wedge \sum_{k=0}^{N-1} \lambda_k^2 = 2N &\implies \mathcal{K}(N) = \frac{2}{N} \wedge R_W(n) = \frac{\binom{2n}{n}}{\binom{2n}{n+1}} = \frac{n + 1}{n} && [\text{D.IT.4.1}, \text{T.HD.11.3}, \text{M.FR.1.1}] \\
3\delta_\ell = 9\delta_q \implies \sqrt{2}\cos(3\delta_\ell) = \sqrt{2} T_3\Bigl(\frac{\gamma_q}{\sqrt{2}}\Bigr) = 2\gamma_q^3 - 3\gamma_q &\wedge \Bigl(16 = 9\cdot 3^k \implies 3 \mid 16 \implies \bot\Bigr) && [\text{T.HD.8.2}, \text{M.HD.8.1}] \\
[J_i, K_j] = i(\delta_{ij}\Sigma - E^{ij}) \wedge [J_i, J_j] = i\epsilon_{ijk} W_k &\implies \dim\operatorname{Lie}\langle J_i, K_i\rangle = 15 \wedge \sum_{i=1}^{3} A_i B_i = \Pi_{\mathcal{R}} \wedge \sum_{i=1}^{3} B_i A_i = 3\Pi_{\mathcal{V}} && [\text{D.IT.4.1}, \text{T.QB.0.4}, \text{M.BT.3.1}] \\
\Sigma = \Pi_{\mathcal{R}} - 3\Pi_{\mathcal{V}} \implies R_{\mathrm{ref}} = e^{i\pi/8}\Pi_{\mathcal{R}} + e^{-3i\pi/8}\Pi_{\mathcal{V}} &\implies R_{\mathrm{ref}}^4 = i(\Pi_{\mathcal{R}} + \Pi_{\mathcal{V}}) = i E_0 \wedge \operatorname{Ad}(R_{\mathrm{ref}})(A_i, B_i) = (i A_i, -i B_i) && [\text{D.IT.4.1}, \text{M.BT.3.1}] \\
c_{\mu\nu} = m_\mu m_\nu = c_{\nu\mu} \implies X_{J_i} = X_{K_i} = 0 &\wedge \mathcal{S} = m_0^2 + \vec{m}^2 \wedge \mathcal{T} = -m_0^2 + \vec{m}^2 \implies X_{E_0} = \tfrac{1}{2}(\mathcal{S} - \mathcal{T}) \wedge X_\Sigma = \tfrac{1}{6}(\mathcal{S} + \mathcal{T}) && [\text{D.IT.4.1}, \text{T.IT.3.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.4.2 [\Delta,\Delta\tau_{\mathrm{rt}},d\tau_\pm]
Stmt: \Bigl( \Delta(\gamma) := \operatorname{disc}_x(2x^3 - 3x - \gamma) = 108(2 - \gamma^2) \wedge \bigl(\Delta(\gamma) > 0 \iff \gamma^2 < 2\bigr) \wedge 2x^3 - 3x - 1 = (x + 1)(2x^2 - 2x - 1) \Bigr) \wedge \Bigl( d\tau_\pm := \frac{\sqrt{g_{xx}}\,dx}{\mathcal{N} \mp s} \implies d\tau_+ - d\tau_- = \frac{2\sqrt{g_{xx}}\,dx\,s}{\mathcal{N}^2 - s^2} \wedge \tfrac{1}{2}(d\tau_+ + d\tau_-)\mathcal{N} = \frac{\sqrt{g_{xx}}\,dx\,\mathcal{N}^2}{\mathcal{N}^2 - s^2} \Bigr) \wedge \Bigl( \forall k \in \tau_+, \forall m \in \tau : \sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m + 1} = 0 \wedge \bigl(\Delta\tau_{\mathrm{rt}} = 2\delta h \implies d := \tfrac{1}{2}\Delta\tau_{\mathrm{rt}} = \delta h \in \tau\bigr) \Bigr) \wedge \Bigl( \bigl|\{\pi \in S(\{e_1, r_1, e_2, r_2\}) : e_1 \prec r_1 \wedge e_2 \prec r_2 \wedge r_1 \prec e_2\}\bigr| = 1 \Bigr)
Proof:
\[\begin{aligned}
2^4\Bigl(-4\Bigl(-\frac{3}{2}\Bigr)^3 - 27\Bigl(-\frac{\gamma}{2}\Bigr)^2\Bigr) = 16 \cdot \frac{27}{4}(2 - \gamma^2) = 108(2 - \gamma^2) &\wedge (x + 1)(2x^2 - 2x - 1) = 2x^3 - 3x - 1 && [\text{M.FR.1.1}] \\
\frac{1}{\mathcal{N} - s} - \frac{1}{\mathcal{N} + s} = \frac{2s}{\mathcal{N}^2 - s^2} &\wedge \frac{1}{\mathcal{N} - s} + \frac{1}{\mathcal{N} + s} = \frac{2\mathcal{N}}{\mathcal{N}^2 - s^2} && [\text{M.FR.1.1}] \\
j \mapsto k - j \implies \binom{k}{k - j}(k - 2j)^{2m + 1} = -\binom{k}{j}(2j - k)^{2m + 1} &\implies \sum_{j=0}^{k} \binom{k}{j}(2j - k)^{2m + 1} = 0 && [\text{M.BO.1.1}] \\
e_1 \prec r_1 \wedge r_1 \prec e_2 \wedge e_2 \prec r_2 &\implies e_1 \prec r_1 \prec e_2 \prec r_2 && [\text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.4.3 [N_{\min},g,W_{3m}]
Stmt: \Bigl( \forall E_{\mathrm{int}} \in \tau_+, \forall \xi \in \mathbb{Q}_{>0}, \forall N \in \tau_+ : N\xi \ge 2 E_{\mathrm{int}} \iff N \ge N_{\min}(E_{\mathrm{int}}, \xi) \Bigr) \wedge \Bigl( g(15) = 27152125 \wedge g_\varepsilon(15) = 1401400 \wedge \delta_{\mathrm{sh}}(15) = \frac{147}{155} \wedge g(18) = 6443061625 \wedge g_\varepsilon(18) = 190590400 \wedge \delta_{\mathrm{sh}}(18) = \frac{14697}{15145} \Bigr) \wedge \Bigl( \forall m \in \tau_+ : \sum_{Q=0}^{m} \binom{m}{Q} 15^Q 20^{m - Q} = 35^m \wedge \Bigl(\bigl(\forall Q \in \{0, 1\} : W_{3m}(Q) = \binom{m}{Q} 15^Q 20^{m - Q}\bigr) \iff m = 1\Bigr) \Bigr)
Proof:
\[\begin{aligned}
N \in \tau_+ \wedge N \ge \frac{2 E_{\mathrm{int}}}{\xi} &\iff N \ge \Bigl\lceil\frac{2 E_{\mathrm{int}}}{\xi}\Bigr\rceil = N_{\min}(E_{\mathrm{int}}, \xi) && [\text{D.IT.4.1}, \text{M.HD.8.1}] \\
g_\varepsilon(15) = \frac{15!}{5!\, 6^5} = 1401400 \wedge g(15) = 1401400 + 21021000 + 4729725 = 27152125 &\implies \delta_{\mathrm{sh}}(15) = \frac{25750725}{27152125} = \frac{147}{155} && [\text{D.IT.0.1}, \text{M.BO.1.1}] \\
g_\varepsilon(18) = \frac{18!}{6!\, 6^6} = 190590400 \wedge g(18) = 190590400 + 4288284000 + 1929727800 + 34459425 = 6443061625 &\implies \delta_{\mathrm{sh}}(18) = \frac{6252471225}{6443061625} = \frac{14697}{15145} && [\text{D.IT.0.1}, \text{M.BO.1.1}] \\
\sum_{Q=0}^{m} \binom{m}{Q} 15^Q 20^{m - Q} = (15 + 20)^m = 35^m &\wedge W_3(0) = 20 \wedge W_3(1) = 15 \wedge \bigl(m \ge 2 \implies W_{3m}(0) = \binom{6m}{3m} > 20^m\bigr) && [\text{T.HD.11.3}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

D.IT.5.1 [E_{\mathrm{int}}^{\mathrm{tree}},D_m,P_{\min},S_\Xi,\mathcal{R}_{\mathrm{lock}}]
Type: E_{\mathrm{int}}^{\mathrm{tree}} : \tau^2 \to \tau \wedge D_m \in \mathbb{Q}[z]/(\Phi_n(z)) \wedge P_{\min} \in \mathbb{Q}[z] \wedge S_\Xi : \tau_+ \to \tau_+ \wedge \mathcal{R}_{\mathrm{lock}} : \tau_+ \to \mathbb{Q}_{\ge 0}
Sema:
E_{\mathrm{int}}^{\mathrm{tree}}(a, b) := (2a + 6b) + 2(a + b - 1)\ (a + b \ge 1) \wedge \zeta := [z] \in \mathbb{Q}[z]/(\Phi_n(z)) \wedge D_m(d) := \sum_{j=0}^{n-1} d_j \zeta^{jm} \wedge P_{\min}(z) := \prod_{\substack{0 \le m < n \\ D_m(d) \neq 0}} (z - \zeta^{-m}) \wedge S_\Xi(n) := \sum_{k=1}^{n} (k + 1) 2^k \wedge \mathcal{R}_{\mathrm{lock}}(d) := \frac{O(2d)}{d}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.0.9}, \text{D.BT.1.1}, \text{D.BT.3.2}, \text{D.BT.3.5}, \text{D.QB.0.4}, \text{D.QB.0.5}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.FR.0.7}, \text{D.FR.5.1}, \text{D.HD.4.1}, \text{D.AT.6.1}, \text{D.IT.0.1}

T.IT.5.1 [E_{\mathrm{int}}^{\mathrm{tree}},\Sigma,W_i,N^2]
Stmt: \Bigl( \forall a, b \in \tau : a + b \ge 1 \wedge N := 2a + 3b \implies E_{\mathrm{int}}^{\mathrm{disj}}(a, b) := 2a + 6b = 2N - 2a \wedge E_{\mathrm{int}}^{\mathrm{tree}}(a, b) - E_{\mathrm{int}}^{\mathrm{disj}}(a, b) = 2(a + b - 1) \Bigr) \wedge \Bigl( \forall i \in \{1, 2, 3\} : [\Sigma, W_i] = 0 \wedge \det\gamma\,(\mathcal{N}^2 - \Omega^2) = \Omega^8 \varkappa^2 \beta^2 \bigl(w^T \operatorname{adj}(I_3 + \varkappa q) w\bigr) \wedge \forall n \in \tau_+ : \sum_{m=0}^{n} \binom{2n}{2m} = 2^{2n - 1} \Bigr) \wedge \Bigl( \forall c = (e_1, \dots, e_k) : G(e) := \sigma_e \exp\bigl(i\alpha_e \widehat{ds}^{\,2}(e)\bigr) \implies \prod_{e \in c} G(e) = \Bigl(\prod_{e \in c} \sigma_e\Bigr)(-1)^{\Theta_{\mathcal{P}}(c)} \Bigr) \wedge \Bigl( \max\Bigl\{\sum_{A \in S} \dim A : S \subsetneq \{G, W, H, D^+\}\Bigr\} = 9 < 10 = \dim(\mathcal{E}_{++} \oplus \mathcal{E}_{+-}) \Bigr)
Proof:
\[\begin{aligned}
2a + 6b = 2(2a + 3b) - 2a = 2N - 2a &\wedge E_{\mathrm{int}}^{\mathrm{tree}}(a, b) - E_{\mathrm{int}}^{\mathrm{disj}}(a, b) = 2(a + b - 1) && [\text{D.IT.5.1}, \text{M.FR.1.1}] \\
\gamma = \Omega^2 M \wedge \mathcal{N}_i = \Omega^2 \varkappa\beta w_i \implies \mathcal{N}^2 - \Omega^2 = \gamma^{ij}\mathcal{N}_i\mathcal{N}_j &= \Omega^2 \varkappa^2\beta^2 w^T M^{-1} w \implies \det\gamma\,(\mathcal{N}^2 - \Omega^2) = \Omega^8\varkappa^2\beta^2 w^T\operatorname{adj}(M) w && [\text{T.HD.4.1}, \text{M.BT.3.1}] \\
\sum_{m=0}^{n} \binom{2n}{2m} = \frac{(1 + 1)^{2n} + (1 - 1)^{2n}}{2} = 2^{2n - 1} &\wedge \forall i \in \{1,2,3\} : [\Sigma, W_i] = 0 && [\text{T.QB.0.4}, \text{M.BO.1.1}] \\
\alpha_e \in \{0, \pi\} \implies \exp\bigl(i\alpha_e \widehat{ds}^{\,2}(e)\bigr) = (-1)^{\widehat{ds}^{\,2}(e)[\alpha_e = \pi]} &\implies \prod_{e \in c} G(e) = \Bigl(\prod_{e \in c} \sigma_e\Bigr)(-1)^{\Theta_{\mathcal{P}}(c)} && [\text{D.QB.0.2}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.5.2 [D_m,P_{\min},S_\Xi]
Stmt: \Bigl( \forall n \in \tau_+ : \bigl|\{\pi \in S(\{e_1, r_1, \dots, e_n, r_n\}) : \forall j, e_j \prec r_j \wedge \forall j < n, r_j \prec e_{j+1}\}\bigr| = 1 \Bigr) \wedge \Bigl( \forall n \in \tau_+, \forall d \in \mathbb{Q}^n : \sum_{m=0}^{n-1} \zeta^{mk} = n[n \mid k] \wedge d_j = \frac{1}{n}\sum_{m=0}^{n-1} D_m(d)\zeta^{-jm} \wedge \sum_{j=0}^{n-1} d_j^2 = \frac{1}{n}\sum_{m=0}^{n-1} D_m(d)\overline{D_m(d)} \wedge \forall P \in \mathbb{Q}[z] : D_m\bigl(P(\sigma) d\bigr) = P(\zeta^{-m}) D_m(d) \wedge \bigl(P(\sigma) d = 0 \iff \forall m, P(\zeta^{-m}) D_m(d) = 0\bigr) \wedge P_{\min} \in \mathbb{Q}[z] \Bigr) \wedge \Bigl( \forall n \in \tau_+ : S_\Xi(n) = n 2^{n + 1} \wedge \frac{S_\Xi(n)}{n} = 2^{n + 1} = D_\tau(n) \Bigr)
Proof:
\[\begin{aligned}
e_1 \prec r_1 \prec e_2 \prec \dots \prec e_n \prec r_n &\implies && [\text{M.BO.1.1}] \\
\frac{1}{n}\sum_{m=0}^{n-1} D_m(d)\zeta^{-jm} = \frac{1}{n}\sum_{r=0}^{n-1} d_r \sum_{m=0}^{n-1} \zeta^{m(r - j)} = d_j &\wedge D_m(\sigma d) = \sum_{j=0}^{n-1} d_{j+1}\zeta^{jm} = \zeta^{-m} D_m(d) && [\text{D.IT.5.1}, \text{M.FR.1.1}] \\
D_{n - m}(d) = \overline{D_m(d)} \implies P_{\min} = P_{\min}^* &\implies P_{\min} \in \mathbb{Q}[z] && [\text{D.IT.5.1}, \text{M.FR.1.1}] \\
(k + 1) 2^k = k 2^{k + 1} - (k - 1) 2^k &\implies S_\Xi(n) = \sum_{k=1}^{n} \bigl(k 2^{k+1} - (k-1) 2^k\bigr) = n 2^{n + 1} && [\text{D.IT.5.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.5.3 [n(v),\mathcal{R}_{\mathrm{lock}},g(8)]
Stmt: \Bigl( \forall \Gamma = (V, E_{\mathcal{R}}) : \sum_{v \in V} n(v) = 2|E_{\mathcal{R}}| \wedge \Bigl(\forall v \in V : n(v) \in \{0, 2, 3\} \implies \bigl|\{v \in V : n(v) = 3\}\bigr| \in 2\mathbb{Z}\Bigr) \wedge \Bigl(\sum_{v \in V} n(v) = 2C + h \implies \bigl|\{v \in V : n(v) \in 2\mathbb{Z} + 1\}\bigr| \equiv h \pmod{2}\Bigr) \Bigr) \wedge \Bigl( \forall a, b, N \in \tau : 2a + 3b = N \implies b \equiv N \pmod{2} \wedge \bigl(2a + 3b = 8 \iff (a, b) \in \{(4, 0), (1, 2)\}\bigr) \wedge g(8) = 105 + 280 = 385 \Bigr) \wedge \Bigl( \forall d \in \tau_+ : \mathcal{R}_{\mathrm{lock}}(d) = \frac{\max(0, 2^{2d + 1} - 16)}{d} \wedge \bigl(\mathcal{R}_{\mathrm{lock}}(d)\bigr)_{d=1}^{5} = \Bigl(0, 8, \frac{112}{3}, 124, \frac{2032}{5}\Bigr) \Bigr)
Proof:
\[\begin{aligned}
\sum_{v \in V} n(v) = 2|E_{\mathcal{R}}| = 3k + 2m \implies 3k \in 2\mathbb{Z} \implies k \in 2\mathbb{Z} &\wedge \sum_{v \in V} n(v) = 2C + h \implies \bigl|\{v : n(v) \in 2\mathbb{Z}+1\}\bigr| \equiv h \pmod{2} && [\text{M.HD.8.1}] \\
2a + 3b = N \implies 3b \equiv N \pmod{2} \implies b \equiv N \pmod{2} &\wedge 2a + 3b = 8 \implies b \in \{0, 2\} \implies g(8) = \frac{8!}{4!\, 2^4} + \frac{8!}{1!\, 2\cdot 2!\, 6^2} = 105 + 280 = 385 && [\text{D.IT.0.1}, \text{M.HD.8.1}, \text{M.BO.1.1}] \\
\frac{V\cdot O(2d)}{V\cdot d} = \frac{O(2d)}{d} = \frac{\max(0, 2^{2d + 1} - 16)}{d} &\implies \bigl(\mathcal{R}_{\mathrm{lock}}(d)\bigr)_{d=1}^{5} = \Bigl(0, 8, \frac{112}{3}, 124, \frac{2032}{5}\Bigr) && [\text{D.IT.5.1}, \text{T.AT.7.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

D.IT.6.1 [M_{\mathrm{nuc}},T_p,\Delta M_\beta,r_{\mathrm{dil}}]
Type: M_{\mathrm{nuc}} : \tau \times \mathbb{C} \to \mathfrak{H}(\mathbb{C}^2) \wedge T_p \in M_4(\mathbb{Z}) \wedge \Delta M_\beta \in \mathfrak{H}(\mathbb{C}^2) \wedge r_{\mathrm{dil}} : \mathbb{R}_{>0} \to \mathbb{R}_{>0}
Sema:
M_{\mathrm{nuc}}(N, Z) := \begin{pmatrix} N & \bar{Z} \\ Z & 1 \end{pmatrix} \wedge n_{\mathrm{vec}} := \bigl(1, A, Z(Z - 1), (N - Z)^2\bigr) \wedge T_p[i][j] := \mu_{\mathrm{p}}\, n_{\mathrm{vec}, i}\, n_{\mathrm{vec}, j} \wedge \Delta M_\beta := M_{\mathrm{nuc}}(2, 1) - M_{\mathrm{nuc}}(1, 2) \wedge r_{\mathrm{dil}}(B) := \frac{B + \ln 20}{B + \ln 15 + 3 N w \mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.2}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.FR.7.1}, \text{D.HD.5.1}, \text{D.HD.11.1}, \text{D.HD.16.1}, \text{D.AT.0.1}, \text{D.IT.0.1}

T.IT.6.1 [M_{\mathrm{nuc}},T_p]
Stmt: \Bigl( \forall N \in \tau, \forall Z \in \mathbb{C}, \forall \phi \in \mathbb{R} : \mathfrak{T}\bigl(M_{\mathrm{nuc}}(N, Z)\bigr) = N + 1 \wedge \det M_{\mathrm{nuc}}(N, Z) = N - |Z|^2 \wedge \operatorname{disc} M_{\mathrm{nuc}}(N, Z) = (N - 1)^2 + 4|Z|^2 \wedge \det M_{\mathrm{nuc}}(N, Z e^{i\phi}) = \det M_{\mathrm{nuc}}(N, Z) \Bigr) \wedge \Bigl( \forall (N, Z) \in \tau_+^2 : \det M_{\mathrm{nuc}}(N, Z) = 0 \iff N = Z^2 \Bigr) \wedge \Bigl( \forall p : T_p^T = T_p \wedge \operatorname{rk}(T_p) \le 1 \wedge \det(T_p) = 0 \wedge \bigl|\{(i, j) : 1 \le i \le j \le 4\}\bigr| = 10 \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}\begin{pmatrix} N & \bar{Z} \\ Z & 1 \end{pmatrix} = N + 1 \wedge \det\begin{pmatrix} N & \bar{Z} \\ Z & 1 \end{pmatrix} = N - |Z|^2 &\wedge (N + 1)^2 - 4(N - |Z|^2) = (N - 1)^2 + 4|Z|^2 && [\text{D.IT.6.1}, \text{M.FR.1.1}] \\
|Z e^{i\phi}|^2 = |Z|^2 &\wedge \bigl(T_p = \mu_{\mathrm{p}}\, n_{\mathrm{vec}} n_{\mathrm{vec}}^T \implies T_p^T = T_p \wedge \operatorname{rk}(T_p) \le 1 \wedge \det(T_p) = 0\bigr) && [\text{D.IT.6.1}, \text{M.BT.3.1}] \quad \blacksquare
\end{aligned}\]

T.IT.6.2 [M_{\mathrm{nuc}},\Delta M_\beta,r_{\mathrm{dil}}]
Stmt: \Bigl( M_{\mathrm{nuc}}(1, 0) = \sigma_0 \wedge M_{\mathrm{nuc}}(0, 1) = \tfrac{1}{2}\sigma_0 + \sigma_1 - \tfrac{1}{2}\sigma_3 \wedge \frac{1}{\|M_{\mathrm{nuc}}(0, 1)\|_F^2}\Bigl(\bigl\|\tfrac{1}{2}\sigma_0\bigr\|_F^2, \|\sigma_1\|_F^2, \bigl\|-\tfrac{1}{2}\sigma_3\bigr\|_F^2\Bigr) = \Bigl(\frac{1}{6}, \frac{2}{3}, \frac{1}{6}\Bigr) \Bigr) \wedge \Bigl( \Delta M_\beta = A_\beta + B_\beta \wedge A_\beta := \tfrac{1}{2}(\sigma_0 + \sigma_3) \wedge B_\beta := -\sigma_1 \implies \frac{\|A_\beta\|_F^2}{\|\Delta M_\beta\|_F^2} = \frac{1}{3} \wedge \frac{\|B_\beta\|_F^2}{\|\Delta M_\beta\|_F^2} = \frac{2}{3} \wedge \mathfrak{T}(\Delta M_\beta) = 1 \Bigr) \wedge \Bigl( \forall M \in \mathfrak{H}(\mathbb{C}^2), \forall \lambda \in \mathbb{R} : \mathfrak{T}(M + \lambda\sigma_0) - \mathfrak{T}(M) = 2\lambda \wedge \bigl\|(M + \lambda\sigma_0)_0\bigr\|_F^2 = \|M_0\|_F^2 \Bigr) \wedge \Bigl( \ln\tfrac{4}{3} > 3 N w \mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 \implies \forall B > 0 : r_{\mathrm{dil}}'(B) < 0 \wedge \lim_{B \to \infty} r_{\mathrm{dil}}(B) = 1 \Bigr)
Proof:
\[\begin{aligned}
\tfrac{1}{2}\sigma_0 + \sigma_1 - \tfrac{1}{2}\sigma_3 = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix} = M_{\mathrm{nuc}}(0, 1) &\wedge \bigl\|\tfrac{1}{2}\sigma_0\bigr\|_F^2 = \tfrac{1}{2} \wedge \|\sigma_1\|_F^2 = 2 \wedge \bigl\|-\tfrac{1}{2}\sigma_3\bigr\|_F^2 = \tfrac{1}{2} \wedge \|M_{\mathrm{nuc}}(0, 1)\|_F^2 = \tfrac{1}{2} + 2 + \tfrac{1}{2} = 3 \implies \frac{1}{3}\Bigl(\tfrac{1}{2}, 2, \tfrac{1}{2}\Bigr) = \Bigl(\frac{1}{6}, \frac{2}{3}, \frac{1}{6}\Bigr) && [\text{D.IT.6.1}, \text{M.BT.3.1}] \\
\Delta M_\beta = \begin{pmatrix} 1 & -1 \\ -1 & 0 \end{pmatrix} = \tfrac{1}{2}(\sigma_0 + \sigma_3) - \sigma_1 &\implies \|A_\beta\|_F^2 = 1 \wedge \|B_\beta\|_F^2 = 2 \implies \Bigl(\frac{1}{3}, \frac{2}{3}\Bigr) \wedge \mathfrak{T}(\Delta M_\beta) = 1 && [\text{D.IT.6.1}, \text{M.BT.3.1}] \\
\mathfrak{T}(\sigma_0) = 2 \wedge (M + \lambda\sigma_0)_0 = M_0 &\wedge r_{\mathrm{dil}}'(B) = \frac{\ln 15 + 3 N w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2 - \ln 20}{(B + \ln 15 + 3 N w\mathsf{g}\varepsilon_{\mathrm{EM}}\ln 2)^2} < 0 && [\text{D.IT.6.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.IT.6.3 [M_{\mathrm{nuc}},\varphi_{\mathrm{g}}]
Stmt: \Bigl( M_{\mathrm{nuc}}(1,0) = \sigma_0 \wedge \operatorname{disc} M_{\mathrm{nuc}}(1,0) = 0 \wedge \operatorname{spec} M_{\mathrm{nuc}}(1,0) = \{1, 1\} \Bigr) \wedge \Bigl( M_{\mathrm{nuc}}(0,1) = \tfrac{1}{2}\sigma_0 + \sigma_1 - \tfrac{1}{2}\sigma_3 \wedge \operatorname{disc} M_{\mathrm{nuc}}(0,1) = 5 \wedge \operatorname{spec} M_{\mathrm{nuc}}(0,1) = \{\varphi_{\mathrm{g}}, -1/\varphi_{\mathrm{g}}\} \Bigr) \wedge \Bigl( \forall N \in \tau : \operatorname{spec} M_{\mathrm{nuc}}(N,1) = \Bigl\{ \tfrac{1}{2}\bigl((N+1) \pm \sqrt{(N-1)^2 + 4}\bigr) \Bigr\} \wedge \bigl((N-1)^2 + 4\bigr)_{N=0}^{4} = (5, 4, 5, 8, 13) \Bigr) \wedge \Bigl( \varphi_{\mathrm{g}} := \tfrac{1}{2}(1 + \sqrt{5}) \wedge \sqrt{5} = \sqrt{\operatorname{disc} M_{\mathrm{nuc}}(0,1)} \wedge 2\cos(\pi/5) = \varphi_{\mathrm{g}} \wedge 2\cos(\pi/10) = \sqrt{2 + \varphi_{\mathrm{g}}} \wedge 1 + \varphi_{\mathrm{g}}^2 = 2 + \varphi_{\mathrm{g}} \wedge 16\cos^4(\pi/10) - 20\cos^2(\pi/10) + 5 = 0 \Bigr)
Proof:
\[\begin{aligned}
\operatorname{disc} M_{\mathrm{nuc}}(1,0) = 0 + 4\cdot 0 = 0 &\wedge \operatorname{disc} M_{\mathrm{nuc}}(0,1) = 1 + 4 = 5 && [\text{T.IT.6.1}, \text{D.IT.6.1}] \\
\lambda^2 - (N+1)\lambda + (N - |Z|^2) = 0 \wedge |Z| = 1 &\implies \lambda_\pm = \tfrac{1}{2}\bigl((N+1) \pm \sqrt{(N-1)^2 + 4}\bigr) && [\text{T.IT.6.1}, \text{M.QB.2.2}] \\
\operatorname{disc} = 5 \wedge \varphi_{\mathrm{g}} + (-1/\varphi_{\mathrm{g}}) = 1 \wedge \varphi_{\mathrm{g}}(-1/\varphi_{\mathrm{g}}) = -1 &\implies \lambda^2 - \lambda - 1 = (x - \varphi_{\mathrm{g}})(x + 1/\varphi_{\mathrm{g}}) && [\text{T.IT.6.1}, \text{M.QB.2.2}] \\
2\cos(\pi/5) = \varphi_{\mathrm{g}} \wedge 2\cos(\pi/10) = \sqrt{2 + \varphi_{\mathrm{g}}} \wedge 1 + \varphi_{\mathrm{g}}^2 = 2 + \varphi_{\mathrm{g}} &\implies \sqrt{5} = \sqrt{\operatorname{disc} M_{\mathrm{nuc}}(0,1)} && [\text{T.HD.8.2}, \text{T.HD.11.3}] \quad \blacksquare
\end{aligned}

T.IT.6.4 [\Delta M_\beta,M_{\mathrm{nuc}},U_\beta,\varphi_{\mathrm{g}}]
Stmt: \Bigl( \mathfrak{T}(\Delta M_\beta) = 1 \wedge \det\Delta M_\beta = -1 \wedge \operatorname{charpoly}(\Delta M_\beta) = \operatorname{charpoly}(M_{\mathrm{nuc}}(0,1)) = \lambda^2 - \lambda - 1 \Bigr) \wedge \Bigl( U_\beta := \frac{1}{\sqrt{5}}\begin{pmatrix} 2 & 1 \\ 1 & -2 \end{pmatrix} \wedge U_\beta^{\mathrm{T}} = U_\beta \wedge U_\beta^2 = I_2 \wedge \det U_\beta = -1 \wedge \mathfrak{T}(U_\beta) = 0 \Bigr) \wedge \Bigl( U_\beta M_{\mathrm{nuc}}(0,1) U_\beta = \Delta M_\beta \Bigr) \wedge \Bigl( \operatorname{spec}\Delta M_\beta = \{\varphi_{\mathrm{g}}, -1/\varphi_{\mathrm{g}}\} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}(\Delta M_\beta) = 1 \wedge \det\Delta M_\beta = 0 - 1 = -1 &\implies \operatorname{charpoly}(\Delta M_\beta) = \lambda^2 - \lambda - 1 = \operatorname{charpoly}(M_{\mathrm{nuc}}(0,1)) && [\text{D.IT.6.1}, \text{T.IT.6.3}] \\
U_\beta^{\mathrm{T}} U_\beta = \tfrac{1}{5}\begin{pmatrix} 5 & 0 \\ 0 & 5 \end{pmatrix} = I_2 \wedge U_\beta^2 = I_2 &\wedge \det U_\beta = \tfrac{1}{5}(-4 - 1) = -1 \wedge \mathfrak{T}(U_\beta) = 0 && [\text{M.BT.3.1}] \\
U_\beta M_{\mathrm{nuc}}(0,1) U_\beta = \tfrac{1}{5}\begin{pmatrix} 2 & 1 \\ 1 & -2 \end{pmatrix}\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 2 & 1 \\ 1 & -2 \end{pmatrix} = \begin{pmatrix} 1 & -1 \\ -1 & 0 \end{pmatrix} &= \Delta M_\beta && [\text{T.IT.6.2}, \text{M.BT.3.1}] \\
\operatorname{charpoly}(\Delta M_\beta) = \operatorname{charpoly}(M_{\mathrm{nuc}}(0,1)) \implies \operatorname{spec}\Delta M_\beta = \operatorname{spec} M_{\mathrm{nuc}}(0,1) = \{\varphi_{\mathrm{g}}, -1/\varphi_{\mathrm{g}}\} && [\text{T.IT.6.3}] \quad \blacksquare
\end{aligned}

D.IT.7.1 [a_v,a_a,a_c,a_s,\varrho_{\mathrm{nuc}}]
Type: a_v, a_a, a_c, a_s, \varrho_{\mathrm{nuc}} \in \mathbb{R}_{>0} \wedge \varepsilon_{\mathrm{EM}} > 0 \wedge \mathfrak{h} > 0
Sema:
a_v := \frac{\ln 2}{6\,\mathfrak{h}} \wedge a_a := \frac{1}{6\,\mathfrak{h}} \wedge a_c := \frac{3\,\varepsilon_{\mathrm{EM}}}{5\,\varrho_{\mathrm{nuc}}} \wedge a_s := a_v\Bigl(1 + \frac{1}{26}\Bigr) \wedge \varrho_{\mathrm{nuc}} := \frac{26}{45}\,\frac{\mathfrak{h}}{\ln 2} \wedge \bigl( [a_v] = [a_a] = [a_c] = [a_s] = +\tfrac{1}{2} \wedge [\varrho_{\mathrm{nuc}}] = -\tfrac{1}{2} \bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.1}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.HD.5.1}, \text{D.HD.11.1}

D.IT.7.2 [\mathcal{E}_{\mathrm{nuc}},\mathcal{E}_0,\varphi_{\mathrm{nuc}},b_0,b_N,b_Z,b_p,d_N,d_Z,p_{\mathrm{EM}},m_{\mathrm{pole}}]
Type: \mathcal{E}_{\mathrm{nuc}}, \mathcal{E}_0, \varphi_{\mathrm{nuc}} : \tau_+ \times \tau_+ \to \mathbb{R} \wedge b_0, b_N, b_Z, b_p \in \mathbb{R} \wedge d_N, d_Z, p_{\mathrm{EM}} : \tau_+ \times \tau_+ \to \mathbb{R}_{>0} \wedge m_{\mathrm{pole}} \in \mathbb{R}_{>0}
Sema:
\mathcal{E}_0(N,Z) := a_v (N+Z) \,-\, a_a\, \frac{(N-Z)^2}{N+Z} \,-\, a_c\, \frac{Z(Z-1)}{(N+Z)^{1/3}} \,-\, a_s\, (N+Z)^{2/3} \wedge \mathcal{E}_{\mathrm{nuc}}(N,Z) := b_0\, \mathcal{E}_0(N,Z) \,-\, b_N \ln d_N(N,Z) \,-\, b_Z \ln d_Z(N,Z) \,+\, b_p\, p_{\mathrm{EM}}(N,Z) \wedge \varphi_{\mathrm{nuc}}(N,Z) := \frac{\mathcal{E}_{\mathrm{nuc}}(N,Z)}{m_{\mathrm{pole}}} \wedge m_{\mathrm{pole}} := \frac{\ln 1280}{\mathfrak{h}} \wedge \bigl( [\mathcal{E}_{\mathrm{nuc}}] = [\mathcal{E}_0] = +\tfrac{1}{2} \wedge [\varphi_{\mathrm{nuc}}] = 0 \bigr)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.1}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.HD.4.1}, \text{D.AT.6.1}, \text{D.IT.7.1}

D.IT.7.3 [W_{3m},\Delta S_{\mathrm{mix}}]
Type: W_{3m} : \tau_+ \times \tau_+ \to \mathbb{R}_{>0} \wedge \Delta S_{\mathrm{mix}} : \tau_+ \times \tau_+ \to \mathbb{R}
Sema:
W_{3m}(m,Q) := \binom{m}{Q}\, 15^Q\, 20^{m-Q} \wedge \Delta S_{\mathrm{mix}}(N,Z) := \ln W_{3m}(N{+}Z, Z) \,-\, N\ln 20 \,-\, Z\ln 15
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.1.7}, \text{D.QB.2.2}, \text{D.BO.0.1}

D.IT.7.4 [\varrho_{(A,Z)}]
Type: \varrho_{(A,Z)} \in \mathbb{R}
Sema:
\varrho_{(A,Z)} := \varrho_G\,E_{\mathrm{int}} + A^{-1/3}
Basis: \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.HD.4.1}

T.IT.7.1 [a_v,a_a,a_c,a_s,\varrho_{\mathrm{nuc}}]
Stmt: \Bigl( \frac{a_a}{a_v} = \frac{1}{\ln 2} \Bigr) \wedge \Bigl( \frac{a_s}{a_v} = \frac{27}{26} = \frac{\dim_{\mathbb{R}}\mathcal{K}_A + \dim_{\mathbb{R}}\mathcal{K}^{(\mathrm{EM})}}{\dim_{\mathbb{R}}\mathcal{K}_A} \Bigr) \wedge \Bigl( \frac{a_c}{a_s} = 6\,\varepsilon_{\mathrm{EM}} \Bigr) \wedge \Bigl( \frac{6\,a_v}{\ln 2} = 6\,a_a = \frac{1}{\mathfrak{h}} \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \implies \frac{a_c}{a_s} = E_{\mathrm{int}}\, \varepsilon_{\mathrm{EM}} \Bigr)
Proof:
\[\begin{aligned}
\frac{a_a}{a_v} = \frac{1/(6\mathfrak{h})}{\ln 2/(6\mathfrak{h})} = \frac{1}{\ln 2} && [\text{D.IT.7.1}, \text{M.FR.1.1}] \\
\frac{a_s}{a_v} = 1 + \frac{1}{26} = \frac{27}{26} \wedge \dim_{\mathbb{R}}\mathcal{K}_A = 26 \wedge \dim_{\mathbb{R}}\mathcal{K}^{(\mathrm{EM})} = \varrho_{\mathrm{EM}} = 1 &\implies \frac{a_s}{a_v} = \frac{\dim_{\mathbb{R}}\mathcal{K}_A + \dim_{\mathbb{R}}\mathcal{K}^{(\mathrm{EM})}}{\dim_{\mathbb{R}}\mathcal{K}_A} && [\text{D.IT.7.1}, \text{T.BO.8.1}, \text{M.QB.2.2}] \\
\frac{a_c}{a_s} = \frac{3\,\varepsilon_{\mathrm{EM}}}{5\,\varrho_{\mathrm{nuc}}}\, \frac{6\,\mathfrak{h}}{\ln 2}\, \frac{26}{27} \wedge \varrho_{\mathrm{nuc}} = \frac{26\,\mathfrak{h}}{45\ln 2} &\implies \frac{a_c}{a_s} = \frac{3\cdot 6\cdot 26\cdot 45\ln 2}{5\cdot 27\cdot 26\,\mathfrak{h}\,\ln 2}\, \varepsilon_{\mathrm{EM}} = \frac{3\cdot 6\cdot 45}{5\cdot 27}\,\varepsilon_{\mathrm{EM}} = 6\,\varepsilon_{\mathrm{EM}} && [\text{D.IT.7.1}, \text{M.FR.1.1}] \\
\frac{6\,a_v}{\ln 2} = \frac{6\ln 2}{6\mathfrak{h}\,\ln 2} = \frac{1}{\mathfrak{h}} = \frac{6}{6\mathfrak{h}} = 6\,a_a && [\text{D.IT.7.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.7.2 [a_v,a_a,a_c,a_s,\mathcal{E}_0,\varrho_{\mathrm{nuc}}]
Stmt: \Bigl( 6\,\mathfrak{h}\, a_v = \ln 2 \Bigr) \wedge \Bigl( 6\,\mathfrak{h}\, a_a = 1 \Bigr) \wedge \Bigl( 6\,\mathfrak{h}\, \mathcal{E}_0(N,Z) = \ln 2\,(N+Z) \,-\, \frac{(N-Z)^2}{N+Z} \,-\, 6\,\mathfrak{h}\, a_c\, \frac{Z(Z-1)}{(N+Z)^{1/3}} \,-\, 6\,\mathfrak{h}\, a_s\, (N+Z)^{2/3} \Bigr) \wedge \Bigl( \Phi_{\mathrm{N}} = \frac{3(N+Z)\,\mathfrak{h}}{2\,\varrho_{\mathrm{nuc}}\,(N+Z)^{1/3}} \implies \Phi_{\mathrm{N}} = \frac{3\,\mathfrak{h}}{2\,\varrho_{\mathrm{nuc}}}\, (N+Z)^{2/3} \Bigr)
Proof:
\[\begin{aligned}
6\,\mathfrak{h}\, a_v = \frac{6\mathfrak{h}\,\ln 2}{6\mathfrak{h}} = \ln 2 \;\wedge\; 6\,\mathfrak{h}\, a_a = \frac{6\mathfrak{h}}{6\mathfrak{h}} = 1 && [\text{D.IT.7.1}, \text{M.FR.1.1}] \\
6\,\mathfrak{h}\, \mathcal{E}_0(N,Z) = 6\mathfrak{h} a_v (N+Z) \,-\, 6\mathfrak{h} a_a \frac{(N-Z)^2}{N+Z} \,-\, 6\mathfrak{h} a_c \frac{Z(Z-1)}{(N+Z)^{1/3}} \,-\, 6\mathfrak{h} a_s (N+Z)^{2/3} && [\text{D.IT.7.2}, \text{M.FR.1.1}] \\
\frac{3(N+Z)\,\mathfrak{h}}{2\,\varrho_{\mathrm{nuc}}\,(N+Z)^{1/3}} = \frac{3\mathfrak{h}}{2\varrho_{\mathrm{nuc}}}\, (N+Z)^{1 - 1/3} = \frac{3\,\mathfrak{h}}{2\,\varrho_{\mathrm{nuc}}}\, (N+Z)^{2/3} && [\text{D.IT.7.1}, \text{M.FR.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.7.3 [m_{\mathrm{pole}},\varphi_{\mathrm{nuc}},\mathcal{E}_{\mathrm{nuc}}]
Stmt: \Bigl( m_{\mathrm{pole}}\,\mathfrak{h} = \ln 1280 \Bigr) \wedge \Bigl( \ln 1280 = 6\ln 2 + \ln 20 \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \implies m_{\mathrm{pole}} = \mu_{\mathrm{rest}}^{\mathrm{ref}}(0) \Bigr) \wedge \Bigl( E_{\mathrm{int}} = 6 \wedge \varphi_{\max} = 2.093256 \implies \varphi_{\max} < \frac{4\pi}{E_{\mathrm{int}}} = \frac{2\pi}{3} = 2.0943951 \Bigr)
Proof:
\[\begin{aligned}
m_{\mathrm{pole}}\,\mathfrak{h} = \frac{\ln 1280}{\mathfrak{h}}\,\mathfrak{h} = \ln 1280 \;\wedge\; \ln 1280 = \ln(2^6 \cdot 20) = 6\ln 2 + \ln 20 && [\text{D.IT.7.2}, \text{M.QB.2.2}] \\
E_{\mathrm{int}} = 6 \implies \mu_{\mathrm{rest}}^{\mathrm{ref}}(0)\,\mathfrak{h} = \ln 1280 = m_{\mathrm{pole}}\,\mathfrak{h} \implies m_{\mathrm{pole}} = \mu_{\mathrm{rest}}^{\mathrm{ref}}(0) && [\text{T.HD.6.3}, \text{D.IT.7.2}, \text{M.FR.1.1}] \\
E_{\mathrm{int}} = 6 \implies \frac{4\pi}{E_{\mathrm{int}}} = \frac{4\pi}{6} = \frac{2\pi}{3} = 2.0943951 \;\wedge\; \varphi_{\max} = 2.093256 < 2.0943951 && [\text{T.HD.6.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}\]

T.IT.7.4 [W_{3m},\Delta S_{\mathrm{mix}}]
Stmt: \Bigl( \Delta S_{\mathrm{mix}}(N,Z) = \ln\binom{N+Z}{Z} \Bigr) \wedge \Bigl( W_3(0) = \binom{6}{3} = 20 \wedge W_3(1) = \binom{6}{4} = 15 \Bigr)
Proof:
\[\begin{aligned}
\ln W_{3m}(N{+}Z, Z) = \ln\binom{N+Z}{Z} + N\ln 20 + Z\ln 15 &\implies \Delta S_{\mathrm{mix}}(N,Z) = \ln\binom{N+Z}{Z} && [\text{D.IT.7.3}, \text{M.QB.2.2}] \\
\binom{6}{3} = 20 \wedge \binom{6}{4} = 15 \wedge W_3(0) = 20 \wedge W_3(1) = 15 && [\text{T.AT.9.1}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}\]

T.IT.7.5 [a_c,a_s,\varepsilon_{\mathrm{EM}}]
Stmt: \Bigl( \frac{a_c}{a_s} = \sum_{k=1}^{6} \varepsilon_{\mathrm{EM}} = 6\,\varepsilon_{\mathrm{EM}} \Bigr) \wedge \Bigl( \frac{1}{\varepsilon_{\mathrm{EM}}} = 137.036 \Bigr)
Proof:
\[\begin{aligned}
\frac{a_c}{a_s} = 6\,\varepsilon_{\mathrm{EM}} &\implies \frac{a_c}{a_s} = \sum_{k=1}^{6} \varepsilon_{\mathrm{EM}} && [\text{T.IT.7.1}] \\
\varepsilon_{\mathrm{EM}} = \frac{e^2}{4\pi} &\implies \frac{1}{\varepsilon_{\mathrm{EM}}} = \frac{4\pi}{e^2} = 137.036 && [\text{T.HD.9.10}] \quad \blacksquare
\end{aligned}

T.IT.7.6 [\varrho_{(A,Z)},\varrho_G,E_{\mathrm{int}}]
Stmt: \Bigl( \varrho_{(A,Z)} - \varrho_G\,E_{\mathrm{int}} = A^{-1/3} \Bigr) \wedge \Bigl( \varrho_G\,E_{\mathrm{int}} = 5 \cdot 6 = 30 \Bigr)
Proof:
\[\begin{aligned}
\varrho_{(A,Z)} := \varrho_G\,E_{\mathrm{int}} + A^{-1/3} &\implies \varrho_{(A,Z)} - \varrho_G\,E_{\mathrm{int}} = A^{-1/3} && [\text{D.IT.7.4}] \\
\varrho_G = 5 \wedge E_{\mathrm{int}} = 6 &\implies \varrho_G\,E_{\mathrm{int}} = 5 \cdot 6 = 30 && [\text{T.BO.8.1}, \text{T.HD.14.6}] \quad \blacksquare
\end{aligned}

D.IT.8.1 [\vartheta_{\mathrm{edge}}]
Type: \vartheta_{\mathrm{edge}} \in \mathbb{R}_{>0}
Sema:
\vartheta_{\mathrm{edge}} := \frac{\pi}{E_{\mathrm{int}}} \wedge \frac{\vartheta_{\mathrm{edge}}}{2\pi} = \frac{1}{2E_{\mathrm{int}}} \wedge \Bigl( E_{\mathrm{int}} = 6 \implies \vartheta_{\mathrm{edge}} = \frac{\pi}{6} \wedge \frac{\vartheta_{\mathrm{edge}}}{2\pi} = \frac{1}{12} \Bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.BO.0.1}, \text{D.HD.4.1}

D.IT.8.2 [\mathrm{q}_{\mathrm{r}}]
Type: \mathrm{q}_{\mathrm{r}} : \tau_+ \times \bigl(0, \tfrac{\pi}{2}\bigr) \to \mathbb{R}_{>0}
Sema:
\mathrm{q}_{\mathrm{r}}(d, \theta) := \frac{1}{d\cos^2\theta} \wedge \mathrm{q}_{\mathrm{r}}(3, 0) = \frac{1}{3} \wedge \mathrm{q}_{\mathrm{r}}\Bigl(3, \frac{\pi}{4}\Bigr) = \frac{2}{3}
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BO.0.1}, \text{D.FR.0.6}

D.IT.8.3 [\mathfrak{N}_{\ell},\mathfrak{N}_{\nu},\mathfrak{N}_{\mathsf{d}},\mathfrak{N}_{\mathsf{u}},\mathfrak{w}_{\ell},\mathfrak{w}_{\nu},\mathfrak{w}_{\mathsf{d}},\mathfrak{w}_{\mathsf{u}},\mathfrak{N}_{\mathrm{col}},\mathfrak{N}_{\mathrm{lh}},\mathfrak{N}_{\mathrm{cp}},\mathfrak{N}_{\mathrm{cp}}^{(\nu)},\mathfrak{N}_{\mathrm{cells}},\theta_{\ell},\mathsf{d},\mathsf{u}]
Type: \mathfrak{N}_{\ell}, \mathfrak{N}_{\nu}, \mathfrak{N}_{\mathsf{d}}, \mathfrak{N}_{\mathsf{u}}, \mathfrak{N}_{\mathrm{col}}, \mathfrak{N}_{\mathrm{lh}}, \mathfrak{N}_{\mathrm{cp}}, \mathfrak{N}_{\mathrm{cp}}^{(\nu)}, \mathfrak{N}_{\mathrm{cells}} \in \tau_+ \wedge \mathfrak{w}_{\ell}, \mathfrak{w}_{\nu}, \mathfrak{w}_{\mathsf{d}}, \mathfrak{w}_{\mathsf{u}} \in \mathbb{R}_{\ge 0} \wedge \theta_{\ell} \in \bigl(0, \tfrac{\pi}{2}\bigr) \wedge \mathrm{q}_{\mathrm{r}} : \{\ell, \nu, \mathsf{d}, \mathsf{u}\} \to \mathbb{R}
Sema:
|\Phi_0| = 2 \wedge |\Phi_0|^2 = 4 \wedge \mathfrak{N}_{\mathrm{cells}} := \dim_{\mathbb{R}}\mathcal{K}^{(J^+)} \cdot |\Phi_0|^2 = 3 \cdot 4 = 12 \wedge \mathfrak{N}_{\mathrm{col}} := 3 \wedge \mathfrak{N}_{\mathrm{lh}} := 2 \wedge \mathfrak{N}_{\mathrm{cp}} := 2 \wedge \mathfrak{N}_{\mathrm{cp}}^{(\nu)} := 1 \wedge \mathfrak{N}_{\mathrm{col}} \cdot \mathfrak{N}_{\mathrm{lh}} \cdot \mathfrak{N}_{\mathrm{cp}} = 12 \wedge \mathfrak{N}_{\ell} := \dim_{\mathbb{R}}\mathcal{K}^{(\mathrm{S})} = 8 \wedge \mathfrak{N}_{\nu} := \varrho_W + \varrho_{J^-} + \varrho_{D^-} = 3 + 3 + 1 = 7 \wedge \mathfrak{w}_{\ell} := 0 \wedge \mathfrak{w}_{\nu} := 0 \wedge \mathfrak{w}_{\mathsf{d}} > 0 \wedge \mathfrak{w}_{\mathsf{u}} > 0 \wedge \forall f \in \{\ell, \nu, \mathsf{d}, \mathsf{u}\} : \mathrm{q}_{\mathrm{r}}(f) := \frac{\mathfrak{N}_f}{\mathfrak{N}_{\mathrm{cells}}} + \mathfrak{w}_f \wedge \mathrm{q}_{\mathrm{r}}(3, \theta_{\ell}) = \mathrm{q}_{\mathrm{r}}(\ell)
Basis: \text{A.2}, \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.0.5}, \text{D.QB.1.6}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.IT.4.1}, \text{D.IT.8.2}

D.IT.8.4 [\mathfrak{K}_{\mathrm{sym}},\mathfrak{K}_{\mathrm{anti}},\varepsilon_q^{(\mathrm{vac})}]
Type: \mathfrak{K}_{\mathrm{sym}} \oplus \mathfrak{K}_{\mathrm{anti}} = \mathcal{K}_{\mathrm{core}} \wedge \varepsilon_q^{(\mathrm{vac})} \in \mathbb{R}_{\ge 0}
Sema:
\dim\mathfrak{K}_{\mathrm{sym}} = 10 \wedge \dim\mathfrak{K}_{\mathrm{anti}} = 6 \wedge \varepsilon_q^{(\mathrm{vac})} := \frac{\dim\mathfrak{K}_{\mathrm{sym}} - \dim\mathfrak{K}_{\mathrm{anti}}}{\dim\mathcal{K}_{\mathrm{core}}} = \frac{10 - 6}{16} = \frac{1}{4}
Basis: \text{D.BT.0.3}, \text{D.BT.2.3}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.6.1}, \text{D.HD.11.1}, \text{D.IT.4.1}

T.IT.8.1 [\mathrm{q}_{\mathrm{r}},\vartheta_{\mathrm{edge}}]
Stmt: \Bigl( \frac{\pi}{4} = \frac{\pi}{12} \cdot 3 \wedge \dim\mathcal{K}^{(J^+)} = 3 \implies \frac{\pi}{12} = \frac{\pi/4}{\dim\mathcal{K}^{(J^+)}} \Bigr) \wedge \Bigl( \tan\frac{\pi}{12} = 2 - \sqrt{3} \Bigr) \wedge \Bigl( \mathrm{q}_{\mathrm{r}}(3, \tfrac{\pi}{4}) = \frac{2}{3} \Bigr) \wedge \Bigl( t := 2 - \sqrt{3} \implies \frac{1 + t^2}{(1 + t)^2} = \frac{2}{3} \Bigr) \wedge \Bigl( \vartheta_{\mathrm{edge}} = \frac{\pi}{6} \implies \frac{\vartheta_{\mathrm{edge}}}{2\pi} = \frac{1}{12} = \frac{1}{\mathfrak{N}_{\mathrm{cells}}} \Bigr)
Proof:
\[\begin{aligned}
\mathrm{q}_{\mathrm{r}}(d, \theta) := \frac{1}{d\cos^2\theta} &\implies \mathrm{q}_{\mathrm{r}}(3, 0) = \frac{1}{3} \wedge \mathrm{q}_{\mathrm{r}}\Bigl(3, \frac{\pi}{4}\Bigr) = \frac{2}{3} && [\text{D.IT.8.2}] \\
\tan\frac{\pi}{12} = \tan\Bigl(\frac{\pi}{4} - \frac{\pi}{6}\Bigr) = \frac{1 - 1/\sqrt{3}}{1 + 1/\sqrt{3}} &\implies \tan\frac{\pi}{12} = \frac{\sqrt{3} - 1}{\sqrt{3} + 1} = 2 - \sqrt{3} && [\text{D.IT.8.2}] \\
t := 2 - \sqrt{3} \implies t^2 = 4t - 1 &\implies \frac{1 + t^2}{(1 + t)^2} = \frac{4t}{6t} = \frac{2}{3} && [\text{D.IT.8.2}, \text{M.QB.2.2}] \\
\dim\mathcal{K}^{(J^+)} = 3 \wedge \frac{\pi}{4} = \frac{\pi}{12} \cdot 3 &\implies \frac{\pi}{12} = \frac{\pi/4}{\dim\mathcal{K}^{(J^+)}} && [\text{D.BO.6.2}, \text{D.IT.8.2}] \\
\mathfrak{N}_{\mathrm{cells}} = 12 \wedge E_{\mathrm{int}} = 6 &\implies \frac{\vartheta_{\mathrm{edge}}}{2\pi} = \frac{1}{12} = \frac{1}{\mathfrak{N}_{\mathrm{cells}}} && [\text{D.IT.8.1}, \text{D.IT.8.3}] \quad \blacksquare
\end{aligned}

T.IT.8.2 [\mathrm{q}_{\mathrm{r}},\mathfrak{N}_{\ell},\mathfrak{w}_{\ell}]
Stmt: \Bigl( \mathfrak{N}_{\ell} = \dim\mathcal{K}^{(\mathrm{S})} = 8 \wedge \mathfrak{w}_{\ell} = 0 \implies \mathrm{q}_{\mathrm{r}}(\ell) = \frac{\mathfrak{N}_{\ell}}{\mathfrak{N}_{\mathrm{cells}}} + \mathfrak{w}_{\ell} = \frac{8}{12} = \frac{2}{3} \Bigr) \wedge \Bigl( \mathrm{q}_{\mathrm{r}}(\ell) = \frac{1}{3\cos^2\theta_{\ell}} \implies \cos^2\theta_{\ell} = \tfrac{1}{2} \wedge \theta_{\ell} = \frac{\pi}{4} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{N}_{\ell} := \dim\mathcal{K}^{(\mathrm{S})} = 8 \wedge \mathfrak{w}_{\ell} := 0 \wedge \mathrm{q}_{\mathrm{r}}(\ell) := \frac{\mathfrak{N}_{\ell}}{\mathfrak{N}_{\mathrm{cells}}} + \mathfrak{w}_{\ell} &\implies \mathrm{q}_{\mathrm{r}}(\ell) = \frac{8}{12} = \frac{2}{3} && [\text{D.IT.8.3}, \text{T.BO.6.1}] \\
\mathrm{q}_{\mathrm{r}}(\ell) = \frac{2}{3} \wedge \mathrm{q}_{\mathrm{r}}(\ell) = \frac{1}{3\cos^2\theta_{\ell}} &\implies \frac{1}{3\cos^2\theta_{\ell}} = \frac{2}{3} \implies \cos^2\theta_{\ell} = \tfrac{1}{2} \implies \theta_{\ell} = \frac{\pi}{4} \ \Bigl(\theta_{\ell} \in \bigl(0, \tfrac{\pi}{2}\bigr)\Bigr) && [\text{D.IT.8.2}, \text{D.IT.8.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}

T.IT.8.3 [\mathrm{q}_{\mathrm{r}},\mathfrak{N}_{\nu},\mathfrak{N}_{\mathrm{cp}}]
Stmt: \Bigl( \mathfrak{N}_{\mathrm{cp}}^{(\nu)} = 1 \wedge \mathfrak{N}_{\mathrm{cp}} = 2 \implies \mathfrak{N}_{\nu} = \mathfrak{N}_{\ell} - 1 = 7 \Bigr) \wedge \Bigl( \mathfrak{N}_{\nu} = \varrho_W + \varrho_{J^-} + \varrho_{D^-} = 7 \wedge \mathfrak{w}_{\nu} = 0 \implies \mathrm{q}_{\mathrm{r}}(\nu) = \frac{7}{12} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{N}_{\nu} := \varrho_W + \varrho_{J^-} + \varrho_{D^-} &= 3 + 3 + 1 = 7 && [\text{D.IT.8.3}, \text{T.BO.8.1}] \\
\mathfrak{N}_{\ell} = 8 \wedge \mathfrak{N}_{\nu} = 7 &\implies \mathfrak{N}_{\nu} = \mathfrak{N}_{\ell} - 1 && [\text{D.IT.8.3}] \\
\mathfrak{w}_{\nu} := 0 \wedge \mathrm{q}_{\mathrm{r}}(\nu) := \frac{\mathfrak{N}_{\nu}}{12} + \mathfrak{w}_{\nu} &\implies \mathrm{q}_{\mathrm{r}}(\nu) = \frac{7}{12} && [\text{D.IT.8.3}] \quad \blacksquare
\end{aligned}

T.IT.8.4 [\mathrm{q}_{\mathrm{r}},\mathfrak{w}_{\mathsf{d}},\mathfrak{w}_{\mathsf{u}}]
Stmt: \Bigl( \mathfrak{w}_{\mathsf{d}} > 0 \wedge \mathfrak{w}_{\mathsf{u}} > 0 \implies \mathrm{q}_{\mathrm{r}}(\mathsf{d}) \neq \frac{\mathfrak{N}_{\mathsf{d}}}{12} \wedge \mathrm{q}_{\mathrm{r}}(\mathsf{u}) \neq \frac{\mathfrak{N}_{\mathsf{u}}}{12} \Bigr) \wedge \Bigl( \mathrm{q}_{\mathrm{r}}(f) := \frac{\mathfrak{N}_f}{12} + \mathfrak{w}_f \implies \mathrm{q}_{\mathrm{r}}(f) - \frac{\mathfrak{N}_f}{12} = \mathfrak{w}_f \ge 0 \Bigr)
Proof:
\[\begin{aligned}
\mathrm{q}_{\mathrm{r}}(f) := \frac{\mathfrak{N}_f}{\mathfrak{N}_{\mathrm{cells}}} + \mathfrak{w}_f \wedge \mathfrak{N}_{\mathrm{cells}} = 12 &\implies \mathrm{q}_{\mathrm{r}}(f) - \frac{\mathfrak{N}_f}{12} = \mathfrak{w}_f && [\text{D.IT.8.3}] \\
\mathfrak{w}_{\mathsf{d}} > 0 \wedge \mathfrak{w}_{\mathsf{u}} > 0 &\implies \mathrm{q}_{\mathrm{r}}(\mathsf{d}) \neq \frac{\mathfrak{N}_{\mathsf{d}}}{12} \wedge \mathrm{q}_{\mathrm{r}}(\mathsf{u}) \neq \frac{\mathfrak{N}_{\mathsf{u}}}{12} && [\text{D.IT.8.3}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}

T.IT.8.5 [\vartheta_{\mathrm{edge}},\mathfrak{N}_{\mathrm{cells}}]
Stmt: \Bigl( E_{\mathrm{int}} = 6 \implies 12 = 2E_{\mathrm{int}} \Bigr) \wedge \Bigl( 12 = \mathfrak{N}_{\mathrm{col}} \cdot \mathfrak{N}_{\mathrm{lh}} \cdot \mathfrak{N}_{\mathrm{cp}} = 3 \cdot 2 \cdot 2 \Bigr) \wedge \Bigl( 12 = \dim\mathcal{K}^{(J^+)} \cdot |\Phi_0|^2 = \mathfrak{N}_{\mathrm{cells}} \Bigr) \wedge \Bigl( \frac{\vartheta_{\mathrm{edge}}}{2\pi} = \frac{1}{2E_{\mathrm{int}}} = \frac{1}{12} = \frac{1}{\mathfrak{N}_{\mathrm{cells}}} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{N}_{\mathrm{cells}} := \dim_{\mathbb{R}}\mathcal{K}^{(J^+)} \cdot |\Phi_0|^2 = 3 \cdot 4 = 12 &\implies 12 = \mathfrak{N}_{\mathrm{cells}} && [\text{D.IT.8.3}, \text{D.BO.6.2}, \text{A.2}] \\
\mathfrak{N}_{\mathrm{col}} \cdot \mathfrak{N}_{\mathrm{lh}} \cdot \mathfrak{N}_{\mathrm{cp}} = 3 \cdot 2 \cdot 2 = 12 &\implies 12 = \mathfrak{N}_{\mathrm{col}} \cdot \mathfrak{N}_{\mathrm{lh}} \cdot \mathfrak{N}_{\mathrm{cp}} && [\text{D.IT.8.3}] \\
\vartheta_{\mathrm{edge}} := \frac{\pi}{E_{\mathrm{int}}} \wedge E_{\mathrm{int}} = 6 &\implies \frac{\vartheta_{\mathrm{edge}}}{2\pi} = \frac{1}{12} = \frac{1}{\mathfrak{N}_{\mathrm{cells}}} && [\text{D.IT.8.1}, \text{D.IT.8.3}] \quad \blacksquare
\end{aligned}

T.IT.8.6 [\mathfrak{N}_{\mathrm{col}},\mathfrak{N}_{\mathrm{lh}}]
Stmt: \Bigl( 6 = \mathfrak{N}_{\mathrm{col}} \cdot \mathfrak{N}_{\mathrm{lh}} = 3 \cdot 2 \Bigr) \wedge \Bigl( \binom{6}{3} = 20 = \max_{0 \le k \le 6} \binom{6}{k} \Bigr) \wedge \Bigl( \frac{\binom{6}{3}}{\binom{6}{4}} = \frac{20}{15} = \frac{4}{3} \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{N}_{\mathrm{col}} \cdot \mathfrak{N}_{\mathrm{lh}} = 3 \cdot 2 = 6 &\implies 6 = \mathfrak{N}_{\mathrm{col}} \cdot \mathfrak{N}_{\mathrm{lh}} && [\text{D.IT.8.3}] \\
\binom{6}{k} = \binom{6}{6-k} \wedge \binom{6}{3} = 20 \wedge \binom{6}{2} = \binom{6}{4} = 15 &\implies \binom{6}{3} = \max_{0 \le k \le 6} \binom{6}{k} && [\text{T.IT.7.4}, \text{M.BO.1.1}] \\
\binom{6}{3} = 20 \wedge \binom{6}{4} = 15 &\implies \frac{\binom{6}{3}}{\binom{6}{4}} = \frac{20}{15} = \frac{4}{3} && [\text{T.IT.7.4}] \quad \blacksquare
\end{aligned}

T.IT.8.7 [\varepsilon_q^{(\mathrm{vac})},\varpi_A,\mathcal{N}_{k,E}]
Stmt: \Bigl( \varepsilon_q^{(\mathrm{vac})} = \frac{10 - 6}{16} = \frac{1}{4} \Bigr) \wedge \Bigl( \varpi_A = 1 - 4\varepsilon_q^{(\mathrm{vac})} = 0 \Bigr) \wedge \Bigl( \theta_A = \frac{\pi}{2} \Bigr) \wedge \Bigl( \mathcal{N}_{k,E}^2 = 0 \iff \varepsilon_q = \frac{1}{4} \Bigr) \wedge \Bigl( 0 \le \varepsilon_q < \frac{1}{4} \iff r > r_s \Bigr)
Proof:
\[\begin{aligned}
\varepsilon_q^{(\mathrm{vac})} := \frac{\dim\mathfrak{K}_{\mathrm{sym}} - \dim\mathfrak{K}_{\mathrm{anti}}}{\dim\mathcal{K}_{\mathrm{core}}} = \frac{10 - 6}{16} &\implies \varepsilon_q^{(\mathrm{vac})} = \frac{1}{4} && [\text{D.IT.8.4}] \\
\varpi_A := 1 - 4\varepsilon_q \wedge \varepsilon_q^{(\mathrm{vac})} = \frac{1}{4} &\implies \varpi_A = 0 \wedge \theta_A = \arccos 0 = \frac{\pi}{2} && [\text{D.FR.8.1}] \\
\mathcal{N}_{k,E}^2 = 0 \iff \varepsilon_q = \tfrac{1}{4} \wedge 0 \le \varepsilon_q < \tfrac{1}{4} \iff r > r_s &\implies \varepsilon_q^{(\mathrm{vac})} = \tfrac{1}{4} \implies \mathcal{N}_{k,E}^2 = 0 \wedge r = r_s && [\text{T.HD.14.4}] \quad \blacksquare
\end{aligned}

D.IT.9.1 [\mathsf{R},v_{\mathrm{EM}}]
Type: \mathsf{R} \subseteq \mathfrak{I}_{\mathbf{F}} \wedge v_{\mathrm{EM}} : \mathcal{A}(1) \to \mathrm{End}(\mathcal{K}_A)
Sema:
\forall A \in \{ G, H, D^+, J^+, \mathrm{EM}, \mathrm{S} \} : F_A := +\mathbb{I}_{\mathcal{K}^{(A)}} \wedge \forall A \in \{ W, J^-, D^- \} : F_A := -\mathbb{I}_{\mathcal{K}^{(A)}} \wedge \forall A \in \mathcal{A}(1) : v_{\mathrm{EM}}(A) := F_{\mathrm{EM}} - F_A \wedge \mathsf{R} := \{ A \in \mathfrak{I}_{\mathbf{F}} : v_{\mathrm{EM}}(A) \neq 0 \}
Basis: \text{D.BT.0.3}, \text{D.BT.0.4}, \text{D.BT.0.5}, \text{D.BT.3.2}, \text{D.QB.1.5}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.BO.6.2}, \text{D.IT.4.1}

D.IT.9.2 [c_{\mathrm{ang}},c_{\mathrm{lin}},c_{\mathrm{EM}},c_{\nu},c_{D^-}]
Type: c_{\mathrm{ang}}, c_{\mathrm{lin}}, c_{\mathrm{EM}}, c_{\nu}, c_{D^-} \in \mathbb{R}_{>0}
Sema:
c_{\mathrm{ang}} := 1 \wedge c_{\mathrm{lin}} := \frac{\varrho_G}{10} \wedge c_{\mathrm{EM}} := \frac{\varrho_W}{10} \wedge c_{\nu} := \frac{\varrho_H}{10} \wedge c_{D^-} := \frac{\varrho_{D^+}}{10} \wedge 10 := \varrho_G + \varrho_W + \varrho_H + \varrho_{D^+} \wedge \varrho_W + \varrho_H + \varrho_{D^+} + \varrho_G + \varrho_{J^+} + \varrho_{J^-} = 16 = C_{\mathfrak{q}} \wedge \frac{c_{\mathrm{ang}}}{c_{\mathrm{lin}}} = 2
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.3.5}, \text{D.BO.0.1}, \text{D.BO.3.1}

D.IT.9.3 [\mathsf{M}_\sigma,\mathfrak{f},\mathsf{B}_{\mathrm{NB}}]
Type: \mathsf{M}_\sigma \in \mathrm{End}(\mathbb{C}^4) \wedge \mathfrak{f} : \{\pm 1\}^{E(K_4)} \to \mathbb{Z}_{\ge 0} \wedge \mathsf{B}_{\mathrm{NB}} \in \mathrm{End}(\mathbb{C}^{2|E(K_4)|})
Sema:
\mathsf{M}_\sigma := \sum_{1 \le i < j \le 4} \sigma_{ij}\,\bigl( |i\rangle\langle j| + |j\rangle\langle i| \bigr) \wedge \mathfrak{f}(\sigma) := \bigl| \{ (i,j,k) \subset \{1,2,3,4\}^3 : \sigma_{ij}\sigma_{jk}\sigma_{ki} = -1 \} \bigr| \wedge \mathsf{B}_{\mathrm{NB}}\bigl[(u \to v), (w \to x)\bigr] := \begin{cases} 1 & v = w \wedge u \neq x \\ 0 & v \neq w \vee u = x \end{cases} \wedge \mathrm{cut}(\sigma) :\iff \exists\, \chi : V(K_4) \to \{ +1, -1 \} : \forall\, (i,j) \in E(K_4) : \sigma_{ij} = \chi_i\,\chi_j
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.4}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.FR.7.1}, \text{D.HD.4.1}, \text{D.AT.0.1}

D.IT.9.4 [\mathsf{Z}]
Type: \mathsf{Z} : \mathbb{Z}_{>0} \times \mathbb{Z}_{>0} \to \mathbb{C}
Sema:
\mathsf{Z}(A, N) := \tfrac{3}{2}\,A + \mathrm{i}\,\tfrac{5}{2}\,N
Basis: \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.BT.2.4}, \text{D.QB.1.7}

D.IT.9.5 [p_D]
Type: p_D : \mathbb{Z}_{>0} \to \mathbb{R}
Sema:
p_D(A) := \frac{A - 4}{4A}
Basis: \text{D.BT.1.1}, \text{D.BT.2.3}, \text{D.QB.1.7}, \text{D.BO.0.1}

D.IT.9.6 [\mathsf{b}_1]
Type: \mathsf{b}_1 : \mathbf{Set} \to \mathbb{Z}_{\ge 0}
Sema:
\mathsf{b}_1(\Gamma) := |E_\Gamma| - |V_\Gamma| + c(\Gamma) \wedge \Gamma_A := \bigsqcup_{a=1}^{A} K_4 \wedge |E(\Gamma_A)| = 6A \wedge |V(\Gamma_A)| = 4A \wedge c(\Gamma_A) = A \wedge \Gamma_A^{\mathrm{bond}} := \bigl( |V|, |E|, c \bigr) = (4A, 7A - 1, 1) \wedge \mathrm{br}(\Gamma, \Gamma') :\iff \bigl( |V_{\Gamma'}| = |V_\Gamma| \wedge |E_{\Gamma'}| = |E_\Gamma| + 1 \wedge c(\Gamma') = c(\Gamma) - 1 \bigr)
Basis: \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.1}, \text{D.QB.1.7}, \text{D.QB.2.1}, \text{D.BO.0.1}, \text{D.HD.4.1}, \text{D.AT.6.1}

D.IT.9.7 [x_C,Z^*,\varepsilon_q^{(\mathrm{edge})},f_u,D_m,D_r,D_j,S_\tau,w_{\mathrm{HO}},w_{\mathrm{SO}},d_{\mathrm{sh}},d_{\min}]
Type: x_C, Z^* : \tau_+ \to \mathbb{R}_{>0} \wedge \varepsilon_q^{(\mathrm{edge})} \in \mathbb{R}_{>0} \wedge f_u : \tau_+^2 \to \mathbb{R} \wedge D_m, D_r, D_j : \tau \to \tau_+ \wedge S_\tau : \tau_+^2 \to \mathbb{R} \wedge w_{\mathrm{HO}}, w_{\mathrm{SO}}, d_{\mathrm{sh}} : \tau \to \mathbb{R} \wedge d_{\min} \in \mathbb{R}_{>0}
Sema:
x_C(A) := \frac{a_c}{4 a_a}\, A^{2/3} \wedge Z^*(A) := \frac{A + x_C(A)}{2\bigl(1 + x_C(A)\bigr)} \wedge \varepsilon_q^{(\mathrm{edge})} := \frac{r_1(\delta_\ell)^2}{2\sum_{i=0}^{2} r_i(\delta_\ell)^2} \wedge f_u(N, Z) := \frac{N + 2Z}{3(N + Z)} \wedge D_m(m) := m^2 + m + 2 \wedge D_r(m) := m(m - 1) \wedge D_j(m) := 2m + 2 \wedge S_\tau(n_\tau; D_\tau) := \frac{n_\tau (D_\tau - n_\tau)}{D_\tau} \wedge w_{\mathrm{HO}}(x) := \mathbf{1}_{[x \le 24]}\, \ln\bigl(d_{\mathrm{sh}}(x) + d_{\min}\bigr) \wedge w_{\mathrm{SO}}(x) := \mathbf{1}_{[x > 24]}\, \ln\bigl(d_{\mathrm{sh}}(x) + d_{\min}\bigr)
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.1.2}, \text{D.BT.2.3}, \text{D.BT.3.2}, \text{D.QB.1.6}, \text{D.QB.1.7}, \text{D.BO.0.1}, \text{D.FR.0.6}, \text{D.HD.11.1}, \text{D.IT.5.1}, \text{D.IT.7.1}

D.IT.9.8 [\hat{h}_{\mathrm{ax}},\Delta E_{\mathrm{mac}},H_{\mathrm{Nil}},\varepsilon_{\mathrm{Nil}},\kappa_{\mathrm{SO}},\mu_{\mathrm{Nil}},N_{\mathrm{osc}},\varrho_s,\theta_s,P_2,\mathbf{l}_s,\mathbf{s},l_s,\hbar,\omega_0,\mathcal{H}_{\mathrm{osc}}]
Type: \hat{h}_{\mathrm{ax}} : \mathbb{R} \to \mathfrak{H}(\mathbb{C}^3) \wedge \Delta E_{\mathrm{mac}} : \tau_+ \times \tau_+ \times \mathbb{R} \to \mathbb{R} \wedge H_{\mathrm{Nil}} : \mathbb{R} \to \mathfrak{H}(\mathcal{H}_{\mathrm{osc}}) \wedge \mathcal{H}_{\mathrm{osc}} : \mathbf{Set} \wedge N_{\mathrm{osc}} \in \mathbb{N} \wedge \varepsilon_{\mathrm{Nil}}, \kappa_{\mathrm{SO}}, \mu_{\mathrm{Nil}}, \hbar, \omega_0 \in \mathbb{R}_{>0} \wedge \varrho_s, \theta_s \in \mathbb{R} \wedge P_2 : \mathbb{R} \to \mathbb{R} \wedge \mathbf{l}_s, \mathbf{s} \in \mathbb{R}^3 \wedge l_s \in \mathbb{R}_{\ge 0}
Sema:
\hat{h}_{\mathrm{ax}}(\beta_2) := \operatorname{diag}\bigl(-\tfrac{1}{2}\beta_2, -\tfrac{1}{2}\beta_2, \beta_2\bigr) \wedge \Delta E_{\mathrm{mac}}(A, Z; \beta_2) := \Bigl( \tfrac{2}{5}\, a_s\, A^{2/3} - \tfrac{1}{5}\, a_c\, \frac{Z^2}{A^{1/3}} \Bigr) \beta_2^2 + O(\beta_2^3) \wedge l_s := |\mathbf{l}_s| \wedge \frac{H_{\mathrm{Nil}}(\varepsilon_{\mathrm{Nil}})}{\hbar\, \omega_0} := \Bigl(1 - \tfrac{1}{3}\varepsilon_{\mathrm{Nil}}^2 - \tfrac{2}{27}\varepsilon_{\mathrm{Nil}}^3\Bigr)^{-1/3} \Bigl[ \Bigl(N_{\mathrm{osc}} + \tfrac{3}{2}\Bigr) - \tfrac{2}{3}\,\varepsilon_{\mathrm{Nil}}\, \varrho_s^2\, P_2(\cos\theta_s) - \kappa_{\mathrm{SO}}\Bigl( 2\,\mathbf{l}_s \cdot \mathbf{s} + \mu_{\mathrm{Nil}}\bigl( l_s^2 - \tfrac{1}{2} N_{\mathrm{osc}} (N_{\mathrm{osc}} + 3) \bigr) \Bigr) \Bigr]
Basis: \text{A.3}, \text{D.BT.0.3}, \text{D.BT.0.5}, \text{D.BT.2.3}, \text{D.BT.2.4}, \text{D.BT.3.5}, \text{D.QB.1.7}, \text{D.QB.1.8}, \text{D.BO.0.1}, \text{D.BO.3.1}, \text{D.FR.0.6}, \text{D.HD.4.1}, \text{D.HD.11.1}, \text{D.HD.16.1}, \text{D.IT.7.1}

T.IT.9.1 [\mathsf{R},v_{\mathrm{EM}}]
Stmt: \Bigl( \mathsf{R} = \{ W, J^-, D^- \} \wedge |\mathsf{R}| = \varrho_W + \varrho_{J^-} + \varrho_{D^-} = 3 + 3 + 1 = 7 \Bigr) \wedge \Bigl( \forall A \in \{ G, H, D^+, \mathrm{S} \} : v_{\mathrm{EM}}(A) = 0 \wedge \varrho_G + \varrho_H + \varrho_{D^+} + \varrho_{\mathrm{S}} = 5 + 1 + 1 + 8 = 15 \Bigr) \wedge \Bigl( v_{\mathrm{EM}}(\mathrm{EM}) = 0 \Bigr) \wedge \Bigl( 7 + 15 + 1 + \varrho_{J^+} = 26 = \dim_{\mathbb{R}} \mathcal{K}_A \Bigr)
Proof:
\[\begin{aligned}
F_{\mathrm{EM}} = +\mathbb{I}_{\mathcal{K}^{(\mathrm{EM})}} \wedge \forall A \in \{ W, J^-, D^- \} : F_A = -\mathbb{I}_{\mathcal{K}^{(A)}} &\implies \forall A \in \{ W, J^-, D^- \} : v_{\mathrm{EM}}(A) = +2\mathbb{I}_{\mathcal{K}^{(A)}} \neq 0 \wedge \forall A \in \{ G, H, D^+, J^+, \mathrm{EM}, \mathrm{S} \} : v_{\mathrm{EM}}(A) = 0 && [\text{D.IT.9.1}] \\
v_{\mathrm{EM}}(A) := F_{\mathrm{EM}} - F_A \wedge \mathsf{R} := \{ A : v_{\mathrm{EM}}(A) \neq 0 \} &\implies \mathsf{R} = \{ W, J^-, D^- \} \wedge v_{\mathrm{EM}}(\mathrm{EM}) = 0 && [\text{D.IT.9.1}] \\
\varrho_W + \varrho_{J^-} + \varrho_{D^-} = 3 + 3 + 1 = 7 &\wedge \varrho_G + \varrho_H + \varrho_{D^+} + \varrho_{\mathrm{S}} = 5 + 1 + 1 + 8 = 15 && [\text{T.BO.8.1}] \\
7 + 15 + 1 + \varrho_{J^+} = 7 + 15 + 1 + 3 = 26 = \dim_{\mathbb{R}} \mathcal{K}_A && [\text{D.IT.9.1}, \text{T.BO.8.1}] \quad \blacksquare
\end{aligned}

T.IT.9.2 [\mathsf{R},c_{\mathrm{ang}},c_{\mathrm{lin}},c_{\mathrm{EM}},c_{D^-}]
Stmt: \Bigl( \operatorname{spec}\begin{pmatrix} F_A & c \\ c & F_B \end{pmatrix} = \Bigl\{ \tfrac{F_A + F_B}{2} \pm \sqrt{ \bigl( \tfrac{F_A - F_B}{2} \bigr)^2 + c^2 } \Bigr\} \Bigr) \wedge \Bigl( (F_{J^+}, F_{J^-}, c_{\mathrm{ang}}) = (+1, -1, 1) \implies \pm\sqrt{2}\ (\times\,3) \Bigr) \wedge \Bigl( (F_G, F_H, c_{\mathrm{lin}}) = (+1, +1, \tfrac{5}{10}) \implies \Bigl\{ \tfrac{3}{2}, \tfrac{1}{2} \Bigr\} \Bigr) \wedge \Bigl( (F_{\mathrm{EM}}, F_W, c_{\mathrm{EM}}) = (+1, -1, \tfrac{3}{10}) \implies \pm\tfrac{\sqrt{109}}{10} \Bigr) \wedge \Bigl( (F_{D^+}, F_{D^-}, c_{D^-}) = (+1, -1, \tfrac{1}{10}) \implies \pm\tfrac{\sqrt{101}}{10} \Bigr) \wedge \Bigl( \operatorname{spec}(\mathbf{F}_{\mathrm{full}}) \supseteq \bigl\{ \pm\sqrt{2}\ (\times 3), \tfrac{3}{2}, \tfrac{1}{2}, \pm\tfrac{\sqrt{109}}{10}, \pm\tfrac{\sqrt{101}}{10}, +1\ (\times 8) \bigr\} \Bigr)
Proof:
\[\begin{aligned}
\det\begin{pmatrix} F_A - \lambda & c \\ c & F_B - \lambda \end{pmatrix} = (F_A - \lambda)(F_B - \lambda) - c^2 = 0 &\implies \lambda_\pm = \tfrac{F_A + F_B}{2} \pm \sqrt{ \bigl( \tfrac{F_A - F_B}{2} \bigr)^2 + c^2 } && [\text{M.BO.1.1}] \\
(F_{J^+}, F_{J^-}, c_{\mathrm{ang}}) = (+1, -1, 1) &\implies \lambda_\pm = \pm\sqrt{1 + 1} = \pm\sqrt{2}\ \mathrm{with\ multiplicity}\ \varrho_{J^+} = 3 && [\text{D.IT.9.1}, \text{D.IT.9.2}, \text{T.BO.8.1}] \\
(F_G, F_H, c_{\mathrm{lin}}) = (+1, +1, \tfrac{1}{2}) &\implies \lambda_\pm = 1 \pm \tfrac{1}{2} = \Bigl\{ \tfrac{3}{2}, \tfrac{1}{2} \Bigr\} && [\text{D.IT.9.1}, \text{D.IT.9.2}] \\
(F_{\mathrm{EM}}, F_W, c_{\mathrm{EM}}) = (+1, -1, \tfrac{3}{10}) &\implies \lambda_\pm = \pm\sqrt{1 + \tfrac{9}{100}} = \pm\tfrac{\sqrt{109}}{10} && [\text{D.IT.9.1}, \text{D.IT.9.2}] \\
(F_{D^+}, F_{D^-}, c_{D^-}) = (+1, -1, \tfrac{1}{10}) &\implies \lambda_\pm = \pm\sqrt{1 + \tfrac{1}{100}} = \pm\tfrac{\sqrt{101}}{10} && [\text{D.IT.9.1}, \text{D.IT.9.2}] \quad \blacksquare
\end{aligned}

T.IT.9.3 [\mathbf{F},\mathbf{F}_{\mathrm{full}},\mathsf{U}]
Stmt: \Bigl( \mathfrak{T}(\mathbf{F}) (x) = 11 + \varTheta_\star(x) \wedge \bigl( \varTheta_\star(x) = 1 \implies \mathfrak{T}(\mathbf{F}) = 12 = 2\,E_{\mathrm{int}} \bigr) \Bigr) \wedge \Bigl( \mathsf{U}\mathsf{U}^\dagger = \mathbb{I}_{\mathcal{K}_A} \implies \mathfrak{T}(\mathbf{F}_{\mathrm{full}}) = \mathfrak{T}(\mathbf{F}) \Bigr)
Proof:
\[\begin{aligned}
\forall A \in \{ G, H, J^+, \mathrm{EM}, \mathrm{S} \} : F_A = +\mathbb{I} \wedge \forall A \in \{ W, J^-, D^- \} : F_A = -\mathbb{I} \wedge F_{D^+} = \varTheta_\star(x)\,\mathbb{I} &\implies \mathfrak{T}(\mathbf{F}) (x) = \sum_{A \in \{ G, H, J^+, \mathrm{EM}, \mathrm{S} \}} \varrho_A - \sum_{A \in \{ W, J^-, D^- \}} \varrho_A + \varTheta_\star(x) = (5+1+3+1+8) - (3+3+1) + \varTheta_\star(x) = 18 - 7 + \varTheta_\star(x) = 11 + \varTheta_\star(x) && [\text{D.IT.9.1}, \text{T.BO.8.1}, \text{D.QB.1.5}] \\
\varTheta_\star(x) = 1 \wedge E_{\mathrm{int}} = 6 &\implies \mathfrak{T}(\mathbf{F}) = 12 = 2\,E_{\mathrm{int}} && [\text{T.HD.14.6}, \text{T.BO.9.4}] \\
\mathbf{F}_{\mathrm{full}} = \mathsf{U}\mathbf{F}\mathsf{U}^\dagger \wedge \mathsf{U}^\dagger\mathsf{U} = \mathbb{I}_{\mathcal{K}_A} &\implies \mathfrak{T}(\mathbf{F}_{\mathrm{full}}) = \mathfrak{T}(\mathsf{U}\mathbf{F}\mathsf{U}^\dagger) = \mathfrak{T}(\mathbf{F}\mathsf{U}^\dagger\mathsf{U}) = \mathfrak{T}(\mathbf{F}) && [\text{D.BO.6.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}

T.IT.9.4 [\mathsf{M}_\sigma,\mathfrak{f}]
Stmt: \Bigl( \forall \sigma \in \{\pm 1\}^{E(K_4)} : \mathfrak{f}(\sigma) \in \{ 0, 2, 4 \} \wedge \bigl( \bigl|\{ \sigma : \mathfrak{f}(\sigma) = 0 \}\bigr|, \bigl|\{ \sigma : \mathfrak{f}(\sigma) = 2 \}\bigr|, \bigl|\{ \sigma : \mathfrak{f}(\sigma) = 4 \}\bigr| \bigr) = (8, 48, 8) \Bigr) \wedge \Bigl( \forall \sigma : \mathfrak{T}(\mathsf{M}_\sigma^2) = 2\,|E(K_4)| = 12 \wedge \mathfrak{T}(\mathsf{M}_\sigma^3) = 6\,(4 - 2\mathfrak{f}(\sigma)) \in \{ +24, 0, -24 \} \wedge 24 = \mathfrak{T}(\Pi_{24}) \Bigr) \wedge \Bigl( \bigl( \mathfrak{f}(\sigma) = 0 \iff \operatorname{spec}(\mathsf{M}_\sigma) = \{ -1, -1, -1, 3 \} \bigr) \wedge \bigl( \mathfrak{f}(\sigma) = 2 \implies \pm\sqrt{5} \in \operatorname{spec}(\mathsf{M}_\sigma) \wedge \operatorname{spec}(\mathsf{M}_\sigma) = \{ -\sqrt{5}, -1, 1, \sqrt{5} \} \bigr) \wedge \bigl( \mathfrak{f}(\sigma) = 4 \implies \operatorname{spec}(\mathsf{M}_\sigma) = \{ -3, 1, 1, 1 \} \bigr) \Bigr) \wedge \Bigl( \bigl( \mathrm{cut}(\sigma) \iff \mathfrak{f}(\sigma) = 0 \bigr) \wedge \bigl|\{ \sigma : \mathrm{cut}(\sigma) \}\bigr| = 8 \wedge \bigl|\{ \sigma : \neg\,\mathrm{cut}(\sigma) \}\bigr| = 56 \Bigr)
Proof:
\[\begin{aligned}
\mathfrak{T}(\mathsf{M}_\sigma^2) = \sum_{i,j} \sigma_{ij}^2 = 2\,|E(K_4)| = 12 &\wedge \mathfrak{T}(\mathsf{M}_\sigma^3) = 6 \sum_{(i,j,k) \subset K_4} \sigma_{ij}\sigma_{jk}\sigma_{ki} = 6\,(4 - 2\mathfrak{f}(\sigma)) && [\text{D.IT.9.3}] \\
\mathfrak{f}(\sigma) \in \{ 0, 2, 4 \} \wedge (8, 48, 8) &\wedge \mathfrak{T}(\Pi_{24}) = 24 = 6 \cdot 4 && [\text{D.IT.9.3}, \text{M.BO.1.1}, \text{D.BO.7.1}] \\
\sigma\ \mathrm{cut} \iff \exists\, \chi : V(K_4) \to \{\pm 1\} : \sigma_{ij} = \chi_i \chi_j &\iff \forall (i,j,k): \sigma_{ij}\sigma_{jk}\sigma_{ki} = +1 \iff \mathfrak{f}(\sigma) = 0 && [\text{D.IT.9.3}] \\
\mathfrak{f} = 0 \implies \operatorname{spec}(\mathsf{M}_\sigma) = \operatorname{spec}(A(K_4)) = \{ -1, -1, -1, 3 \} &\wedge \bigl|\{ \sigma : \mathrm{cut}(\sigma) \}\bigr| = 8 \wedge \bigl|\{ \sigma : \neg\,\mathrm{cut}(\sigma) \}\bigr| = 56 && [\text{M.BO.1.1}] \\
\mathfrak{f} = 2 \implies \operatorname{spec}(\mathsf{M}_\sigma) = \{ -\sqrt{5}, -1, 1, \sqrt{5} \} &\wedge \mathfrak{f} = 4 \implies \operatorname{spec}(\mathsf{M}_\sigma) = \{ -3, 1, 1, 1 \} && [\text{D.IT.9.3}, \text{M.BO.1.1}] \quad \blacksquare
\end{aligned}

T.IT.9.5 [\mathsf{B}_{\mathrm{NB}}]
Stmt: \Bigl( \rho\bigl( \mathsf{B}_{\mathrm{NB}}(K_4) \bigr) = 2 = d(K_4) - 1 \Bigr) \wedge \Bigl( u_\star := \frac{1}{\rho} = \frac{1}{2} \Bigr) \wedge \Bigl( \zeta_{\mathsf{T}}(u) = (1-u)^{C_{\mathfrak{q}}}(1-2u)^{-2} \implies \mathrm{pole}(\zeta_{\mathsf{T}}) = \tfrac{1}{2} = u_\star \Bigr)
Proof:
\[\begin{aligned}
d(K_4) = 3 \wedge |E(K_4)| = 6 &\implies \mathsf{B}_{\mathrm{NB}} \in \mathrm{End}(\mathbb{C}^{12}) \wedge \forall (u \to v) : \bigl( \mathsf{B}_{\mathrm{NB}}\, \mathbf{1} \bigr)_{(u \to v)} = \sum_{x \neq u} 1 = 2 = (d - 1)\,\mathbf{1} && [\text{D.IT.9.3}] \\
\forall \lambda \in \operatorname{spec}(\mathsf{B}_{\mathrm{NB}}) : |\lambda| \le d - 1 &\implies \rho\bigl( \mathsf{B}_{\mathrm{NB}}(K_4) \bigr) = d - 1 = 2 && [\text{D.IT.9.3}, \text{M.BO.1.1}] \\
u_\star := 1/\rho = \tfrac{1}{2} \wedge \zeta_{\mathsf{T}}(u) = (1-u)^{C_{\mathfrak{q}}}(1-2u)^{-2} &\implies \mathrm{pole}(\zeta_{\mathsf{T}}) = \tfrac{1}{2} = u_\star && [\text{T.BO.9.1}] \quad \blacksquare
\end{aligned}

T.IT.9.6 [\mathsf{b}_1,E_{\mathrm{int}}^{\mathrm{glue}}]
Stmt: \Bigl( \forall \Gamma, \Gamma' : \mathrm{br}(\Gamma, \Gamma') \implies \mathsf{b}_1(\Gamma') = \mathsf{b}_1(\Gamma) \Bigr) \wedge \Bigl( \mathsf{b}_1(\Gamma_A) = \mathsf{b}_1(\Gamma_A^{\mathrm{bond}}) = 3A \Bigr) \wedge \Bigl( 2\,\mathsf{b}_1(\Gamma_A)/A = 2\,\mathsf{b}_1(\Gamma_A^{\mathrm{bond}})/A = 6 = E_{\mathrm{int}} \Bigr) \wedge \Bigl( E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, 0) = 12 = 2\,\mathsf{b}_1(\Gamma_2) \wedge \forall E_G > 0 : E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, E_G) = 12 - E_G < 12 \Bigr)
Proof:
\[\begin{aligned}
\mathsf{b}_1 := |E| - |V| + c \wedge \mathrm{br}(\Gamma, \Gamma') \implies (|E_{\Gamma'}|, c(\Gamma')) = (|E_\Gamma| + 1, c(\Gamma) - 1) &\implies \mathsf{b}_1(\Gamma') = (|E_\Gamma|+1) - |V_\Gamma| + (c(\Gamma)-1) = \mathsf{b}_1(\Gamma) && [\text{D.IT.9.6}] \\
\mathsf{b}_1(\Gamma_A) = 6A - 4A + A = 3A &\wedge \mathsf{b}_1(\Gamma_A^{\mathrm{bond}}) = (7A - 1) - 4A + 1 = 3A && [\text{D.IT.9.6}] \\
2\,\mathsf{b}_1/A = 6 = E_{\mathrm{int}} &\wedge E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, 0) = 12 = 2 \cdot 6 = 2\,\mathsf{b}_1(\Gamma_2) && [\text{T.HD.14.6}, \text{D.IT.2.1}] \\
E_{\mathrm{int}}^{\mathrm{glue}}(6, 6, E_G) = 12 - E_G < 12 &\wedge \mathsf{b}_1(\Gamma_A^{\mathrm{bond}}) = \mathsf{b}_1(\Gamma_A) \implies E_G \notin \mathrm{Form}\bigl( \mathsf{b}_1 \bigr) && [\text{D.IT.2.1}, \text{D.IT.9.6}] \quad \blacksquare
\end{aligned}

T.IT.9.7 [\mathsf{Z},\varrho_G,N_{\mathrm{col}}]
Stmt: \Bigl( \arg \mathsf{Z}(A, N) = \arctan\Bigl( \tfrac{5N}{3A} \Bigr) \Bigr) \wedge \Bigl( \arg \mathsf{Z}(A, N) = \tfrac{\pi}{4} \iff \tfrac{N}{A} = \tfrac{3}{5} = \tfrac{N_{\mathrm{col}}}{\varrho_G} \Bigr) \wedge \Bigl( \tfrac{N}{A} < \tfrac{3}{5} \iff \arg \mathsf{Z}(A, N) < \tfrac{\pi}{4} \Bigr)
Proof:
\[\begin{aligned}
\mathsf{Z}(A, N) = \tfrac{3}{2}A + \mathrm{i}\tfrac{5}{2}N &\implies \arg \mathsf{Z} = \arctan\Bigl( \tfrac{(5/2)N}{(3/2)A} \Bigr) = \arctan\Bigl( \tfrac{5N}{3A} \Bigr) && [\text{D.IT.9.4}] \\
\arctan\Bigl( \tfrac{5N}{3A} \Bigr) = \tfrac{\pi}{4} \iff \tfrac{5N}{3A} = 1 &\iff \tfrac{N}{A} = \tfrac{3}{5} && [\text{M.QB.2.2}] \\
N_{\mathrm{col}} = \lfloor\log_2 C_{\mathfrak{q}}\rfloor - 1 = 3 \wedge \varrho_G = 5 &\implies \tfrac{N_{\mathrm{col}}}{\varrho_G} = \tfrac{3}{5} \wedge \forall\, x < y : \arctan x < \arctan y \implies \Bigl( \tfrac{N}{A} < \tfrac{3}{5} \iff \arg \mathsf{Z} < \tfrac{\pi}{4} \Bigr) && [\text{T.AT.7.1}, \text{T.BO.8.1}, \text{M.QB.2.2}] \quad \blacksquare
\end{aligned}

T.IT.9.8 [p_D,\varepsilon_q^{(\mathrm{vac})}]
Stmt: \Bigl( p_D(A) = \tfrac{1}{4} - \tfrac{1}{A} \Bigr) \wedge \Bigl( p_D(A) < 0 \iff A \in \{ 1, 2, 3 \} \Bigr) \wedge \Bigl( p_D(4) = 0 \wedge p_D(A+1) - p_D(A) = \tfrac{1}{A(A+1)} > 0 \Bigr) \wedge \Bigl( \lim_{A \to \infty} p_D(A) = \tfrac{1}{4} = \varepsilon_q^{(\mathrm{vac})} = \tfrac{10 - 6}{16} \Bigr) \wedge \Bigl( \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 \Bigr)
Proof:
\[\begin{aligned}
p_D(A) = \frac{A - 4}{4A} = \frac{1}{4} - \frac{1}{A} &\implies p_D(A) < 0 \iff A < 4 \iff A \in \{ 1, 2, 3 \} \wedge p_D(4) = 0 && [\text{D.IT.9.5}] \\
p_D(A+1) - p_D(A) = \Bigl( \frac{1}{A} - \frac{1}{A+1} \Bigr) = \frac{1}{A(A+1)} > 0 &\wedge \lim_{A \to \infty} p_D(A) = \frac{1}{4} && [\text{D.IT.9.5}] \\
\varepsilon_q^{(\mathrm{vac})} = \frac{\dim\mathfrak{K}_{\mathrm{sym}} - \dim\mathfrak{K}_{\mathrm{anti}}}{\dim\mathcal{K}_{\mathrm{core}}} = \frac{10 - 6}{16} = \frac{1}{4} &\wedge \forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 && [\text{D.IT.8.4}, \text{T.AT.7.1}] \quad \blacksquare
\end{aligned}

T.IT.9.9 [\mathsf{M}_\sigma,\mathfrak{f},M_{\mathrm{nuc}},m_{\mathrm{pole}}]
Stmt: \Bigl( \operatorname{disc} M_{\mathrm{nuc}}(0,1) = 5 \wedge \operatorname{spec} M_{\mathrm{nuc}}(0,1) = \{ \varphi_{\mathrm{g}}, -1/\varphi_{\mathrm{g}} \} \Bigr) \wedge \Bigl( \operatorname{disc} M_{\mathrm{nuc}}(1,0) = 0 \wedge \operatorname{spec} M_{\mathrm{nuc}}(1,0) = \{ 1, 1 \} \Bigr) \wedge \Bigl( \forall \sigma : \mathfrak{f}(\sigma) = 2 \implies \{ -\sqrt{5}, \sqrt{5} \} \subseteq \operatorname{spec}(\mathsf{M}_\sigma) \wedge \sqrt{5} = \sqrt{\operatorname{disc} M_{\mathrm{nuc}}(0,1)} \Bigr) \wedge \Bigl( \mathfrak{h}^{-1} = \frac{m_{\mathrm{pole}}}{\ln 1280} \Bigr)
Proof:
\[\begin{aligned}
\operatorname{disc} M_{\mathrm{nuc}}(0,1) = 5 \wedge \operatorname{spec} M_{\mathrm{nuc}}(0,1) = \{ \varphi_{\mathrm{g}}, -1/\varphi_{\mathrm{g}} \} &\wedge \operatorname{disc} M_{\mathrm{nuc}}(1,0) = 0 \wedge \operatorname{spec} M_{\mathrm{nuc}}(1,0) = \{ 1, 1 \} && [\text{T.IT.6.3}] \\
\mathfrak{f}(\sigma) = 2 \implies \operatorname{spec}(\mathsf{M}_\sigma) = \{ -\sqrt{5}, -1, 1, \sqrt{5} \} &\implies \{ \pm\sqrt{5} \} \subseteq \operatorname{spec}(\mathsf{M}_\sigma) \wedge \sqrt{5} = \sqrt{\operatorname{disc} M_{\mathrm{nuc}}(0,1)} && [\text{T.IT.9.4}] \\
m_{\mathrm{pole}} := \frac{\ln 1280}{\mathfrak{h}} &\implies \mathfrak{h}^{-1} = \frac{m_{\mathrm{pole}}}{\ln 1280} && [\text{D.IT.7.2}] \quad \blacksquare
\end{aligned}

T.IT.9.10 [x_C,Z^*,\mathcal{E}_0,\varepsilon_q^{(\mathrm{edge})},f_u,(Z^2/A)_{\mathrm{fiss}}]
Stmt: \Bigl( x_C(A) = \frac{81 \ln 2}{52}\, \varepsilon_{\mathrm{EM}}\, A^{2/3} \wedge \partial_Z \mathcal{E}_0(A - Z, Z)\big|_{Z = Z^*(A)} = 0 \wedge \Bigl( \frac{Z^2}{A} \Bigr)_{\mathrm{fiss}} := \frac{2 a_s}{a_c} = \frac{1}{3\,\varepsilon_{\mathrm{EM}}} \wedge a_v - a_a = \frac{\ln 2 - 1}{6\,\mathfrak{h}} < 0 \Bigr) \wedge \Bigl( \varepsilon_q^{(\mathrm{edge})} = \frac{r_1(\delta_\ell)^2}{12} \wedge 4\,C_{\mathfrak{q}}\, \varepsilon_q^{(\mathrm{edge})} = \frac{16}{3}\, r_1(\delta_\ell)^2 \Bigr) \wedge \Bigl( 1 - 4 f_u(N, Z)\bigl(1 - f_u(N, Z)\bigr) = \frac{(N - Z)^2}{9\,(N + Z)^2} \Bigr)
Proof:
\[\begin{aligned}
\frac{a_c}{4 a_a} = \frac{3\,\varepsilon_{\mathrm{EM}}}{5\,\varrho_{\mathrm{nuc}}} \cdot \frac{6\,\mathfrak{h}}{4} = \frac{81 \ln 2}{52}\,\varepsilon_{\mathrm{EM}} &\wedge \partial_Z \mathcal{E}_0(A - Z, Z) = \frac{4 a_a}{A}(A - 2Z) - \frac{a_c}{A^{1/3}}(2Z - 1) = 0 \iff Z = \frac{A + x_C(A)}{2(1 + x_C(A))} && [\text{D.IT.7.1}, \text{D.IT.7.2}, \text{M.QB.2.2}] \\
\frac{2 a_s}{a_c} = \frac{2}{6\,\varepsilon_{\mathrm{EM}}} = \frac{1}{3\,\varepsilon_{\mathrm{EM}}} &\wedge a_v - a_a = \frac{\ln 2 - 1}{6\,\mathfrak{h}} < 0 && [\text{T.IT.7.1}, \text{D.IT.7.1}, \text{M.QB.2.2}] \\
\sum_{i=0}^{2} r_i(\delta_\ell)^2 = 6 \implies \varepsilon_q^{(\mathrm{edge})} = \frac{r_1(\delta_\ell)^2}{2 \cdot 6} = \frac{r_1(\delta_\ell)^2}{12} &\wedge 4\,C_{\mathfrak{q}}\, \varepsilon_q^{(\mathrm{edge})} = \frac{64}{12}\, r_1(\delta_\ell)^2 = \frac{16}{3}\, r_1(\delta_\ell)^2 && [\text{D.IT.9.7}, \text{T.HD.16.5}, \text{T.BT.3.2}] \\
1 - 4 f_u (1 - f_u) = (1 - 2 f_u)^2 = \Bigl( \frac{N - Z}{3(N + Z)} \Bigr)^2 &= \frac{(N - Z)^2}{9\,(N + Z)^2} && [\text{D.IT.9.7}] \quad \blacksquare
\end{aligned}\]

T.IT.9.11 [D_m,D_r,D_j,S_\tau,w_{\mathrm{HO}},w_{\mathrm{SO}},\mathrm{q}_{\mathrm{r}}]
Stmt: \Bigl( \forall m \in \tau_+ : D_m(m) = D_r(m) + D_j(m) \wedge \bigl( (D_m, D_r(m), D_j(m)) \bigr)_{m=4}^{7} = \bigl( (22, 12, 10), (32, 20, 12), (44, 30, 14), (58, 42, 16) \bigr) \wedge 126 + D_7 = 184 \Bigr) \wedge \Bigl( \forall n_\tau \in [0, D_\tau] : \bigl( S_\tau(n_\tau; D_\tau) = 0 \iff n_\tau \in \{ 0, D_\tau \} \bigr) \wedge \forall x \in \tau : w_{\mathrm{HO}}(x) + w_{\mathrm{SO}}(x) = \ln\bigl( d_{\mathrm{sh}}(x) + d_{\min} \bigr) \Bigr) \wedge \Bigl( \mathrm{q}_{\mathrm{r}}(\nu) = \frac{7}{12} \implies \cos^2\theta_\nu = \frac{4}{7} \wedge \tan\theta_\nu = \frac{\sqrt{3}}{2} \Bigr)
Proof:
\[\begin{aligned}
m(m - 1) + (2m + 2) = m^2 + m + 2 = D_m(m) &\wedge D_7 = 7^2 + 7 + 2 = 58 \implies 126 + D_7 = 184 && [\text{D.IT.9.7}, \text{T.AT.1.1}] \\
\frac{n_\tau (D_\tau - n_\tau)}{D_\tau} = 0 \iff n_\tau \in \{ 0, D_\tau \} &\wedge \mathbf{1}_{[x \le 24]} + \mathbf{1}_{[x > 24]} = 1 \implies w_{\mathrm{HO}} + w_{\mathrm{SO}} = \ln(d_{\mathrm{sh}} + d_{\min}) && [\text{D.IT.9.7}] \\
\mathrm{q}_{\mathrm{r}}(\nu) = \frac{7}{12} = \frac{1}{3 \cos^2\theta_\nu} \implies \cos^2\theta_\nu = \frac{4}{7} &\wedge \tan\theta_\nu = \sqrt{\frac{7}{4} - 1} = \frac{\sqrt{3}}{2} && [\text{T.IT.8.3}, \text{D.IT.8.2}, \text{D.IT.9.7}] \quad \blacksquare
\end{aligned}\]

T.IT.9.12 [\hat{h}_{\mathrm{ax}},\Delta E_{\mathrm{mac}}]
Stmt: \Bigl( \forall \beta_2 \in \mathbb{R} : \operatorname{tr}\hat{h}_{\mathrm{ax}}(\beta_2) = 0 \wedge \hat{h}_{\mathrm{ax}}(\beta_2) = \beta_2 \operatorname{diag}\bigl( -\tfrac{1}{2}, -\tfrac{1}{2}, 1 \bigr) \Bigr) \wedge \Bigl( \tfrac{1}{2}\, \partial_{\beta_2}^2 \Delta E_{\mathrm{mac}}(A, Z; 0) = \frac{1}{5}\, a_c\, A^{2/3} \Bigl( \frac{1}{3\,\varepsilon_{\mathrm{EM}}} - \frac{Z^2}{A} \Bigr) \wedge \Bigl( \partial_{\beta_2}^2 \Delta E_{\mathrm{mac}}(A, Z; 0) = 0 \iff \frac{Z^2}{A} = \frac{1}{3\,\varepsilon_{\mathrm{EM}}} \Bigr) \Bigr)
Proof:
\[\begin{aligned}
-\tfrac{1}{2}\beta_2 - \tfrac{1}{2}\beta_2 + \beta_2 = 0 &\implies \operatorname{tr}\hat{h}_{\mathrm{ax}}(\beta_2) = 0 \wedge \hat{h}_{\mathrm{ax}}(\beta_2) = \beta_2 \operatorname{diag}\bigl( -\tfrac{1}{2}, -\tfrac{1}{2}, 1 \bigr) && [\text{D.IT.9.8}] \\
\frac{2}{5}\, a_s\, A^{2/3} - \frac{1}{5}\, a_c\, \frac{Z^2}{A^{1/3}} = \frac{1}{5}\, a_c\, A^{2/3} \Bigl( \frac{2 a_s}{a_c} - \frac{Z^2}{A} \Bigr) &= \frac{1}{5}\, a_c\, A^{2/3} \Bigl( \frac{1}{3\,\varepsilon_{\mathrm{EM}}} - \frac{Z^2}{A} \Bigr) && [\text{T.IT.9.10}, \text{D.IT.9.8}] \quad \blacksquare
\end{aligned}\]

D.IT.10.1 [H_{\mathrm{eff}},H_{BB},H_{BI},H_{IB},H_{II},E_{\mathrm{int}}^{\mathrm{eff}},n_{\mathrm{ext}},B_{\mathrm{ext}},I_{\mathrm{int}}]
Type: H_{BB}, H_{BI}, H_{IB} \in \mathbb{R} \wedge H_{II} \in \mathrm{End}(\mathcal{K}_{\mathrm{core}}) \wedge H_{\mathrm{eff}} : \mathbb{R} \to \mathrm{End}(\mathcal{K}_{\mathrm{core}}) \wedge E_{\mathrm{int}}^{\mathrm{eff}} \in \mathbb{R} \wedge n_{\mathrm{ext}} \in \mathbb{N} \wedge B_{\mathrm{ext}}, I_{\mathrm{int}} \subseteq \mathcal{K}_{\mathrm{core}}
Sema:
H_{\mathrm{eff}}(\omega) := H_{BB} I + H_{BI} \bigl( \omega I - H_{II} \bigr)^{-1} H_{IB} \wedge \bigl( H_{II} = E_{\mathrm{int}} I \implies E_{\mathrm{int}}^{\mathrm{eff}} = E_{\mathrm{int}} - \frac{H_{BI} H_{IB}}{E_{\mathrm{int}}} \bigr) \wedge B_{\mathrm{ext}} \cap I_{\mathrm{int}} = \emptyset \wedge B_{\mathrm{ext}} \cup I_{\mathrm{int}} = \mathcal{K}_{\mathrm{core}} \wedge n_{\mathrm{ext}} := \dim_{\mathbb{R}} B_{\mathrm{ext}} \wedge \Bigl( H_{II} = E_{\mathrm{int}} I \vee \exists\, F_A, F_B, c \in \mathbb{R} : H_{II} = \begin{pmatrix} F_A & c \\ c & F_B \end{pmatrix} \Bigr)
Basis: \text{D.BO.8.1}, \text{D.BO.6.1}, \text{T.BO.1.5}, \text{T.BO.8.2}, \text{T.HD.14.6}, \text{D.IT.9.1}, \text{T.IT.9.2}

D.IT.10.2 [\mathcal{C}_{3+3},\Pi_{I,S},B_{\mathrm{bind}},P_{D^-},n_{\mathrm{link}},L_{\mathrm{orb}},S_{\mathrm{spin}},I_{\mathrm{iso}}]
Type: \mathcal{C}_{3+3} : \mathcal{K}_{\mathrm{core}} \to \mathcal{K}_{\mathrm{core}} \wedge \Pi_{I,S} \in \mathrm{End}(\mathcal{K}_{\mathrm{core}}) \wedge B_{\mathrm{bind}} : \Pi_{I,S} \to \mathbb{R} \wedge P_{D^-} : \mathbb{N} \times [0, 1] \to [0, 1] \wedge n_{\mathrm{link}} \in \mathbb{N} \wedge L_{\mathrm{orb}}, S_{\mathrm{spin}}, I_{\mathrm{iso}} \in \mathbb{N}
Sema:
n_{\mathrm{link}} \le 2 \wedge (-1)^{L_{\mathrm{orb}} + S_{\mathrm{spin}} + I_{\mathrm{iso}}} = -1 \wedge \bigl( L_{\mathrm{orb}} = 0 \implies (I_{\mathrm{iso}} = 0 \wedge S_{\mathrm{spin}} = 1) \vee (I_{\mathrm{iso}} = 1 \wedge S_{\mathrm{spin}} = 0) \bigr) \wedge \Pi_{I,S}^2 = \Pi_{I,S} \wedge \sum_{I,S} \Pi_{I,S} = I \wedge B_{\mathrm{bind}}(\Pi_{0,1}) > 0 \wedge B_{\mathrm{bind}}(\Pi_{1,0}) = 0 \wedge P_{D^-}(n, p) := 1 - f_{\mathrm{adm}}(n, p)
Basis: \text{D.IT.10.1}, \text{D.BO.4.1}, \text{T.BO.4.1}, \text{T.AT.7.2}, \text{T.QB.1.5}

T.IT.10.1 [H_{\mathrm{eff}},H_{II},F_{\mathrm{S}}^\Sigma,M_g,M_A,\mathrm{Prop}_\infty,E_{\mathrm{int}}^{\mathrm{eff}}]
Stmt: \Bigl( n_{\mathrm{ext}} = 2 \wedge |\mathcal{Q}_{\mathrm{c}}(\Sigma)| = 1 \implies F_{\mathrm{S}}^\Sigma(C) = 0 \Bigr) \wedge \Bigl( H_{II} = E_{\mathrm{int}} I \wedge \omega \neq E_{\mathrm{int}} \implies H_{\mathrm{eff}}(\omega) = \Bigl( H_{BB} + \frac{H_{BI} H_{IB}}{\omega - E_{\mathrm{int}}} \Bigr) I \wedge E_{\mathrm{int}}^{\mathrm{eff}} = E_{\mathrm{int}} - \frac{H_{BI} H_{IB}}{E_{\mathrm{int}}} \Bigr) \wedge \Bigl( H_{II} = E_{\mathrm{int}} I \implies \operatorname{spec}(H_{II}) = \{ E_{\mathrm{int}} \} \Bigr) \wedge \Bigl( \{ A \in \mathfrak{I}_{\mathbf{F}} : \mathrm{Prop}_\infty(A) \} = \{ \mathrm{EM} \} \Bigr)
Proof:
\[\begin{aligned}
|\mathcal{Q}_{\mathrm{c}}(\Sigma)| = 1 &\implies \mathcal{C}(\Sigma; C) = 0 \implies F_{\mathrm{S}}^\Sigma(C) = 0 && [\text{T.BO.1.5}] \\
H_{II} = E_{\mathrm{int}} I &\implies H_{BI} \bigl( \omega I - H_{II} \bigr)^{-1} H_{IB} = H_{BI} \frac{1}{\omega - E_{\mathrm{int}}} H_{IB} = \frac{H_{BI} H_{IB}}{\omega - E_{\mathrm{int}}} \wedge H_{\mathrm{eff}}(\omega) = \Bigl( H_{BB} + \frac{H_{BI} H_{IB}}{\omega - E_{\mathrm{int}}} \Bigr) I \wedge E_{\mathrm{int}}^{\mathrm{eff}} = E_{\mathrm{int}} - \frac{H_{BI} H_{IB}}{E_{\mathrm{int}}} && [\text{D.IT.10.1}] \\
H_{II} = E_{\mathrm{int}} I &\implies \operatorname{spec}(H_{II}) = \operatorname{spec}\bigl( E_{\mathrm{int}} I \bigr) = \{ E_{\mathrm{int}} \} && [\text{D.IT.10.1}, \text{T.HD.14.6}] \\
\{ A \in \mathfrak{I}_{\mathbf{F}} : \mathrm{Prop}_\infty(A) \} = \{ \mathrm{EM} \} && [\text{T.BO.8.2}] \quad \blacksquare
\end{aligned}\]

T.IT.10.2 [\theta_j,\Theta_j,\varpi_A,\mathrm{Or},\delta_q,F_{\mathrm{S}}^\Sigma,\mathfrak{w}_{\mathsf{u}},\mathfrak{w}_{\mathsf{d}},H_{\mathrm{eff}},H_{II}]
Stmt: \Bigl( \theta_2(\delta_q) = \frac{3\pi}{2} - \delta_q \wedge \Theta_2(\delta_q) - \frac{\pi}{2} = \delta_q = \frac{2}{27} \wedge \varpi_A\bigl(\mathrm{Or}(2)\bigr) = -\sin\frac{2}{27} \wedge \frac{1}{\bigl|\varpi_A\bigl(\mathrm{Or}(2)\bigr)\bigr|} = \csc\frac{2}{27} \Bigr) \wedge \Bigl( \mathfrak{w}_{\mathsf{u}} > 0 \wedge \mathfrak{w}_{\mathsf{d}} > 0 \implies \mathrm{q}_{\mathrm{r}}(\mathsf{u}) \neq \frac{\mathfrak{N}_{\mathsf{u}}}{\mathfrak{N}_{\mathrm{cells}}} \wedge \mathrm{q}_{\mathrm{r}}(\mathsf{d}) \neq \frac{\mathfrak{N}_{\mathsf{d}}}{\mathfrak{N}_{\mathrm{cells}}} \Bigr) \wedge \Bigl( H_{II} = \begin{pmatrix} F_A & c \\ c & F_B \end{pmatrix} \wedge (F_A, F_B, c) \in \bigl\{ (1, 1, \tfrac{5}{10}), (1, -1, \tfrac{3}{10}), (1, -1, \tfrac{1}{10}) \bigr\} \implies \operatorname{spec}(H_{II}) \in \bigl\{ \bigl\{ \tfrac{3}{2}, \tfrac{1}{2} \bigr\}, \bigl\{ \pm \tfrac{\sqrt{109}}{10} \bigr\}, \bigl\{ \pm \tfrac{\sqrt{101}}{10} \bigr\} \bigr\} \Bigr) \wedge \Bigl( H_{II} \neq E_{\mathrm{int}} I \wedge \omega \neq E_{\mathrm{int}} \implies \bigl( \omega I - H_{II} \bigr)^{-1} \neq (\omega - E_{\mathrm{int}})^{-1} I \Bigr) \wedge \Bigl( H_{BI} \bigl( (\omega I - H_{II})^{-1} - (\omega - E_{\mathrm{int}})^{-1} I \bigr) H_{IB} \neq 0 \implies H_{\mathrm{eff}}(\omega) \neq \Bigl( H_{BB} + \frac{H_{BI} H_{IB}}{\omega - E_{\mathrm{int}}} \Bigr) I \Bigr)
Proof:
\[\begin{aligned}
\theta_j(\delta_{\mathrm{ch}}) = \Bigl( \frac{\pi}{6} - \delta_{\mathrm{ch}} \Bigr) + \frac{2\pi j}{3} \wedge \delta_q = \frac{2}{27} &\implies \theta_2(\delta_q) = \frac{\pi}{6} + \frac{4\pi}{3} - \frac{2}{27} = \frac{3\pi}{2} - \frac{2}{27} && [\text{D.FR.8.4}, \text{T.FR.5.3}] \\
\cos\Bigl( \frac{3\pi}{2} - \delta_q \Bigr) = -\sin\delta_q \wedge \Theta_j := \arccos\bigl( \cos\theta_j(\delta_{\mathrm{ch}}) \bigr) &\implies \Theta_2(\delta_q) = \arccos\Bigl( -\sin\frac{2}{27} \Bigr) = \frac{\pi}{2} + \frac{2}{27} && [\text{D.FR.8.4}, \text{M.BT.2.2}] \\
\Theta_2(\delta_q) - \frac{\pi}{2} = \frac{2}{27} \wedge \varpi_A\bigl(\mathrm{Or}(j)\bigr) = 1 - 4\varepsilon_q^{(j)} = \cos\Theta_j &\implies \varpi_A\bigl(\mathrm{Or}(2)\bigr) = -\sin\frac{2}{27} \wedge \frac{1}{\bigl|\varpi_A\bigl(\mathrm{Or}(2)\bigr)\bigr|} = \csc\frac{2}{27} && [\text{D.FR.8.1}, \text{D.FR.8.4}, \text{T.HD.14.9}] \\
\mathfrak{w}_{\mathsf{u}} > 0 \wedge \mathfrak{w}_{\mathsf{d}} > 0 &\implies \mathrm{q}_{\mathrm{r}}(\mathsf{u}) \neq \frac{\mathfrak{N}_{\mathsf{u}}}{\mathfrak{N}_{\mathrm{cells}}} \wedge \mathrm{q}_{\mathrm{r}}(\mathsf{d}) \neq \frac{\mathfrak{N}_{\mathsf{d}}}{\mathfrak{N}_{\mathrm{cells}}} && [\text{T.IT.8.4}, \text{D.IT.8.3}] \\
(F_A, F_B, c) \in \bigl\{ (1, 1, \tfrac{5}{10}), (1, -1, \tfrac{3}{10}), (1, -1, \tfrac{1}{10}) \bigr\} \wedge H_{II} = \begin{pmatrix} F_A & c \\ c & F_B \end{pmatrix} &\implies \operatorname{spec}(H_{II}) \in \bigl\{ \bigl\{ \tfrac{3}{2}, \tfrac{1}{2} \bigr\}, \bigl\{ \pm \tfrac{\sqrt{109}}{10} \bigr\}, \bigl\{ \pm \tfrac{\sqrt{101}}{10} \bigr\} \bigr\} && [\text{T.IT.9.2}, \text{D.IT.10.1}] \\
(\omega I - H_{II})^{-1} = (\omega - E_{\mathrm{int}})^{-1} I &\implies \omega I - H_{II} = (\omega - E_{\mathrm{int}}) I \implies H_{II} = E_{\mathrm{int}} I && [\text{D.IT.10.1}] \\
H_{\mathrm{eff}}(\omega) = \Bigl( H_{BB} + \frac{H_{BI} H_{IB}}{\omega - E_{\mathrm{int}}} \Bigr) I + H_{BI} \bigl( (\omega I - H_{II})^{-1} - (\omega - E_{\mathrm{int}})^{-1} I \bigr) H_{IB} \wedge H_{BI} \bigl( (\omega I - H_{II})^{-1} - (\omega - E_{\mathrm{int}})^{-1} I \bigr) H_{IB} \neq 0 &\implies H_{\mathrm{eff}}(\omega) \neq \Bigl( H_{BB} + \frac{H_{BI} H_{IB}}{\omega - E_{\mathrm{int}}} \Bigr) I && [\text{D.IT.10.1}] \quad \blacksquare
\end{aligned}\]

T.IT.10.3 [P_{D^-},O,\mathcal{C}_{3+3},\Pi_{I,S},B_{\mathrm{bind}},f_{\mathrm{adm}}]
Stmt: \Bigl( \forall p \in [0, 1] : P_{D^-}(3, p) = 1 - f_{\mathrm{adm}}(3, p) = 0 \Bigr) \wedge \Bigl( O(6) = 2^{7} - 16 = 112 \wedge \forall p \in (0, 1] : P_{D^-}(6, p) = 1 - f_{\mathrm{adm}}(6, p) > 0 \Bigr) \wedge \Bigl( \mathcal{C}_{3+3} \implies \forall p \in [0, 1] : P_{D^-}(3, p) = 0 \Bigr) \wedge \Bigl( B_{\mathrm{bind}}(\Pi_{0,1}) > 0 \wedge B_{\mathrm{bind}}(\Pi_{1,0}) = 0 \Bigr)
Proof:
\[\begin{aligned}
f_{\mathrm{adm}}(3, p) := \sum_{k=0}^{3} \binom{3}{k} p^k (1 - p)^{3 - k} = \bigl( p + (1 - p) \bigr)^{3} = 1 &\implies P_{D^-}(3, p) = 1 - f_{\mathrm{adm}}(3, p) = 0 && [\text{D.BO.4.1}, \text{D.IT.10.2}] \\
\forall n \le 3 : \mathcal{P}_M^{(n)} F_{D^-} \mathcal{P}_M^{(n)} = 0 &\implies P_{D^-}(3, p) = 0 && [\text{T.BO.4.1}] \\
O(6) = 2^{7} - 16 = 128 - 16 = 112 && [\text{T.BO.4.1}] \\
P_{D^-}(6, p) = \sum_{k=4}^{6} \binom{6}{k} p^k (1 - p)^{6 - k} \wedge p \in (0, 1] &\implies P_{D^-}(6, p) > 0 && [\text{T.AT.7.2}, \text{D.IT.10.2}] \\
\mathcal{C}_{3+3} \wedge n_{\mathrm{link}} \le 2 &\implies n \le 3 \implies P_{D^-}(3, p) = 0 && [\text{D.IT.10.2}, \text{T.BO.4.1}] \\
B_{\mathrm{bind}}(\Pi_{0,1}) > 0 \wedge B_{\mathrm{bind}}(\Pi_{1,0}) = 0 && [\text{D.IT.10.2}] \quad \blacksquare
\end{aligned}\]

D.IT.11.1 [d_{\mathrm{sh}},d_{\min},\delta_{\mathrm{pair}},\hat{\delta}_{\mathrm{pair}},a_p,\mathcal{E}_{\mathrm{nuc}}^{\mathrm{sh}},\Omega_{\mathrm{nuc}}]
Type: d_{\mathrm{sh}}: \tau\to\mathbb{R}_{\ge0} \wedge d_{\min}\in\mathbb{R}_{>0} \wedge \delta_{\mathrm{pair}},\hat{\delta}_{\mathrm{pair}}:\tau_+\times\tau_+\to\mathbb{Z} \wedge a_p\in\mathbb{R}_{>0} \wedge \Omega_{\mathrm{nuc}}:\mathcal{M}\to\mathbb{R}_{>0} \wedge \mathcal{E}_{\mathrm{nuc}}^{\mathrm{sh}}:\tau_+\times\tau_+\to\mathbb{R}
Sema:
d_{\mathrm{sh}}(x) := \min_{c \in \mathcal{C}_{\mathrm{cl}}}|x-c| \wedge d_{\min} := |\Phi_0| \wedge \delta_{\mathrm{pair}}(N,Z) := (-1)^N + (-1)^Z \wedge \hat{\delta}_{\mathrm{pair}}(N,Z) := -\tfrac{1}{2}\bigl((-1)^N+(-1)^Z\bigr) \wedge a_p := \tfrac{3}{4}a_v \wedge \Omega_{\mathrm{nuc}}(x) := \sqrt{1-2\,\varepsilon_q^{\mathrm{amb}}(x)} \wedge \mathcal{E}_{\mathrm{nuc}}^{\mathrm{sh}}(N,Z) := \frac{\mathcal{E}_0(N,Z)}{\Omega_{\mathrm{nuc}}} - \frac{a_v}{E_{\mathrm{int}}}\Bigl[ \ln\bigl(d_{\mathrm{sh}}(N)+d_{\min}\bigr) + \ln\bigl(d_{\mathrm{sh}}(Z)+d_{\min}\bigr) \Bigr] - a_p\,\frac{\hat{\delta}_{\mathrm{pair}}(N,Z)}{(N+Z)^{1/2}}
Basis: \text{D.AT.1.1}, \text{A.2}, \text{D.IT.7.1}, \text{D.IT.7.2}, \text{D.IT.9.7}, \text{T.HD.14.6}, \text{T.FR.5.3}, \text{D.FR.8.5}

T.IT.11.1 [d_{\mathrm{sh}},d_{\min},\Omega_{\mathrm{nuc}},\mathcal{E}_{\mathrm{nuc}}^{\mathrm{sh}},\hat{\delta}_{\mathrm{pair}},a_p]
Stmt: \Bigl( \forall x\in\tau: \bigl(d_{\mathrm{sh}}(x)=0 \iff x\in\mathcal{C}_{\mathrm{cl}}\bigr) \wedge \bigl(d_{\mathrm{sh}}(x)+d_{\min}\ge 2 > 1\bigr) \Bigr) \wedge \Bigl( \frac{a_v}{E_{\mathrm{int}}} = \frac{\ln 2}{36\,\mathfrak{h}} \wedge a_p = \tfrac{3}{4}a_v = \frac{\ln 2}{8\,\mathfrak{h}} = \frac{\delta_\nu \ln 2}{\mathfrak{h}} \Bigr) \wedge \Bigl( \forall x\in\mathcal{M}: 0<\varepsilon_q^{\mathrm{amb}}(x)<\tfrac{1}{4} \implies \Omega_{\mathrm{nuc}}(x)\in\Bigl(\tfrac{1}{\sqrt{2}},1\Bigr) \wedge \Omega_{\mathrm{nuc}}(x)>\Omega^{\mathrm{amb}}(x) \Bigr) \wedge \Bigl( N\equiv Z\equiv 0\;(\mathrm{mod}\;2) \implies \hat{\delta}_{\mathrm{pair}}=-1 \wedge -\frac{a_p\,\hat{\delta}_{\mathrm{pair}}}{(N+Z)^{1/2}}=+\frac{a_p}{(N+Z)^{1/2}}>0 \Bigr) \wedge \Bigl( N+Z\equiv 1\;(\mathrm{mod}\;2) \implies \hat{\delta}_{\mathrm{pair}}=0 \Bigr) \wedge \Bigl( N\equiv Z\equiv 1\;(\mathrm{mod}\;2) \implies \hat{\delta}_{\mathrm{pair}}=+1 \wedge -\frac{a_p\,\hat{\delta}_{\mathrm{pair}}}{(N+Z)^{1/2}}=-\frac{a_p}{(N+Z)^{1/2}}<0 \Bigr)
Proof:
\[\begin{aligned}
d_{\mathrm{sh}}(x)=\min_{c\in\mathcal{C}_{\mathrm{cl}}}|x-c|=0 &\iff \exists c\in\mathcal{C}_{\mathrm{cl}}:x=c \iff x\in\mathcal{C}_{\mathrm{cl}} && [\text{D.IT.11.1}, \text{D.AT.1.1}] \\
d_{\min}=|\Phi_0|=2 \wedge d_{\mathrm{sh}}(x)\ge0 &\implies d_{\mathrm{sh}}(x)+d_{\min}\ge2>1 && [\text{A.2}, \text{D.IT.11.1}] \\
a_v=\frac{\ln 2}{6\mathfrak{h}} \wedge E_{\mathrm{int}}=6 &\implies \frac{a_v}{E_{\mathrm{int}}}=\frac{\ln 2}{36\mathfrak{h}} \wedge a_p=\tfrac{3}{4}a_v=\frac{\ln 2}{8\mathfrak{h}} && [\text{D.IT.7.1}, \text{T.HD.14.6}, \text{D.IT.11.1}] \\
\delta_\nu=\tfrac{1}{8} &\implies \frac{\delta_\nu\ln 2}{\mathfrak{h}}=\frac{\ln 2}{8\mathfrak{h}}=a_p && [\text{T.FR.5.3}, \text{D.IT.11.1}] \\
0<\varepsilon_q^{\mathrm{amb}}(x)<\tfrac{1}{4} &\implies \tfrac{1}{2}<1-2\varepsilon_q^{\mathrm{amb}}(x)<1 \implies \Omega_{\mathrm{nuc}}(x)=\sqrt{1-2\varepsilon_q^{\mathrm{amb}}(x)}\in\Bigl(\tfrac{1}{\sqrt{2}},1\Bigr) && [\text{D.FR.8.5}, \text{D.IT.11.1}] \\
1-2\varepsilon_q^{\mathrm{amb}}(x)>1-4\varepsilon_q^{\mathrm{amb}}(x)>0 &\implies \Omega_{\mathrm{nuc}}(x)=\sqrt{1-2\varepsilon_q^{\mathrm{amb}}(x)}>\sqrt{1-4\varepsilon_q^{\mathrm{amb}}(x)}=\Omega^{\mathrm{amb}}(x) && [\text{D.FR.8.5}, \text{D.IT.11.1}] \\
\bigl((-1)^N,(-1)^Z\bigr)=(+1,+1) &\implies \hat{\delta}_{\mathrm{pair}}=-\tfrac{1}{2}(1+1)=-1 \wedge -\frac{a_p\,\hat{\delta}_{\mathrm{pair}}}{(N+Z)^{1/2}}=+\frac{a_p}{(N+Z)^{1/2}}>0 && [\text{D.IT.11.1}] \\
\bigl((-1)^N,(-1)^Z\bigr)\in\{(+1,-1),(-1,+1)\} &\implies \hat{\delta}_{\mathrm{pair}}=-\tfrac{1}{2}(0)=0 && [\text{D.IT.11.1}] \\
\bigl((-1)^N,(-1)^Z\bigr)=(-1,-1) &\implies \hat{\delta}_{\mathrm{pair}}=-\tfrac{1}{2}(-2)=+1 \wedge -\frac{a_p\,\hat{\delta}_{\mathrm{pair}}}{(N+Z)^{1/2}}=-\frac{a_p}{(N+Z)^{1/2}}<0 && [\text{D.IT.11.1}] \quad \blacksquare
\end{aligned}\]
