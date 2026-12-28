"""Writes README.md so every image gets its dark, light and phone version."""
import pathlib
ROOT = pathlib.Path(__file__).parent.parent
RAW = "https://raw.githubusercontent.com/AtomNetw0rk/AtomNetw0rk/main/assets/"
SITE = "https://atom-net-blush.vercel.app"
def pic(name, alt, attrs="", mobile=False):
    s = "".join(f'<source media="(max-width: 640px) and (prefers-color-scheme: {t})" srcset="{RAW}{name}-mobile-{t}.svg">' for t in ("dark", "light")) if mobile else ""
    return f'<picture>{s}<source media="(prefers-color-scheme: light)" srcset="{RAW}{name}-light.svg"><img src="{RAW}{name}-dark.svg" alt="{alt}"{" "+attrs if attrs else ""}></picture>'
def link(u, p): return f'<a href="{u}">{p}</a>'
def h(k, t): return f"<h2>{pic('h-'+k, t)}</h2>"
cards = [("zaal-market", "Zaal Market", "https://zaalmarket.com"), ("cs-zaal", "Caspian Sanat Zaal", SITE+"/work/cs-zaal"), ("siw", "Stellar Interchain Escrow", SITE+"/work/siw"),
         ("glb-viewer", "GLB Viewer", "https://github.com/AtomNetw0rk/glb-viewer"), ("voting-dapp", "On-Chain Voting", "https://github.com/AtomNetw0rk/voting-dapp"), ("sulli-run", "Sulli Run", "https://sulli-game.vercel.app")]
out = f"""{link(SITE, pic("hero", "I'm sulli1. I build digital products that grow businesses. AtomNet, digital product studio.", 'width="100%"', True))}

<p align="center">
{chr(10).join(link(u, pic("btn-"+k, a)) for k, a, u in (("website", "Visit AtomNet", SITE), ("work", "See case studies", SITE+"/work"), ("contact", "Start a project", SITE+"/contact")))}
</p>

{h("work", "Selected work")}

<p align="center">
{chr(10).join(link(u, pic("card-"+k, a, 'width="410"')) for k, a, u in cards)}
</p>

{h("stack", "The stack")}

{pic("stack", "TypeScript, React, Next.js, Tailwind CSS, Node.js, PostgreSQL, Prisma, Redis, Python, Rust, Soroban, Solidity, Axelar, Three.js, WebXR, WebGL, Claude API, Gemini API", 'width="100%"', True)}

{h("source", "Open source")}

I build video and image tools that AI agents can run offline, and contribute them to [ImagineArt CreativeWorkshop](https://github.com/imagine-art/CreativeWorkshop-for-Agents).

- **[Clean background plates](https://github.com/imagine-art/CreativeWorkshop-for-Agents/pull/598)**: builds an empty scene from three aligned photos.

[![ImagineArt builder](https://oss.imagine.art/badge/AtomNetw0rk.svg)](https://oss.imagine.art)

{h("activity", "Activity")}

{pic("activity", "Contribution calendar for the past year", 'width="100%"', True)}
"""
(ROOT/"README.md").write_text(out, encoding="utf8", newline="\n")
