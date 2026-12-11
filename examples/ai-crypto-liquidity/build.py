"""Example carousel: "Is AI Stealing Crypto's Liquidity?" (data as of 25 Nov 2026).

Copy this folder for a new post, then change POST, data.json, the chart functions and slides().

    python build.py            out/png/*.png
    python build.py --no-png   HTML only
"""
import datetime as dt
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "kit"))
from carousel import *  # noqa: E402,F401,F403

AS_OF = dt.date(2026, 11, 25)   # every series stops here
BASE = dt.date(2026, 10, 30)    # index base for the November chart

# Figures quoted from named sources (Nvidia, Crunchbase, CryptoRank, Tiger Research).
POST = dict(nvda_rev="USD 115.8bn", nvda_growth="103%", nvda_ni="USD 65.3bn",
            ai_share_q1=80, ai_usd_q1=242, ai_share_q3=64, ai_usd_q3=102, vc_usd_q3=159,
            crypto_vc_drop=24, crypto_rounds_usd="USD 2.62bn", crypto_rounds_n=127, ai_crypto_share=40)


def chart_venture():
    x0, x1, bh = 0, CW, 112
    rows = [("Q1 2026", POST["ai_share_q1"], f'${POST["ai_usd_q1"]}B to AI'),
            ("Q3 2026", POST["ai_share_q3"], f'${POST["ai_usd_q3"]}B of ${POST["vc_usd_q3"]}B')]
    s = [f'<svg viewBox="0 0 {CW} 330" width="{CW}" height="330">']
    for i, (q, share, lab) in enumerate(rows):
        y = 34 + i * (bh + 54)
        split = x0 + (x1 - x0) * share / 100
        s.append(f'<text x="0" y="{y - 12}" class="m lab">{q}</text>'
                 f'<text x="{x1}" y="{y - 12}" class="m lab" text-anchor="end" style="fill:{A5}">{lab}</text>'
                 f'<rect x="{x0}" y="{y}" width="{split - x0:.1f}" height="{bh}" fill="{NAVY}"/>'
                 f'<rect x="{split:.1f}" y="{y}" width="{x1 - split:.1f}" height="{bh}" fill="{B2}"/>'
                 f'<text x="{x0 + 24}" y="{y + 72}" class="m big" style="fill:#fff">{share}%</text>'
                 f'<text x="{x1 - 24}" y="{y + 72}" class="m big" text-anchor="end" style="fill:{NAVY}">{100 - share}%</text>')
    return "".join(s) + "</svg>"


def chart_november(d):
    h = 520
    x0, x1, yt, yb, lo, hi = 52, 800, 16, 468, 52, 118
    n = (AS_OF - BASE).days
    X = lambda iso: x0 + (dt.date.fromisoformat(iso) - BASE).days * (x1 - x0) / n
    Y = lambda v: yb - (v - lo) * (yb - yt) / (hi - lo)
    btc = [(X(a), Y(v)) for a, v in d["btc_idx"]]
    nv = [(X(a), Y(v)) for a, v in d["nvda_idx"]]
    bi, ni = dict(d["btc_idx"]), dict(d["nvda_idx"])
    s = [f'<svg viewBox="0 0 {CW} {h}" width="{CW}" height="{h}">']
    for v in (60, 80, 100):
        s.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{EDGE}" stroke-width="1.5"/>'
                 f'<text x="{x0 - 12}" y="{Y(v) + 7:.1f}" text-anchor="end" class="m ax">{v}</text>')
    s.append(f'<line x1="{x0}" x2="{x1}" y1="{yb}" y2="{yb}" stroke="{INK}" stroke-width="2"/>')
    for iso, lab in (("2026-10-30", "30 OCT"), ("2026-11-05", "5 NOV"), ("2026-11-12", "12 NOV"), ("2026-11-19", "19 NOV"), ("2026-11-25", "25 NOV")):
        s.append(f'<text x="{X(iso):.1f}" y="{yb + 34}" text-anchor="middle" class="m ax">{lab}</text>')
    s.append(f'<path d="{path(nv)}" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    s.append(f'<path d="{path(btc)}" fill="none" stroke="{AMBER}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    for pts, col, ink, val in ((nv, NAVY, NAVY, d["nvda_window"]), (btc, AMBER, AMBER_INK, d["btc_window"])):
        s.append(f'<rect x="{pts[-1][0] - 7:.1f}" y="{pts[-1][1] - 7:.1f}" width="14" height="14" fill="{col}"/>'
                 f'<text x="{x1 + 18}" y="{pts[-1][1] + 9:.1f}" class="m end" style="fill:{ink}">{mn(f"{val:+.0f}%")}</text>')

    def mark(x, y, k):
        return (f'<rect x="{x - 15:.1f}" y="{y - 15:.1f}" width="30" height="30" fill="{INK}" stroke="#fff" stroke-width="2.5"/>'
                f'<text x="{x:.1f}" y="{y + 6.5:.1f}" text-anchor="middle" class="m bn">{k}</text>')

    def note(x, y, k, head, lines):
        t = (f'<rect x="{x}" y="{y - 20}" width="24" height="24" fill="{INK}"/>'
             f'<text x="{x + 12}" y="{y - 2.5}" text-anchor="middle" class="m bn" style="font-size:15px">{k}</text>'
             f'<text x="{x + 34}" y="{y}" class="m nh">{head}</text><text x="{x}" y="{y}" class="nt">')
        for ln in lines:
            t += f'<tspan x="{x}" dy="27">{esc(ln)}</tspan>'
        return t + "</text>"

    s += [mark(X("2026-11-05"), Y(bi["2026-11-05"]), 1), mark(X("2026-11-13"), Y(bi["2026-11-13"]), 2),
          mark(X("2026-11-15"), Y(bi["2026-11-15"]), 3), mark(X("2026-11-23"), Y(ni["2026-11-23"]), 4)]
    s.append(note(x0 + 14, Y(76.5), 1, "5 NOV", ["AI stocks rout. Nvidia " + mn(f'{d["nov5_nvda"]:.1f}%,'), "Bitcoin " + mn(f'{d["nov5_btc"]:.1f}%.')]))
    s.append(note(x0 + 14, Y(63.5), 2, "12 TO 13 NOV", ["Huang resigns as Nvidia CEO.", "Bitcoin closes below $70,000."]))
    s.append(note(X("2026-11-11") + 4, Y(115), 3, "15 NOV", [f'Bitcoin touches about ${round(d["nov15_low"], -3):,},', "a four-month low."]))
    s.append(note(X("2026-11-19") - 4, Y(99), 4, "23 NOV", ["Huang returns. Nvidia " + mn(f'{d["nov23_nvda"]:+.1f}%,'), "Bitcoin flat."]))
    return "".join(s) + "</svg>"


def chart_stables(d):
    h = 432
    x0, x1, yt, yb, lo, hi = 52, 772, 14, 380, 270, 310
    pts = d["stables"]
    start = dt.date.fromisoformat(pts[0][0])
    n = (AS_OF - start).days
    X = lambda iso: x0 + (dt.date.fromisoformat(iso) - start).days * (x1 - x0) / n
    Y = lambda v: yb - (v - lo) * (yb - yt) / (hi - lo)
    line = [(X(a), Y(v)) for a, v in pts]
    gap = [(X(a), Y(v)) for a, v in pts if a >= d["stables_last_300"]]
    s = [f'<svg viewBox="0 0 {CW} {h}" width="{CW}" height="{h}">']
    s.append(f'<path d="{path(gap)} L{gap[-1][0]:.1f} {Y(300):.1f} L{gap[0][0]:.1f} {Y(300):.1f}Z" fill="#fbe9c8"/>')
    for v in (270, 280, 290, 310):
        s.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{EDGE}" stroke-width="1.5"/>')
    for v in (270, 280, 290, 300, 310):
        s.append(f'<text x="{x0 - 12}" y="{Y(v) + 7:.1f}" text-anchor="end" class="m ax">{v}</text>')
    s.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(300):.1f}" y2="{Y(300):.1f}" stroke="{NAVY}" stroke-width="2.5" stroke-dasharray="2 7"/>')
    s.append(f'<text x="{x0 + 8}" y="{Y(300) - 14:.1f}" class="m nh" style="fill:{NAVY}">$300B: NEW DOLLARS ENTERING</text>')
    s.append(f'<line x1="{x0}" x2="{x1}" y1="{yb}" y2="{yb}" stroke="{INK}" stroke-width="2"/>')
    for iso, lab in (("2026-07-01", "JUL"), ("2026-08-01", "AUG"), ("2026-09-01", "SEP"), ("2026-10-01", "OCT"), ("2026-11-01", "NOV")):
        s.append(f'<text x="{X(iso):.1f}" y="{yb + 34}" class="m ax">{lab}</text>')
    s.append(f'<path d="{path(line)}" fill="none" stroke="{AMBER}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    s.append(f'<rect x="{line[-1][0] - 7:.1f}" y="{line[-1][1] - 7:.1f}" width="14" height="14" fill="{AMBER}"/>'
             f'<text x="{x1 + 18}" y="{line[-1][1] + 9:.1f}" class="m end" style="fill:{AMBER_INK}">${d["stables_now"]:.1f}B</text>')
    bx = X("2026-08-22")
    s.append(f'<text x="{bx:.1f}" y="{Y(281.5):.1f}" class="m end" style="fill:{AMBER_INK};font-size:26px">{mn(f"-${abs(d["stables_30d"]):.1f}B")} IN 30 DAYS</text>'
             f'<text x="{bx:.1f}" y="{Y(281.5) + 30:.1f}" class="nt">${d["stables_gap"]:.1f}B below the line on 25 Nov</text>')
    return "".join(s) + "</svg>"


def slides(d):
    nv, bt = abs(d["nvda_window"]), abs(d["btc_window"])
    S = []
    S.append(f'''<section class="slide navy cover">
<div class="ph" style="background-image:url(img/cover.jpg)"></div><div class="phfade"></div>
{header(1, dark=True, pg=False)}
<div class="body">
<h1 class="disp">Is AI stealing<br><em>crypto&rsquo;s liquidity?</em></h1>
<p class="dek">Nvidia posted a record quarter days after Bitcoin hit a four-month low. The data says the story is about half true.</p>
</div>
<div class="statrow">
<div><div class="sl">AI SHARE OF VC</div><div class="sv">{POST["ai_share_q1"]}%</div><div class="sc">Q1 2026, Crunchbase</div></div>
<div><div class="sl">NVIDIA / BITCOIN</div><div class="sv">{mn(f"-{nv:.0f}%")} / {mn(f"-{bt:.0f}%")}</div><div class="sc">30 Oct to 25 Nov</div></div>
<div><div class="sl">STABLECOIN SUPPLY</div><div class="sv">{mn(f"-${abs(d['stables_30d']):.1f}B")}</div><div class="sc">in 30 days</div></div>
</div>
</section>''')

    S.append(f'''<section class="slide">
{header(2)}
<div class="body">
<h1>AI is taking crypto&rsquo;s venture money. <em>It didn&rsquo;t cause November&rsquo;s sell-off.</em></h1>
<p>Nvidia reported <b>$115.8B</b> in quarterly revenue, up 103%. A few days earlier Bitcoin had touched a four-month low near <b>$62,000</b>. People put the two together, but three separate things are going on:</p>
<div class="rows">
<div><span class="no">01</span><div><h3>Venture money is moving to AI</h3><p>Crypto funding is down while AI takes most of the total.</p></div></div>
<div><span class="no">02</span><div><h3>Everything sold off in November</h3><p>AI stocks and crypto fell in the same four weeks.</p></div></div>
<div><span class="no">03</span><div><h3>Crypto has a story problem</h3><p>When money is tight, it goes to businesses with visible cash flows.</p></div></div>
</div>
<div class="call">Crypto fell with AI stocks in November <em>and didn&rsquo;t rise with them.</em></div>
</div>
{footer("SOURCE: NVIDIA, BINANCE", 2)}
</section>''')

    S.append(f'''<section class="slide">
{header(3)}
<div class="body">
<h1>AI startups now get <em>most of the world&rsquo;s venture money.</em></h1>
<p style="margin-bottom:26px">AI startups took <b>80%</b> of global venture funding in Q1 2026, according to Crunchbase. Over the same stretch, crypto venture and strategic equity ran <b>24%</b> below its first-half monthly average.</p>
{card("AI&rsquo;S SHARE OF GLOBAL VENTURE FUNDING", "% OF TOTAL", key([(NAVY, "AI startups"), (B2, "Everything else")]) + chart_venture())}
<div class="tiles two">
<div class="tile"><div class="sl">CRYPTO VENTURE VS H1 AVERAGE</div><div class="sv">{mn("-" + str(POST["crypto_vc_drop"]))}%</div><p>$2.62B raised across {POST["crypto_rounds_n"]} crypto rounds in Q3.</p></div>
<div class="tile"><div class="sl">WENT TO AI-CRYPTO FIRMS</div><div class="sv">~{POST["ai_crypto_share"]}%</div><p>of crypto venture dollars in 2025. AI&rsquo;s share of all venture also slipped to 64% by Q3.</p></div>
</div>
</div>
{footer("SOURCE: CRUNCHBASE, TIGER RESEARCH, CRYPTORANK", 3)}
</section>''')

    S.append(f'''<section class="slide">
<div class="band">
{header(4, dark=True)}
<h1>AI stocks fell in November too. <em>Nvidia dropped more than Bitcoin.</em></h1>
<p>Nvidia fell <b>{nv:.0f}%</b> and Bitcoin <b>{bt:.0f}%</b> between 30 Oct and 25 Nov. Markets were pricing an 85 to 91% chance of a December Fed hike, and the dollar was at its highest since April 2025.</p>
</div>
<div class="body flush">
{card("BITCOIN AND NVIDIA, NOVEMBER 2026", "30 OCT = 100", key([(NAVY, "Nvidia"), (AMBER, "Bitcoin")]) + chart_november(d))}
</div>
{footer("SOURCE: BINANCE, YAHOO FINANCE, COMPANY ANNOUNCEMENTS", 4)}
</section>''')

    S.append(f'''<section class="slide">
{header(5)}
<div class="body">
<h1>Crypto fell with AI stocks. <em>It didn&rsquo;t rise with them.</em></h1>
<p style="margin-bottom:26px">Nvidia reported its record quarter on 17 Nov. BTC, ETH and XRP all closed lower the next day.</p>
<div class="tiles two">
<div class="tile"><div class="sl">5 NOV &middot; WHEN AI FELL</div><div class="pair"><div><span>NVIDIA</span>{mn(f'{d["nov5_nvda"]:.1f}%')}</div><div class="am"><span>BITCOIN</span>{mn(f'{d["nov5_btc"]:.1f}%')}</div></div><p>AI stocks sold off and Bitcoin fell the same day.</p></div>
<div class="tile"><div class="sl">23 NOV &middot; WHEN AI RALLIED</div><div class="pair"><div><span>NVIDIA</span>{mn(f'{d["nov23_nvda"]:+.1f}%')}</div><div class="am"><span>BITCOIN</span>0.0%</div></div><p>Nvidia&rsquo;s founder came back as CEO. Bitcoin closed flat.</p></div>
</div>
<div class="sub">MINERS ARE MOVING THEIR POWER TO AI</div>
<div class="tiles three">
<div class="tile"><div class="sv">~7 GW</div><p>of miner power contracted to AI firms</p></div>
<div class="tile"><div class="sv">~$19B</div><p>TeraWulf&rsquo;s 20-year lease with Anthropic</p></div>
<div class="tile"><div class="sv">32K BTC</div><p>sold by public miners in Q1 to pay for the switch</p></div>
</div>
</div>
{footer("SOURCE: BINANCE, YAHOO FINANCE, BERNSTEIN, TERAWULF", 5)}
</section>''')

    S.append(f'''<section class="slide">
{header(6)}
<div class="body">
<h1>Four things to watch <em>to see if the money comes back.</em></h1>
{card("TOTAL STABLECOIN SUPPLY", "$B, JUL TO NOV 2026", chart_stables(d))}
<div class="rows grid">
<div><span class="no">01</span><div><h3>Stablecoin supply</h3><p>Back above $300B would mean new dollars are coming in.</p></div></div>
<div><span class="no">02</span><div><h3>ETF flows</h3><p>Several positive weeks in a row.</p></div></div>
<div><span class="no">03</span><div><h3>Good AI news</h3><p>If Bitcoin rallies on a strong AI print, the one-way link is broken.</p></div></div>
<div><span class="no">04</span><div><h3>The December Fed</h3><p>Meets 8 to 9 Dec. A pause would test the macro explanation.</p></div></div>
</div>
</div>
{footer("SOURCE: DEFILLAMA. DATA AS OF 25 NOV 2026", 6)}
</section>''')

    S.append(f'''<section class="slide navy close">
<div class="phfull" style="background-image:url(img/close.jpg)"></div><div class="phtint"></div>
{header(7, dark=True, pg=False)}
<div class="body">
<h1 class="disp">AI isn&rsquo;t stealing it.<br><em>Both want the same capital.</em></h1>
<p class="dek">AI took the venture funding and the miners&rsquo; power capacity. It did not cause November&rsquo;s sell-off: a hawkish Fed hit AI stocks as well.</p>
<p class="dek">Nvidia earned <b>$65.3B</b> in net income last quarter. Crypto needs a reason for capital to come back that doesn&rsquo;t rely on AI stumbling.</p>
</div>
<div class="sign">{wordmark("#ffffff")}<div class="m">RESEARCH.SHARPBYTE.XYZ</div></div>
<div class="fine">SOURCES: NVIDIA, CRUNCHBASE, CRYPTORANK, TIGER RESEARCH, BERNSTEIN, TERAWULF, BINANCE, YAHOO FINANCE, DEFILLAMA. DATA AS OF 25 NOV 2026. PHOTOS: NERSC, U.S. DEPARTMENT OF ENERGY (PUBLIC DOMAIN). FOR INFORMATION ONLY. NOT FINANCIAL ADVICE.</div>
</section>''')
    return S


def main():
    d = json.loads((HERE / "data.json").read_text(encoding="utf8"))   # pulled from Binance, Yahoo Finance, DefiLlama
    setup(HERE, total=7, name="sharpbyte-ai-crypto-liquidity")
    duotone("aisle.jpg", "cover.jpg", "#04182b", "#eef8ff", 0.72)
    duotone("hall.jpg", "close.jpg", "#04182b", "#bde1fa")
    render(slides(d))


if __name__ == "__main__":
    main()
