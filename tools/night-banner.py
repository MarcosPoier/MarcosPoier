"""Rebuild the GitHub dark-mode banner when the original invitation changes."""
from base64 import b64encode
from pathlib import Path

assets = Path(__file__).resolve().parents[1] / "assets"
# SVGs loaded via <img> can't request a separate WebP. Embed its original bytes.
invitation = b64encode((assets / "invitation.webp").read_bytes()).decode("ascii")
(assets / "invitation-night.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="5322" height="2661" viewBox="0 0 1000 500">
  <!-- Generated with tools/night-banner.py -->
  <defs>
    <radialGradient id="dusk" cx="70%" cy="44%" r="72%">
      <stop stop-color="#151f45" stop-opacity=".14"/>
      <stop offset=".48" stop-color="#101e49" stop-opacity=".31"/>
      <stop offset="1" stop-color="#071633" stop-opacity=".65"/>
    </radialGradient>
    <linearGradient id="sky" x2="0" y2="1">
      <stop stop-color="#071539" stop-opacity=".72"/>
      <stop offset=".43" stop-color="#1b3167" stop-opacity="0"/>
      <stop offset=".8" stop-color="#1b3167" stop-opacity="0"/>
      <stop offset="1" stop-color="#0d1d33" stop-opacity=".49"/>
    </linearGradient>
    <path id="star" d="M0 -6Q0 0 5 0Q0 0 0 6Q0 0 -5 0Q0 0 0 -6" fill="#fff6d4"/>
  </defs>
  <image width="1000" height="500" href="data:image/webp;base64,{invitation}"/>
  <rect width="1000" height="500" fill="url(#dusk)"/>
  <rect width="1000" height="500" fill="url(#sky)"/>
  <g fill="#fff5bf">
    <path d="M347 37a23 23 0 1 0 15 34A24 24 0 0 1 347 37Z"/>
    <use href="#star" x="291" y="70"/><use href="#star" x="406" y="44"/>
    <use href="#star" x="239" y="105"/><use href="#star" x="457" y="99"/>
    <use href="#star" x="893" y="93"/><use href="#star" x="969" y="40"/>
    <circle cx="316" cy="35" r="1.3"/><circle cx="432" cy="50" r="1.6"/>
    <circle cx="360" cy="100" r="1.5"/><circle cx="395" cy="76" r="1.1"/>
    <circle cx="261" cy="83" r="1"/><circle cx="290" cy="124" r="1.7"/>
    <circle cx="933" cy="71" r="1.4"/><circle cx="896" cy="59" r="1.4"/>
  </g>
</svg>
''', encoding="utf-8")
