"""
Kaabe v4 — Academic AI Platform (كعبه)
Fast · Bilingual EN/AR · Real Word/PPTX output
Zero external packages — streamlit + requests only
"""
import streamlit as st
import requests, json, re, base64, io, zipfile, random

st.set_page_config(page_title="Kaabe — Academic AI", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&family=Amiri:wght@400;700&display=swap');

/* ── Reset & Base ── */
*{box-sizing:border-box;margin:0;padding:0;}
html,body,[class*=css]{
  font-family:'Inter',sans-serif;
  background:#020409!important;
  color:#e2e8f8!important;
}
.stApp{background:#020409!important;}
#MainMenu,footer,header{visibility:hidden;}

/* ── Sidebar ── */
section[data-testid=stSidebar]{
  background:linear-gradient(180deg,#05080f 0%,#040710 100%)!important;
  border-right:1px solid rgba(99,102,241,.15)!important;
}
section[data-testid=stSidebar] *{color:#8899cc!important;}
section[data-testid=stSidebar] h3{
  color:#c7d2fe!important;font-size:.78rem!important;
  text-transform:uppercase;letter-spacing:.12em;
  font-weight:700!important;
}

/* ── API Key hidden input ── */
.api-wrap{
  background:rgba(99,102,241,.06);
  border:1px solid rgba(99,102,241,.2);
  border-radius:10px;padding:.6rem .8rem;
  margin:.4rem 0;
}
.api-wrap input{
  background:transparent!important;border:none!important;
  font-size:.85rem!important;letter-spacing:.08em!important;
}
.api-status{
  display:flex;align-items:center;gap:6px;
  font-size:.72rem;color:#6366f1;margin-top:.3rem;
}

/* ── Hero Banner ── */
.hero-banner{
  background:linear-gradient(135deg,#0d1117 0%,#0f172a 40%,#0d1117 100%);
  border:1px solid rgba(99,102,241,.25);
  border-radius:20px;padding:0;margin-bottom:1.4rem;
  overflow:hidden;position:relative;
}
.hero-banner::before{
  content:'';position:absolute;top:-60px;right:-60px;
  width:300px;height:300px;border-radius:50%;
  background:radial-gradient(circle,rgba(99,102,241,.12) 0%,transparent 70%);
  pointer-events:none;
}
.hero-banner::after{
  content:'';position:absolute;bottom:-80px;left:20px;
  width:250px;height:250px;border-radius:50%;
  background:radial-gradient(circle,rgba(16,185,129,.07) 0%,transparent 70%);
  pointer-events:none;
}
.hero-inner{
  display:flex;align-items:center;gap:0;position:relative;z-index:1;
}
.hero-left{
  padding:2rem 2.2rem;flex:1;
}
.hero-badge{
  display:inline-flex;align-items:center;gap:6px;
  background:rgba(99,102,241,.15);border:1px solid rgba(99,102,241,.3);
  border-radius:20px;padding:4px 12px;font-size:.7rem;
  color:#818cf8;font-weight:600;letter-spacing:.05em;
  text-transform:uppercase;margin-bottom:.9rem;
}
.hero-badge span{
  width:6px;height:6px;border-radius:50%;
  background:#10b981;animation:pulse 2s infinite;
  display:inline-block;
}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1);}50%{opacity:.5;transform:scale(.8);}}
.hero-title{
  font-family:'Space Grotesk',sans-serif;
  font-size:2.4rem;font-weight:700;
  background:linear-gradient(135deg,#fff 0%,#c7d2fe 50%,#818cf8 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
  background-clip:text;line-height:1.1;margin-bottom:.3rem;
}
.hero-arabic{
  font-family:'Amiri',serif;font-size:1.1rem;
  color:#6366f1;direction:rtl;margin-bottom:.5rem;
}
.hero-desc{font-size:.83rem;color:#475569;line-height:1.6;}
.hero-right-panel{
  width:220px;flex-shrink:0;
  background:rgba(99,102,241,.06);
  border-left:1px solid rgba(99,102,241,.12);
  padding:1.5rem 1.2rem;align-self:stretch;
  display:flex;flex-direction:column;gap:.5rem;justify-content:center;
}
.stat-chip{
  background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);
  border-radius:8px;padding:.45rem .7rem;
  font-size:.72rem;color:#64748b;
}
.stat-chip b{color:#e2e8f8;display:block;font-size:.8rem;margin-bottom:1px;}

/* ── Tool Nav ── */
.tool-nav-wrap{
  display:flex;gap:4px;background:#05080f;
  border:1px solid rgba(99,102,241,.15);
  border-radius:14px;padding:5px;margin-bottom:1.4rem;
  flex-wrap:wrap;
}

/* ── Cards ── */
.glass-card{
  background:rgba(255,255,255,.025);
  border:1px solid rgba(255,255,255,.06);
  border-radius:14px;padding:1.2rem 1.4rem;
  margin-bottom:.9rem;backdrop-filter:blur(10px);
}
.glass-card:hover{border-color:rgba(99,102,241,.25);}
.card-label{
  font-size:.68rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.1em;color:#6366f1;margin-bottom:.6rem;
  display:flex;align-items:center;gap:6px;
}
.card-label::before{content:'';display:inline-block;width:3px;height:14px;background:#6366f1;border-radius:2px;}

/* ── MCQ ── */
.mcq-wrap{
  background:rgba(255,255,255,.02);
  border:1px solid rgba(255,255,255,.06);
  border-radius:12px;padding:1.1rem 1.2rem;margin-bottom:.8rem;
  transition:border-color .2s;
}
.mcq-wrap:hover{border-color:rgba(99,102,241,.3);}
.mcq-q{font-weight:600;font-size:.92rem;color:#e2e8f8;margin-bottom:.55rem;line-height:1.5;}
.mcq-ar{font-family:'Amiri',serif;font-size:.95rem;color:#6366f1;direction:rtl;text-align:right;margin-bottom:.45rem;}
.mcq-opt{
  display:flex;align-items:flex-start;gap:10px;
  padding:.32rem .5rem;border-radius:7px;font-size:.84rem;
  color:#64748b;margin-bottom:3px;border:1px solid transparent;
  transition:all .15s;
}
.mcq-opt.ok{background:rgba(16,185,129,.08);border-color:rgba(16,185,129,.25);color:#34d399;}
.mcq-ltr{font-family:'Space Grotesk',sans-serif;font-weight:700;color:#6366f1;min-width:18px;}
.mcq-exp{
  background:rgba(99,102,241,.08);
  border-left:3px solid #6366f1;
  border-radius:0 8px 8px 0;padding:.5rem .8rem;
  font-size:.78rem;color:#818cf8;margin-top:.5rem;
}

/* ── Flashcard ── */
.fc{
  background:linear-gradient(135deg,rgba(99,102,241,.08),rgba(16,185,129,.05));
  border:1px solid rgba(99,102,241,.2);
  border-radius:16px;padding:2rem;text-align:center;
  min-height:185px;display:flex;flex-direction:column;
  align-items:center;justify-content:center;
  margin-bottom:1rem;cursor:pointer;
  transition:all .25s;position:relative;overflow:hidden;
}
.fc::before{
  content:'';position:absolute;top:0;left:0;right:0;height:2px;
  background:linear-gradient(90deg,#6366f1,#10b981);
}
.fc:hover{border-color:rgba(99,102,241,.5);transform:translateY(-3px);
  box-shadow:0 12px 40px rgba(99,102,241,.15);}
.fc-lbl{font-size:.65rem;color:#6366f1;text-transform:uppercase;
  letter-spacing:.14em;margin-bottom:.7rem;font-weight:700;}
.fc-txt{font-size:1.05rem;font-weight:600;color:#e2e8f8;line-height:1.55;}
.fc-ar{font-family:'Amiri',serif;font-size:1rem;color:#818cf8;
  direction:rtl;margin-top:.6rem;}

/* ── Summary ── */
.sum-s{
  background:rgba(255,255,255,.02);
  border:1px solid rgba(255,255,255,.06);
  border-radius:12px;padding:1.1rem 1.2rem;margin-bottom:.7rem;
  border-left:3px solid #6366f1;
}
.sum-h{
  font-family:'Space Grotesk',sans-serif;
  font-size:.92rem;font-weight:700;color:#818cf8;margin-bottom:.4rem;
}
.sum-ar{font-family:'Amiri',serif;font-size:.95rem;color:#6366f1;
  direction:rtl;text-align:right;margin-bottom:.35rem;}
.sum-txt{font-size:.84rem;color:#64748b;line-height:1.75;}
.kterm{
  display:inline-block;
  background:rgba(99,102,241,.12);
  border:1px solid rgba(99,102,241,.25);
  border-radius:6px;padding:3px 10px;font-size:.76rem;
  color:#818cf8;margin:2px 3px;font-weight:500;
}
.audio-btn{
  display:inline-flex;align-items:center;gap:8px;
  background:linear-gradient(135deg,#6366f1,#8b5cf6);
  border:none;border-radius:25px;padding:.45rem 1.1rem;
  font-size:.78rem;font-weight:600;color:#fff;cursor:pointer;
  transition:all .2s;box-shadow:0 4px 15px rgba(99,102,241,.3);
}
.audio-btn:hover{transform:translateY(-1px);box-shadow:0 6px 20px rgba(99,102,241,.4);}

/* ── Exam ── */
.exam-sec{
  background:linear-gradient(90deg,rgba(99,102,241,.12),rgba(99,102,241,.04));
  border:1px solid rgba(99,102,241,.2);
  border-left:3px solid #6366f1;
  border-radius:8px;padding:.55rem 1rem;
  font-family:'Space Grotesk',sans-serif;font-size:.87rem;
  font-weight:700;color:#c7d2fe;margin:.8rem 0 .5rem;
}
.exam-q{
  padding:.45rem 0;border-bottom:1px solid rgba(255,255,255,.05);
  font-size:.87rem;color:#cbd5e1;line-height:1.55;
}
.exam-qn{color:#6366f1;font-weight:700;margin-right:6px;}
.mktag{
  float:right;background:rgba(99,102,241,.12);
  border:1px solid rgba(99,102,241,.2);border-radius:20px;
  padding:1px 8px;font-size:.7rem;color:#818cf8;
}
.ans-ln{
  border-bottom:1px dashed rgba(99,102,241,.2);
  height:24px;margin:.28rem 0;
}

/* ── Quiz ── */
.quiz-q{
  background:rgba(255,255,255,.02);
  border:1px solid rgba(255,255,255,.07);
  border-radius:12px;padding:1.1rem 1.2rem;
  margin-bottom:.8rem;
}
.quiz-opt{
  display:flex;align-items:center;gap:10px;
  padding:.38rem .6rem;border-radius:8px;
  font-size:.86rem;color:#64748b;
  margin-bottom:4px;border:1px solid transparent;
  cursor:pointer;transition:all .15s;
}
.quiz-opt.selected{background:rgba(99,102,241,.12);border-color:rgba(99,102,241,.3);color:#c7d2fe;}
.quiz-opt.correct{background:rgba(16,185,129,.1);border-color:rgba(16,185,129,.3);color:#34d399;}
.quiz-opt.wrong{background:rgba(239,68,68,.08);border-color:rgba(239,68,68,.25);color:#f87171;}
.score-card{
  background:linear-gradient(135deg,rgba(99,102,241,.15),rgba(16,185,129,.1));
  border:1px solid rgba(99,102,241,.3);border-radius:16px;
  padding:2rem;text-align:center;margin:1rem 0;
}
.score-num{
  font-family:'Space Grotesk',sans-serif;font-size:3.5rem;
  font-weight:700;
  background:linear-gradient(135deg,#6366f1,#10b981);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
  background-clip:text;
}
.score-label{font-size:.85rem;color:#64748b;margin-top:.3rem;}

/* ── Chat ── */
.qmsg{padding:.75rem 1rem;border-radius:10px;margin-bottom:.55rem;
  font-size:.87rem;line-height:1.65;}
.quser{background:rgba(99,102,241,.1);border:1px solid rgba(99,102,241,.2);
  color:#c7d2fe;text-align:right;}
.qai{background:rgba(255,255,255,.025);border:1px solid rgba(255,255,255,.07);color:#94a3b8;}
.qlbl{font-size:.65rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.1em;color:#6366f1;margin-bottom:.25rem;}

/* ── Progress ── */
.pb{background:rgba(255,255,255,.06);border-radius:6px;height:3px;overflow:hidden;margin:.35rem 0;}
.pf{height:100%;border-radius:6px;background:linear-gradient(90deg,#6366f1,#10b981);transition:width .3s ease;}

/* ── Info boxes ── */
.sbox{
  background:rgba(99,102,241,.06);
  border:1px solid rgba(99,102,241,.15);
  border-radius:10px;padding:.9rem 1rem;
  font-size:.79rem;color:#475569;line-height:1.7;
}
.sbox b{color:#c7d2fe;}

/* ── Streamlit overrides ── */
div[data-testid="stExpander"]{
  background:rgba(255,255,255,.02)!important;
  border:1px solid rgba(255,255,255,.06)!important;
  border-radius:10px!important;
}
.stButton>button{
  font-family:'Inter',sans-serif!important;
  font-weight:500!important;border-radius:8px!important;
  transition:all .2s!important;
}
.stButton>button:hover{transform:translateY(-1px)!important;}
button[kind="primary"]{
  background:linear-gradient(135deg,#4f46e5,#6366f1)!important;
  border:none!important;
  box-shadow:0 4px 15px rgba(99,102,241,.3)!important;
}
.stTextInput>div>div input,
.stTextArea textarea,
.stSelectbox>div>div,
.stNumberInput>div>div>input{
  background:rgba(255,255,255,.04)!important;
  border:1px solid rgba(255,255,255,.08)!important;
  border-radius:8px!important;
  color:#e2e8f8!important;
  font-family:'Inter',sans-serif!important;
}
.stSlider>div>div>div>div{background:#6366f1!important;}
.stRadio>div{gap:.4rem!important;}
.stCheckbox label{font-size:.84rem!important;}
</style>
""", unsafe_allow_html=True)

# ── THEMES ────────────────────────────────────────────────────
THEMES = {
    "Academic Dark":   {"bg":"0F1729","tb":"1E293B","ac":"60A5FA","tx":"F8FAFC","su":"94A3B8","bx":"182538","mn":"93C5FD"},
    "Royal Blue":      {"bg":"0A1940","tb":"0F2850","ac":"3B82F6","tx":"FFFFFF","su":"93C5FD","bx":"143264","mn":"BAE6FD"},
    "Forest Scholar":  {"bg":"0A1A0A","tb":"142E14","ac":"4ADE80","tx":"F0FDF4","su":"86EFAC","bx":"143214","mn":"BBF7D0"},
    "Executive White": {"bg":"FFFFFF","tb":"EFF6FF","ac":"1D4ED8","tx":"0F172A","su":"475569","bx":"F1F5F9","mn":"1E40AF"},
    "Crimson Power":   {"bg":"140505","tb":"280A0A","ac":"EF4444","tx":"FEF2F2","su":"FCA5A5","bx":"280A0A","mn":"FECACA"},
    "Purple Scholar":  {"bg":"0F0A1A","tb":"1E1040","ac":"A855F7","tx":"FAF5FF","su":"D8B4FE","bx":"1A1035","mn":"E9D5FF"},
    "Teal Modern":     {"bg":"021B1F","tb":"083344","ac":"06B6D4","tx":"ECFEFF","su":"67E8F9","bx":"0E3A45","mn":"A5F3FC"},
    "Gold Prestige":   {"bg":"1A1400","tb":"2D2200","ac":"F59E0B","tx":"FFFBEB","su":"FCD34D","bx":"2A1F00","mn":"FDE68A"},
}

# Two static dicts — picked at runtime based on ar_only
SECTION_TYPES_EN = {
    "mcq":          "MCQ (Multiple Choice)",
    "true_false":   "True / False",
    "short_answer": "Short Answer",
    "long_answer":  "Long Answer / Essay",
    "calculation":  "Calculation",
    "fill_blank":   "Fill in the Blank",
    "matching":     "Matching",
    "case_study":   "Case Study",
}
SECTION_TYPES_AR = {
    "mcq":          "اختيار من متعدد",
    "true_false":   "صح أو خطأ",
    "short_answer": "إجابة قصيرة",
    "long_answer":  "إجابة مطولة",
    "calculation":  "حساب ومسائل",
    "fill_blank":   "أكمل الفراغ",
    "matching":     "مطابقة",
    "case_study":   "دراسة حالة",
}

# ── GEMINI — fast, single best model first ────────────────────
def call_gemini(api_key, prompt, pdf_b64=None, tokens=3500, json_mode=True):
    """Tries 5 models in order. Auto-retries on 404 and 429 rate limits."""
    MODELS = [
        "gemini-2.5-flash",
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-2.5-flash-lite",
    ]
    parts = []
    if pdf_b64:
        parts.append({"inline_data": {"mime_type": "application/pdf", "data": pdf_b64}})
    parts.append({"text": prompt})
    cfg = {"temperature": 0.1, "maxOutputTokens": tokens}
    if json_mode:
        cfg["responseMimeType"] = "application/json"
    last_err = ""
    for model in MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        try:
            r = requests.post(
                url,
                json={"contents": [{"parts": parts}], "generationConfig": cfg},
                timeout=60
            )
        except requests.exceptions.Timeout:
            raise ValueError("⏱️ Request timed out. Try a shorter PDF or fewer questions.")
        except requests.exceptions.ConnectionError:
            raise ValueError("🌐 No internet connection.")
        if r.status_code == 200:
            try:
                return r.json()["candidates"][0]["content"]["parts"][0]["text"]
            except (KeyError, IndexError):
                raise ValueError("Unexpected API response format.")
        elif r.status_code == 404:
            last_err = f"Model {model} not found"
            continue
        elif r.status_code == 429:
            # Auto-retry on next model instead of crashing
            last_err = f"Rate limit on {model}"
            continue
        elif r.status_code == 403:
            raise ValueError("🔑 Invalid API key. Get your free key at aistudio.google.com/app/apikey")
        elif r.status_code == 400:
            raise ValueError("📄 PDF may be too large. Try a document under 5MB.")
        else:
            last_err = f"Error {r.status_code}"
            continue
    raise ValueError(
        f"All Gemini models are busy or unavailable. Last: {last_err}\n\n"
        f"✅ Try this:\n"
        f"• Wait 60 seconds and click Generate again\n"
        f"• Reduce number of slides/questions in sidebar\n"
        f"• The free tier allows 15 requests per minute"
    )

# ── JSON REPAIR ────────────────────────────────────────────────
def safe_parse(raw: str) -> dict:
    t = raw.strip()
    t = re.sub(r"^```(?:json)?", "", t).strip()
    t = re.sub(r"```$", "", t).strip()
    s = t.find("{"); e = t.rfind("}") + 1
    if s == -1: raise ValueError("No JSON found in AI response. Click Generate again.")
    c = t[s:e]
    # fix literal newlines in strings
    r2 = []; in_s = False; esc = False
    for ch in c:
        if esc: r2.append(ch); esc = False; continue
        if ch == "\\" and in_s: esc = True; r2.append(ch); continue
        if ch == '"': in_s = not in_s; r2.append(ch); continue
        if in_s and ch in "\n\r": r2.append(" "); continue
        r2.append(ch)
    c = "".join(r2)
    c = re.sub(r",\s*([\}\]])", r"\1", c)
    c = re.sub(r'(?<!\\)\\([^"\\/bfnrtu])', r' ', c)
    try: return json.loads(c)
    except:
        # close unclosed structures
        stk = []; in_s = False; esc = False
        for ch in c:
            if esc: esc = False; continue
            if ch == "\\" and in_s: esc = True; continue
            if ch == '"': in_s = not in_s; continue
            if not in_s:
                if ch in "{[": stk.append("}" if ch == "{" else "]")
                elif ch in "}]" and stk and stk[-1] == ch: stk.pop()
        c = c + "".join(reversed(stk))
        c = re.sub(r",\s*([\}\]])", r"\1", c)
        try: return json.loads(c)
        except: raise ValueError("Could not parse AI response. Click Generate again.")

# ══════════════════════════════════════════════════════════════
# WORD DOCX BUILDER — zero external packages
# ══════════════════════════════════════════════════════════════
def we(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;")

def build_docx(body_xml: str) -> bytes:
    CT = "application/vnd.openxmlformats-officedocument"
    content_types = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml"  ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="{CT}.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml"   ContentType="{CT}.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="{CT}.wordprocessingml.settings+xml"/>
</Types>"""
    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""
    doc_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles"   Target="styles.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
</Relationships>"""
    styles = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults><w:rPrDefault><w:rPr>
    <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Amiri"/>
    <w:sz w:val="24"/><w:szCs w:val="24"/>
  </w:rPr></w:rPrDefault></w:docDefaults>
  <w:style w:type="paragraph" w:styleId="Normal">
    <w:name w:val="Normal"/>
    <w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="H1">
    <w:name w:val="heading 1"/>
    <w:pPr><w:spacing w:before="240" w:after="120"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="36"/><w:color w:val="1D3461"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="H2">
    <w:name w:val="heading 2"/>
    <w:pPr><w:spacing w:before="200" w:after="80"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="28"/><w:color w:val="1E4D8C"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="AR">
    <w:name w:val="Arabic"/>
    <w:pPr><w:bidi/><w:jc w:val="right"/><w:spacing w:after="80"/></w:pPr>
    <w:rPr><w:rFonts w:ascii="Amiri" w:hAnsi="Amiri" w:cs="Amiri"/>
    <w:sz w:val="24"/><w:szCs w:val="24"/><w:color w:val="1E3A5F"/></w:rPr>
  </w:style>
</w:styles>"""
    settings = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:defaultTabStop w:val="720"/>
</w:settings>"""
    document = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>{body_xml}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080"/>
    </w:sectPr>
  </w:body>
</w:document>"""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types)
        z.writestr("_rels/.rels", rels)
        z.writestr("word/document.xml", document)
        z.writestr("word/_rels/document.xml.rels", doc_rels)
        z.writestr("word/styles.xml", styles)
        z.writestr("word/settings.xml", settings)
    buf.seek(0)
    return buf.read()

def wp(text, bold=False, italic=False, sz=24, color=None, align="left", after=120, indent=0, rtl=False, font=None):
    b = "<w:b/>" if bold else ""
    i = "<w:i/>" if italic else ""
    co = f'<w:color w:val="{color}"/>' if color else ""
    fn_tag = f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>' if font else ""
    rt = "<w:rtl/>" if rtl else ""
    bidi = "<w:bidi/>" if rtl else ""
    alg = {"left":"left","center":"center","right":"right","justify":"both"}.get(align,"left")
    ind_tag = f'<w:ind w:left="{indent}"/>' if indent else ""
    return (f'<w:p><w:pPr><w:jc w:val="{alg}"/><w:spacing w:after="{after}"/>{ind_tag}{bidi}</w:pPr>'
            f'<w:r><w:rPr>{b}{i}{co}{fn_tag}{rt}<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>'
            f'<w:t xml:space="preserve">{we(text)}</w:t></w:r></w:p>')

def wp_ar(text, sz=24, color="1E3A5F", after=100):
    return (f'<w:p><w:pPr><w:bidi/><w:jc w:val="right"/><w:spacing w:after="{after}"/></w:pPr>'
            f'<w:r><w:rPr><w:rFonts w:ascii="Amiri" w:hAnsi="Amiri" w:cs="Amiri"/>'
            f'<w:rtl/><w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/><w:color w:val="{color}"/></w:rPr>'
            f'<w:t xml:space="preserve">{we(text)}</w:t></w:r></w:p>')

def wp_runs(runs, align="left", after=120, indent=0):
    alg = {"left":"left","center":"center","right":"right"}.get(align,"left")
    ind_tag = f'<w:ind w:left="{indent}"/>' if indent else ""
    xml = ""
    for r in runs:
        b = "<w:b/>" if r.get("b") else ""
        i = "<w:i/>" if r.get("i") else ""
        sz = r.get("sz", 22)
        rc2 = r.get("co","")
        co = f'<w:color w:val="{rc2}"/>' if rc2 else ""
        fn = r.get("fn","")
        fn_tag = f'<w:rFonts w:ascii="{fn}" w:hAnsi="{fn}" w:cs="{fn}"/>' if fn else ""
        rt = "<w:rtl/>" if r.get("rtl") else ""
        xml += (f'<w:r><w:rPr>{b}{i}{co}{fn_tag}{rt}'
                f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>'
                f'<w:t xml:space="preserve">{we(r.get("t",""))}</w:t></w:r>')
    return f'<w:p><w:pPr><w:jc w:val="{alg}"/><w:spacing w:after="{after}"/>{ind_tag}</w:pPr>{xml}</w:p>'

def wempty(n=1):
    return '<w:p><w:pPr><w:spacing w:after="0"/></w:pPr></w:p>' * n

def whr(col="2563EB"):
    return (f'<w:p><w:pPr><w:pBdr>'
            f'<w:bottom w:val="single" w:sz="6" w:space="1" w:color="{col}"/>'
            f'</w:pBdr><w:spacing w:after="80"/></w:pPr></w:p>')

def wans(n=4):
    lines = ""
    for _ in range(n):
        lines += ('<w:p><w:pPr><w:spacing w:after="0"/>'
                  '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="BBBBBB"/></w:pBdr>'
                  '</w:pPr></w:p>')
    return lines + wempty()

def wtable(h_en, h_ar, rows, cws=None):
    """Real Word table with blue header, alternating rows."""
    n = len(h_en)
    tw = 9360
    if not cws:
        cws = [tw // n] * n

    def cell_hdr(en, ar, cw):
        return (f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="1D3461"/></w:tcPr>'
                f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="60"/></w:pPr>'
                f'<w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>'
                f'<w:t>{we(en)}</w:t></w:r>'
                f'{"<w:r><w:rPr><w:rFonts w:ascii=\"Amiri\" w:hAnsi=\"Amiri\" w:cs=\"Amiri\"/><w:rtl/><w:color w:val=\"BAD0FF\"/><w:sz w:val=\"18\"/><w:szCs w:val=\"18\"/></w:rPr><w:t> | "+we(ar)+"</w:t></w:r>" if ar else ""}'
                f'</w:p></w:tc>')

    def cell_data(val, cw, fill):
        return (f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>'
                f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:after="60"/></w:pPr>'
                f'<w:r><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/><w:color w:val="1E293B"/></w:rPr>'
                f'<w:t xml:space="preserve">{we(str(val))}</w:t></w:r></w:p></w:tc>')

    hdr_cells = "".join(cell_hdr(h_en[i], h_ar[i] if i < len(h_ar) else "", cws[i] if i < len(cws) else cws[-1]) for i in range(n))
    body = ""
    for ri, row in enumerate(rows):
        fill = "EEF3FB" if ri % 2 == 0 else "F8FAFF"
        cells = "".join(cell_data(row[ci] if ci < len(row) else "", cws[ci] if ci < len(cws) else cws[-1], fill) for ci in range(n))
        body += f"<w:tr>{cells}</w:tr>"

    return (f'<w:tbl><w:tblPr>'
            f'<w:tblW w:w="{tw}" w:type="dxa"/>'
            f'<w:tblBorders>'
            f'<w:top    w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:left   w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:bottom w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:right  w:val="single" w:sz="6" w:color="2563EB"/>'
            f'<w:insideH w:val="single" w:sz="4" w:color="BFDBFE"/>'
            f'<w:insideV w:val="single" w:sz="4" w:color="BFDBFE"/>'
            f'</w:tblBorders>'
            f'<w:tblCellMar><w:top w:w="80" w:type="dxa"/><w:left w:w="120" w:type="dxa"/>'
            f'<w:bottom w:w="80" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tblCellMar>'
            f'</w:tblPr>'
            f'<w:tr>{hdr_cells}</w:tr>{body}</w:tbl>{wempty()}')

def wcover(title_en, title_ar, meta):
    p = []
    p.append(f'<w:p><w:pPr><w:pBdr><w:top w:val="single" w:sz="12" w:space="1" w:color="1D3461"/></w:pBdr><w:spacing w:after="80"/></w:pPr></w:p>')
    p.append(wp(title_en, bold=True, sz=36, color="1D3461", align="center", after=60))
    if title_ar:
        p.append(wp_ar(title_ar, sz=30, color="1E4D8C", after=80))
    for en, ar in meta:
        p.append(wp_runs([{"t": en, "sz": 20, "b": True, "co": "1D3461"},
                          {"t": "  |  " + ar if ar else "", "sz": 20, "co": "374151", "fn": "Amiri", "rtl": bool(ar)}],
                         after=60))
    p.append(f'<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="12" w:space="1" w:color="1D3461"/></w:pBdr><w:spacing w:after="160"/></w:pPr></w:p>')
    return "".join(p)

# ── MCQ DOCX ──────────────────────────────────────────────────
def make_mcq_docx(data, show_ans, show_ar):
    p = []
    p.append(wcover("MCQ — " + data.get("subject",""), "أسئلة متعددة — " + data.get("subject_ar",""), []))
    for q in data.get("questions", []):
        p.append(wp_runs([
            {"t": f"Q{q.get('num','')}. ", "b": True, "sz": 24, "co": "1D3461"},
            {"t": q.get("question",""), "sz": 22},
            {"t": f"  [{q.get('difficulty','')}]", "sz": 18, "co": "888888", "i": True},
        ], after=60))
        if show_ar and q.get("question_ar"):
            p.append(wp_ar(q["question_ar"], sz=22, after=60))
        opts = q.get("options", {})
        if opts:
            rows = [[k, opts[k]] for k in sorted(opts.keys())]
            p.append(wtable(["Option", "Text"], ["الخيار", "النص"], rows, cws=[900, 8460]))
        if show_ans:
            corr = q.get("correct","")
            if corr:
                p.append(wp_runs([{"t":"✓ Answer: ","b":True,"sz":20,"co":"16A34A"},
                                   {"t":f"{corr} — {opts.get(corr,'')}","sz":20,"co":"16A34A"}], indent=360, after=40))
            if q.get("explanation"):
                p.append(wp(q["explanation"], italic=True, sz=20, color="374151", indent=360, after=60))
                if show_ar and q.get("explanation_ar"):
                    p.append(wp_ar(q["explanation_ar"], sz=20, after=60))
        p.append(wempty())
    return build_docx("".join(p))

# ── EXAM DOCX ─────────────────────────────────────────────────
def make_exam_docx(data, incl_ms, show_ar):
    p = []
    p.append(wcover(
        data.get("title","EXAMINATION"),
        data.get("title_ar","اختبار"),
        [
            (f"Institution: {data.get('institution','')}", data.get("institution_ar","")),
            (f"Course: {data.get('course','')}  |  Duration: {data.get('duration','')}  |  Total: {data.get('total_marks','')} marks",
             f"المادة: {data.get('course_ar','')}  |  المدة: {data.get('duration','')}  |  المجموع: {data.get('total_marks','')}"),
            (f"Lecturer: {data.get('lecturer','')}", data.get("lecturer_ar","")),
            (f"Date: {data.get('date','_______________')}", f"التاريخ: {data.get('date','_______________')}"),
            ("Student Name: ___________________________", "اسم الطالب: ___________________________"),
        ]
    ))
    p.append(wp("Instructions | التعليمات", bold=True, sz=26, color="1D3461", after=80))
    for inst in data.get("instructions", []):
        en = inst.get("en","") if isinstance(inst,dict) else str(inst)
        ar = inst.get("ar","") if isinstance(inst,dict) else ""
        p.append(wp_runs([{"t":"• ","b":True,"co":"2563EB","sz":22},
                           {"t":en,"sz":22},
                           {"t":"  |  "+ar if ar and show_ar else "","sz":20,"co":"374151","fn":"Amiri","rtl":bool(ar)}], after=50))
    p.append(wempty())

    for sec in data.get("sections", []):
        p.append(whr())
        name = sec.get("name",""); name_ar = sec.get("name_ar","")
        desc = sec.get("description",""); mks = sec.get("marks","")
        p.append(wp_runs([
            {"t": f"{name}  —  {desc}  ({mks} marks)", "b": True, "sz": 26, "co": "1D3461"},
        ], after=60))
        if show_ar and name_ar:
            p.append(wp_ar(f"{name_ar}  —  {sec.get('description_ar','')}  ({mks} درجة)", sz=22, after=80))
        ins = sec.get("instructions",""); ins_ar = sec.get("instructions_ar","")
        if ins:
            p.append(wp(ins + ("  |  " + ins_ar if ins_ar and show_ar else ""), italic=True, sz=20, color="555555", after=100))

        stype = sec.get("type","short_answer")

        # Matching — render as real table
        if stype == "matching" and sec.get("col_a") and sec.get("col_b"):
            rows = list(zip(
                [f"{i+1}. {v}" for i,v in enumerate(sec["col_a"])],
                [f"{chr(65+i)}. {v}" for i,v in enumerate(sec["col_b"])]
            ))
            p.append(wtable(["Column A | العمود أ","Column B | العمود ب"],["",""],rows,cws=[4680,4680]))

        for q in sec.get("questions", []):
            qn = q.get("num",""); qt = q.get("text",""); qar = q.get("text_ar",""); qmk = q.get("marks","")
            p.append(wp_runs([
                {"t": f"Q{qn}.  ", "b": True, "sz": 24, "co": "1D3461"},
                {"t": qt, "sz": 22},
                {"t": f"  [{qmk} marks]", "b": True, "sz": 20, "co": "2563EB", "i": True},
            ], after=60))
            if show_ar and qar:
                p.append(wp_ar(qar, sz=20, after=60))

            if stype == "mcq" and q.get("options"):
                rows = [[k, q["options"][k]] for k in sorted(q["options"].keys())]
                p.append(wtable(["","Option | الخيار"],["",""],rows,cws=[720,8640]))
            elif q.get("parts"):
                for pt in q["parts"]:
                    p.append(wp_runs([
                        {"t": f"  ({pt.get('part','')})  ", "b": True, "sz": 22, "co": "2563EB"},
                        {"t": pt.get("text",""), "sz": 22},
                        {"t": f"  [{pt.get('marks','')} marks]", "sz": 18, "co": "888888", "i": True},
                    ], indent=360, after=50))
                    if show_ar and pt.get("text_ar"):
                        p.append(wp_ar(pt["text_ar"], sz=20, after=50))
                    p.append(wans(pt.get("answer_lines", 3)))
            elif stype not in ("mcq", "matching"):
                p.append(wans(q.get("answer_lines", 4)))

        p.append(wempty())

    if incl_ms:
        p.append(wp("─"*80, sz=8, color="CCCCCC"))
        p.append(wempty())
        p.append(wcover("MARK SCHEME", "مخطط التصحيح", [(data.get("title",""),"")]))
        for sec in data.get("sections",[]):
            p.append(wp(sec.get("name",""), bold=True, sz=24, color="1D3461", after=80))
            for q in sec.get("questions",[]):
                p.append(wp_runs([
                    {"t":f"Q{q.get('num','')}  [{q.get('marks','')} marks]:  ","b":True,"sz":22,"co":"1D3461"},
                    {"t":q.get("model_answer",""),"sz":22},
                ], after=60))
                if show_ar and q.get("model_answer_ar"):
                    p.append(wp_ar(q["model_answer_ar"], sz=20, after=60))
                if q.get("correct"):
                    corr = q["correct"]; opts = q.get("options",{})
                    p.append(wp_runs([{"t":f"   ✓ {corr}: {opts.get(corr,'')}","b":True,"sz":20,"co":"16A34A"}], indent=360, after=40))
                if q.get("parts"):
                    for pt in q["parts"]:
                        p.append(wp_runs([
                            {"t":f"   ({pt.get('part','')}) ","b":True,"sz":20,"co":"2563EB"},
                            {"t":pt.get("model_answer",""),"sz":20},
                        ], indent=360, after=40))
                p.append(wempty())
    return build_docx("".join(p))

# ── SUMMARY DOCX ──────────────────────────────────────────────
def make_summary_docx(data, show_ar):
    p = []
    p.append(wcover(data.get("title","Summary"), data.get("title_ar","ملخص"),
                    [(data.get("subject",""), data.get("subject_ar",""))]))
    p.append(wp("Overview | نظرة عامة", bold=True, sz=26, color="1D3461", after=80))
    p.append(wp(data.get("overview",""), sz=22, after=80))
    if show_ar and data.get("overview_ar"):
        p.append(wp_ar(data["overview_ar"], sz=22, after=120))

    for sec in data.get("sections",[]):
        p.append(wp(sec.get("heading",""), bold=True, sz=26, color="1E4D8C", after=70))
        if show_ar and sec.get("heading_ar"):
            p.append(wp_ar(sec["heading_ar"], sz=24, color="2563EB", after=60))
        p.append(wp(sec.get("summary",""), sz=22, after=70))
        if show_ar and sec.get("summary_ar"):
            p.append(wp_ar(sec["summary_ar"], sz=20, after=80))
        kps = sec.get("key_points",[]); kps_ar = (sec.get("key_points_ar",[]) or []) + [""]*20
        for kp, kp_ar in zip(kps, kps_ar):
            line = f"▸  {kp}" + (f"  |  {kp_ar}" if kp_ar and show_ar else "")
            p.append(wp(line, sz=22, color="2563EB", after=40))
        p.append(wempty())

    if data.get("key_terms"):
        p.append(wp("Key Terms & Definitions | المصطلحات والتعريفات", bold=True, sz=26, color="1D3461", after=80))
        rows = [[kt.get("term",""), kt.get("term_ar",""), kt.get("definition",""), kt.get("definition_ar","")] for kt in data["key_terms"]]
        p.append(wtable(["Term","المصطلح","Definition","التعريف"],["","","",""],rows,cws=[1560,1560,3120,3120]))

    if data.get("formulas"):
        p.append(wempty())
        p.append(wp("Key Formulas | الصيغ الأساسية", bold=True, sz=26, color="1D3461", after=80))
        rows = [[f.get("name",""), f.get("name_ar",""), f.get("formula",""), f.get("meaning",""), f.get("meaning_ar","")] for f in data["formulas"]]
        p.append(wtable(["Name","الاسم","Formula / الصيغة","Meaning","المعنى"],["","","","",""],rows,cws=[1560,1560,2200,2200,1840]))

    if data.get("key_conclusions"):
        p.append(wempty())
        p.append(wp("Key Conclusions | الاستنتاجات", bold=True, sz=26, color="1D3461", after=80))
        concs_ar = (data.get("key_conclusions_ar",[]) or []) + [""]*20
        for c, c_ar in zip(data["key_conclusions"], concs_ar):
            line = f"✓  {c}" + (f"  |  {c_ar}" if c_ar and show_ar else "")
            p.append(wp(line, bold=True, sz=22, color="16A34A", after=50))
    return build_docx("".join(p))

# ══════════════════════════════════════════════════════════════
# PPTX BUILDER — advanced professional design
# ══════════════════════════════════════════════════════════════

# ══════════════════════════════════════════════════════════════
# PPTX BUILDER — Premium design matching reference slides
# ══════════════════════════════════════════════════════════════
def emu(i): return int(i * 914400)
def pt_(p): return int(p * 12700)
SW = emu(13.33); SH = emu(7.5)

def xe(s):
    return str(s).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;").replace("'","&apos;")

def is_ar(text):
    return any('\u0600' <= c <= '\u06FF' for c in str(text))

def smart_font(text, default="Calibri"):
    return "Amiri" if is_ar(text) else default

def smart_align(text, default="l"):
    return "r" if is_ar(text) else default

# ── Low-level XML primitives ──────────────────────────────────
def rect(n, x, y, w, h, fill, ln=None, lw=0):
    line = (f'<a:ln w="{pt_(lw)}"><a:solidFill><a:srgbClr val="{ln}"/></a:solidFill></a:ln>'
            if ln and lw > 0 else '<a:ln><a:noFill/></a:ln>')
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="1" name="{n}"/>'
            f'<p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>{line}</p:spPr></p:sp>')

def para(text, sz, bold=False, italic=False, col="FFFFFF",
         alg=None, font=None, bul="", spc=0, rtl=None):
    text = str(text)
    a   = alg  if alg  is not None else smart_align(text)
    fn  = font if font is not None else smart_font(text)
    rt  = rtl  if rtl  is not None else is_ar(text)
    a2  = {"l":"l","c":"ctr","r":"r"}.get(a,"l")
    b   = ' b="1"' if bold   else ""
    i   = ' i="1"' if italic else ""
    bx  = f'<a:buChar char="{xe(bul)}"/>' if bul else "<a:buNone/>"
    sa  = f'<a:spcAft><a:spcPts val="{spc*100}"/></a:spcAft>' if spc else ""
    ra  = ' rtl="1"' if rt else ""
    lng = "ar-SA" if rt else "en-US"
    return (f'<a:p><a:pPr algn="{a2}" indent="0" marL="114300"{ra}>{bx}{sa}</a:pPr>'
            f'<a:r><a:rPr lang="{lng}" sz="{int(sz*100)}" dirty="0"{b}{i}>'
            f'<a:solidFill><a:srgbClr val="{col}"/></a:solidFill>'
            f'<a:latin typeface="{fn}"/></a:rPr>'
            f'<a:t>{xe(text)}</a:t></a:r></a:p>')

def txbox(n, x, y, w, h, paras, wrap="square"):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="2" name="{n}"/>'
            f'<p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="{wrap}" lIns="45720" rIns="45720" tIns="45720" bIns="45720"/>'
            f'<a:lstStyle/>{"".join(paras)}</p:txBody></p:sp>')

def slide_xml(shapes, bg="1A2744"):
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            f' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            f' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<p:cSld><p:bg><p:bgPr>'
            f'<a:solidFill><a:srgbClr val="{bg}"/></a:solidFill>'
            f'<a:effectLst/></p:bgPr></p:bg><p:spTree>'
            f'<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            f'<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{SW}" cy="{SH}"/>'
            f'<a:chOff x="0" y="0"/><a:chExt cx="{SW}" cy="{SH}"/></a:xfrm></p:grpSpPr>'
            f'{"".join(shapes)}</p:spTree></p:cSld></p:sld>')

def footer_bar(T, slide_title="", lecturer="", institution=""):
    """Bottom footer bar like the reference slides."""
    footer_text = ""
    parts = [p for p in [slide_title, lecturer, institution] if p]
    if parts:
        footer_text = "  |  ".join(parts)
    return [
        rect("ftbg", 0, 7.18, 13.33, 0.32, T["footer_bg"]),
        txbox("ft", 0.3, 7.19, 12.73, 0.3,
              [para(footer_text, 9, col=T["footer_txt"], alg="c", italic=True)])
    ]

def slide_num(n, T):
    return txbox("pg", 12.6, 0.08, 0.55, 0.32,
                 [para(str(n), 11, col=T["gold"], alg="r", bold=True)])

# ── Themes matching the reference style ──────────────────────
THEMES = {
    "Academic Dark": {
        "bg":"1A2744","hdr_bg":"1A2744","hdr_line":"C8960C",
        "card_bg":"FFFFFF","card_border":"E8EDF5","card_left":"1A2744",
        "title_col":"FFFFFF","sub_col":"C8960C","body_col":"2D3748",
        "bullet_col":"1A2744","accent":"C8960C","gold":"C8960C",
        "formula_bg":"1A2744","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1A2744","stat_lbl":"4A5568",
        "footer_bg":"0F1A2E","footer_txt":"8899BB",
        "tbl_hdr":"1A2744","tbl_even":"EEF2FF","tbl_odd":"F8FAFF",
    },
    "Forest Scholar": {
        "bg":"F5F5F0","hdr_bg":"1B3A2D","hdr_line":"C8960C",
        "card_bg":"FFFFFF","card_border":"D4E6D9","card_left":"1B3A2D",
        "title_col":"FFFFFF","sub_col":"C8960C","body_col":"2D3748",
        "bullet_col":"1B3A2D","accent":"C8960C","gold":"C8960C",
        "formula_bg":"1B3A2D","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1B3A2D","stat_lbl":"4A5568",
        "footer_bg":"0F2218","footer_txt":"8AA89A",
        "tbl_hdr":"1B3A2D","tbl_even":"EEF5F0","tbl_odd":"F8FBF9",
    },
    "Royal Blue": {
        "bg":"EEF2FF","hdr_bg":"1E3A8A","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"BFDBFE","card_left":"1E3A8A",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1E293B",
        "bullet_col":"1E3A8A","accent":"1E3A8A","gold":"F59E0B",
        "formula_bg":"1E3A8A","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1E3A8A","stat_lbl":"4A5568",
        "footer_bg":"1E3A8A","footer_txt":"BFDBFE",
        "tbl_hdr":"1E3A8A","tbl_even":"EEF2FF","tbl_odd":"F8FAFF",
    },
    "Executive White": {
        "bg":"F7F8FA","hdr_bg":"1F2937","hdr_line":"6366F1",
        "card_bg":"FFFFFF","card_border":"E5E7EB","card_left":"1F2937",
        "title_col":"FFFFFF","sub_col":"A5B4FC","body_col":"1F2937",
        "bullet_col":"1F2937","accent":"6366F1","gold":"6366F1",
        "formula_bg":"1F2937","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"1F2937","stat_lbl":"6B7280",
        "footer_bg":"1F2937","footer_txt":"9CA3AF",
        "tbl_hdr":"1F2937","tbl_even":"F3F4F6","tbl_odd":"FFFFFF",
    },
    "Crimson Power": {
        "bg":"FFF5F5","hdr_bg":"7F1D1D","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"FECACA","card_left":"7F1D1D",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"7F1D1D","accent":"7F1D1D","gold":"F59E0B",
        "formula_bg":"7F1D1D","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"7F1D1D","stat_lbl":"4A5568",
        "footer_bg":"7F1D1D","footer_txt":"FECACA",
        "tbl_hdr":"7F1D1D","tbl_even":"FFF5F5","tbl_odd":"FFFFFF",
    },
    "Purple Scholar": {
        "bg":"FAF5FF","hdr_bg":"4C1D95","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"E9D5FF","card_left":"4C1D95",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"4C1D95","accent":"4C1D95","gold":"F59E0B",
        "formula_bg":"4C1D95","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"4C1D95","stat_lbl":"4A5568",
        "footer_bg":"3B0764","footer_txt":"E9D5FF",
        "tbl_hdr":"4C1D95","tbl_even":"FAF5FF","tbl_odd":"FFFFFF",
    },
    "Teal Modern": {
        "bg":"F0FDFA","hdr_bg":"134E4A","hdr_line":"F59E0B",
        "card_bg":"FFFFFF","card_border":"99F6E4","card_left":"134E4A",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"134E4A","accent":"0D9488","gold":"F59E0B",
        "formula_bg":"134E4A","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"134E4A","stat_lbl":"4A5568",
        "footer_bg":"0F3D3A","footer_txt":"99F6E4",
        "tbl_hdr":"134E4A","tbl_even":"F0FDFA","tbl_odd":"FFFFFF",
    },
    "Gold Prestige": {
        "bg":"FFFDF0","hdr_bg":"78350F","hdr_line":"C8960C",
        "card_bg":"FFFFFF","card_border":"FDE68A","card_left":"78350F",
        "title_col":"FFFFFF","sub_col":"FCD34D","body_col":"1F2937",
        "bullet_col":"78350F","accent":"92400E","gold":"C8960C",
        "formula_bg":"78350F","formula_col":"FFFFFF",
        "stat_bg":"FFFFFF","stat_val":"78350F","stat_lbl":"4A5568",
        "footer_bg":"78350F","footer_txt":"FDE68A",
        "tbl_hdr":"78350F","tbl_even":"FFFDF0","tbl_odd":"FFFFFF",
    },
}

# ── Math cleaner ──────────────────────────────────────────────
def clean_math(text):
    """Convert LaTeX to clean Unicode for PowerPoint."""
    import re as _re
    t = str(text).replace('$','')
    subs = [
        (_re.compile(r'\\bar\{x\}'), 'x̄'), (_re.compile(r'\\bar\{X\}'), 'X̄'),
        (_re.compile(r'\\bar\{([^}]+)\}'), r'\1̄'),
        (_re.compile(r'\\frac\{([^}]+)\}\{([^}]+)\}'), r'(\1)/(\2)'),
        (_re.compile(r'\\sqrt\{([^}]+)\}'), r'√(\1)'),
        (_re.compile(r'\\sum'), 'Σ'), (_re.compile(r'\\Sigma'), 'Σ'),
        (_re.compile(r'\\alpha'), 'α'), (_re.compile(r'\\beta'), 'β'),
        (_re.compile(r'\\gamma'), 'γ'), (_re.compile(r'\\delta'), 'δ'),
        (_re.compile(r'\\mu'), 'μ'), (_re.compile(r'\\sigma'), 'σ'),
        (_re.compile(r'\\pi'), 'π'), (_re.compile(r'\\theta'), 'θ'),
        (_re.compile(r'\\times'), '×'), (_re.compile(r'\\div'), '÷'),
        (_re.compile(r'\\pm'), '±'), (_re.compile(r'\\neq'), '≠'),
        (_re.compile(r'\\leq'), '≤'), (_re.compile(r'\\geq'), '≥'),
        (_re.compile(r'\\approx'), '≈'), (_re.compile(r'\\infty'), '∞'),
        (_re.compile(r'\\cdot'), '·'), (_re.compile(r'\\rightarrow'), '→'),
        (_re.compile(r'\^\{([^}]+)\}'), r'^\1'),
        (_re.compile(r'_\{([^}]+)\}'),  r'_\1'),
        (_re.compile(r'x_i'), 'xᵢ'), (_re.compile(r'f_i'), 'fᵢ'),
        (_re.compile(r'd_i'), 'dᵢ'), (_re.compile(r'm_i'), 'mᵢ'),
        (_re.compile(r'\{([^}]*)\}'), r'\1'),
        (_re.compile(r'\\([a-zA-Z]+)'), r'\1'),
    ]
    for pat, rep in subs:
        try: t = pat.sub(rep, t)
        except: pass
    return t.replace('  ',' ').strip()

def clean_all(s_dict):
    r = dict(s_dict)
    for f in ('formula','where','theory','example','calculation','body','title','subtitle'):
        if r.get(f): r[f] = clean_math(r[f])
    if r.get('bullets'):     r['bullets']     = [clean_math(b) for b in r['bullets']]
    if r.get('left_points'): r['left_points']  = [clean_math(p) for p in r['left_points']]
    if r.get('right_points'):r['right_points'] = [clean_math(p) for p in r['right_points']]
    if r.get('headers'):     r['headers']      = [clean_math(h) for h in r['headers']]
    if r.get('rows'):
        r['rows'] = [[clean_math(c) for c in row] for row in r['rows']]
    if r.get('stats'):
        r['stats'] = [{k: clean_math(v) if isinstance(v,str) else v
                       for k,v in st2.items()} for st2 in r['stats']]
    return r

# ── Header component (matches reference design) ───────────────
def premium_header(title, T, subtitle="", slide_n=0, lecturer="", institution=""):
    """Dark full-width header with gold underline, like the reference."""
    ar = is_ar(title)
    ta = "r" if ar else "l"
    fn = smart_font(title, "Georgia") if not ar else "Amiri"
    title_sz = 28 if len(title) > 50 else (32 if len(title) > 35 else 36)
    shapes = [
        # Full dark header background
        rect("hbg", 0, 0, 13.33, 1.35 if subtitle else 1.1, T["hdr_bg"]),
        # Gold accent line below header
        rect("hln", 0, 1.35 if subtitle else 1.1, 13.33, 0.06, T["hdr_line"]),
        # Title text
        txbox("ht", 0.32, 0.06, 12.7, 1.0 if not subtitle else 0.75,
              [para(title, title_sz, bold=True, col=T["title_col"],
                    alg=ta, font=fn)]),
    ]
    if subtitle:
        shapes.append(txbox("hs", 0.32, 0.78, 12.7, 0.5,
                            [para(subtitle, 16, italic=True,
                                  col=T["sub_col"], alg=ta)]))
    if slide_n:
        shapes.append(slide_num(slide_n, T))
    shapes += footer_bar(T, lecturer=lecturer, institution=institution)
    return shapes

def white_card(n, x, y, w, h, T, left_accent=True):
    """White card with optional dark left accent stripe, like reference."""
    shapes = [rect(f"{n}bg", x, y, w, h, T["card_bg"],
                   T["card_border"], 0.5)]
    if left_accent:
        shapes.append(rect(f"{n}la", x, y, 0.07, h, T["card_left"]))
    return shapes

def native_table(headers, rows, T, x=0.25, y=1.48, w=12.83):
    """Native PPTX table with premium styling."""
    n   = len(headers)
    cw  = int(emu(w) / n)
    rh  = emu(0.44)

    def tc_h(h):
        ar = is_ar(h)
        return (f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>'
                f'<a:p><a:pPr algn="{"r" if ar else "ctr"}"/>'
                f'<a:r><a:rPr lang="{"ar-SA" if ar else "en-US"}" b="1" sz="1300" dirty="0">'
                f'<a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>'
                f'<a:latin typeface="{"Amiri" if ar else "Calibri"}"/></a:rPr>'
                f'<a:t>{xe(str(h))}</a:t></a:r></a:p></a:txBody>'
                f'<a:tcPr><a:solidFill><a:srgbClr val="{T["tbl_hdr"]}"/></a:solidFill></a:tcPr></a:tc>')

    def tc_d(v, bg):
        ar = is_ar(v)
        return (f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>'
                f'<a:p><a:pPr algn="{"r" if ar else "ctr"}"/>'
                f'<a:r><a:rPr lang="{"ar-SA" if ar else "en-US"}" sz="1150" dirty="0">'
                f'<a:solidFill><a:srgbClr val="{T["body_col"]}"/></a:solidFill>'
                f'<a:latin typeface="{"Amiri" if ar else "Calibri"}"/></a:rPr>'
                f'<a:t>{xe(str(v))}</a:t></a:r></a:p></a:txBody>'
                f'<a:tcPr><a:solidFill><a:srgbClr val="{bg}"/></a:solidFill></a:tcPr></a:tc>')

    hrow  = "".join(tc_h(h) for h in headers)
    brows = ""
    for ri, row in enumerate(rows[:18]):
        bg    = T["tbl_even"] if ri%2==0 else T["tbl_odd"]
        cells = "".join(tc_d(row[ci] if ci<len(row) else "", bg) for ci in range(n))
        brows += f'<a:tr h="{rh}">{cells}</a:tr>'

    th = rh * (len(rows[:18]) + 1)
    tbl = (f'<a:tbl><a:tblPr firstRow="1" bandRow="1"/>'
           f'<a:tblGrid>{"".join(f"<a:gridCol w=\"{cw}\"/>" for _ in range(n))}</a:tblGrid>'
           f'<a:tr h="{rh}">{hrow}</a:tr>{brows}</a:tbl>')
    return (f'<p:graphicFrame>'
            f'<p:nvGraphicFramePr><p:cNvPr id="10" name="tbl"/>'
            f'<p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr>'
            f'<p:nvPr/></p:nvGraphicFramePr>'
            f'<p:xfrm><a:off x="{emu(x)}" y="{emu(y)}"/>'
            f'<a:ext cx="{emu(w)}" cy="{th}"/></p:xfrm>'
            f'<a:graphic><a:graphicData '
            f'uri="http://schemas.openxmlformats.org/drawingml/2006/table">'
            f'{tbl}</a:graphicData></a:graphic></p:graphicFrame>')

# ── Slide builders — premium design ──────────────────────────

def _meta(s):
    return {
        'lecturer':    s.get('_lecturer',''),
        'institution': s.get('_institution',''),
        'snum':        s.get('slide_num',''),
    }

def s_title(s, T):
    title    = str(s.get("title",""))
    subtitle = str(s.get("subtitle",""))
    body     = str(s.get("body",""))
    ar       = is_ar(title)
    ta       = "r" if ar else "l"
    m        = _meta(s)
    tsz      = 52 if len(title) < 25 else (40 if len(title) < 40 else 32)

    shapes = [
        # Left panel — dark
        rect("lp",  0,    0,    6.0,  7.5, T["hdr_bg"]),
        # Right panel — slightly lighter
        rect("rp",  6.0,  0,    7.33, 7.5, T["card_bg"]),
        # Gold accent horizontal line in left panel
        rect("gl",  0.32, 4.8,  3.5,  0.06, T["hdr_line"]),
        # Bottom gold bar
        rect("gb",  0,    7.18, 13.33,0.32, T["hdr_line"]),
        # Institution badge top-left
        txbox("ib", 0.32, 0.22, 4.5, 0.4,
              [para(m['institution'] or "Kaabe Academic AI", 11,
                    col=T["sub_col"], bold=True)]),
        # Main title
        txbox("ti", 0.32, 1.1, 5.5, 3.4,
              [para(title, tsz, bold=True, col=T["title_col"],
                    alg=ta, font=smart_font(title,"Georgia"))]),
        # Subtitle
        txbox("su", 0.32, 4.95, 5.5, 0.8,
              [para(subtitle, 18, col=T["sub_col"], alg=ta,
                    font=smart_font(subtitle))]),
        # Lecturer / author bottom-left
        txbox("au", 0.32, 5.85, 5.5, 0.8,
              [para(m['lecturer'] or body, 14, bold=True,
                    col="FFFFFF", alg=ta)]),
        # Date / details
        txbox("dt", 0.32, 6.55, 5.5, 0.5,
              [para(body if m['lecturer'] else "", 12,
                    col=T["sub_col"], alg=ta, italic=True)]),
        # Right panel — big decorative icon
        txbox("ic", 6.5, 1.5, 6.2, 4.0,
              [para("📖", 140, alg="c")]),
        # Right panel footer text
        txbox("rf", 6.2, 6.6, 6.8, 0.5,
              [para("Kaabe Academic AI", 11,
                    col=T["card_left"], alg="c", italic=True)]),
    ]
    return slide_xml(shapes, T["hdr_bg"])

def s_section(s, T):
    """Section divider slide — like 'PART ONE' in reference."""
    title    = str(s.get("title",""))
    subtitle = str(s.get("subtitle",""))
    body     = str(s.get("body",""))
    ar       = is_ar(title)
    m        = _meta(s)
    shapes = [
        rect("bg",  0,    0, 13.33, 7.5,  T["hdr_bg"]),
        rect("gl",  0.32, 5.1, 2.5,  0.06, T["hdr_line"]),
        rect("gb",  0,    7.18,13.33,0.32, T["hdr_line"]),
        txbox("lb", 0.32, 0.5, 12.0, 0.55,
              [para(body or "PART", 14, col=T["sub_col"], bold=True,
                    alg="r" if ar else "l")]),
        txbox("ti", 0.32, 1.1, 12.0, 3.8,
              [para(title, 54, bold=True, col=T["title_col"],
                    alg="r" if ar else "l",
                    font=smart_font(title,"Georgia"))]),
        txbox("su", 0.32, 5.2, 12.0, 1.6,
              [para(subtitle, 20, col=T["sub_col"],
                    italic=True, alg="r" if ar else "l")]),
    ]
    shapes += footer_bar(T, lecturer=m['lecturer'], institution=m['institution'])
    return slide_xml(shapes, T["hdr_bg"])

def s_bullets(s, T):
    title   = str(s.get("title",""))
    bullets = s.get("bullets") or []
    m       = _meta(s)
    ar      = is_ar(title)
    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])
    y_start = 1.5
    gap     = min(0.9, (5.55 / max(len(bullets), 1)))
    for i, b in enumerate(bullets[:6]):
        b    = str(b)
        b_ar = is_ar(b)
        bul  = "◆" if b_ar else "▶"
        # Card background for each bullet
        shapes += white_card(f"bc{i}", 0.25, y_start + i*gap,
                             12.83, gap-0.06, T, left_accent=True)
        shapes.append(txbox(f"bt{i}", 0.5, y_start + i*gap + 0.04,
                            12.4, gap-0.1,
                            [para(b, 17, col=T["bullet_col"],
                                  bul=bul, bold=False,
                                  font=smart_font(b))]))
    return slide_xml(shapes, T["bg"])

def s_lecture(s, T):
    title    = str(s.get("title",""))
    theory   = str(s.get("theory",""))
    formula  = str(s.get("formula",""))
    where    = str(s.get("where",""))
    example  = str(s.get("example",""))
    calc     = str(s.get("calculation",""))
    m        = _meta(s)
    ar       = is_ar(title or theory)

    shapes   = premium_header(title, T, slide_n=m['snum'],
                              lecturer=m['lecturer'],
                              institution=m['institution'])

    # Left column — theory + formula
    lx, ly, lw = 0.25, 1.5, 6.2
    shapes += white_card("lc", lx, ly, lw, 5.55, T, left_accent=True)

    ps = []
    if theory:
        lbl = "النظرية" if ar else "Theory"
        ps.append(para(lbl, 12, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        ps.append(para(theory, 14, col=T["body_col"],
                       font=smart_font(theory), spc=4))
        ps.append(para("", 6, col="FFFFFF"))
    if formula:
        lbl = "الصيغة" if ar else "Formula"
        ps.append(para(lbl, 12, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        ps.append(para(formula, 17, bold=True, col=T["hdr_bg"],
                       font="Courier New", alg="c", spc=2))
        if where:
            for part in where.replace(";",",").split(","):
                pt = part.strip()
                if len(pt) > 2:
                    ps.append(para(pt, 13, col=T["stat_lbl"],
                                   bul="•", font=smart_font(pt)))
        ps.append(para("", 6, col="FFFFFF"))
    shapes.append(txbox("lct", lx+0.15, ly+0.1, lw-0.25, 5.3, ps))

    # Right column — example + calculation
    rx, ry, rw = 6.6, 1.5, 6.48
    shapes += white_card("rc", rx, ry, rw, 5.55, T, left_accent=True)

    ps2 = []
    if example:
        lbl = "مثال رقمي" if ar else "Worked Example"
        ps2.append(para(lbl, 12, bold=True, col=T["card_left"],
                        alg="r" if ar else "l"))
        ps2.append(para(example, 14, col=T["body_col"],
                        font=smart_font(example), spc=4))
        ps2.append(para("", 6, col="FFFFFF"))
    if calc:
        lbl = "خطوات الحل" if ar else "Solution"
        ps2.append(para(lbl, 12, bold=True, col=T["card_left"],
                        alg="r" if ar else "l"))
        for step in calc.replace("\\n","\n").split("\n"):
            step = step.strip()
            if step:
                ps2.append(para(step, 15, col=T["hdr_bg"],
                                font="Courier New", bul="→", spc=3))
    shapes.append(txbox("rct", rx+0.15, ry+0.1, rw-0.25, 5.3, ps2))
    return slide_xml(shapes, T["bg"])

def s_formula(s, T):
    title   = str(s.get("title",""))
    formula = str(s.get("formula",""))
    where   = str(s.get("where",""))
    example = str(s.get("example",""))
    calc    = str(s.get("calculation",""))
    m       = _meta(s)
    ar      = is_ar(title or formula)

    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])

    # Big formula box — full width, dark background
    shapes.append(rect("fb", 0.25, 1.5, 12.83, 1.6, T["formula_bg"],
                        T["hdr_line"], 1.5))
    fsz = 34 if len(formula) < 30 else (26 if len(formula) < 50 else 20)
    shapes.append(txbox("fml", 0.4, 1.55, 12.5, 1.5,
                        [para(formula, fsz, bold=True,
                              col=T["formula_col"],
                              font="Courier New", alg="c")]))

    # Where + Example left | Calculation right
    lx, ry2 = 0.25, 3.25
    shapes += white_card("wc", lx, ry2, 6.2, 3.8, T, True)
    ps = []
    if where:
        lbl = "تعريف المتغيرات" if ar else "Where:"
        ps.append(para(lbl, 13, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        for part in where.replace(";",",").split(","):
            pt = part.strip()
            if len(pt) > 2:
                ps.append(para(pt, 14, col=T["body_col"],
                               bul="▪", font=smart_font(pt), spc=3))
        ps.append(para("", 6, col="FFFFFF"))
    if example:
        lbl = "مثال" if ar else "Example:"
        ps.append(para(lbl, 13, bold=True, col=T["card_left"],
                       alg="r" if ar else "l"))
        ps.append(para(example, 14, col=T["body_col"],
                       font=smart_font(example)))
    shapes.append(txbox("wct", lx+0.15, ry2+0.1, 5.9, 3.6, ps))

    rx2 = 6.6
    shapes += white_card("sc", rx2, ry2, 6.48, 3.8, T, True)
    ps2 = []
    if calc:
        lbl = "خطوات الحل" if ar else "Step-by-Step Solution:"
        ps2.append(para(lbl, 13, bold=True, col=T["card_left"],
                        alg="r" if ar else "l"))
        for i, step in enumerate(calc.replace("\\n","\n").split("\n")):
            step = step.strip()
            if step:
                ps2.append(para(step, 16, bold=(i==len(calc.split("\\n"))-1),
                                col=T["hdr_bg"], font="Courier New",
                                bul="→", spc=4))
    shapes.append(txbox("sct", rx2+0.15, ry2+0.1, 6.18, 3.6, ps2))
    return slide_xml(shapes, T["bg"])

def s_two_col(s, T):
    title   = str(s.get("title",""))
    ltitle  = str(s.get("left_title",""))
    rtitle  = str(s.get("right_title",""))
    lpts    = s.get("left_points") or []
    rpts    = s.get("right_points") or []
    m       = _meta(s)
    ar      = is_ar(title)

    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])

    for side, (sx, st_, pts) in enumerate([(0.25, ltitle, lpts),
                                            (6.88, rtitle, rpts)]):
        w = 6.2
        shapes.append(rect(f"ch{side}", sx, 1.5, w, 0.52, T["hdr_bg"]))
        shapes.append(rect(f"cl{side}", sx, 1.5, 0.07, 0.52, T["hdr_line"]))
        sar = is_ar(st_)
        shapes.append(txbox(f"ct{side}", sx+0.12, 1.52, w-0.18, 0.46,
                            [para(st_, 15, bold=True, col="FFFFFF",
                                  alg="r" if sar else "c",
                                  font=smart_font(st_))]))
        shapes += white_card(f"cc{side}", sx, 2.1, w, 4.95, T, True)
        ps = []
        for pt in pts[:6]:
            pt = str(pt)
            bul = "◆" if is_ar(pt) else "▶"
            ps.append(para(pt, 15, col=T["bullet_col"],
                           bul=bul, font=smart_font(pt), spc=5))
        shapes.append(txbox(f"cb{side}", sx+0.2, 2.2, w-0.3, 4.75, ps))
    return slide_xml(shapes, T["bg"])

def s_stat(s, T):
    title = str(s.get("title",""))
    stats = s.get("stats") or []
    body  = str(s.get("body",""))
    m     = _meta(s)

    shapes = premium_header(title, T, slide_n=m['snum'],
                            lecturer=m['lecturer'],
                            institution=m['institution'])

    xs = [0.25, 4.55, 8.86]
    ww = 4.05
    for i, si in enumerate(stats[:3]):
        xp  = xs[i]
        val = str(si.get("value",""))
        lbl = str(si.get("label",""))
        src = str(si.get("note",""))
        ar  = is_ar(lbl)
        # White card
        shapes += white_card(f"sc{i}", xp, 1.5, ww, 5.1, T, False)
        # Top colored accent
        shapes.append(rect(f"sa{i}", xp, 1.5, ww, 0.1, T["hdr_line"]))
        # Big value
        vsz = 64 if len(val) < 6 else (48 if len(val) < 10 else 36)
        shapes.append(txbox(f"sv{i}", xp+0.1, 1.75, ww-0.2, 2.2,
                            [para(val, vsz, bold=True,
                                  col=T["stat_val"], alg="c",
                                  font="Georgia")]))
        # Label
        shapes.append(txbox(f"sl{i}", xp+0.1, 3.95, ww-0.2, 1.3,
                            [para(lbl, 15, col=T["stat_lbl"],
                                  alg="r" if ar else "c",
                                  font=smart_font(lbl))]))
        # Source note
        if src:
            shapes.append(txbox(f"sn{i}", xp+0.1, 5.2, ww-0.2, 0.3,
                                [para(src, 10, italic=True,
                                      col=T["footer_txt"], alg="c")]))
    if body:
        shapes.append(txbox("bd", 0.32, 6.55, 12.7, 0.55,
                            [para(body, 12, italic=True,
                                  col=T["footer_txt"], alg="c")]))
    return slide_xml(shapes, T["bg"])

def s_table(s, T):
    title   = str(s.get("title",""))
    headers = s.get("headers") or []
    rows    = s.get("rows") or []
    m       = _meta(s)

    shapes  = premium_header(title, T, slide_n=m['snum'],
                             lecturer=m['lecturer'],
                             institution=m['institution'])
    if headers and rows:
        shapes.append(native_table(headers, rows, T,
                                   x=0.25, y=1.5, w=12.83))
    else:
        shapes.append(txbox("nb", 0.32, 2.2, 12.7, 1.0,
                            [para("No table data.", 16,
                                  col=T["body_col"])]))
    return slide_xml(shapes, T["bg"])

def s_quote(s, T):
    title = str(s.get("title",""))
    body  = str(s.get("body",""))
    src   = str(s.get("source",""))
    m     = _meta(s)
    ar    = is_ar(body)

    shapes = premium_header(title, T, slide_n=m['snum'],
                            lecturer=m['lecturer'],
                            institution=m['institution'])
    # Quote mark
    shapes.append(txbox("qm", 0.32, 1.5, 1.5, 2.0,
                        [para('"', 120, bold=True,
                              col=T["hdr_line"], alg="l",
                              font="Georgia")]))
    # Quote text card
    shapes += white_card("qc", 0.25, 1.5, 12.83, 4.5, T, True)
    qsz = 22 if len(body) < 150 else (18 if len(body) < 250 else 15)
    shapes.append(txbox("qt", 1.6, 1.7, 11.3, 3.8,
                        [para(body, qsz, italic=True,
                              col=T["body_col"],
                              font=smart_font(body,"Georgia"),
                              alg="r" if ar else "l")]))
    if src:
        shapes.append(txbox("qs", 0.32, 6.15, 12.7, 0.85,
                            [para("— " + src, 13,
                                  col=T["stat_lbl"],
                                  alg="r" if ar else "l",
                                  italic=True)]))
    return slide_xml(shapes, T["bg"])

def s_conclusion(s, T):
    title   = str(s.get("title","Key Takeaways"))
    bullets = s.get("bullets") or []
    m       = _meta(s)
    ar      = is_ar(title)

    shapes  = [
        rect("bg",  0, 0, 13.33, 7.5,  T["hdr_bg"]),
        rect("hln", 0, 1.1, 13.33, 0.06, T["hdr_line"]),
        txbox("ti", 0.32, 0.1, 12.7, 0.92,
              [para(title, 34, bold=True, col=T["title_col"],
                    alg="r" if ar else "l",
                    font=smart_font(title,"Georgia"))]),
        rect("gb",  0, 7.18, 13.33, 0.32, T["hdr_line"]),
    ]
    if m['snum']:
        shapes.append(slide_num(m['snum'], T))
    shapes += footer_bar(T, lecturer=m['lecturer'],
                         institution=m['institution'])

    # Two columns of bullets as white cards
    mid   = max(1, len(bullets)//2)
    left  = bullets[:mid]
    right = bullets[mid:]
    for si, pts in enumerate([left, right]):
        sx = 0.25 if si==0 else 6.88
        shapes += white_card(f"ck{si}", sx, 1.22, 6.2, 5.75, T, True)
        ps = []
        for b in pts:
            b  = str(b)
            ps.append(para(b, 16, col=T["bullet_col"],
                           bul="✓", font=smart_font(b), spc=8))
        shapes.append(txbox(f"cb{si}", sx+0.2, 1.32, 5.9, 5.55, ps))
    return slide_xml(shapes, T["hdr_bg"])

def build_slide(s, T):
    s = clean_all(s)
    if "ac2" not in T: T = dict(T)
    t = s.get("type","bullets")
    if   t == "title":        return s_title(s, T)
    elif t == "section":      return s_section(s, T)
    elif t == "lecture":      return s_lecture(s, T)
    elif t == "formula":      return s_formula(s, T)
    elif t == "two_col":      return s_two_col(s, T)
    elif t == "stat_callout": return s_stat(s, T)
    elif t == "table":        return s_table(s, T)
    elif t == "quote":        return s_quote(s, T)
    elif t == "conclusion":   return s_conclusion(s, T)
    else:                     return s_bullets(s, T)

def assemble_pptx(xmls):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        n    = len(xmls)
        ct_s = "".join(
            f'<Override PartName="/ppt/slides/slide{i+1}.xml" '
            f'ContentType="application/vnd.openxmlformats-officedocument.'
            f'presentationml.slide+xml"/>' for i in range(n))
        z.writestr("[Content_Types].xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
            '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>'
            '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>'
            f'{ct_s}</Types>')
        z.writestr("_rels/.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
            '</Relationships>')
        z.writestr("docProps/app.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
            '<Application>Kaabe Academic AI</Application></Properties>')
        z.writestr("ppt/theme/theme1.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Kaabe">'
            '<a:themeElements><a:clrScheme name="Kaabe">'
            '<a:dk1><a:sysClr lastClr="000000" val="windowText"/></a:dk1>'
            '<a:lt1><a:sysClr lastClr="FFFFFF" val="window"/></a:lt1>'
            '<a:dk2><a:srgbClr val="1A2744"/></a:dk2>'
            '<a:lt2><a:srgbClr val="F5F7FA"/></a:lt2>'
            '<a:accent1><a:srgbClr val="C8960C"/></a:accent1>'
            '<a:accent2><a:srgbClr val="1B3A2D"/></a:accent2>'
            '<a:accent3><a:srgbClr val="1E3A8A"/></a:accent3>'
            '<a:accent4><a:srgbClr val="7C3AED"/></a:accent4>'
            '<a:accent5><a:srgbClr val="DC2626"/></a:accent5>'
            '<a:accent6><a:srgbClr val="0D9488"/></a:accent6>'
            '<a:hlink><a:srgbClr val="1E3A8A"/></a:hlink>'
            '<a:folHlink><a:srgbClr val="7C3AED"/></a:folHlink>'
            '</a:clrScheme>'
            '<a:fontScheme name="Kaabe">'
            '<a:majorFont><a:latin typeface="Georgia"/><a:ea typeface="Amiri"/><a:cs typeface="Amiri"/></a:majorFont>'
            '<a:minorFont><a:latin typeface="Calibri"/><a:ea typeface="Amiri"/><a:cs typeface="Amiri"/></a:minorFont>'
            '</a:fontScheme>'
            '<a:fmtScheme name="Kaabe">'
            '<a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>'
            '<a:lnStyleLst>'
            '<a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '<a:ln w="12700"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '<a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>'
            '</a:lnStyleLst>'
            '<a:effectStyleLst>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '<a:effectStyle><a:effectLst/></a:effectStyle>'
            '</a:effectStyleLst>'
            '<a:bgFillStyleLst>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>'
            '</a:bgFillStyleLst>'
            '</a:fmtScheme></a:themeElements></a:theme>')
        z.writestr("ppt/slideMasters/slideMaster1.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            ' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            ' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>'
            '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
            '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '</p:spTree></p:cSld>'
            '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1"'
            ' accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5"'
            ' accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
            '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>'
            '<p:txStyles><p:titleStyle><a:lstStyle/></p:titleStyle>'
            '<p:bodyStyle><a:lstStyle/></p:bodyStyle>'
            '<p:otherStyle><a:lstStyle/></p:otherStyle></p:txStyles>'
            '</p:sldMaster>')
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>'
            '</Relationships>')
        z.writestr("ppt/slideLayouts/slideLayout1.xml",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            ' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            ' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" type="blank">'
            '<p:cSld name="Blank"><p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/>'
            '<a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
            '</p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>')
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels",
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>'
            '</Relationships>')
        ids = "\n".join(f'<p:sldId id="{256+i}" r:id="rId{i+3}"/>' for i in range(n))
        prs_rels = "\n".join(
            f'<Relationship Id="rId{i+3}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i+1}.xml"/>'
            for i in range(n))
        for i, xml in enumerate(xmls):
            z.writestr(f"ppt/slides/slide{i+1}.xml", xml)
            z.writestr(f"ppt/slides/_rels/slide{i+1}.xml.rels",
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
                '</Relationships>')
        z.writestr("ppt/presentation.xml",
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            f' xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
            f' xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
            f' saveSubsetFonts="1">'
            f'<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
            f'<p:sldIdLst>{ids}</p:sldIdLst>'
            f'<p:sldSz cx="{SW}" cy="{SH}" type="custom"/>'
            f'<p:notesSz cx="{emu(7.5)}" cy="{emu(10)}"/>'
            f'</p:presentation>')
        z.writestr("ppt/_rels/presentation.xml.rels",
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            f'<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
            f'<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>'
            f'{prs_rels}</Relationships>')
    buf.seek(0)
    return buf.read()


for k, v in {
    "tool":"slides","pdf_b64":None,"filename":"",
    "chat":[],"fc_idx":0,"fc_show":False,
    "mcq_data":None,"sum_data":None,"exam_data":None,"fc_data":None,"quiz_data":None,"quiz_answers":{},"quiz_submitted":False,
    "exam_sections":[
        {"name":"Section A","name_ar":"القسم أ","type":"mcq",         "marks":20,"num_q":10,"desc":"Multiple choice questions","desc_ar":"أسئلة الاختيار من متعدد"},
        {"name":"Section B","name_ar":"القسم ب","type":"short_answer","marks":30,"num_q":5, "desc":"Short answer questions","desc_ar":"أسئلة الإجابة القصيرة"},
        {"name":"Section C","name_ar":"القسم ج","type":"long_answer", "marks":30,"num_q":3, "desc":"Long answer questions","desc_ar":"أسئلة الإجابة المطولة"},
    ]
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    # ── Language first — everything else depends on it ──────
    st.markdown("### 🌐 Language")
    lang_mode = st.radio("", ["🇬🇧  English", "🇸🇦  Arabic"], label_visibility="collapsed")
    ar_only   = lang_mode == "🇸🇦  Arabic"
    show_ar   = ar_only  # alias used throughout UI
    st.markdown("---")

    # ── API Key — inline paste, hidden, no external wall ───────
    st.markdown("### 🔑 " + ("مفتاح Gemini API" if ar_only else "Gemini API Key"))
    api_key = st.text_input(
        "",
        type="password",
        placeholder="Paste key here — AIzaSy..." if not ar_only else "الصق المفتاح هنا — AIzaSy...",
        label_visibility="collapsed",
        help="Get free key: aistudio.google.com/app/apikey"
    )
    if api_key:
        st.markdown('<div style="font-size:.72rem;color:#10b981;margin-top:-6px">✓ ' + ("مفتاح نشط" if ar_only else "Key active") + '</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="font-size:.7rem;color:#6366f1;margin-top:-4px"><a href="https://aistudio.google.com/app/apikey" target="_blank" style="color:#6366f1;text-decoration:none">' + ("← احصل على مفتاح مجاني" if ar_only else "Get free key →") + '</a></div>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Upload ───────────────────────────────────────────────
    st.markdown("### 📄 " + ("رفع ملف PDF" if ar_only else "Upload PDF"))
    uploaded = st.file_uploader("", type=["pdf"], label_visibility="collapsed")
    if uploaded:
        b64 = base64.standard_b64encode(uploaded.getvalue()).decode()
        st.session_state.pdf_b64 = b64
        st.session_state.filename = uploaded.name
        kb = len(uploaded.getvalue()) // 1024
        st.markdown(
            f'<div style="background:#071a0e;border:1px solid #14532d;border-radius:8px;padding:.55rem .9rem;font-size:.78rem;color:#4ade80">' +
            f"✓ {uploaded.name}<br>" +
            f'<span style="color:#5a7099">{kb} KB</span></div>',
            unsafe_allow_html=True)
    st.markdown("---")

    # ── Theme ────────────────────────────────────────────────
    st.markdown("### 🎨 " + ("سمة الشرائح" if ar_only else "Slide Theme"))
    sel_theme = st.selectbox("", list(THEMES.keys()), label_visibility="collapsed")
    st.markdown("---")

    # ── Settings ─────────────────────────────────────────────
    st.markdown("### ⚙️ " + ("الإعدادات" if ar_only else "Settings"))
    num_slides  = st.slider("Slides" if not ar_only else "عدد الشرائح",  6, 20, 10)
    num_mcq     = st.slider("MCQ Qs" if not ar_only else "عدد الأسئلة",  5, 30, 15)
    num_fc      = st.slider("Flashcards" if not ar_only else "البطاقات",  5, 25, 12)
    difficulty  = st.selectbox(
        "Exam difficulty" if not ar_only else "مستوى الاختبار",
        ["Easy","Medium","Hard","Mixed"] if not ar_only else ["سهل","متوسط","صعب","مختلط"])
    course_name = st.text_input(
        "Course" if not ar_only else "اسم المادة",
        placeholder="e.g. BBA Mathematics" if not ar_only else "مثال: الرياضيات")
    institution = st.text_input(
        "Institution" if not ar_only else "المؤسسة",
        placeholder="e.g. University of Somalia" if not ar_only else "مثال: جامعة الصومال")
    lecturer    = st.text_input(
        "Lecturer" if not ar_only else "اسم المحاضر",
        placeholder="e.g. Dr. Ahmed" if not ar_only else "مثال: د. أحمد")
    focus_topic = st.text_input(
        "Focus topic" if not ar_only else "موضوع التركيز",
        placeholder="e.g. probability, forces" if not ar_only else "مثال: الاحتمالات، القوى")

# ══════════════════════════════════════════════════════════════
# HERO
# ══════════════════════════════════════════════════════════════
fn = st.session_state.filename
if ar_only:
    _htitle  = "كعبه"
    _hsubt   = "منصة الذكاء الاصطناعي الأكاديمية"
    _hdesc   = "من PDF إلى شرائح احترافية · أسئلة · اختبارات · ملخصات · بطاقات · معلم ذكي"
    _badge   = "جاهز للاستخدام"
    _nopdf   = "لا يوجد ملف"
    _lang_lbl= "عربي"
    _key_lbl = "🔑 مفتاح مُدخل" if api_key else "🔑 لا يوجد مفتاح"
else:
    _htitle  = "Kaabe"
    _hsubt   = "Academic AI Platform"
    _hdesc   = "PDF → Professional Slides · MCQ · Exams · Summaries · Flashcards · AI Tutor"
    _badge   = "Ready to use"
    _nopdf   = "No PDF uploaded"
    _lang_lbl= "English"
    _key_lbl = "🔑 Key ready" if api_key else "🔑 No key"

_fn_display = (fn[:24]+"…") if len(fn)>26 else (fn or _nopdf)
_key_color  = "#10b981" if api_key else "#ef4444"
_pdf_color  = "#10b981" if fn else "#ef4444"

st.markdown(f"""
<div class="hero-banner">
  <div class="hero-inner">
    <div class="hero-left">
      <div class="hero-badge"><span></span>{_badge} — Kaabe v4</div>
      <div class="hero-title">{_htitle}</div>
      <div class="hero-arabic">{_hsubt}</div>
      <div class="hero-desc">{_hdesc}</div>
    </div>
    <div class="hero-right-panel">
      <div class="stat-chip"><b style="color:{_key_color}">{_key_lbl}</b>Gemini API</div>
      <div class="stat-chip"><b style="color:{_pdf_color}">📄 {_fn_display}</b>PDF Document</div>
      <div class="stat-chip"><b>🌐 {_lang_lbl}</b>Language</div>
      <div class="stat-chip"><b>🎨 {sel_theme}</b>Slide Theme</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


