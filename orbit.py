"""Draw a family of (2, n) curves. Run with Python 3.9 or newer."""

from argparse import ArgumentParser
from math import cos, sin, tau
from pathlib import Path


def curve(n, layer):
    """Project one closed orbit onto the drawing plane."""
    radius = 58 + 28 * layer
    phase = 0.92 * layer
    points = []
    for step in range(600):
        t = tau * step / 600
        angle = n * t + phase
        r = 122 + radius * cos(angle)
        x = r * cos(2 * t - 0.45)
        y = r * sin(2 * t - 0.45)
        z = radius * sin(angle)
        points.append(f"{x:.1f},{0.81 * y - 0.59 * z:.1f}")
    return "M" + " ".join(points) + "Z"


def draw(n):
    paths = []
    for i in range(48):
        u = i / 47
        color = f"rgb(255,{int(85 + 135*u)},{int(24 + 149*u)})"
        paths.append(f'<path stroke="{color}" d="{curve(n, u)}"/>')

    strokes = "\n".join(paths)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 408" width="1080" height="408">
<title>Kabir · Orbit (2, {n})</title>
<desc>Forty-eight projections of a parametric curve in copper and cream.</desc>
<rect width="1080" height="408" rx="16" fill="#101112"/>
<g fill="none" stroke="#363739" stroke-width="1">
  <circle cx="795" cy="204" r="169" stroke-dasharray="2 8"/>
  <path d="M560 204H1030M795 12V396" stroke-dasharray="2 8"/>
</g>
<g transform="translate(795 204)" fill="none" stroke-width="1.25" stroke-opacity=".9">
{strokes}
</g>
<g fill="#f8f4eb">
  <text x="49" y="231" font-family="Arial, Helvetica, sans-serif" font-size="144" font-weight="bold" letter-spacing="-5">Kabir</text>
  <g font-family="monospace" font-size="18" letter-spacing="1.5">
    <text x="58" y="66" fill="#ff8247">+  ORBIT (2, {n})</text>
    <text x="58" y="354">C  /  PYTHON  /  MACHINE LEARNING</text>
  </g>
</g>
</svg>
"""


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("n", nargs="?", default=3, type=int, choices=range(1, 10))
    n = parser.parse_args().n
    output = Path(__file__).resolve().parent / "assets" / f"orbit-{n}.svg"
    output.parent.mkdir(exist_ok=True)
    output.write_text(draw(n), encoding="utf-8")
    print(output)
