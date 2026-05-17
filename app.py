import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
import json
import re

# ─────────────────────────────────────────
# ENV + CLIENT
# ─────────────────────────────────────────
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)
MODEL = "gemini-2.5-flash"

# ─────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────
st.set_page_config(
    page_title="LEXGUARD AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────
# SVG ASSETS — no emoji dependency
# ─────────────────────────────────────────
SHIELD_HEADER = """<svg width="52" height="52" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M32 4L8 14V32C8 45.3 18.4 57.8 32 61C45.6 57.8 56 45.3 56 32V14L32 4Z" fill="#071209" stroke="#00ff88" stroke-width="2.2"/>
  <path d="M32 11L15 19V32C15 42 22.5 51.2 32 54C41.5 51.2 49 42 49 32V19L32 11Z" fill="#030a05" stroke="#00cc66" stroke-width="1.2"/>
  <path d="M26 32.5L30 36.5L39 27" stroke="#00ff88" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""

SHIELD_SIDEBAR = """<svg width="22" height="22" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M32 4L8 14V32C8 45.3 18.4 57.8 32 61C45.6 57.8 56 45.3 56 32V14L32 4Z" fill="#071209" stroke="#00ff88" stroke-width="3"/>
  <path d="M26 32.5L30 36.5L39 27" stroke="#00ff88" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""

SHIELD_EMPTY = """<svg width="88" height="88" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
  <path d="M32 4L8 14V32C8 45.3 18.4 57.8 32 61C45.6 57.8 56 45.3 56 32V14L32 4Z" fill="#071209" stroke="#00ff88" stroke-width="2"/>
  <path d="M32 11L15 19V32C15 42 22.5 51.2 32 54C41.5 51.2 49 42 49 32V19L32 11Z" fill="#030a05" stroke="#00cc66" stroke-width="1.2"/>
  <path d="M26 32.5L30 36.5L39 27" stroke="#00ff88" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""

# ─────────────────────────────────────────
# CSS
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Syne:wght@400;600;800&display=swap');

html, body, [class*="css"] { font-family: 'Syne', sans-serif !important; }
.main { background-color: #06090f !important; }
.block-container { padding: 2rem 2.5rem 4rem !important; max-width: 1200px !important; }

/* Header */
.lex-header {
    display: flex; align-items: center; gap: 18px;
    padding: 12px 0 20px; border-bottom: 1px solid #182030; margin-bottom: 2rem;
}
.lex-logo-text {
    font-family: 'Syne', sans-serif !important;
    font-size: 2rem; font-weight: 800; color: #00ff88;
    letter-spacing: 3px; line-height: 1; text-transform: uppercase;
}
.lex-sub {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.65rem; color: #3a5068; text-transform: uppercase;
    letter-spacing: 3px; margin-top: 6px;
}

/* Metrics */
div[data-testid="stMetric"] {
    background: #0b1220 !important; border: 1px solid #182030 !important;
    border-radius: 10px !important; padding: 16px 20px !important;
}
div[data-testid="stMetric"] label {
    color: #3a5068 !important; font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.62rem !important; text-transform: uppercase !important; letter-spacing: 2px !important;
}
div[data-testid="stMetricValue"] {
    color: #dde8f0 !important; font-family: 'Syne', sans-serif !important;
    font-size: 1.45rem !important; font-weight: 600 !important;
}
div[data-testid="stMetricDelta"] {
    color: #00bb55 !important; font-family: 'JetBrains Mono', monospace !important; font-size: 0.65rem !important;
}

/* Risk badges */
.risk-badge-row { display: flex; gap: 14px; margin: 18px 0 14px; }
.risk-badge {
    flex: 1; border-radius: 10px; padding: 18px 22px;
    font-family: 'JetBrains Mono', monospace; border: 1px solid;
}
.rb-count { font-size: 2.1rem; font-weight: 600; line-height: 1.1; }
.rb-label { font-size: 0.62rem; text-transform: uppercase; letter-spacing: 2px; margin-top: 5px; opacity: 0.65; }
.rb-high  { background: #140707; border-color: #bb2222; color: #ff6666; }
.rb-med   { background: #141000; border-color: #bb7700; color: #ffbb33; }
.rb-low   { background: #061410; border-color: #009944; color: #33dd77; }

/* Verdict pill */
.lex-verdict {
    display: inline-flex; align-items: center; gap: 8px;
    font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; font-weight: 600;
    padding: 7px 20px; border-radius: 999px;
    text-transform: uppercase; letter-spacing: 2.5px; margin-bottom: 16px;
}
.verdict-HIGH   { background: #280606; color: #ff4444; border: 1px solid #bb2222; }
.verdict-MEDIUM { background: #221a00; color: #ffcc22; border: 1px solid #bb7700; }
.verdict-LOW    { background: #061d0e; color: #22ff77; border: 1px solid #009944; }

/* Analysis card */
.lex-card {
    background: #0b1220; border: 1px solid #182030; border-radius: 12px;
    padding: 28px 34px; margin-top: 18px; line-height: 1.85;
    color: #adc0d4; font-size: 0.92rem;
}
.lex-card h2 {
    font-family: 'Syne', sans-serif !important; font-size: 1.05rem !important;
    font-weight: 600 !important; color: #dde8f0 !important;
    margin-top: 1.5rem !important; padding-bottom: 6px !important;
    border-bottom: 1px solid #182030 !important;
}
.lex-card h3 {
    font-family: 'Syne', sans-serif !important; font-size: 0.98rem !important;
    font-weight: 600 !important; color: #c0d4e8 !important; margin-top: 1.2rem !important;
}
.lex-card strong { color: #cddce8 !important; }
.lex-card hr { border-color: #182030 !important; margin: 1.5rem 0 !important; }
.lex-card ul li { margin-bottom: 5px; }
.lex-card p { margin-bottom: 0.7rem; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 2px; background: transparent; border-bottom: 1px solid #182030;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.68rem !important; text-transform: uppercase !important;
    letter-spacing: 2px !important; color: #3a5068 !important;
    padding: 10px 22px !important; border-radius: 8px 8px 0 0 !important;
    background: transparent !important; border: none !important;
}
.stTabs [aria-selected="true"] {
    color: #00ff88 !important; background: #0b1220 !important;
    border-bottom: 2px solid #00ff88 !important;
}

/* Buttons */
.stButton > button {
    font-family: 'JetBrains Mono', monospace !important;
    background: #00ff88 !important; color: #020c04 !important;
    font-size: 0.7rem !important; font-weight: 600 !important;
    text-transform: uppercase !important; letter-spacing: 2px !important;
    border: none !important; border-radius: 7px !important;
    padding: 10px 24px !important; transition: all 0.18s ease !important;
}
.stButton > button:hover {
    background: #00dd77 !important; transform: translateY(-1px) !important;
    box-shadow: 0 4px 18px rgba(0,255,136,0.18) !important;
}

/* Inputs */
.stTextArea textarea, .stTextInput input {
    background: #0b1220 !important; color: #adc0d4 !important;
    border: 1px solid #182030 !important; border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important; font-size: 0.8rem !important;
}
.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: #00ff88 !important; box-shadow: 0 0 0 2px rgba(0,255,136,0.07) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #06090f !important; border-right: 1px solid #182030 !important;
}
section[data-testid="stSidebar"] .block-container { padding: 1.8rem 1.3rem !important; }
.sb-brand {
    display: flex; align-items: center; gap: 9px;
    font-family: 'Syne', sans-serif; font-size: 1.05rem;
    font-weight: 800; color: #00ff88; letter-spacing: 1.5px;
    margin-bottom: 6px;
}
.sb-caption {
    font-family: 'JetBrains Mono', monospace; font-size: 0.66rem;
    color: #3a5068; margin-bottom: 18px; line-height: 1.7;
}
.sb-section {
    font-family: 'JetBrains Mono', monospace; font-size: 0.6rem;
    color: #3a5068; text-transform: uppercase; letter-spacing: 2.5px; margin: 18px 0 7px;
}
.sb-agent-row {
    font-family: 'JetBrains Mono', monospace; font-size: 0.68rem;
    color: #4a6480; line-height: 2.1;
}
.sb-agent-name { color: #7aaac8; }

/* File uploader */
[data-testid="stFileUploadDropzone"] {
    background: #0b1220 !important; border: 1px dashed #182030 !important;
    border-radius: 10px !important;
}

/* Risk bullet list */
.risk-item {
    display: flex; align-items: flex-start; gap: 10px;
    font-family: 'JetBrains Mono', monospace; font-size: 0.8rem;
    color: #7a9ab8; padding: 6px 0; border-bottom: 1px solid #0f1824;
}
.risk-arrow { color: #00aa55; flex-shrink: 0; margin-top: 1px; }

/* Misc */
hr { border-color: #182030 !important; }
.stAlert { border-radius: 8px !important; font-family: 'JetBrains Mono', monospace !important; font-size: 0.75rem !important; }
.stSpinner > div { border-top-color: #00ff88 !important; }
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #06090f; }
::-webkit-scrollbar-thumb { background: #182030; border-radius: 3px; }

/* Section micro-labels */
.micro-label {
    font-family: 'JetBrains Mono', monospace; font-size: 0.62rem;
    color: #3a5068; text-transform: uppercase; letter-spacing: 2.5px; margin-bottom: 8px;
}
.section-title {
    font-family: 'Syne', sans-serif; font-size: 1.05rem; font-weight: 600;
    color: #c8d8e8; margin-bottom: 4px;
}

/* Empty state */
.empty-wrap {
    text-align: center; padding: 80px 40px;
    border: 1px dashed #182030; border-radius: 16px; margin-top: 20px;
}
.empty-title {
    font-family: 'Syne', sans-serif; font-size: 1.55rem; font-weight: 700;
    color: #c0d0de; margin: 18px 0 10px;
}
.empty-sub {
    font-family: 'JetBrains Mono', monospace; font-size: 0.75rem;
    color: #3a5068; line-height: 2;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────
st.markdown(f"""
<div class="lex-header">
    {SHIELD_HEADER}
    <div>
        <div class="lex-logo-text">LEXGUARD</div>
        <div class="lex-sub">AI Rights &amp; Contract Intelligence &nbsp;·&nbsp; Guardian Stack v2</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────
for key, default in [("contract_text", ""), ("analysis_result", None), ("metrics", None)]:
    if key not in st.session_state:
        st.session_state[key] = default

# ─────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div class="sb-brand">{SHIELD_SIDEBAR} LEXGUARD</div>
    <div class="sb-caption">Upload a contract or load the sample to begin.</div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Upload Contract", type=["txt", "pdf"])
    use_sample = st.button("Load Sample Employment Contract", use_container_width=True)

    st.markdown("<hr style='border-color:#182030;margin:16px 0'>", unsafe_allow_html=True)
    st.markdown("""
    <div class="sb-section">Guardian Stack</div>
    <div class="sb-agent-row">
        <span style="color:#2a4060">┣</span> <span class="sb-agent-name">Auditor</span> — clause extraction<br>
        <span style="color:#2a4060">┣</span> <span class="sb-agent-name">Adversary</span> — worst-case reasoning<br>
        <span style="color:#2a4060">┗</span> <span class="sb-agent-name">Translator</span> — plain language
    </div>
    <div class="sb-section">Model</div>
    <div class="sb-agent-row"><span class="sb-agent-name">Gemini 2.5 Flash</span></div>
    <div class="sb-section">Formats</div>
    <div class="sb-agent-row"><span class="sb-agent-name">TXT &nbsp;·&nbsp; PDF</span></div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────
# LOAD CONTRACT
# ─────────────────────────────────────────
if use_sample:
    try:
        with open("samples/employment_contract_mock.txt", "r", encoding="utf-8") as f:
            st.session_state.contract_text = f.read()
        st.session_state.analysis_result = None
        st.session_state.metrics = None
    except FileNotFoundError:
        st.error("Sample file not found: samples/employment_contract_mock.txt")

elif uploaded_file:
    if uploaded_file.name.lower().endswith(".txt"):
        st.session_state.contract_text = uploaded_file.read().decode("utf-8")
    elif uploaded_file.name.lower().endswith(".pdf"):
        try:
            import fitz
            doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
            st.session_state.contract_text = "\n".join(p.get_text() for p in doc)
        except ImportError:
            st.error("PDF support requires PyMuPDF. Add pymupdf to requirements.txt")
    st.session_state.analysis_result = None
    st.session_state.metrics = None

# ─────────────────────────────────────────
# PROMPTS
# ─────────────────────────────────────────
METRICS_PROMPT = """You are a contract risk classifier. Analyze the contract and return ONLY valid JSON — no markdown, no backticks, no explanation.

Return exactly this structure:
{{
  "overall_risk": "HIGH",
  "high_count": 3,
  "medium_count": 2,
  "low_count": 4,
  "top_risks": [
    "Risk description 1 in max 12 words",
    "Risk description 2 in max 12 words",
    "Risk description 3 in max 12 words"
  ]
}}

Rules: overall_risk = HIGH, MEDIUM, or LOW. Counts = integers. Exactly 3 top_risks.

CONTRACT:
{contract}"""

GUARDIAN_PROMPT = """You are LEXGUARD, an AI contract intelligence system powered by the Guardian Stack.

Analyze this contract through three specialized AI legal agents.

━━━ AGENT 1: THE AUDITOR ━━━
Role: Systematic clause extraction and classification
- Identify every clause creating obligation, liability, restriction, or rights transfer
- For each clause: cite the section, name the type, assign severity 1-10
- Focus on: non-compete, IP transfer, arbitration, auto-renewal, termination, data collection

━━━ AGENT 2: THE ADVERSARY ━━━
Role: Hostile legal reasoning — worst-faith interpretation
- Describe exactly how each clause could be weaponized against the signer
- Quantify financial exposure where possible
- Compare to industry norms — flag if MORE restrictive than standard

━━━ AGENT 3: THE TRANSLATOR ━━━
Role: Plain-language explainability for non-lawyers
- Explain each finding as if talking directly to the person about to sign
- Cover: daily impact, what you could lose, what to request
- Give one specific negotiable alternative wording per high-risk clause

━━━ OUTPUT FORMAT ━━━

## Overall Risk Assessment
[One paragraph synthesizing the contract's risk profile]

## Key Risks
- [Risk 1]
- [Risk 2]
- [Risk 3]

---

## Detailed Findings

### [🔴/🟡/🟢] [Clause Name] — Section [X]
**Risk Level:** HIGH / MEDIUM / LOW | **Severity:** X/10 | **Type:** [Clause Type]

**Auditor's Finding**
[What the clause creates — obligations, restrictions, rights transfers]

**Adversary's Analysis**
[How it could be weaponized. Worst-case. Financial exposure. Industry comparison.]

**Translator's Explanation**
[Plain English: what this means for you]

**Negotiation Recommendation**
[Specific wording change or red line to request]

---

## Risk Synthesis
[Final verdict: top 3 priorities to negotiate before signing]

CONTRACT:
{contract}"""

SCENARIO_PROMPT = """You are LEXGUARD's legal scenario simulator.

Based on the contract below, analyze this specific scenario.

SCENARIO: {scenario}

## Direct Answer
[Clear, direct answer]

## Legal Basis
[Which clause(s) govern this — cite section numbers]

## Risk Exposure
[What the person stands to lose: financial, legal, professional]

## Likely Outcome
[Most probable result based on the contract language]

## Recommended Action
[What to do or negotiate before this situation arises]

Ground every point in the contract text. Be specific, not generic.

CONTRACT:
{contract}"""

# ─────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────
def parse_metrics(text: str) -> dict:
    try:
        return json.loads(text.strip())
    except Exception:
        pass
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except Exception:
            pass
    return {"overall_risk": "UNKNOWN", "high_count": "?", "medium_count": "?", "low_count": "?", "top_risks": []}

def render_verdict(risk: str):
    dot = {"HIGH": "#ff3333", "MEDIUM": "#ffbb22", "LOW": "#22ee66"}.get(risk, "#22ee66")
    cls = f"verdict-{risk}" if risk in ("HIGH", "MEDIUM", "LOW") else "verdict-LOW"
    st.markdown(
        f'<span class="lex-verdict {cls}">'
        f'<span style="width:7px;height:7px;border-radius:50%;background:{dot};display:inline-block"></span>'
        f'Overall Risk: {risk}</span>',
        unsafe_allow_html=True
    )

# ─────────────────────────────────────────
# MAIN DASHBOARD
# ─────────────────────────────────────────
if st.session_state.contract_text:
    contract_text = st.session_state.contract_text[:14000]

    c1, c2, c3, c4 = st.columns(4)
    with c1: st.metric("System", "Online", "Gemini 2.5 Flash")
    with c2: st.metric("Mode", "Adversarial", "3-Agent Stack")
    with c3: st.metric("Words", f"{len(contract_text.split()):,}", "Loaded")
    with c4: st.metric("Characters", f"{len(contract_text):,}", "Analyzed")

    st.markdown("<hr style='border-color:#182030;margin:1.5rem 0'>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        "  Document View  ",
        "  Guardian Analysis  ",
        "  Scenario Simulator  "
    ])

    # ── TAB 1
    with tab1:
        st.markdown('<p class="micro-label">Contract Source Text</p>', unsafe_allow_html=True)
        st.text_area("contract", contract_text, height=440, label_visibility="collapsed")

    # ── TAB 2
    with tab2:
        st.markdown('<p class="section-title">Guardian Stack — Multi-Agent Risk Analysis</p>', unsafe_allow_html=True)
        st.markdown('<p class="micro-label">Auditor &nbsp;·&nbsp; Adversary &nbsp;·&nbsp; Translator</p>', unsafe_allow_html=True)

        if st.button("Run Guardian Analysis"):
            with st.spinner("Auditor scanning clauses..."):
                try:
                    r = client.models.generate_content(
                        model=MODEL,
                        contents=METRICS_PROMPT.format(contract=contract_text[:6000])
                    )
                    st.session_state.metrics = parse_metrics(r.text)
                except Exception as e:
                    st.session_state.metrics = {}
                    st.warning(f"Metrics error: {e}")

            with st.spinner("Adversary reasoning about worst-case scenarios..."):
                try:
                    r2 = client.models.generate_content(
                        model=MODEL,
                        contents=GUARDIAN_PROMPT.format(contract=contract_text)
                    )
                    st.session_state.analysis_result = r2.text
                except Exception as e:
                    st.error(f"Analysis error: {e}")

        if st.session_state.metrics or st.session_state.analysis_result:
            m = st.session_state.metrics or {}
            render_verdict(m.get("overall_risk", "UNKNOWN"))

            st.markdown(f"""
            <div class="risk-badge-row">
                <div class="risk-badge rb-high">
                    <div class="rb-count">{m.get('high_count','?')}</div>
                    <div class="rb-label">High Risk Clauses</div>
                </div>
                <div class="risk-badge rb-med">
                    <div class="rb-count">{m.get('medium_count','?')}</div>
                    <div class="rb-label">Medium Risk Clauses</div>
                </div>
                <div class="risk-badge rb-low">
                    <div class="rb-count">{m.get('low_count','?')}</div>
                    <div class="rb-label">Standard Clauses</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            top = m.get("top_risks", [])
            if top:
                st.markdown('<p class="micro-label" style="margin-top:16px">Key Risks Identified</p>', unsafe_allow_html=True)
                for r in top:
                    st.markdown(f'<div class="risk-item"><span class="risk-arrow">›</span>{r}</div>', unsafe_allow_html=True)
                st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

            if st.session_state.analysis_result:
                st.markdown('<div class="lex-card">', unsafe_allow_html=True)
                st.markdown(st.session_state.analysis_result)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('<p class="micro-label" style="color:#009944;margin-top:10px">Analysis complete</p>', unsafe_allow_html=True)

    # ── TAB 3
    with tab3:
        st.markdown('<p class="section-title">Legal Scenario Simulator</p>', unsafe_allow_html=True)
        st.markdown('<p class="micro-label">Ask what happens under specific conditions in this contract</p>', unsafe_allow_html=True)

        st.markdown('<p class="micro-label" style="margin-top:16px">Quick scenarios</p>', unsafe_allow_html=True)

        sc1, sc2, sc3, sc4 = st.columns(4)
        quick = ""
        with sc1:
            if st.button("Resign after 6 months", use_container_width=True):
                quick = "What happens if I resign after 6 months?"
        with sc2:
            if st.button("Start a side project", use_container_width=True):
                quick = "Can I freelance or run a side project while employed here?"
        with sc3:
            if st.button("Terminated without cause", use_container_width=True):
                quick = "What are my rights if the company terminates me without cause?"
        with sc4:
            if st.button("IP created at home", use_container_width=True):
                quick = "Who owns IP I create on my own time, outside work hours?"

        scenario_input = st.text_input(
            "Or type your own",
            value=quick,
            placeholder="e.g. What if I join a competitor after leaving?"
        )

        if st.button("Simulate Outcome"):
            if not scenario_input.strip():
                st.warning("Please enter a scenario question.")
            else:
                with st.spinner("Analyzing legal consequences..."):
                    try:
                        sim = client.models.generate_content(
                            model=MODEL,
                            contents=SCENARIO_PROMPT.format(
                                scenario=scenario_input,
                                contract=contract_text
                            )
                        )
                        st.markdown('<div class="lex-card">', unsafe_allow_html=True)
                        st.markdown(sim.text)
                        st.markdown('</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"Simulation error: {e}")

# ─────────────────────────────────────────
# EMPTY STATE
# ─────────────────────────────────────────
else:
    st.markdown(f"""
    <div class="empty-wrap">
        {SHIELD_EMPTY}
        <div class="empty-title">Ready to analyze your contract</div>
        <div class="empty-sub">
            Upload a TXT or PDF contract from the sidebar<br>
            or load the sample employment contract<br>
            to see the Guardian Stack in action
        </div>
    </div>
    """, unsafe_allow_html=True)