"""Two 1080x1350 share cards for the Bengali STT serving-speed benchmark (HTML -> PNG via Playwright Chromium)."""
import json, math, sys, os
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "data.json"))
FONT = os.environ.get("FONTDIR", "fonts")
M = [  # key, display, hf id, colour, server
    ("N40", "cohere-transcribe-2.0-nano-bn-BD", "ehzawad/cohere-transcribe-2.0-nano-bn-BD", "#0B7A5F", "vLLM"),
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
td{{padding:15px 8px;border-top:1px solid #E3E7EE;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
td:first-child{{text-align:left}}
.mname{{font-family:Manrope;font-weight:800;font-size:19px;letter-spacing:-.2px;white-space:nowrap}} .mid{{font-family:Manrope;font-size:13px;color:#6B7380;margin-top:3px;white-space:normal;max-width:390px}}
.dot{{display:inline-block;width:14px;height:14px;border-radius:7px;margin-right:10px;vertical-align:1px}}
tr.hi td{{background:#EEF7F3}} tr.hi td:first-child{{border-radius:12px 0 0 12px}} tr.hi td:last-child{{border-radius:0 12px 12px 0}}
.big{{font-weight:800;color:#0B7A5F}}
.box{{margin-top:24px;border:1.5px solid #E3E7EE;border-radius:18px;padding:18px 22px;background:#FFFFFFCC;font-size:18px;line-height:1.5;color:#2D3748}}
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
    g.append(f'<text x="{L+pw/2:.1f}" y="{H-8}" text-anchor="middle" font-size="18" font-weight="700" fill="#3B4A63">requests in flight at the same time (log scale)</text>')
    for k, name, hf, col, srv in reversed(M):
        pts = [(xs(c), ys(v(k, c))) for c in LV if v(k, c) is not None]
        wdt = 6 if k == "N40" else 3.5
        g.append('<polyline fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" points="%s"/>' % (col, wdt, " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)))
        for x, y in pts:
            g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if k=="N40" else 4.5}" fill="#fff" stroke="{col}" stroke-width="{3 if k=="N40" else 2.5}"/>')
        lx, ly = pts[-1]
        off = {"N40": -2, "RB": 10, "FC": -14, "W2V": 4, "TW": 2, "VS": 22}[k]
        lab = {"N40": "Nano", "RB": "Rumble", "FC": "FastConformer †", "W2V": "wav2vec2 †", "TW": "Whisper-med", "VS": "Voxtral Slim"}[k]
        g.append(f'<text x="{lx+14:.1f}" y="{ly+6+off:.1f}" font-size="{19 if k=="N40" else 17}" font-weight="{800 if k=="N40" else 600}" fill="{col}">{lab} {v(k,4096):,.0f}×</text>')
    g.append("</svg>")
    return "".join(g)
FOOT = ("Hardware: a single NVIDIA Blackwell GPU, the same for every model (exact configuration not disclosed because of infrastructure constraints). "
        "Same Bengali clips for every model (2–25 s, mean 11.5 s), OpenAI-style /v1/audio/transcriptions, greedy decoding, one pass per level, 0 failed requests. "
        "Served with vLLM except † (vLLM cannot serve CTC/NeMo models; a simple batching server with the same API was used, so those numbers are lower bounds). "
        "Workload, scripts and raw results: huggingface.co/datasets/ehzawad/bengali-stt-serving-speed")
def page(body, n):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><div class="brand">huggingface.co/<span>ehzawad</span></div><div class="pg">{n} / 02</div></div>{body}
<div class="foot">{FOOT}<div class="tag"><div>BENGALI SPEECH-TO-TEXT. <span>SERVED FAST.</span></div><div>{'Swipe →' if n=='01' else ''}</div></div></div></body></html>"""
n4 = v("N40", 2048)
p1 = page(f"""<div class="kick">SERVING SPEED · BENGALI SPEECH-TO-TEXT · 6 MODELS</div>
<h1>An hour of Bengali audio<br>in 1.4 seconds.</h1>
<div class="sub"><b>cohere-transcribe-2.0-nano-bn-BD</b> keeps scaling as load grows: <b>{n4:,.0f}× real time</b> with 2,048 requests in flight, about <b>2×</b> the next model and <b>14×</b> Whisper-medium, on a single Blackwell GPU.</div>
<div class="chip"><b>“In flight”</b> = requests the server is working on at the same moment. <b>1</b> = a single user who waits for each answer before sending the next. <b>2,048</b> = 2,048 users sending audio at once.  <b>× real time</b>: 1,000× = 1 hour of audio transcribed in 3.6 s.</div>
<div style="margin-top:22px">{chart()}</div>""", "01")
rows = []
for k, name, hf, col, srv in M:
    cls = ' class="hi"' if k == "N40" else ""
    cells = "".join(f'<td{" class=big" if k=="N40" else ""}>{v(k,c,1):.2f} s</td>' if v(k,c,1) < 1 else f'<td{" class=big" if k=="N40" else ""}>{v(k,c,1):.0f} s</td>' for c in (1, 64, 2048, 4096))
    hr = 3600 / v(k, 2048)
    rows.append(f'<tr{cls}><td><div class="mname"><span class="dot" style="background:{col}"></span>{name}</div><div class="mid">{hf} · {srv}</div></td>{cells}<td{" class=big" if k=="N40" else ""}>{hr:.1f} s</td></tr>')
p2 = page(f"""<div class="kick">WHAT EACH USER WAITS · MEDIAN, SECONDS</div>
<h1>Shorter waits at<br>every load.</h1>
<div class="sub">With 2,048 users at once, half of them get their transcript within <b>8 s</b> from Nano, 14 s from Rumble and about <b>2 minutes</b> from Whisper-medium and Voxtral Slim.</div>
<table><tr><th>Model</th><th>1 at a time</th><th>64</th><th>2,048</th><th>4,096</th><th>1 h audio*</th></tr>{''.join(rows)}</table>
<div class="box"><h3>HOW TO READ IT</h3>Each cell is the <b>median wait per request</b>: half of the requests finished faster. Columns are <b>requests in flight</b>, i.e. processed together on the same server: “1 at a time” is a single user; 64, 2,048 and 4,096 are that many users sending audio at once. * Time to transcribe one hour of audio at 2,048 in flight (from throughput). Lower is better everywhere.</div>""", "02")
open("card1.html", "w").write(p1); open("card2.html", "w").write(p2); print("ok")
