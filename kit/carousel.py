"""SharpByte carousel kit: tokens, CSS, slide chrome, photo treatment and the PNG renderer.

    from carousel import *
    setup(HERE, total=7, name="sharpbyte-my-topic")
    duotone("photo.jpg", "cover.jpg", "#04182b", "#eef8ff", 0.72)
    render([slide_html, ...])

Slides are 1080 x 1350 CSS px, rendered at 2x by headless Chrome or Edge.
"""
import html
import os
import pathlib
import shutil
import subprocess
import sys
import time

KIT = pathlib.Path(__file__).parent
ASSETS = KIT / "assets"
W, H, SCALE = 1080, 1350, 2

NAVY, NAVY9, INK, PAPER, EDGE = "#0c4b78", "#0a2a45", "#090f15", "#f6f6f6", "#dfe3e7"
B2, B3, B4, B6, B7 = "#bde1fa", "#7fc6f4", "#41aeef", "#0b75be", "#0a5d9a"
AMBER, AMBER_INK = "#e8a020", "#a86a00"
A5, A7 = "#646e76", "#454a50"
CW = 904  # inner width of a chart card: draw SVGs this wide

OUT = PHOTOS = None
N, NAME = 7, "sharpbyte-carousel"


def setup(here, total, name):
    """Call once: the post's folder, the number of slides, and the PNG file prefix."""
    global OUT, PHOTOS, N, NAME
    here = pathlib.Path(here)
    OUT, PHOTOS, N, NAME = here / "out", here / "photos", total, name


def browser():
    env = os.environ.get("CAROUSEL_BROWSER")
    if env:
        return env
    for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"):
        if os.path.exists(p):
            return p
    for n in ("google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        if shutil.which(n):
            return shutil.which(n)
    raise SystemExit("No Chrome or Edge found. Set CAROUSEL_BROWSER to its path.")


def esc(s):
    return html.escape(s, quote=False)


def path(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def mn(t):
    return t.replace("-", "−")


def duotone(src, name, lo, hi, gamma=1.0):
    """A real photograph, greyscale then mapped onto the navy ramp."""
    from PIL import Image, ImageOps
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    g = ImageOps.autocontrast(Image.open(PHOTOS / src).convert("L"), cutoff=1)
    g = g.point(lambda v: int(255 * (v / 255) ** gamma))
    im = ImageOps.colorize(g, lo, hi)
    im.thumbnail((2400, 2400))
    im.save(OUT / "img" / name, quality=90)


def wordmark(fill):
    return (ASSETS / "wordmark-ink.svg").read_text(encoding="utf8").replace('fill="#0c4b78"', f'fill="{fill}"')


def shark(fill, opacity):
    svg = (ASSETS / "shark-mark.svg").read_text(encoding="utf8").replace('fill="#0C4B78"', f'fill="{fill}"')
    return f'<div class="shark" style="opacity:{opacity}">{svg}</div>'


def header(i, dark=False, pg=True):
    c = "#ffffff" if dark else NAVY
    return (f'<div class="hd{" dk" if dark else ""}"><div class="wm">{wordmark(c)}<span class="tag">RESEARCH</span></div>'
            + (f'<div class="pg">{i:02d} / {N:02d}</div>' if pg else "") + "</div>")


def footer(src, i, dark=False):
    nxt = "" if i < N else "FOLLOW SHARPBYTE"
    return f'<div class="ft{" dk" if dark else ""}"><div class="src">{src}</div><div class="nx">{nxt}</div></div>'


def card(title, unit, body):
    return f'<div class="card"><div class="cb"><span>{title}</span><span class="u">{unit}</span></div><div class="cc">{body}</div></div>'


def key(items):
    return '<div class="key">' + "".join(f'<span><i style="background:{c}"></i>{esc(t)}</span>' for c, t in items) + "</div>"


def face(fam, w, f):
    return f'@font-face{{font-family:{fam};font-weight:{w};src:url("{(ASSETS / "fonts" / f).as_uri()}") format("woff2")}}'


def css():
    return "".join([face("IS", 400, "InstrumentSans-static-400.woff2"), face("IS", 500, "InstrumentSans-static-500.woff2"),
                   face("IS", 600, "InstrumentSans-static-600.woff2"), face("IS", 700, "InstrumentSans-static-700.woff2"),
                   face("SM", 400, "SpaceMono-400-normal.woff2"), face("SM", 700, "SpaceMono-700-normal.woff2")]) + f'''
    *{{box-sizing:border-box;margin:0}}
    html,body{{background:#222}}
    .slide{{width:{W}px;height:{H}px;position:relative;overflow:hidden;background:{PAPER};color:{INK};font-family:IS,system-ui,sans-serif;font-weight:500}}
    .deck .slide{{margin:24px auto}}
    .navy{{background:{NAVY};color:#fff}}
    .m,.kick,.sl,.sv,.pg,.tag,.src,.nx,.no,.cb,.sub,.fine,.pair{{font-family:SM,ui-monospace,monospace}}
    .hd{{position:absolute;left:60px;right:60px;top:0;height:112px;display:flex;justify-content:space-between;align-items:center;border-bottom:1.5px solid {EDGE};z-index:5}}
    .hd.dk{{border-color:rgba(255,255,255,.22)}}
    .wm{{display:flex;align-items:center;gap:20px;line-height:0}} .wm svg{{height:40px;width:auto}}
    .tag{{font-size:17px;letter-spacing:.14em;padding-left:20px;border-left:1.5px solid {EDGE};line-height:30px;color:{A5}}}
    .dk .tag{{color:{B2};border-color:rgba(255,255,255,.3)}}
    .pg{{font-size:18px;letter-spacing:.1em;color:{A5}}} .dk .pg{{color:{B2}}}
    .ft{{position:absolute;left:60px;right:60px;bottom:0;height:84px;display:flex;justify-content:space-between;align-items:center;border-top:1.5px solid {EDGE};z-index:5}}
    .ft.dk{{border-color:rgba(255,255,255,.22)}}
    .src{{font-size:16.5px;letter-spacing:.06em;color:{A5}}} .nx{{font-size:18px;font-weight:700;letter-spacing:.12em;color:{B6}}} .dk .nx{{color:{B3}}}
    .body{{position:absolute;left:60px;right:60px;top:156px;bottom:108px;z-index:3;display:flex;flex-direction:column}}
    .call{{background:{NAVY};color:#fff;padding:26px 30px 28px;font-size:32px;line-height:1.22;font-weight:600;letter-spacing:-.025em;margin-top:26px}} .call em{{font-style:normal;color:{B3}}}
    .kick{{font-size:19px;font-weight:700;letter-spacing:.14em;color:{B6};margin-bottom:22px}}
    .navy .kick,.band .kick{{color:{B3}}}
    h1{{font-weight:600;font-size:62px;line-height:1.08;letter-spacing:-.035em;color:{INK};margin-bottom:30px}}
    h1 em{{font-style:normal;color:{B6}}}
    .navy h1,.band h1{{color:#fff}} .navy h1 em,.band h1 em{{color:{B3}}}
    h1.disp{{font-size:102px;line-height:1.0;letter-spacing:-.04em}}
    p{{font-size:29px;line-height:1.36;color:{A7}}} p b{{font-weight:600;color:{INK}}}
    .band p,.navy p{{color:{B2}}} .band p b,.navy p b{{color:#fff}}
    .dek{{font-size:36px;line-height:1.3}}
    /* numbered rows */
    .rows{{margin-top:34px;border-bottom:1.5px solid {EDGE};flex:1;display:flex;flex-direction:column}}
    .rows>div{{display:flex;gap:28px;padding:10px 0;border-top:1.5px solid {EDGE};flex:1;align-items:center}}
    .no{{font-size:24px;font-weight:700;color:{B6};letter-spacing:.06em;flex:none;width:50px;align-self:flex-start;padding-top:calc(var(--np,0px))}}
    h3{{font-size:40px;font-weight:600;letter-spacing:-.025em;line-height:1.15;margin-bottom:8px}}
    .rows p{{font-size:29px}} .rows>div{{--np:0px}} .rows .no{{align-self:center}}
    .rows.grid{{display:grid;grid-template-columns:1fr 1fr;column-gap:36px;margin-top:24px;border-bottom:0}}
    .rows.grid>div{{gap:16px;padding:16px 0 10px;align-items:flex-start}} .rows.grid h3{{font-size:32px}} .rows.grid p{{font-size:25px;line-height:1.3}} .rows.grid .no{{width:40px;font-size:21px;align-self:flex-start;padding-top:8px}}
    /* exhibit card */
    .card{{background:#fff;border:1.5px solid {EDGE}}}
    .cb{{background:{NAVY};color:#fff;font-size:18.5px;font-weight:700;letter-spacing:.1em;height:54px;padding:0 26px;display:flex;justify-content:space-between;align-items:center}}
    .cb .u{{font-weight:400;color:{B2}}}
    .cc{{padding:22px 26px 20px}} .cc svg{{display:block;overflow:visible}}
    .key{{display:flex;gap:34px;font-size:22px;color:{A7};margin-bottom:18px}} .key span{{display:flex;align-items:center;gap:12px}} .key i{{width:20px;height:20px;display:block}}
    svg text{{font-family:IS,sans-serif;fill:{INK};font-weight:500}}
    svg text.m{{font-family:SM,monospace}}
    .ax{{font-size:18px;fill:{A5};letter-spacing:.04em}} .lab{{font-size:21px;font-weight:700;letter-spacing:.08em}}
    .big{{font-size:44px;font-weight:700}} .end{{font-size:28px;font-weight:700}} .bn{{font-size:17px;font-weight:700;fill:#fff}}
    .nh{{font-size:19px;font-weight:700;letter-spacing:.08em;paint-order:stroke;stroke:#fff;stroke-width:7px}} .nt{{font-size:21.5px;fill:{A7};paint-order:stroke;stroke:#fff;stroke-width:7px}}
    /* tiles */
    .tiles{{display:grid;gap:20px;margin-top:20px}} .tiles.two{{grid-template-columns:1fr 1fr}} .tiles.three{{grid-template-columns:1fr 1fr 1fr}}
    .tile{{background:#fff;border:1.5px solid {EDGE};padding:24px 26px 26px}}
    .sl{{font-size:17px;font-weight:700;letter-spacing:.12em;color:{B6}}}
    .sv{{font-size:66px;font-weight:700;letter-spacing:-.03em;line-height:1.15;color:{NAVY};margin:6px 0 8px;white-space:nowrap}}
    .tile p{{font-size:27px;line-height:1.32}}
    .three .sv{{font-size:60px;margin-bottom:18px}} .three .tile{{padding:54px 22px 58px}} .three .tile p{{font-size:25.5px}}
    .pair{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0 18px;font-size:50px;font-weight:700;letter-spacing:-.04em;color:{NAVY};line-height:1.1}}
    .pair span{{display:block;font-size:15.5px;letter-spacing:.12em;color:{A5};margin-bottom:4px}} .pair .am{{color:{AMBER_INK}}}
    .sub{{font-size:19px;font-weight:700;letter-spacing:.14em;color:{B6};margin-top:52px;padding-top:38px;border-top:1.5px solid {EDGE}}}
    /* band */
    .band{{background:{NAVY};padding:160px 60px 44px;position:relative}}
    .band h1{{margin-bottom:22px}} .band p{{font-size:27.5px}}
    .body.flush{{position:relative;top:auto;bottom:auto;left:auto;right:auto;margin:30px 60px 0;display:block}}
    /* cover */
    .ht{{position:absolute;left:0;right:0;bottom:0;height:880px;background-size:cover;background-position:center bottom;opacity:.9}}
    .htfade{{position:absolute;left:0;right:0;bottom:0;height:882px;background:linear-gradient({NAVY} 0,rgba(12,75,120,.72) 22%,rgba(12,75,120,.18) 50%,rgba(12,75,120,.12) 78%,rgba(12,75,120,.5) 100%)}}
    .cover .body{{top:190px}}
    .ph{{position:absolute;left:0;right:0;bottom:0;height:900px;background-size:cover;background-position:center 60%}}
    .phfade{{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(180deg,{NAVY} 0%,rgba(12,75,120,.5) 16%,rgba(12,75,120,0) 40%,rgba(10,42,69,.3) 100%)}}
    .phfull{{position:absolute;inset:0;background-size:cover;background-position:center}}
    .phtint{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,75,120,.9) 0%,rgba(12,75,120,.8) 50%,rgba(10,42,69,.62) 100%)}}
    .close .dek+.dek{{margin-top:30px}} .close h1{{margin-bottom:54px}}
    .sign{{position:absolute;left:60px;bottom:170px;z-index:4;display:flex;align-items:center;gap:26px}} .sign svg{{height:64px;width:auto}} .sign .m{{color:{B3};font-size:19px;letter-spacing:.14em;padding-left:26px;border-left:1.5px solid rgba(255,255,255,.4);line-height:44px}}
    .statrow{{position:absolute;left:60px;right:60px;bottom:60px;display:grid;grid-template-columns:.9fr 1.25fr 1fr;border:1.5px solid rgba(255,255,255,.3);background:rgba(10,42,69,.82);z-index:4}}
    .statrow>div{{padding:24px 26px 24px;border-left:1.5px solid rgba(255,255,255,.3)}} .statrow>div:first-child{{border-left:0}}
    .statrow .sl{{color:{B3};font-size:15.5px}} .statrow .sv{{color:#fff;font-size:46px;margin:8px 0 6px}} .statrow .sc{{font-size:20px;color:{B2}}}
    /* close */
    .shark{{position:absolute;right:-110px;bottom:120px;width:860px;line-height:0;-webkit-mask-image:radial-gradient(circle,#000 0 3.6px,transparent 4.3px);-webkit-mask-size:11px 11px;mask-image:radial-gradient(circle,#000 0 3.6px,transparent 4.3px);mask-size:11px 11px}}
    .cover .shark{{right:190px;bottom:300px;width:690px}} .shark svg{{width:100%;height:auto}}
    .close .body{{top:200px}}
    .vs{{display:grid;grid-template-columns:1fr 1fr;margin:46px 0 44px;border:1.5px solid rgba(255,255,255,.3);background:rgba(10,42,69,.55)}}
    .vs>div{{padding:26px 28px 28px}} .vs>div+div{{border-left:1.5px solid rgba(255,255,255,.3)}}
    .vs .sl{{color:{B3};margin-bottom:12px}} .vs p{{color:#fff;font-size:28px;line-height:1.32}}
    .close .dek{{font-size:33px}}
    .fine{{position:absolute;left:60px;right:60px;bottom:60px;font-size:15.5px;line-height:1.6;letter-spacing:.06em;color:{B2};z-index:4}}
    '''


def page(body, cls=""):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css()}</style></head><body class="{cls}">{body}</body></html>'


def shoot(src, png):
    if png.exists():
        png.unlink()
    subprocess.run([browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=6000",
                    f"--window-size={W},{H}", f"--force-device-scale-factor={SCALE}", f"--screenshot={png}", src.as_uri()],
                   capture_output=True, timeout=120)
    for _ in range(80):
        if png.exists() and png.stat().st_size > 0:
            return
        time.sleep(0.25)
    raise SystemExit(f"no screenshot for {src.name}")


def render(slides):
    """Write out/sN.html, out/slides.html and, unless --no-png is passed, out/png/NAME-NN.png."""
    assert len(slides) == N, f"setup() said {N} slides, got {len(slides)}"
    (OUT / "png").mkdir(parents=True, exist_ok=True)
    (OUT / "slides.html").write_text(page("".join(slides), "deck"), encoding="utf8")
    for i, s in enumerate(slides, 1):
        f = OUT / f"s{i}.html"
        f.write_text(page(s), encoding="utf8")
        if "--no-png" not in sys.argv:
            shoot(f, OUT / "png" / f"{NAME}-{i:02d}.png")
    print("ok", len(slides))
