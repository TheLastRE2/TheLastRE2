#!/usr/bin/env python3
"""Generate the PRO label and achievement vault SVGs for TheLastRE2's profile README."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
BADGES = ROOT / "Images" / "badges"
BADGES.mkdir(parents=True, exist_ok=True)

TIERS = {
    "MYTHIC":    ("#fde68a", "#f59e0b", "#7c2d12"),
    "LEGENDARY": ("#e9d5ff", "#a855f7", "#4c1d95"),
    "PLATINUM":  ("#a5f3fc", "#06b6d4", "#164e63"),
    "NEON":      ("#86efac", "#22c55e", "#14532d"),
    "GOLD":      ("#fef08a", "#eab308", "#713f12"),
    "SILVER":    ("#e2e8f0", "#94a3b8", "#334155"),
    "BRONZE":    ("#fed7aa", "#ea580c", "#7c2d12"),
}

BADGE_LIST = [
    ("PULL SHARK",          "2 MERGED PULL REQUESTS",      "GOLD",      "><"),
    ("QUICKDRAW",           "MERGED IN UNDER 60 MIN",      "PLATINUM",  ">>"),
    ("YOLO",                "MERGED WITH ZERO REVIEW",     "MYTHIC",    "!!"),
    ("PAIR EXTRAORDINAIRE", "CO-AUTHORED COMMIT MERGED",   "SILVER",    "&&"),
    ("SECURITY HAWK",       "VULNERABILITY REPORTED",      "NEON",      "<>"),
    ("GALAXY BRAIN",        "ACCEPTED DISCUSSION ANSWER",  "PLATINUM",  "{}"),
    ("ARCTIC CODE VAULT",   "ARCHIVED IN PERMAFROST",      "PLATINUM",  "[]"),
    ("STARSTRUCK",          "100 REPOSITORIES STARRED",    "GOLD",      "**"),
    ("PUBLIC TEMPLE OF DOOM", "PUBLIC REPO DESTROYED",     "MYTHIC",    "@@"),
    ("MARS ATTACK",         "INTERPLANETARY COMMIT",       "LEGENDARY", "//"),
    ("STACK SMASHER",       "Pwns / IAT ROP CHAIN",        "MYTHIC",    "0x"),
    ("HEAP WHISPERER",      "heaplens / SAFE-LINKING",     "LEGENDARY", "::"),
    ("ELF WARDEN",          "elfscout / CET ENDBR64",      "PLATINUM",  "EL"),
    ("PTRACE ORACLE",       "utrace / REG-TO-VMA",         "GOLD",      "@@"),
    ("VM ARCHITECT",        "PWNWARE / STACK VM",          "LEGENDARY", "[_]"),
    ("HOST SEIZURE",        "B0LT / DESKTOP LOCK",         "MYTHIC",    "##"),
    ("GHOST IN THE IAT",    "HASH-WALKED API RESOLUTION",  "PLATINUM",  "??"),
    ("SYSCALL GATEKEEPER",  "CLEAN ON-DISK SSN EXTRACTION","NEON",      "sys"),
    ("TELEMETRY BLIND",     "EtwEventWrite NEUTRALIZED",   "GOLD",      "\\0"),
    ("CRASH-ON-TERMINATE",  "ProcessBreakOnTermination",   "MYTHIC",    "!!"),
    ("PERSISTENCE LORD",    "SERVICE / RUN / ONLOGON",     "LEGENDARY", "inf"),
    ("CONTINUUM MASTER",    "1604 CONTRIBUTIONS IN 2026",  "GOLD",      "###"),
    ("ROOT PRIVILEGE",      "$ whoami -> !root",           "MYTHIC",    "#!"),
    ("NIGHT OWL",           "COMPILES AFTER MIDNIGHT",     "BRONZE",    "()"),
]


def badge_svg(idx, title, subtitle, tier, sigil):
    hi, mid, deep = TIERS[tier]
    title, subtitle, sigil = escape(title), escape(subtitle), escape(sigil)
    name = title.lower().replace(" ", "-")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="320" height="96" viewBox="0 0 320 96" role="img" aria-label="Achievement: {title} — {subtitle} ({tier})">
  <defs>
    <linearGradient id="bg{idx}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070b14"/><stop offset="100%" stop-color="#111c33"/>
    </linearGradient>
    <linearGradient id="edge{idx}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{mid}"/><stop offset="100%" stop-color="{hi}" stop-opacity="0.25"/>
    </linearGradient>
    <radialGradient id="tile{idx}" cx="0.5" cy="0.5" r="0.7">
      <stop offset="0%" stop-color="{mid}" stop-opacity="0.28"/><stop offset="100%" stop-color="{deep}" stop-opacity="0.9"/>
    </radialGradient>
  </defs>
  <rect x="1" y="1" width="318" height="94" rx="10" fill="url(#bg{idx})" stroke="url(#edge{idx})" stroke-width="1.5"/>
  <path d="M2 24 L2 10 Q2 2 10 2 L60 2" fill="none" stroke="{hi}" stroke-opacity="0.55" stroke-width="1"/>
  <rect x="12" y="14" width="68" height="68" rx="8" fill="url(#tile{idx})" stroke="{mid}" stroke-opacity="0.55"/>
  <text x="46" y="55" text-anchor="middle" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="19" font-weight="700" fill="{hi}">{sigil}</text>
  <text x="94" y="38" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="13.5" font-weight="700" letter-spacing="0.3" fill="{hi}">{title}</text>
  <text x="94" y="57" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="9.5" fill="#94a3b8">{subtitle}</text>
  <rect x="94" y="67" width="{min(62, 10 + len(tier) * 6.5):.0f}" height="15" rx="3" fill="{deep}" stroke="{mid}" stroke-opacity="0.65" stroke-width="0.8"/>
  <text x="99" y="78" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="8.5" font-weight="700" letter-spacing="0.9" fill="{hi}">{tier}</text>
  <text x="306" y="84" text-anchor="end" font-family="'JetBrains Mono',Consolas,monospace" font-size="8" fill="#475569">#{idx:02d}</text>
</svg>
'''


PRO_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="84" viewBox="0 0 420 84" role="img" aria-label="PRO — TheLastRE2 Elite Tier">
  <defs>
    <linearGradient id="metal" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#fef3c7"/><stop offset="35%" stop-color="#f59e0b"/>
      <stop offset="65%" stop-color="#fbbf24"/><stop offset="100%" stop-color="#b45309"/>
    </linearGradient>
    <linearGradient id="plate" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0a0d16"/><stop offset="100%" stop-color="#171f33"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="418" height="82" rx="10" fill="url(#plate)" stroke="url(#metal)" stroke-width="2"/>
  <path d="M14 70 L14 14 L66 14" fill="none" stroke="#fbbf24" stroke-opacity="0.6" stroke-width="1"/>
  <path d="M406 14 L406 70 L354 70" fill="none" stroke="#fbbf24" stroke-opacity="0.6" stroke-width="1"/>
  <rect x="18" y="14" width="92" height="56" rx="7" fill="url(#metal)"/>
  <text x="64" y="52" text-anchor="middle" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="30" font-weight="900" letter-spacing="1" fill="#0a0d16">PRO</text>
  <text x="128" y="37" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="15" font-weight="700" letter-spacing="1.2" fill="#fef3c7">THELASTRE2 // ELITE</text>
  <text x="128" y="57" font-family="'JetBrains Mono','Fira Code',Consolas,monospace" font-size="10" letter-spacing="0.8" fill="#fbbf24">OFFENSIVE SECURITY · 24 ACHIEVEMENTS</text>
</svg>
'''

(ROOT / "Images" / "pro-label.svg").write_text(PRO_SVG, encoding="utf-8")
for i, (title, subtitle, tier, sigil) in enumerate(BADGE_LIST, 1):
    (BADGES / f"{i:02d}-{title.lower().replace(' ', '-').replace('/', '-')}.svg").write_text(
        badge_svg(i, title, subtitle, tier, sigil), encoding="utf-8"
    )
print(f"generated PRO label + {len(BADGE_LIST)} achievement badges")
