"""Three 1080x1350 share cards for the Bengali STT speed and accuracy benchmark (HTML -> PNG via Playwright Chromium)."""
import json, math, sys, os
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "data.json"))
FONT = os.environ.get("FONTDIR", "fonts")
M = [  # key, display, hf id, colour, server
    ("N40", "cohere-transcribe-2.0-nano-bn", "ehzawad/cohere-transcribe-2.0-nano-bn", "#0B7A5F", "vLLM"),
    ("RB",  "Rumble-2-Flash-bn", "ehzawad/Rumble-2-Flash-bn", "#E0701B", "vLLM"),
    ("FC",  "titu_stt_bn_fastconformer", "hishab/titu_stt_bn_fastconformer", "#2563C9", "batching server †"),
    ("W2V", "wav2vec2 Bengali (Kaggle)", "nischaydnk/bengali-wav2vec2-finetuned", "#8B5CC4", "batching server †"),
    ("TW",  "Tugstugi Whisper-medium", "bengaliAI/tugstugi_bengaliai-asr_whisper-medium", "#C0365A", "vLLM"),
    ("VS",  "Voxtral-Mini-Slim-bn", "ehzawad/Voxtral-Mini-Slim-bn", "#7D8590", "vLLM"),
]
LV = [1, 16, 64, 256, 512, 1024, 2048, 4096]
def v(k, c, i=0):
    s = D[k].get(str(c)); return None if s is None else s[i]
CSS = f"""
@font-face{{font-family:Inter;src:url('{FONT}/Inter.ttf')}}
@font-face{{font-family:Manrope;src:url('{FONT}/Manrope.ttf')}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;font-family:Inter,sans-serif;color:#141821;
 background:radial-gradient(1200px 700px at 110% -10%,#D8F1E8 0%,rgba(216,241,232,0) 60%),linear-gradient(180deg,#FFFFFF 0%,#F6F8FB 100%);
 padding:64px 64px 48px;position:relative}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.brand{{font-family:Manrope;font-weight:800;font-size:28px;letter-spacing:-.3px}}
.brand span{{color:#0B7A5F}}
.pg{{font-family:Manrope;font-weight:700;letter-spacing:4px;color:#3B4A63;font-size:22px}}
.kick{{margin-top:44px;font-family:Manrope;font-weight:800;letter-spacing:4px;font-size:19px;color:#3B4A63}}
h1{{font-family:Manrope;font-weight:800;font-size:62px;letter-spacing:-2px;line-height:1.05;margin-top:14px}}
.sub{{font-size:23px;line-height:1.42;color:#4A5568;margin-top:16px}}
.sub b{{color:#141821}}
.chip{{margin-top:22px;background:#EEF7F3;border:1.5px solid #BFE5D7;border-radius:16px;padding:16px 20px;font-size:19px;line-height:1.45;color:#1F3B33}}
.chip b{{color:#0B7A5F}}
.foot{{position:absolute;left:64px;right:64px;bottom:40px;font-size:15px;line-height:1.5;color:#6B7380}}
.foot .tag{{display:flex;justify-content:space-between;margin-top:14px;font-family:Manrope;font-weight:800;letter-spacing:3px;font-size:17px;color:#3B4A63}}
.foot .tag span{{color:#0B7A5F}}
table{{border-collapse:separate;border-spacing:0;width:100%;margin-top:26px;font-size:20px}}
th{{font-family:Manrope;font-weight:800;font-size:14px;letter-spacing:1.2px;white-space:nowrap;color:#3B4A63;text-align:right;padding:0 10px 12px;text-transform:uppercase}}
th:first-child{{text-align:left}}
td{{padding:15px 8px;border-top:1px solid #E3E7EE;text-align:right;vertical-align:middle;font-variant-numeric:tabular-nums;white-space:nowrap}}
td:first-child{{text-align:left}}
.mname{{font-family:Manrope;font-weight:800;font-size:19px;letter-spacing:-.2px;white-space:nowrap}} .mid{{font-family:Manrope;font-size:13px;color:#6B7380;margin-top:3px;white-space:normal;max-width:390px}}
.dot{{display:inline-block;width:14px;height:14px;border-radius:7px;margin-right:10px;vertical-align:1px}}
tr.hi td{{background:#EEF7F3}} tr.hi td:first-child{{border-radius:12px 0 0 12px}} tr.hi td:last-child{{border-radius:0 12px 12px 0}}
.big{{font-weight:800;color:#0B7A5F}}
.box{{margin-top:24px;border:1.5px solid #E3E7EE;border-radius:18px;padding:18px 22px;background:#FFFFFFCC;font-size:18px;line-height:1.5;color:#2D3748}}
.sec{{display:flex;justify-content:space-between;align-items:baseline;margin-top:30px;padding-bottom:10px;border-bottom:1.5px solid #E3E7EE;font-family:Manrope;font-weight:800;font-size:15px;letter-spacing:2.5px;color:#3B4A63}}
.sec .note{{font-family:Inter;font-weight:500;letter-spacing:0;font-size:15px;color:#6B7380}}
.bars{{margin-top:12px}}
.brow{{display:flex;align-items:center;height:33px}}
.bl{{width:300px;font-family:Manrope;font-weight:700;font-size:18px}}
.bhi .bl{{font-weight:800}}
.bt{{flex:1;display:flex;align-items:center;gap:12px}}
.bb{{height:18px;border-radius:9px;opacity:.9}}
.bhi .bb{{height:24px;border-radius:12px;opacity:1}}
.bv{{font-size:18px;font-variant-numeric:tabular-nums;color:#2D3748;white-space:nowrap}}
.bhi .bv{{font-weight:800;color:#0B7A5F;font-size:20px}}
.pc{{color:#6B7380;font-size:18px;padding-right:18px !important}} .pchi{{color:#0B7A5F;font-weight:800}}
.t2{{margin-top:6px}} .t3 td.wcell{{font-size:19px;padding:11px 6px}} .t3 th{{padding:0 6px 12px}} td.best{{font-weight:800;color:#141821}} td.nanox{{color:#0B7A5F;font-weight:600}} .t2 td{{padding:11px 8px}}
.box h3{{font-family:Manrope;font-size:15px;letter-spacing:3px;color:#3B4A63;margin-bottom:8px}}
"""
def chart():
    W, H = 952, 520; L, R, T, B = 78, 210, 18, 70
    pw, ph = W - L - R, H - T - B
    xs = lambda c: L + pw * math.log2(c) / math.log2(4096)
    ymax = 2800
    ys = lambda y: T + ph * (1 - y / ymax)
    g = [f'<svg width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" font-family="Inter">']
    for y in range(0, 2801, 700):
        g.append(f'<line x1="{L}" y1="{ys(y):.1f}" x2="{L+pw}" y2="{ys(y):.1f}" stroke="#E3E7EE" stroke-width="1.5"/>')
        g.append(f'<text x="{L-12}" y="{ys(y)+6:.1f}" text-anchor="end" font-size="17" fill="#6B7380">{y:,}×</text>')
    for c in LV:
        g.append(f'<line x1="{xs(c):.1f}" y1="{T}" x2="{xs(c):.1f}" y2="{T+ph}" stroke="#EEF1F5" stroke-width="1"/>')
        g.append(f'<text x="{xs(c):.1f}" y="{T+ph+30}" text-anchor="middle" font-size="17" fill="#4A5568">{c:,}</text>')
    g.append(f'<text x="{L+pw/2:.1f}" y="{H-8}" text-anchor="middle" font-size="18" font-weight="700" fill="#3B4A63">users sending audio at the same time (log scale)</text>')
    for k, name, hf, col, srv in reversed(M):
        pts = [(xs(c), ys(v(k, c))) for c in LV if v(k, c) is not None]
        wdt = 6 if k == "N40" else 3.5
        g.append('<polyline fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" points="%s"/>' % (col, wdt, " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)))
        for x, y in pts:
            g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if k=="N40" else 4.5}" fill="#fff" stroke="{col}" stroke-width="{3 if k=="N40" else 2.5}"/>')
        lx, ly = pts[-1]
        off = {"N40": -2, "RB": 10, "FC": -14, "W2V": 4, "TW": 2, "VS": 22}[k]
        lab = {"N40": "Nano", "RB": "Rumble", "FC": "FastConformer †", "W2V": "wav2vec2 †", "TW": "Whisper-med", "VS": "Voxtral Slim"}[k]
        if k == "N40":
            g.append(f'<text x="{lx+14:.1f}" y="{ly-6:.1f}" font-size="19" font-weight="800" fill="{col}"><tspan x="{lx+14:.1f}">Cohere Transcribe</tspan><tspan x="{lx+14:.1f}" dy="23">2.0 Nano {v(k,4096):,.0f}×</tspan></text>')
        else:
            g.append(f'<text x="{lx+14:.1f}" y="{ly+6+off:.1f}" font-size="17" font-weight="600" fill="{col}">{lab} {v(k,4096):,.0f}×</text>')
    g.append("</svg>")
    return "".join(g)
FOOT = ("Hardware: a single NVIDIA Blackwell GPU, the same for every model (exact configuration not disclosed because of infrastructure constraints). "
        "Same Bengali clips for every model (2–25 s, mean 11.5 s), OpenAI-style /v1/audio/transcriptions, greedy decoding, one pass per level, 0 failed requests. "
        "Served with vLLM except †: vLLM does not support CTC/NeMo models, so those two ran without vLLM's serving optimizations (continuous batching, CUDA graphs, parallel preprocessing) on a simple batching server with the same API; their numbers are not their best possible speed. "
        "Test clips: huggingface.co/datasets/ehzawad/bengali-stt-benchmark-testsets · code: github.com/ehzawad/bengali-stt-vllm-benchmark")
FOOT2 = ("Same setup as card 1: a single NVIDIA Blackwell GPU, same Bengali clips for every model, greedy decoding, 0 failed requests. "
         "† not served with vLLM (unsupported model type), so not their best possible speed. "
         "One-hour times are from throughput with 2,048 users at once. Test clips: huggingface.co/datasets/ehzawad/bengali-stt-benchmark-testsets")
def page(body, n, foot=None):
    foot = foot or FOOT
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><div class="brand">huggingface.co/<span>ehzawad</span></div><div class="pg">{n} / 03</div></div>{body}
<div class="foot">{foot}<div class="tag"><div>BENGALI SPEECH-TO-TEXT. <span>SERVED FAST.</span></div><div>{'Swipe →' if n in ('01','02') else ''}</div></div></div></body></html>"""
n4 = v("N40", 2048)
p1 = page(f"""<div class="kick">SERVING SPEED · BENGALI SPEECH-TO-TEXT · 6 MODELS</div>
<h1>An hour of Bengali audio<br>in 1.4 seconds.</h1>
<div class="sub"><b>cohere-transcribe-2.0-nano-bn</b> keeps scaling as load grows: <b>{n4:,.0f}× real time</b> with 2,048 users at once, about <b>2×</b> the next model and <b>14×</b> Whisper-medium, on a single Blackwell GPU.</div>
<div class="chip"><b>Users at once</b> = how many people send a clip at the same moment. <b>1 user</b> waits for each answer before sending the next. <b>× real time</b>: 1,000× = 1 hour of audio transcribed in 3.6 s.</div>
<div style="margin-top:22px">{chart()}</div>""", "01")
PARAMS = {"N40": 456215455, "RB": 423387648, "FC": 115639777, "W2V": 315526871, "TW": 763857920, "VS": 1830490112}  # counted from the weight files
def pfmt(n): return f"{n/1e9:.2f}B" if n >= 1e9 else f"{n/1e6:.0f}M"
SHORT = {"N40": "Cohere Transcribe 2.0 Nano", "RB": "Rumble", "FC": "FastConformer †", "W2V": "wav2vec2 †", "TW": "Whisper-medium", "VS": "Voxtral Slim"}
# section A: time to transcribe one hour of audio at 2,048 users at once (from throughput), bars, shortest first
hrs = sorted(((3600 / v(k, 2048), k, col) for k, _, _, col, _ in M))
mx = max(h for h, _, _ in hrs)
bars = []
for h, k, col in hrs:
    hi = k == "N40"
    w = max(1.2, 84 * h / mx)
    bars.append(f'<div class="brow{" bhi" if hi else ""}"><div class="bl" style="color:{col if hi else "#2D3748"}">{SHORT[k]}</div>'
                f'<div class="bt"><div class="bb" style="width:{w:.1f}%;background:{col}"></div><div class="bv">{h:.1f} s</div></div></div>')
rows = []
for k, name, hf, col, srv in sorted(M, key=lambda m: v(m[0], 2048, 1)):  # order by median wait at 2,048 users
    cls = ' class="hi"' if k == "N40" else ""
    big = " class=big" if k == "N40" else ""
    cells = "".join(f'<td{big}>{v(k,c,1):.2f} s</td>' if v(k,c,1) < 1 else f'<td{big}>{v(k,c,1):.1f} s</td>' for c in (1, 64, 2048, 4096))
    rows.append(f'<tr{cls}><td><div class="mname"><span class="dot" style="background:{col}"></span>{name}</div><div class="mid">{hf} · {srv}</div></td><td class="pc{" pchi" if k=="N40" else ""}">{pfmt(PARAMS[k])}</td>{cells}</tr>')
p2 = page(f"""<div class="kick">WHAT EACH USER WAITS</div>
<h1 style="font-size:56px">Shorter waits at every load.</h1>
<div class="sub">With 2,048 users at once, half of them get their transcript within <b>{v('N40',2048,1):.1f} s</b> from Nano, {v('RB',2048,1):.1f} s from Rumble and about <b>2 minutes</b> from Voxtral Slim and Whisper-medium.</div>
<div class="sec"><div>ONE HOUR OF AUDIO, TRANSCRIBED IN</div><div class="note">shorter is better</div></div>
<div class="bars">{''.join(bars)}</div>
<div class="sec"><div>MEDIAN WAIT PER REQUEST</div><div class="note">half of the requests finished faster · lower is better</div></div>
<table class="t2"><tr><th>Model</th><th>Params</th><th>1 user</th><th>64 users</th><th>2,048 users</th><th>4,096 users</th></tr>{''.join(rows)}</table>""", "02", FOOT2)
# ---- card 3: accuracy (same six models) ----
from decimal import Decimal, ROUND_HALF_UP
def r1(x): return str(Decimal(str(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
ACC = {  # WER %, unmodified scorer; FLEURS bn_in test (920); average = equal-weight mean of SVQ, SPRING-INX, MUCS, panel, audiobooks
    "N40": {"fleurs": 13.65, "sets": [16.10, 26.64, 23.31, 25.86, 18.62]},
    "RB":  {"fleurs": 14.88, "sets": [16.97, 26.85, 23.18, 26.58, 20.01]},
    "FC":  {"fleurs": 36.21, "sets": [101.05, 37.64, 49.31, 55.13, 46.97]},
    "W2V": {"fleurs": 24.40, "sets": [30.48, 47.85, 36.36, 46.74, 32.54]},
    "TW":  {"fleurs": 16.26, "sets": [18.25, 33.30, 26.94, 36.68, 20.38]},
    "VS":  {"fleurs": 14.74, "sets": [16.44, 26.16, 21.41, 26.51, 18.62]},
}
for k in ACC: ACC[k]["avg"] = sum(ACC[k]["sets"]) / 5
order = sorted(M, key=lambda m: ACC[m[0]]["fleurs"])
fmx = max(ACC[k]["fleurs"] for k in ACC)
bars3 = []
for k, name, hf, col, srv in order:
    hi = k == "N40"; f = ACC[k]["fleurs"]
    bars3.append(f'<div class="brow{" bhi" if hi else ""}"><div class="bl" style="color:{col if hi else "#2D3748"}">{SHORT[k].replace(" †","")}</div>'
                 f'<div class="bt"><div class="bb" style="width:{84*f/fmx:.1f}%;background:{col}"></div><div class="bv">{r1(f)}%</div></div></div>')
rows3 = []
COLS = [("FLEURS", lambda k: ACC[k]["fleurs"])] + [(n, (lambda i: (lambda k: ACC[k]["sets"][i]))(i)) for i, n in enumerate(["SVQ", "SPRING", "MUCS", "Panel", "Books"])]
best = [min(Decimal(r1(f(m[0]))) for m in M) for _, f in COLS]
for k, name, hf, col, srv in order:
    cls = ' class="hi"' if k == "N40" else ""
    cells = ""
    for (cn, f), b in zip(COLS, best):
        val = r1(f(k)); isb = Decimal(val) == b
        c = "big" if k == "N40" else ("best" if isb else "")
        if k == "N40" and not isb: c = "nanox"
        cells += f'<td class="{c} wcell">{val}</td>'
    rows3.append(f'<tr{cls}><td><div class="mname"><span class="dot" style="background:{col}"></span>{name}</div><div class="mid">{hf}</div></td>{cells}</tr>')
FOOT3 = ("WER = share of words wrong. FLEURS = google/fleurs Bengali test (920 clips) · SVQ = Google Simple Voice Questions (5,300) · SPRING = SPRING-INX code-mixed (1,301) · "
         "MUCS = code-mixed lectures (2,618) · Panel = mixed public sets (1,055) · Books = 4 audiobooks. Same text normalisation and greedy decoding for every model. "
         "FastConformer adds extra words on noisy and silent audio, which pushes its SVQ WER past 100%. "
         "Data: huggingface.co/datasets/ehzawad/bengali-stt-benchmark-testsets · code: github.com/ehzawad/bengali-stt-vllm-benchmark")
p3 = page(f"""<div class="kick">ACCURACY · WORD ERROR RATE</div>
<h1 style="font-size:56px">Fast, and just as accurate.</h1>
<div class="sub">Best or tied on <b>4 of 6</b> test sets, including FLEURS (<b>{r1(ACC['N40']['fleurs'])}%</b>). Voxtral Slim, a model <b>4×</b> its size and <b>15×</b> slower, leads on the two code-mixed sets.</div>
<div class="sec"><div>FLEURS · STANDARD BENGALI TEST</div><div class="note">WER · lower is better</div></div>
<div class="bars">{''.join(bars3)}</div>
<div class="sec"><div>WORD ERROR RATE (%) ON EVERY TEST SET</div><div class="note">bold = best in column · lower is better</div></div>
<table class="t2 t3"><tr><th>Model</th>{''.join(f"<th>{c}</th>" for c, _ in COLS)}</tr>{''.join(rows3)}</table>""", "03", FOOT3)
open("card1.html", "w").write(p1); open("card2.html", "w").write(p2); open("card3.html", "w").write(p3); print("ok")
