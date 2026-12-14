#!/usr/bin/env python3
"""Generate the animated SVG banner for the GitHub profile README.

Self-contained: the two brand fonts are embedded as base64 woff2 so the SVG
renders identically wherever GitHub serves it (an <img> cannot fetch webfonts).
"""
import base64
import pathlib

HERE = pathlib.Path(__file__).parent

CORAL = "#d95448"
CORAL_DEEP = "#b13125"
BLUSH = "#f2e4e4"
INK = "#2b2626"

W, H = 1600, 500
SPLIT = 1120                      # left panel ends / coral panel starts
RX = SPLIT + (W - SPLIT) / 2      # centre of the coral panel
PAD = 72


def b64(name: str) -> str:
    return base64.b64encode((HERE / name).read_bytes()).decode()


TAGS = ["React", "Angular", "Next.js", "Flutter",
        "Swift", "Kotlin", "Python", "Deep Learning"]
TAG_FS = 19
TAG_H = 34
TAG_PAD = 17
TAG_GAP = 9


def tag_width(label: str) -> float:
    return len(label) * TAG_FS * 0.55 + TAG_PAD * 2


def layout_tags(tags, max_width):
    """Greedy wrap, then centre each row on the coral panel."""
    rows, row = [], []
    for t in tags:
        trial = row + [t]
        if sum(tag_width(x) for x in trial) + TAG_GAP * (len(trial) - 1) > max_width and row:
            rows.append(row)
            row = [t]
        else:
            row = trial
    if row:
        rows.append(row)
    return rows


def build_tags(y0: float, delay0: float) -> str:
    out, i = [], 0
    rows = layout_tags(TAGS, 392)
    for r, row in enumerate(rows):
        total = sum(tag_width(t) for t in row) + TAG_GAP * (len(row) - 1)
        x = RX - total / 2
        y = y0 + r * (TAG_H + TAG_GAP)
        for label in row:
            w = tag_width(label)
            d = round(delay0 + i * 0.07, 2)
            out.append(
                f'<g class="tag" style="animation-delay:{d}s">'
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{TAG_H}" rx="{TAG_H/2}" '
                f'fill="rgba(255,255,255,.10)" stroke="rgba(255,255,255,.48)" stroke-width="1"/>'
                f'<text x="{x + w/2:.1f}" y="{y + TAG_H/2 + 6.5:.1f}" class="tag-t">{label}</text>'
                f"</g>"
            )
            x += w + TAG_GAP
            i += 1
    return "\n    ".join(out)


SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"
     role="img" aria-label="Nesrine Derouiche — AI and Software Engineer. Final-year Computer Engineering student building full-stack web and mobile applications with AI-powered features.">
  <title>Nesrine Derouiche — AI &amp; Software Engineer</title>
  <defs>
    <style>
      @font-face {{
        font-family: 'Fraunces';
        font-style: normal;
        font-weight: 100 900;
        src: url(data:font/woff2;base64,{b64('fraunces.woff2')}) format('woff2');
      }}
      @font-face {{
        font-family: 'InterEmb';
        font-style: normal;
        font-weight: 100 900;
        src: url(data:font/woff2;base64,{b64('inter.woff2')}) format('woff2');
      }}

      text {{ font-family: 'InterEmb', -apple-system, 'Segoe UI', sans-serif; }}
      .serif {{ font-family: 'Fraunces', Georgia, 'Times New Roman', serif; }}

      .name    {{ font-size: 104px; font-weight: 400; fill: {INK}; letter-spacing: -2px; }}
      .role    {{ font-size: 47px;  font-weight: 600; fill: {CORAL_DEEP}; letter-spacing: -.4px; }}
      .lede    {{ font-size: 25px;  font-weight: 400; fill: rgba(43,38,38,.80); }}
      .chip-t  {{ font-size: 20px;  font-weight: 500; fill: {INK}; }}
      .meta    {{ font-size: 21px;  font-weight: 400; fill: rgba(43,38,38,.62); }}
      .meta b, .meta tspan.k {{ font-weight: 600; fill: {INK}; }}
      .mono    {{ font-size: 164px; font-weight: 600; fill: {BLUSH}; letter-spacing: -7px; }}
      .tag-t   {{ font-size: {TAG_FS}px; font-weight: 500; fill: #ffffff; text-anchor: middle; }}
      .handle  {{ font-size: 18px;  font-weight: 500; fill: rgba(255,255,255,.92); letter-spacing: 2.4px; text-anchor: middle; }}

      /* ---------- entrance: plays once, then holds ---------- */
      @keyframes rise {{
        from {{ opacity: 0; transform: translateY(26px); }}
        to   {{ opacity: 1; transform: translateY(0); }}
      }}
      @keyframes fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
      @keyframes pop {{
        0%   {{ opacity: 0; transform: scale(.82); }}
        70%  {{ opacity: 1; transform: scale(1.04); }}
        100% {{ opacity: 1; transform: scale(1); }}
      }}
      @keyframes draw {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}

      .r      {{ opacity: 0; animation: rise .9s cubic-bezier(.22,.61,.36,1) both; }}
      .f      {{ opacity: 0; animation: fade 1.1s ease both; }}
      .tag    {{ opacity: 0; transform-box: fill-box; transform-origin: center;
                 animation: pop .55s cubic-bezier(.22,.61,.36,1) both; }}
      .rule   {{ transform-box: fill-box; transform-origin: left center;
                 animation: draw 1.1s cubic-bezier(.22,.61,.36,1) both; animation-delay: .95s; }}

      /* ---------- continuous, low-key loops ---------- */
      @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
      @keyframes spin-r {{ to {{ transform: rotate(-360deg); }} }}
      @keyframes pulse {{
        0%, 100% {{ opacity: 1;   transform: scale(1); }}
        50%      {{ opacity: .45; transform: scale(.82); }}
      }}
      @keyframes sweep {{
        0%        {{ transform: translateX(-620px); }}
        45%, 100% {{ transform: translateX(1180px); }}
      }}
      @keyframes float {{
        0%, 100% {{ transform: translateY(0); }}
        50%      {{ transform: translateY(-9px); }}
      }}

      .ring-a {{ transform-box: fill-box; transform-origin: center; animation: spin 46s linear infinite; }}
      .ring-b {{ transform-box: fill-box; transform-origin: center; animation: spin-r 64s linear infinite; }}
      .dot    {{ transform-box: fill-box; transform-origin: center;
                 animation: pulse 2.6s ease-in-out infinite; animation-delay: 1.2s; }}
      .shine  {{ animation: sweep 7s cubic-bezier(.5,0,.5,1) infinite; animation-delay: 1.9s; }}
      .mono-g {{ animation: float 7.5s ease-in-out infinite; animation-delay: 1.4s; }}

      @media (prefers-reduced-motion: reduce) {{
        .r, .f, .tag, .rule, .ring-a, .ring-b, .dot, .shine, .mono-g {{
          animation: none !important; opacity: 1 !important; transform: none !important;
        }}
      }}
    </style>

    <linearGradient id="shineGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0"   stop-color="#ffffff" stop-opacity="0"/>
      <stop offset=".5"  stop-color="#ffffff" stop-opacity=".62"/>
      <stop offset="1"   stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <clipPath id="nameClip">
      <text x="{PAD}" y="252" class="serif name">Nesrine Derouiche</text>
    </clipPath>
    <clipPath id="panelClip"><rect x="{SPLIT}" y="0" width="{W-SPLIT}" height="{H}"/></clipPath>
  </defs>

  <!-- ground -->
  <rect width="{W}" height="{H}" fill="{BLUSH}"/>
  <rect x="{SPLIT}" y="0" width="{W-SPLIT}" height="{H}" fill="{CORAL}"/>

  <!-- ============ left ============ -->
  <g class="r" style="animation-delay:.05s">
    <rect x="{PAD}" y="62" width="604" height="50" rx="25"
          fill="rgba(255,255,255,.46)" stroke="rgba(43,38,38,.17)" stroke-width="1"/>
    <circle class="dot" cx="{PAD+28}" cy="87" r="6.5" fill="{CORAL}"/>
    <text x="{PAD+48}" y="94" class="chip-t">Open to international relocation · Available January 2027</text>
  </g>

  <g class="r" style="animation-delay:.2s">
    <text x="{PAD}" y="252" class="serif name">Nesrine Derouiche</text>
  </g>
  <!-- light sweeping across the wordmark -->
  <g clip-path="url(#nameClip)">
    <rect class="shine" x="0" y="150" width="230" height="130" fill="url(#shineGrad)"/>
  </g>

  <g class="r" style="animation-delay:.38s">
    <text x="{PAD}" y="322" class="serif role">AI &amp; Software Engineer</text>
  </g>

  <g class="r" style="animation-delay:.54s">
    <text x="{PAD}" y="376" class="lede">Final-year Computer Engineering student building full-stack web</text>
    <text x="{PAD}" y="410" class="lede">and mobile applications with AI-powered features.</text>
  </g>

  <rect class="rule" x="{PAD}" y="442" width="860" height="1.4" fill="rgba(43,38,38,.20)"/>

  <g class="f" style="animation-delay:1.25s">
    <text x="{PAD}" y="478" class="meta"><tspan class="k">ESPRIT</tspan> School of Engineering</text>
    <text x="{PAD+392}" y="478" class="meta"><tspan class="k">Tunis</tspan>, Tunisia</text>
    <text x="{PAD+632}" y="478" class="meta"><tspan class="k">nesrine-derouiche.pages.dev</tspan></text>
  </g>

  <!-- ============ right ============ -->
  <g clip-path="url(#panelClip)">
    <circle class="ring-a" cx="{SPLIT+430}" cy="92" r="232"
            fill="none" stroke="rgba(255,255,255,.22)" stroke-width="1.4" stroke-dasharray="7 13"/>
    <circle class="ring-b" cx="{SPLIT+40}" cy="438" r="196"
            fill="none" stroke="rgba(255,255,255,.18)" stroke-width="1.4"/>
    <circle class="ring-a" cx="{RX}" cy="178" r="136"
            fill="none" stroke="rgba(255,255,255,.16)" stroke-width="1.4" stroke-dasharray="3 10"/>
  </g>

  <g class="mono-g">
    <g class="r" style="animation-delay:.34s">
      <text x="{RX}" y="232" class="serif mono" text-anchor="middle">nd</text>
    </g>
  </g>

  {build_tags(292, 0.78)}

  <g class="f" style="animation-delay:1.45s">
    <text x="{RX}" y="455" class="handle">@NESRINE-DEROUICHE</text>
  </g>
</svg>
"""

out = HERE / "banner.svg"
out.write_text(SVG, encoding="utf-8")
print(f"wrote {out}  ({out.stat().st_size/1024:.0f} KB)")
