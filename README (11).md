# 🎓 Kaabe — Academic AI Platform
## كعبه — منصة الذكاء الاصطناعي الأكاديمية

> **Built for university lecturers · Somalia & beyond**
> مبنية للمحاضرين الجامعيين · الصومال والعالم

---

## What is Kaabe?

Kaabe is a complete AI-powered academic platform. Upload any PDF lecture material and get 6 powerful tools instantly — in **English or Arabic**.

---

## 6 Tools

| Tool | Output | Description |
|------|--------|-------------|
| 📊 **Lecture Slides** | `.pptx` | Professional slides with formulas, worked examples, calculations, real tables |
| ❓ **MCQ Generator** | `.docx` | Multiple choice questions with answers & explanations |
| 📝 **Exam Paper** | `.docx` | Full Word exam — MCQ, short answer, long answer, calculation, matching, case study |
| 📋 **Smart Summary** | `.docx` | Key concepts, terms, formulas, mind map, conclusions |
| 🃏 **Flashcards** | `.txt` | Interactive flip cards — study anywhere |
| 💬 **AI Tutor** | Chat | Ask any question — responds like a professor |

---

## Key Features

- ✅ **Bilingual** — English and Arabic, fully separated (no mixing)
- ✅ **Smart Arabic** — auto RTL, Amiri font, correct alignment
- ✅ **Real Word tables** — colored headers, alternating rows, professional layout
- ✅ **Native PPTX tables** — real editable PowerPoint tables, not text grids
- ✅ **Professional slide design** — gradient headers, accent bars, slide numbers
- ✅ **Multi-batch generation** — 20 slides? No problem. Splits into batches to beat API token limits
- ✅ **Auto rate-limit retry** — tries 5 Gemini models automatically if one is busy
- ✅ **Custom exam builder** — choose question types per section (MCQ, True/False, Short Answer, Long Answer, Calculation, Fill in Blank, Matching, Case Study)
- ✅ **Zero external packages** — only `streamlit` + `requests` (works on Python 3.14)

---

## Files (3 only)

```
app.py              ← full platform (2000+ lines)
requirements.txt    ← streamlit + requests
README.md           ← this file
```

---

## Get FREE Gemini API Key

1. Go to **https://aistudio.google.com/app/apikey**
2. Sign in with your Google account
3. Click **Create API Key**
4. Copy it — looks like `AIzaSy...`
5. Paste into the Kaabe sidebar

> ✅ Completely free · No credit card · 15 requests/minute

---

## Deploy on Streamlit Cloud (Free, permanent)

1. Create a GitHub repo (e.g. `kaabe-ai`)
2. Upload `app.py` + `requirements.txt` + `README.md`
3. Go to **share.streamlit.io**
4. Click **New app** → select your repo → set main file to `app.py`
5. Click **Deploy**

Your Kaabe link will be live forever for free.

---

## How Slide Generation Works

Kaabe uses a **2-step multi-batch** approach to guarantee all slides are generated:

```
Step 1 — Outline call
  → Gets all slide titles + types (fast, ~500 tokens)

Step 2 — Content batches (5 slides per call)
  → 10 slides = 2 calls
  → 15 slides = 3 calls
  → 20 slides = 4 calls
  → Each call fills 5 slides with full content
```

This solves the token limit problem that causes other tools to return only 2–3 slides.

---

## Slide Types

| Type | Content |
|------|---------|
| `title` | Cover slide — title, subtitle, author |
| `bullets` | 5 specific key facts from the document |
| `lecture` | Theory → Formula → Worked Example → Step-by-step Calculation |
| `formula` | Hero formula box → Variable definitions → Numerical example → Solution |
| `two_col` | Side-by-side comparison with 4 points each |
| `table` | Native PowerPoint table with exact data from PDF |
| `stat_callout` | 3 large statistics with labels and context |
| `conclusion` | Key takeaways with checkmarks |

---

## requirements.txt

```
streamlit
requests
```

> No version pins — Streamlit Cloud uses its pre-installed versions.

---

*Kaabe — Knowledge for everyone.*
*كعبه — المعرفة للجميع.*
