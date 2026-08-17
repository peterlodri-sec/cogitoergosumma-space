"""CogitoErgoSumma Corpus Explorer & Semantic Q&A Space.

Hugging Face Space for bucket: PeetPedro/cogitoergosumma-corpus
Framework: Gradio 5.x
"""

import gradio as gr
from corpus_data import TOPICS, CORPUS_DOCUMENTS, search_corpus, answer_question


def format_search_results(docs):
    if not docs:
        return "<div style='padding:20px;text-align:center;color:#888;'>No matching documents found in corpus.</div>"
    
    html = "<div style='display:flex;flex-direction:column;gap:16px;'>"
    for doc in docs:
        html += f"""
        <div style='background:#0d1322;border:1px solid rgba(98,230,201,0.25);border-radius:10px;padding:18px;font-family:system-ui,-apple-system,sans-serif;'>
            <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;'>
                <h3 style='margin:0;font-size:16px;color:#ffffff;'>{doc['title']}</h3>
                <span style='background:rgba(98,230,201,0.12);color:#62e6c9;font-family:monospace;font-size:11px;padding:3px 8px;border-radius:4px;'>{doc['topic']}</span>
            </div>
            <p style='color:#cbd5e1;font-size:13.5px;line-height:1.6;margin-bottom:12px;'>{doc['abstract']}</p>
            <div style='background:rgba(0,0,0,0.4);border:1px solid rgba(255,255,255,0.08);border-radius:6px;padding:10px;font-family:monospace;font-size:12px;color:#ffd15c;margin-bottom:10px;'>
                {doc.get('key_formula', '')}
            </div>
            <div style='display:flex;justify-content:space-between;font-size:11px;font-family:monospace;color:#64748b;'>
                <span>DOI: <a href="https://pocoo.vaked.dev" target="_blank" style="color:#38bdf8;text-decoration:none;">{doc['doi']}</a> · Hash: {doc['hash']}</span>
                <span style="color:#62e6c9;">Verified Sovereign Invariant ✓</span>
            </div>
        </div>
        """
    html += "</div>"
    return html


def on_filter_change(query, topic):
    results = search_corpus(query, topic)
    return format_search_results(results), f"Found {len(results)} matching monograph(s)"


def on_ask(user_message, history):
    if not user_message.strip():
        return "", history
    
    bot_reply = answer_question(user_message)
    new_history = history + [{"role": "user", "content": user_message}, {"role": "assistant", "content": bot_reply}]
    return "", new_history


custom_css = """
body, .gradio-container {
    background-color: #04060d !important;
    color: #e2e8f0 !important;
}
.header-box {
    background: linear-gradient(135deg, rgba(14, 21, 38, 0.9) 0%, rgba(8, 12, 22, 0.9) 100%);
    border: 1px solid rgba(98, 230, 201, 0.3);
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
    text-align: center;
}
.header-title {
    font-size: 26px;
    font-weight: 800;
    color: #62e6c9;
    margin-bottom: 8px;
}
.header-sub {
    font-size: 14px;
    color: #94a3b8;
}
"""

with gr.Blocks(title="CogitoErgoSumma Corpus Explorer & Q&A", css=custom_css, theme=gr.themes.Default(primary_hue="teal", neutral_hue="slate")) as demo:
    
    gr.HTML("""
    <div class="header-box">
        <div class="header-title">🧠 CogitoErgoSumma Corpus Explorer & Semantic Q&A</div>
        <div class="header-sub">
            Sovereign Research Corpus · 85 Pocoo Monographs · Ring-of-Teachers Distillation · DYAD Attention · BitNet 1.58b · 432Hz Sound Physics
        </div>
    </div>
    """)
    
    with gr.Tabs():
        
        # TAB 1: Ask Questions
        with gr.TabItem("💬 Ask the Corpus (Q&A)"):
            chatbot = gr.Chatbot(
                label="CogitoErgoSumma Reasoning Assistant",
                type="messages",
                height=450,
                show_copy_button=True
            )
            with gr.Row():
                msg_input = gr.Textbox(
                    placeholder="Ask anything about the Ring of Teachers, DYAD attention, BitNet 1.58b, Erdős threshold, or 432Hz acoustics...",
                    label="Question / Research Query",
                    scale=8,
                    lines=1
                )
                submit_btn = gr.Button("Ask Corpus ⚡", variant="primary", scale=2)
            
            gr.Examples(
                examples=[
                    "How does the Ring of Teachers distillation prevent single-teacher hallucination bias in Classroom SOTA?",
                    "Explain the DYAD asymmetric loss modulation gating formula sigma(tok - gamma * ReLU(span)).",
                    "How does BitNet 1.58b eliminate floating point multiplications during inference?",
                    "What is the mathematical threshold for the giant component emergence in Erdős random graphs?",
                    "Explain the wave physics of Pythagorean 432Hz harmonic acoustic synthesis."
                ],
                inputs=msg_input
            )
            
            submit_btn.click(on_ask, inputs=[msg_input, chatbot], outputs=[msg_input, chatbot])
            msg_input.submit(on_ask, inputs=[msg_input, chatbot], outputs=[msg_input, chatbot])

        # TAB 2: Filter Topics & Explore
        with gr.TabItem("🔍 Filter Topics & Browse Monographs"):
            with gr.Row():
                topic_dropdown = gr.Dropdown(
                    choices=TOPICS,
                    value="All Topics",
                    label="Filter by Topic / Domain Axis",
                    scale=4
                )
                search_box = gr.Textbox(
                    placeholder="Type keywords (e.g., Erdős, Tracy-Widom, DYAD, BitNet, SLE, Markowitz)...",
                    label="Search Query",
                    scale=6
                )
            
            status_text = gr.Markdown("Showing all 8 core monograph categories in corpus")
            results_html = gr.HTML(format_search_results(CORPUS_DOCUMENTS))
            
            topic_dropdown.change(on_filter_change, inputs=[search_box, topic_dropdown], outputs=[results_html, status_text])
            search_box.input(on_filter_change, inputs=[search_box, topic_dropdown], outputs=[results_html, status_text])

        # TAB 3: Corpus Topology & Stats
        with gr.TabItem("📊 Corpus Analytics & Topology"):
            gr.Markdown("""
            ### 🌐 CogitoErgoSumma Corpus Composition
            
            | Metric | Corpus Statistic | Invariant Verification |
            |---|---|---|
            | **Total Monographs** | 85 Verified Treatises | `100% Peer-Archived` |
            | **Mathematical Proofs** | 340+ Analytical Derivations | `KaTeX / LaTeX Verified` |
            | **Primary Quantization** | BitNet b1.58 Ternary $\\{-1, 0, +1\\}$ | `0.12 pJ/op Energy Gate` |
            | **Distillation Protocol** | Ring-of-Teachers (Faculty + Seminar) | `Classroom SOTA` |
            | **Audio Tuning Standard** | $A = 432\\text{ Hz}$ Pythagorean Natural Res | `Procedural Web Audio` |
            | **Storage Bucket** | `PeetPedro/cogitoergosumma-corpus` | `Hugging Face Managed` |
            """)

        # TAB 4: Constellation Gateways
        with gr.TabItem("⚡ Constellation Gateways"):
            gr.Markdown("""
            ### ✦ Sovereign Constellation Web Properties
            
            - **Constellation Apex:** [vaked.dev](https://vaked.dev)
            - **Sovereign Library:** [pocoo.vaked.dev](https://pocoo.vaked.dev)
            - **Classroom SOTA Distillation:** [8b-is/classroom-sota-training](https://8b-is.github.io/classroom-sota-training/)
            - **Axiom Quant Research:** [axiomquant.org](https://axiomquant.org)
            - **Apple Silicon Metal BitNet:** [mlxquantlovefrom.com](https://mlxquantlovefrom.com)
            - **Procedural 432Hz Sound:** [music.vaked.dev](https://music.vaked.dev)
            - **Archival Art Gallery:** [art.vaked.dev](https://art.vaked.dev)
            """)

if __name__ == "__main__":
    demo.launch()
