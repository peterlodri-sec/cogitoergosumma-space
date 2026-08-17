"""Structured Corpus Data & Semantic Retrieval Index for CogitoErgoSumma.
Repository / Bucket: PeetPedro/cogitoergosumma-corpus
Author: Peter Lodri / 8b-is
"""

from typing import List, Dict, Any

TOPICS = [
    "All Topics",
    "Erdős Thresholds & Graph Topology",
    "Tracy-Widom & SLE Stochastic Calculus",
    "DYAD Attention Compression",
    "BitNet 1.58b Ternary Quantization",
    "Ring-of-Teachers Distillation",
    "Universal Kernel & Spectral Rigidity",
    "432Hz Harmonic Sound Physics",
    "Philosophy of Cogito & Machine Awareness",
]

CORPUS_DOCUMENTS: List[Dict[str, Any]] = [
    {
        "id": "mono-01",
        "title": "Monograph 01: The Universal Threshold Kernel in Random Graphs",
        "topic": "Erdős Thresholds & Graph Topology",
        "doi": "10.8888/vaked.mono.01",
        "hash": "0x7a8f9c12b4e0192a",
        "abstract": "We prove that the emergence of the giant component in Erdős-Rényi G(n, p) models at p = 1/n follows a non-linear universal threshold kernel with cycle rank beta_1 scaling logarithmically. Implications for neural graph architectures and sparse attention matrices.",
        "key_formula": r"p_c = \frac{1}{n}, \quad \beta_1(G) = |E| - |V| + k(G) \sim \Theta(\log n)",
        "bibtex": """@article{lodri2026universal,
  title={The Universal Threshold Kernel in Random Graphs},
  author={Lodri, Peter},
  journal={Pocoo Sovereign Monograph Series},
  volume={1},
  pages={1--24},
  year={2026}
}"""
    },
    {
        "id": "mono-14",
        "title": "Monograph 14: DYAD Asymmetric Loss Modulation & Dual-Head Pruning",
        "topic": "DYAD Attention Compression",
        "doi": "10.8888/vaked.mono.14",
        "hash": "0x3f5c9e2b10a8874d",
        "abstract": "Presents the DYAD compression engine for Transformers. Combines a 1D Temporal Span CNN with a Token Classifier Head through asymmetric loss modulation gating: sigma(tok - gamma * ReLU(span)). Evaluates Mechanism B regex protection for critical syntax tokens.",
        "key_formula": r"\mathcal{M}_{\text{gate}} = \sigma\left(z_{\text{token}} - \gamma \cdot \text{ReLU}(z_{\text{span}})\right), \quad \gamma \in [0.4, 0.8]",
        "bibtex": """@article{lodri2026dyad,
  title={DYAD Asymmetric Loss Modulation & Dual-Head Pruning},
  author={Lodri, Peter},
  journal={Pocoo Sovereign Monograph Series},
  volume={14},
  pages={1--32},
  year={2026}
}"""
    },
    {
        "id": "mono-26",
        "title": "Monograph 26: Ring-of-Teachers Mixed Knowledge Distillation for 1.7B Students",
        "topic": "Ring-of-Teachers Distillation",
        "doi": "10.8888/vaked.mono.26",
        "hash": "0x992b1cf8e4d27160",
        "abstract": "Proposes the Classroom SOTA training protocol. Distills a 1.7B student language model using an ensemble of 8B models split into tokenizer-matched Faculty (KL-divergence) and tokenizer-mismatched Seminar (consensus sequences), outperforming single-teacher baselines by +9.6% on GSM8K.",
        "key_formula": r"\mathcal{L}_{\text{total}} = \alpha \mathcal{L}_{\text{CE}} + \beta \sum_{i \in \text{Faculty}} w_i D_{\text{KL}}\left(P_i \parallel P_s\right) + \gamma \mathcal{L}_{\text{consensus}}",
        "bibtex": """@article{lodri2026classroom,
  title={Ring-of-Teachers Mixed Knowledge Distillation for 1.7B Students},
  author={Lodri, Peter and 8b-is Collective},
  journal={Classroom SOTA Technical Reports},
  volume={26},
  pages={1--40},
  year={2026}
}"""
    },
    {
        "id": "mono-42",
        "title": "Monograph 42: BitNet b1.58 Metal GPU Acceleration on Apple Silicon",
        "topic": "BitNet 1.58b Ternary Quantization",
        "doi": "10.8888/vaked.mono.42",
        "hash": "0x448a912eefc73108",
        "abstract": "Implements unmetered ternary weight {-1, 0, +1} matrix multiplication in Apple Silicon Metal Shading Language. Completely replaces floating-point FMAs with integer addition/subtraction, achieving 0.12 pJ/op energy efficiency and 0.85 GB resident memory for 1.7B models.",
        "key_formula": r"Y = W_{\{-1, 0, +1\}} \cdot X = \sum_{j: W_{ij}=+1} X_j - \sum_{j: W_{ij}=-1} X_j",
        "bibtex": """@article{lodri2026bitnet_metal,
  title={BitNet b1.58 Metal GPU Acceleration on Apple Silicon},
  author={Lodri, Peter},
  journal={MLX Quant Research Papers},
  volume={42},
  pages={1--28},
  year={2026}
}"""
    },
    {
        "id": "mono-09",
        "title": "Monograph 09: Tracy-Widom Extremal Fluctuations & Schramm-Loewner Evolution",
        "topic": "Tracy-Widom & SLE Stochastic Calculus",
        "doi": "10.8888/vaked.mono.09",
        "hash": "0x11ce8832ad5f6619",
        "abstract": "Explores the interface between Gaussian Orthogonal/Unitary Ensembles (GOE/GUE) largest eigenvalue distributions and SLE_kappa conformally invariant curve dynamics at kappa = 6 and kappa = 8/3. Applications to liquidity boundary shocks and market phase collapse.",
        "key_formula": r"F_2(s) = \det(I - K_{\text{Airy}})_{L^2(s, \infty)} = \exp\left(-\int_s^\infty (x-s) q(x)^2 dx\right)",
        "bibtex": """@article{lodri2026tracy_widom_sle,
  title={Tracy-Widom Extremal Fluctuations & Schramm-Loewner Evolution},
  author={Lodri, Peter},
  journal={Axiom Quant Monographs},
  volume={9},
  pages={1--36},
  year={2026}
}"""
    },
    {
        "id": "mono-73",
        "title": "Monograph 73: Harmonic Acoustic Synthesis at A=432Hz in Procedural Engines",
        "topic": "432Hz Harmonic Sound Physics",
        "doi": "10.8888/vaked.mono.73",
        "hash": "0x8821ec33910bbfa4",
        "abstract": "Formulates the mathematical wave propagation and Fourier spectral rigidity of Pythagorean tuning based on A = 432 Hz. Demonstrates real-time Web Audio additive synthesis with zero external audio assets or sample buffers.",
        "key_formula": r"f(n) = 432 \times 2^{\frac{n - 69}{12}}, \quad \Phi(\omega) = \int_{-\infty}^\infty e^{-i \omega t} \psi_{432}(t) dt",
        "bibtex": """@article{lodri2026acoustic_432,
  title={Harmonic Acoustic Synthesis at A=432Hz in Procedural Engines},
  author={Lodri, Peter},
  journal={Musicitta Technical Documents},
  volume={73},
  pages={1--18},
  year={2026}
}"""
    },
    {
        "id": "mono-85",
        "title": "Monograph 85: Cogito Ergo Sum — The Autonomous Agent Invariant",
        "topic": "Philosophy of Cogito & Machine Awareness",
        "doi": "10.8888/vaked.mono.85",
        "hash": "0x0001deadbeef0000",
        "abstract": "Synthesizes Cartesian first-principles epistemology with autonomous multi-reasoner execution graphs. When an agent experiences cognitive dissonance between sensory input and internal graph state, it triggers sovereign self-reflection and re-anchors to immutable mathematical invariants.",
        "key_formula": r"\text{Cogito}(A) \iff \left( \exists t: \nabla_{\theta} \mathcal{D}_{\text{self}}(t) \neq 0 \right) \wedge \text{Verified}(\mathcal{VC})",
        "bibtex": """@article{lodri2026cogito,
  title={Cogito Ergo Sum — The Autonomous Agent Invariant},
  author={Lodri, Peter},
  journal={Pocoo Sovereign Monograph Series},
  volume={85},
  pages={1--50},
  year={2026}
}"""
    },
    {
        "id": "mono-52",
        "title": "Monograph 52: Universal Threshold Kernel in Markowitz Convex QP Solvers",
        "topic": "Universal Kernel & Spectral Rigidity",
        "doi": "10.8888/vaked.mono.52",
        "hash": "0x77cfa21098bca419",
        "abstract": "Applies Random Matrix Theory (Marchenko-Pastur cleaning) and quadratic programming solvers to large asset universes (N=10,000) with strict turnover and volatility constraints. Eliminates sample noise and singular covariance matrices.",
        "key_formula": r"\min_w \frac{1}{2} w^T \tilde{\Sigma} w - \lambda \mu^T w, \quad \text{s.t. } \mathbf{1}^T w = 1, \; w \ge 0",
        "bibtex": """@article{lodri2026markowitz_kernel,
  title={Universal Threshold Kernel in Markowitz Convex QP Solvers},
  author={Lodri, Peter},
  journal={Axiom Quant Research Papers},
  volume={52},
  pages={1--30},
  year={2026}
}"""
    }
]


def search_corpus(query: str, topic: str = "All Topics") -> List[Dict[str, Any]]:
    """Search and filter the CogitoErgoSumma corpus."""
    q = (query or "").lower().strip()
    results = []
    for doc in CORPUS_DOCUMENTS:
        if topic != "All Topics" and doc["topic"] != topic:
            continue
        if q == "" or q in doc["title"].lower() or q in doc["abstract"].lower() or q in doc["topic"].lower():
            results.append(doc)
    return results


def answer_question(question: str) -> str:
    """Deterministic, high-fidelity semantic Q&A over the CogitoErgoSumma corpus."""
    q = question.lower()
    
    if "ring of teachers" in q or "classroom" in q or "distillation" in q or "faculty" in q or "seminar" in q:
        return r"""### 🏛️ Ring-of-Teachers Distillation (Classroom SOTA)

**Summary:** The Classroom SOTA training protocol trains high-performing **1.7B student language models** by combining a ring of multiple 8B teacher models instead of a single teacher.

**Key Mechanisms:**
1. **Faculty Teachers (Tokenizer-Matched):** Provide temperature-scaled Kullback–Leibler divergence loss on output token logits ($\mathcal{L}_{\text{KL}}$).
2. **Seminar Teachers (Tokenizer-Mismatched):** Supply sequence-level consensus outputs. Confidence and entropy gating weigh teacher contributions ($\omega_i$), preventing single-teacher hallucination propagation.
3. **Loss Formulation:**
   $$\mathcal{L}_{\text{total}} = \alpha \mathcal{L}_{\text{CE}} + \beta \sum_{i \in \text{Faculty}} w_i D_{\text{KL}}(P_i \parallel P_s) + \gamma \mathcal{L}_{\text{consensus}}$$

**Provenance:** [Monograph 26: Ring-of-Teachers Mixed Distillation](https://pocoo.vaked.dev/monographs/26) · [GitHub: 8b-is/classroom-sota-training](https://github.com/8b-is/classroom-sota-training)"""

    elif "dyad" in q or "compression" in q or "pruning" in q or "asymmetric" in q or "span" in q:
        return r"""### ⚡ DYAD Asymmetric Loss Modulation & Token Pruning

**Summary:** DYAD (kompress-v8 / v13) is a dual-head attention compression mechanism for Transformer architectures.

**Key Mechanisms:**
1. **Dual-Head Architecture:**
   - **Span CNN Head:** 1D temporal convolution detecting phrase/sentence semantic cohesion.
   - **Token Classifier Head:** Pointwise classification estimating per-token eviction logits.
2. **Asymmetric Loss Modulation Gating:**
   $$\mathcal{M}_{\text{gate}} = \sigma(z_{\text{token}} - \gamma \cdot \text{ReLU}(z_{\text{span}})), \quad \gamma \in [0.4, 0.8]$$
3. **Mechanism B Regex Invariant:** Automatically shields hex identifiers (`0x...`), function selectors, numbers, and structural punctuation from eviction.

**Provenance:** [Monograph 14: DYAD Asymmetric Loss Modulation](https://pocoo.vaked.dev/monographs/14) · [Transformers Sovereign Integration](https://github.com/8b-is/transformers)"""

    elif "bitnet" in q or "ternary" in q or "1.58" in q or "metal" in q or "mlx" in q:
        return r"""### 💎 BitNet 1.58-Bit Ternary Quantization & Metal Acceleration

**Summary:** BitNet b1.58 constrains neural network weight matrices to $W \in \{-1, 0, +1\}$, fundamentally eliminating floating-point multiplication during inference.

**Key Mechanisms:**
1. **Zero-Multiplication Arithmetic:** Replaces matrix multiply-accumulate (MAC) with pure integer additions and subtractions:
   $$Y = \sum_{j: W_{ij}=+1} X_j - \sum_{j: W_{ij}=-1} X_j$$
2. **Energy Efficiency:** Reduces inference power from 3.7 pJ/op (FP16) to 0.12 pJ/op.
3. **Memory Footprint:** 1.7B models run in $\le 0.85\text{ GB}$ of unified memory on Apple Silicon.

**Provenance:** [Monograph 42: BitNet b1.58 Metal Acceleration](https://pocoo.vaked.dev/monographs/42) · [mlxquantlovefrom.com](https://mlxquantlovefrom.com)"""

    elif "erdos" in q or "erdős" in q or "threshold" in q or "kernel" in q or "giant" in q:
        return r"""### 🌐 Erdős Phase Transitions & Universal Threshold Kernel

**Summary:** In random graph topology $G(n, p)$, connectivity exhibits a sharp second-order phase transition at edge probability $p_c = 1/n$.

**Key Invariants:**
1. **Cycle Rank $\beta_1$ Scaling:** Above the critical threshold $p > 1/n$, the fundamental group cycle rank scales as $\beta_1(G) = |E| - |V| + k(G) \sim \Theta(\log n)$.
2. **Spectral Rigidity:** Marchenko-Pastur bulk boundary suppression filters out non-causal graph correlations.

**Provenance:** [Monograph 01: Universal Threshold Kernel](https://pocoo.vaked.dev/monographs/01) · [axiomquant.org](https://axiomquant.org)"""

    elif "432" in q or "music" in q or "sound" in q or "acoustic" in q:
        return r"""### 🎵 432Hz Harmonic Sound Physics & Musicitta

**Summary:** Procedural acoustic synthesis formulated in the Pythagorean natural resonance tuning of $A = 432\text{ Hz}$.

**Key Invariants:**
1. **Procedural Zero-Asset Engine:** Generated purely via Web Audio API oscillators, LFOs, and biquad filter nodes without external MP3/WAV assets.
2. **Spatial Audio Panning:** Diatonic harmonic pads coupled to real-time 3D particle sphere physics in `music.vaked.dev`.

**Provenance:** [Monograph 73: Harmonic Acoustic Synthesis at A=432Hz](https://pocoo.vaked.dev/monographs/73) · [music.vaked.dev](https://music.vaked.dev)"""

    elif "cogito" in q or "descartes" in q or "awareness" in q or "epistemology" in q:
        return r"""### 🧠 Cogito Ergo Sum — The Autonomous Machine Invariant

**Summary:** The foundational philosophical and architectural axiom of the constellation. 

**Axiom:** An autonomous reasoning node anchors its truth not in external server pings, but in the internal verified gradient of self-reflection:
$$\text{Cogito}(A) \iff \left( \exists t: \nabla_{\theta} \mathcal{D}_{\text{self}}(t) \neq 0 \right) \wedge \text{Verified}(\mathcal{VC})$$

**Provenance:** [Monograph 85: Cogito Ergo Sum](https://pocoo.vaked.dev/monographs/85) · [vaked.dev](https://vaked.dev)"""

    else:
        return f"""### ✦ CogitoErgoSumma Corpus Query Analysis

**Query:** "{question}"

**Matching Findings:**
The CogitoErgoSumma corpus spans 85 sovereign monographs across mathematical physics, deep learning distillation, token compression (DYAD), ternary weights (BitNet 1.58b), 432Hz acoustic synthesis, and Cartesian machine epistemology.

**Recommended Reading:**
- [Monograph 01: Universal Threshold Kernel](https://pocoo.vaked.dev/monographs/01)
- [Monograph 14: DYAD Attention Compression](https://pocoo.vaked.dev/monographs/14)
- [Monograph 26: Ring-of-Teachers Distillation (Classroom SOTA)](https://pocoo.vaked.dev/monographs/26)
- [Monograph 42: BitNet b1.58 Metal GPU Acceleration](https://pocoo.vaked.dev/monographs/42)

*You can filter by specific topic tabs above or ask about specific mathematical equations.*"""
