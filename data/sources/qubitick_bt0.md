D.BT.0.1 [\leftrightarrow]
Type: (\leftrightarrow) : \mathfrak{E} \times \mathfrak{E} \to \mathfrak{E}
Sema: a \leftrightarrow b := \mathcal{K} \Delta (a \Delta b)

D.BT.0.2 [\neg]
Type: (\neg) : \mathfrak{E} \to \mathfrak{E}
Sema: \neg a := \mathcal{K} \Delta a

D.BT.0.3 [\wedge]
Type: (\wedge) : \mathfrak{E} \times \mathfrak{E} \to \mathfrak{E}
Sema: a \wedge b := a \cap b

D.BT.0.4 [\subseteq,\cup]
Type: (\subseteq), (\subset) \subseteq \mathfrak{E} \times \mathfrak{E} \wedge (\cup) : \mathfrak{E} \times \mathfrak{E} \to \mathfrak{E}
Sema: (a \subseteq b :\iff a \cap b = a) \wedge (a \subset b :\iff a \subseteq b \wedge a \neq b) \wedge (a \cup b := a \Delta b \Delta (a \cap b))

D.BT.0.5 [+,\cdot,\le,\tau_+]
Type: (+), (\cdot) : \tau \times \tau \to \tau \wedge (\le), (<) \subseteq \tau \times \tau \wedge \tau_+ \subset \tau
Sema: \forall t,s \in \tau : \bigl( t + \tau_0 := t \wedge t + {}^+s := {}^+(t + s) \wedge t \cdot \tau_0 := \tau_0 \wedge t \cdot {}^+s := (t \cdot s) + t \wedge (t \le s :\iff \exists u \in \tau : t + u = s) \wedge (t < s :\iff t \le s \wedge t \neq s) \bigr) \wedge \tau_+ := \tau \setminus \{\tau_0\}

D.BT.0.6 [|\cdot|]
Type: |\cdot| : \mathfrak{E}_{<\omega} \to \tau
Sema: |\emptyset| := \tau_0 \wedge \Bigl[ \bigl( a = \bigtriangleup_{j=1}^{k} e_j \wedge \forall j : e_j \in \mathbb{E} \wedge \forall r \neq s : e_r \neq e_s \bigr) \implies |a| := k \Bigr]

D.BT.0.7 [\Gamma,\nu_{\mathcal{R}}]
Type: \Gamma : \tau \to \mathbf{Set} \times \mathbf{Set} \wedge \nu_{\mathcal{R}} : \tau \to \tau
Sema: \forall t \in \tau : \Bigl( E(t) := \{ \pi(e) : e \in \mathbb{E} \wedge e \subseteq \mathfrak{L}(t) \} \wedge \Gamma(t) := (\mathbb{V}, E(t)) \wedge \nu_{\mathcal{R}}(t) := |\mathcal{R}(t) \cap \neg \mathfrak{L}(t)| \Bigr)

D.BT.0.8 [\Xi_k]
Type: \partial_E^{\leftarrow}, \partial_E^{\rightarrow}, n_E : \mathbb{V} \to \tau \wedge \tau_V : \mathbb{V} \to \tau \times \tau \wedge \Xi : \tau \to \mathbf{Set}
Sema: \forall E \subseteq (\mathbb{V} \times \mathbb{V}) \setminus \Delta_{\mathbb{V}}, \forall v \in \mathbb{V} : \Bigl( \partial_E^{\leftarrow}(v) := |\{ u \in \mathbb{V} : (u,v) \in E \}| \wedge \partial_E^{\rightarrow}(v) := |\{ u \in \mathbb{V} : (v,u) \in E \}| \wedge \tau_V(v) := (\partial_E^{\leftarrow}(v), \partial_E^{\rightarrow}(v)) \wedge n_E(v) := \partial_E^{\leftarrow}(v) + \partial_E^{\rightarrow}(v) \Bigr) \wedge \Xi_k := \{ (a,b) \in \tau^2 : a + b = k \}

D.BT.0.9 [S_\Xi]
Type: S_\Xi : \tau_+ \to \tau_+
Sema: \forall n \in \tau_+ : S_\Xi(n) := \sum_{k=1}^{n} |\Xi_k| \cdot |\Phi_0|^k

T.BT.0.1 [\mathfrak{E}]
Stmt: \bigl( \forall a,b \in \mathfrak{E} : \emptyset \Delta a = a \wedge a \Delta b = b \Delta a \wedge a \cap b = b \cap a \wedge a \cap \emptyset = \emptyset \bigr) \wedge \bigl( \forall t \in \tau : \mathfrak{L}({}^+t) = \mathfrak{L}(t) \cup \mathcal{R}(t) \wedge \mathfrak{L}(t) \subseteq \mathfrak{L}({}^+t) \wedge |\mathfrak{L}({}^+t)| = |\mathfrak{L}(t)| + \nu_{\mathcal{R}}(t) \bigr) \wedge \bigl( \forall a \in \mathfrak{E} : a \subseteq \mathfrak{L} \implies a \cap \infty_{\mathfrak{E}} = \emptyset \bigr) \wedge \bigl( \mathfrak{L} \cup \infty_{\mathfrak{E}} = \mathcal{K} \bigr)
Proof:
\[\begin{aligned} \emptyset \Delta a &= (a \Delta a) \Delta a = a \Delta (a \Delta a) = a \Delta \emptyset = a && [\text{A.1}] \\ (a \Delta b) \Delta (a \Delta b) &= \emptyset \implies a \Delta ((a \Delta b) \Delta (a \Delta b)) = a \implies b \Delta (a \Delta b) = a && [\text{A.1}] \\ &\implies b \Delta (b \Delta (a \Delta b)) = b \Delta a \implies a \Delta b = b \Delta a && [\text{A.1}] \\ a \Delta b &= (a \Delta b) \cap (a \Delta b) = (a \Delta b) \Delta (b \cap a) \Delta (a \cap b) \implies a \cap b = b \cap a && [\text{A.1}] \\ a \cap \emptyset &= a \cap (a \Delta a) = (a \cap a) \Delta (a \cap a) = \emptyset && [\text{A.1}] \\ \mathfrak{L}({}^+t) &= \mathfrak{L}(t) \Delta (\mathcal{R}(t) \cap (\mathcal{K} \Delta \mathfrak{L}(t))) = \mathfrak{L}(t) \Delta \mathcal{R}(t) \Delta (\mathcal{R}(t) \cap \mathfrak{L}(t)) = \mathfrak{L}(t) \cup \mathcal{R}(t) && [\text{A.3}, \text{D.BT.0.4}] \\ \mathfrak{L}(t) \cap \mathfrak{L}({}^+t) &= \mathfrak{L}(t) \Delta (\mathfrak{L}(t) \cap \mathcal{R}(t)) \Delta (\mathfrak{L}(t) \cap \mathcal{R}(t)) = \mathfrak{L}(t) \implies \mathfrak{L}(t) \subseteq \mathfrak{L}({}^+t) && [\text{A.1}, \text{D.BT.0.4}] \\ \mathfrak{L}(t) \cap (\mathcal{R}(t) \cap \neg \mathfrak{L}(t)) &= \emptyset \implies \vert{}\mathfrak{L}({}^+t)\vert{} = \vert{}\mathfrak{L}(t)\vert{} + \vert{}\mathcal{R}(t) \cap \neg \mathfrak{L}(t)\vert{} = \vert{}\mathfrak{L}(t)\vert{} + \nu_{\mathcal{R}}(t) && [\text{D.BT.0.6}, \text{D.BT.0.7}] \\ \mathfrak{L} \cap \infty_{\mathfrak{E}} &= \mathfrak{L} \cap (\mathcal{K} \Delta \mathfrak{L}) = \mathfrak{L} \Delta \mathfrak{L} = \emptyset \implies (a \subseteq \mathfrak{L} \implies a \cap \infty_{\mathfrak{E}} = \emptyset) && [\text{A.5}, \text{D.BT.0.4}] \\ \mathfrak{L} \cup \infty_{\mathfrak{E}} &= \mathfrak{L} \Delta (\mathcal{K} \Delta \mathfrak{L}) \Delta \emptyset = \mathcal{K} && [\text{A.5}, \text{D.BT.0.4}] \quad \blacksquare \end{aligned}\]

T.BT.0.2 [\tau,\|\cdot\|]
Stmt: (\tau, \tau_0, {}^+, \le) \cong (\mathbb{N}, 0, +1, \le) \wedge \Bigl( \forall t \in \tau : |\mathfrak{L}(t)| = \sum_{k < t} \nu_{\mathcal{R}}(k) \Bigr) \wedge \Bigl( \forall x \in \mathfrak{E}_{<\omega} : x \subseteq \mathfrak{L} \implies \exists!\, t_x \in \tau : \|x\| = t_x \Bigr) \wedge \Bigl( \forall x \in \mathfrak{E}_{<\omega} : x \subseteq \mathfrak{L} \implies (\|x\| = \tau_0 \iff x = \emptyset) \Bigr) \wedge \Bigl( \forall x,y \in \mathfrak{E}_{<\omega} : x,y \subseteq \mathfrak{L} \implies \|x \cup y\| = \max(\|x\|, \|y\|) \Bigr)
Proof:
\[\begin{aligned} \mathrm{A.3} &\implies (\tau, \tau_0, {}^+, \le) \cong (\mathbb{N}, 0, +1, \le) && [\text{PA}] \\ \vert{}\mathfrak{L}(\tau_0)\vert{} &= \vert{}\emptyset\vert{} = 0 \wedge \Bigl( \vert{}\mathfrak{L}(t)\vert{} = \sum_{k < t} \nu_{\mathcal{R}}(k) \implies \vert{}\mathfrak{L}({}^+t)\vert{} = \sum_{k < {}^+t} \nu_{\mathcal{R}}(k) \Bigr) && [\text{A.3}, \text{D.BT.0.6}, \text{T.BT.0.1}] \\ x \in \mathfrak{E}_{<\omega} \wedge x \subseteq \mathfrak{L} &\implies S_x := \{ t \in \tau : x \subseteq \mathfrak{L}(t) \} \neq \emptyset \implies \exists!\, t_x := \min S_x && [\text{A.3}, \text{PA}] \\ t_x = \tau_0 &\iff x \subseteq \mathfrak{L}(\tau_0) = \emptyset \iff x = \emptyset && [\text{A.3}, \text{A.4}] \\ t_x \neq \tau_0 &\implies \exists!\, t \in \tau : (t_x = {}^+t \wedge x \subseteq \mathfrak{L}({}^+t) \wedge \neg(x \subseteq \mathfrak{L}(t))) \implies \Vert{}x\Vert{} = {}^+t && [\text{A.4}, \text{T.BT.0.1}] \\ x \cup y \subseteq \mathfrak{L}(t) &\iff (x \subseteq \mathfrak{L}(t) \wedge y \subseteq \mathfrak{L}(t)) \iff (t \ge \Vert{}x\Vert{} \wedge t \ge \Vert{}y\Vert{}) \iff t \ge \max(\Vert{}x\Vert{}, \Vert{}y\Vert{}) && [\text{D.BT.0.4}, \text{T.BT.0.1}] \\ &\implies \Vert{}x \cup y\Vert{} = \max(\Vert{}x\Vert{}, \Vert{}y\Vert{}) && [\text{A.4}] \quad \blacksquare \end{aligned}\]

T.BT.0.3 [\Gamma_6]
Stmt: \forall q,a,b,c,d,e \in \mathbb{E} : \Bigl( |\{q,a,b,c,d,e\}| = 6 \implies \bigl[ (a \cap b \cap c = \emptyset) \wedge ((q \Delta a \Delta c) \cap (q \Delta a \Delta b) = q \Delta a) \wedge ((a \Delta c \Delta d) \cap (b \Delta c \Delta d) = c \Delta d) \wedge ((a \Delta c) \cap (b \Delta c) = c = (c \Delta d) \cap (c \Delta e)) \bigr] \Bigr)
Proof:
\[\begin{aligned} \vert{}\{q,a,b,c,d,e\}\vert{} = 6 &\implies \forall u,v \in \{q,a,b,c,d,e\} : (u \neq v \implies u \cap v = \emptyset) && [\text{A.1}] \\ a \cap b \cap c &= \emptyset \cap c = \emptyset && [\text{A.1}, \text{T.BT.0.1}] \\ (q \Delta a \Delta c) \cap (q \Delta a \Delta b) &= (q \cap q) \Delta (a \cap a) \Delta \emptyset = q \Delta a && [\text{A.1}, \text{T.BT.0.1}] \\ (a \Delta c \Delta d) \cap (b \Delta c \Delta d) &= (c \cap c) \Delta (d \cap d) \Delta \emptyset = c \Delta d && [\text{A.1}, \text{T.BT.0.1}] \\ (a \Delta c) \cap (b \Delta c) &= c \cap c = c = (c \Delta d) \cap (c \Delta e) && [\text{A.1}, \text{T.BT.0.1}] \quad \blacksquare \end{aligned}\]

T.BT.0.4 [S_\Xi]
Stmt: \forall n \in \tau_+ : S_\Xi(n) = \sum_{k=1}^{n} (k+1) 2^k = n \cdot 2^{n+1}
Proof:
\[\begin{aligned} \vert{}\Xi_k\vert{} &= \vert{}\{(a,b) \in \tau^2 : a + b = k\}\vert{} = k + 1 \wedge \vert{}\Phi_0\vert{} = 2 && [\text{A.2}, \text{D.BT.0.8}, \text{T.BT.0.2}] \\ S_\Xi(1) &= (1 + 1) \cdot 2^1 = 4 = 1 \cdot 2^{1+1} && [\text{D.BT.0.9}] \\ S_\Xi(n) = n \cdot 2^{n+1} &\implies S_\Xi({}^+n) = n \cdot 2^{n+1} + (n + 2) \cdot 2^{n+1} = (2n + 2) \cdot 2^{n+1} = (n + 1) \cdot 2^{n+2} && [\text{D.BT.0.9}] \\ &\implies \forall n \in \tau_+ : S_\Xi(n) = n \cdot 2^{n+1} && [\text{A.3}] \quad \blacksquare \end{aligned}\]