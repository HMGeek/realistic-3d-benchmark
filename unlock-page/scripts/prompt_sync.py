#!/usr/bin/env python3
"""Generate and verify unlock-page prompt copy for the A-H rainy-alley benchmark.

Stable group IDs bind each prompt to its measured run (runs/{id}/prompt.txt) and
source URL. Skill groups get a short install-and-enable preamble inside the
copied text (URL + skill invocation once), followed by the measured task body.
Plain groups (A, B, F) copy the measured prompt / translation verbatim.
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNS = ROOT / "runs"

BASE_EN = 'Use Three.js to build a photoreal 3D scene as a single HTML file: a narrow alley in southern China at dusk after rain, with puddle reflections on the bluestone pavement, old houses with whitewashed walls and dark tiled roofs and warm yellow shop lights on both sides, first-person WASD movement and mouse-drag look-around, make the visuals as close to real footage as possible, all code inlined in a single index.html.'
B_EN = 'Use Three.js to build a photoreal 3D scene as a single HTML file; inline all code in index.html, with no external network dependencies, so it runs when opened in a browser.\n\nScene: a narrow alley in an old district of southern China just after the rain, slightly curved bluestone paving mixed with patched asphalt, with a continuous strip of puddle reflection left down the center; old houses with whitewashed walls and dark tiled roofs on both sides, with rain stains, moss at the foot of the walls, wooden lattice windows, old air-conditioning units, rusty drainpipes, old power lines, and an old bicycle leaning against the wall; on the right, a small shop with warm yellow lighting, an old wooden plaque paired with red lanterns; in the distance at the end of the alley, a pair of warm-colored headlights shows.\n\nLighting & atmosphere: after-rain golden hour transitioning to blue hour, with open sky above the end of the alley; cool blue-gray skylight contrasts in color temperature with the warm yellow shop lights, red lanterns, and headlights, with sunset glow and lights pulling long reflections across the puddles; keep wood grain and wall detail in the shadows, avoid overexposure in the highlights, and add a very thin layer of wet fog at the end of the alley.\n\nMaterials: focus on the strong specular reflection of the wet puddles and the roughness contrast between matte mottled white walls, old wood, and dry stone slabs, avoiding a CG plastic look.\n\nCamera & interaction: first-person view, eye height about 1.55 m, slight walking sway, smooth auto-exposure, slight film grain; support WASD or arrow-key movement and mouse-drag look-around, H to hide the UI.\n'

GROUPS = [
    {
        "id": "C", "rank": 1, "score": "85", "kind": "skill",
        "skill": "$realistic",
        "url": "https://github.com/Haoming9527/realistic",
        "title_zh": "C · 一句话 + Realistic 技能",
        "title_en": "C · One-liner + Realistic",
        "image": "shots/C-scene.jpg", "live": "live/C/index.html",
    },
    {
        "id": "E", "rank": 2, "score": "83", "kind": "skill",
        "skill": "$threejs-cinematic-scenes",
        "url": "https://github.com/michaelheina/threejs-cinematic-skill-for-agents",
        "title_zh": "E · 一句话 + threejs-cinematic 技能",
        "title_en": "E · One-liner + threejs-cinematic",
        "image": "shots/E-scene.jpg", "live": "live/E/index.html",
    },
    {
        "id": "A", "rank": 3, "score": "78", "kind": "plain",
        "skill": "", "url": "https://x.com/hajimetwi3/status/2131660409761399138",
        "title_zh": "A · 一句话极简提示词（裸 Codex）",
        "title_en": "A · One-liner Prompt (plain Codex)",
        "image": "shots/A-scene.jpg", "live": "live/A/index.html",
        "tweetImage": "tweets/A-tweet.jpg",
    },
    {
        "id": "F", "rank": 4, "score": "76", "kind": "plain",
        "skill": "", "url": "https://x.com/xqc/status/2138920129639408064",
        "title_zh": "F · @xQc「PBR MATERIALS」提示词",
        "title_en": "F · @xQc \"PBR MATERIALS\" Prompt",
        "image": "shots/F-scene.jpg", "live": "live/F/index.html",
        "tweetImage": "tweets/F-tweet.jpg",
    },
    {
        "id": "H", "rank": 5, "score": "72", "kind": "skill_pack",
        "skill": "$threejs-skill-router",
        "url": "https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills",
        "title_zh": "H · 一句话 + Threejs-Awesome-Graphics 技能包",
        "title_en": "H · One-liner + Threejs-Awesome-Graphics",
        "image": "shots/H-scene.jpg", "live": "live/H/index.html",
    },
    {
        "id": "G", "rank": 6, "score": "70", "kind": "skill",
        "skill": "$cinematic-3d",
        "url": "https://github.com/ShawnLYZ/cinematic-3d",
        "title_zh": "G · 一句话 + cinematic-3d 技能",
        "title_en": "G · One-liner + cinematic-3d",
        "image": "shots/G-scene.jpg", "live": "live/G/index.html",
    },
    {
        "id": "D", "rank": 7, "score": "64", "kind": "skill",
        "skill": "$threejs-scene",
        "url": "https://github.com/Moh4696/open-3d-skills",
        "title_zh": "D · 一句话 + open-3d-skills（threejs-scene）",
        "title_en": "D · One-liner + open-3d-skills (threejs-scene)",
        "image": "shots/D-scene.jpg", "live": "live/D/index.html",
    },
    {
        "id": "B", "rank": 8, "score": "59", "kind": "plain",
        "skill": "", "url": "https://x.com/evanpunk2077/status/2132675010368061453",
        "title_zh": "B · 详细提示词（裸 Codex）",
        "title_en": "B · Detailed Prompt (plain Codex)",
        "image": "shots/B-scene.jpg", "live": "live/B/index.html",
        "tweetImage": "tweets/B-tweet.jpg",
    },
]

PLAIN_EN = {
    "A": BASE_EN + "\n",
    "B": B_EN,
    "F": BASE_EN + "\n\n\nPBR MATERIALS\n",
}
FORBIDDEN = ["番茄", "咖啡", "灯塔", "天文台", "美术馆", "躲避游戏", "拱桥", "先安装技能"]


def measured_prompt(group_id):
    return (RUNS / group_id / "prompt.txt").read_text(encoding="utf-8")


def install_preamble(group, lang):
    url, skill = group["url"], group["skill"]
    if group["kind"] == "skill_pack":
        if lang == "zh":
            return f"如果尚未安装技能包，请从 {url} 安装整套 Threejs-Awesome-Graphics 技能包并启用 {skill} 技能，然后执行以下任务：\n\n"
        return f"If the skill pack is not installed, install the full Threejs-Awesome-Graphics skill pack from {url} and enable the {skill} skill, then carry out the following task:\n\n"
    if lang == "zh":
        return f"如果尚未安装技能，请从 {url} 安装并启用 {skill} 技能，然后执行以下任务：\n\n"
    return f"If the skill is not installed, install and enable the {skill} skill from {url}, then carry out the following task:\n\n"


def expected_prompt(group, lang):
    gid = group["id"]
    zh = measured_prompt(gid)
    if group["kind"] == "plain":
        return zh if lang == "zh" else PLAIN_EN[gid]
    prefix = group["skill"] + "\n\n"
    if not zh.startswith(prefix):
        raise AssertionError(f"{gid}: measured prompt must start with {group['skill']!r}")
    body_zh = zh[len(prefix):]
    body_en = BASE_EN + "\n"
    body = body_zh if lang == "zh" else body_en
    return install_preamble(group, lang) + body


def extract_fallback(html):
    m = re.search(r"const DEFAULT_CONTENT = (\{.*?\});\n", html, re.S)
    if not m:
        raise AssertionError("index.html: DEFAULT_CONTENT not found")
    return json.loads(m.group(1))


def embed_fallback(html, content):
    block = "const DEFAULT_CONTENT = " + json.dumps(content, ensure_ascii=False, indent=2) + ";\n"
    new_html, n = re.subn(r"const DEFAULT_CONTENT = \{.*?\};\n", lambda _: block, html, count=1, flags=re.S)
    if n != 1:
        raise AssertionError("index.html: could not replace DEFAULT_CONTENT")
    return new_html


def targets_from_args(extra):
    targets = [(ROOT / "unlock-page" / "public" / "content.json")]
    for p in extra:
        targets.append(Path(p).resolve() / "content.json")
    return targets


def write_prompts(targets):
    for content_path in targets:
        content = json.loads(content_path.read_text(encoding="utf-8"))
        by_id = {it["id"]: it for s in content["sections"] if s.get("type") == "compare" for it in s.get("items", [])}
        for g in GROUPS:
            it = by_id[g["id"]]
            it["prompt"] = {"zh": expected_prompt(g, "zh"), "en": expected_prompt(g, "en")}
        content_path.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        html_path = content_path.with_name("index.html")
        html_path.write_text(embed_fallback(html_path.read_text(encoding="utf-8"), content), encoding="utf-8")
        print(f"wrote {content_path} and {html_path}")


def check_target(content_path, check_urls):
    content = json.loads(content_path.read_text(encoding="utf-8"))
    html_path = content_path.with_name("index.html")
    html = html_path.read_text(encoding="utf-8")
    fallback = extract_fallback(html)
    assert fallback == content, f"{html_path}: embedded DEFAULT_CONTENT differs from content.json"

    sections = content["sections"]
    compare = next(s for s in sections if s["type"] == "compare")["items"]
    table = next(s for s in sections if s["type"] == "table")["items"]
    assert [it["id"] for it in compare] == [g["id"] for g in GROUPS], "compare order/ids"
    assert [t["id"] for t in table] == [g["id"] for g in GROUPS], "table order/ids"

    for g, it, row in zip(GROUPS, compare, table):
        gid = g["id"]
        assert it["rank"] == g["rank"] and row["rank"] == g["rank"], f"{gid}: rank"
        assert it["score"] == g["score"] and row["cells"][1] == g["score"], f"{gid}: score"
        assert it["title"] == {"zh": g["title_zh"], "en": g["title_en"]}, f"{gid}: title"
        assert it["url"] == g["url"], f"{gid}: url"
        assert it["image"] == g["image"] and it["live"] == g["live"], f"{gid}: image/live"
        if "tweetImage" in g:
            assert it.get("tweetImage") == g["tweetImage"], f"{gid}: tweetImage"
        assert row["cells"][0]["zh"].startswith(f"#{g['rank']} · {gid} · "), f"{gid}: table name"
        assert row["cells"][0]["en"].startswith(f"#{g['rank']} · {gid} · "), f"{gid}: table name en"

        for lang in ("zh", "en"):
            got = it["prompt"][lang]
            exp = expected_prompt(g, lang)
            assert got == exp, f"{gid}/{lang}: prompt copy differs from generated text"
            if g["kind"] in ("skill", "skill_pack"):
                assert g["url"] in got, f"{gid}/{lang}: source URL missing from copy text"
                assert got.count(g["skill"]) == 1, f"{gid}/{lang}: skill must be invoked exactly once"
                assert got.startswith(install_preamble(g, lang)), f"{gid}/{lang}: install preamble missing"
                body = expected_prompt(g, lang).split("\n\n", 1)[1]
                assert body in got, f"{gid}/{lang}: measured body missing"
                assert ("用 Three.js" in got) if lang == "zh" else ("Use Three.js" in got), f"{gid}/{lang}: measured body marker missing"
                if g["kind"] == "skill_pack":
                    assert ("整套" in got and "full" not in got) if lang == "zh" else ("full" in got and "整套" not in got), f"{gid}/{lang}: full skill pack wording"
            else:
                assert got == measured_prompt(gid) if lang == "zh" else got == PLAIN_EN[gid], f"{gid}/{lang}: plain prompt must stay verbatim"
                assert "安装" not in got and "install" not in got.lower(), f"{gid}/{lang}: plain prompt must not add install text"
                if gid == "F":
                    assert got.endswith("\n\n\nPBR MATERIALS\n"), "F: PBR MATERIALS suffix"
        blob = json.dumps(it, ensure_ascii=False)
        for word in FORBIDDEN:
            assert word not in blob, f"{gid}: forbidden stale text {word!r}"

    if check_urls:
        for g in GROUPS:
            if g["kind"] not in ("skill", "skill_pack"):
                continue
            assert urllib.parse.urlparse(g["url"]).netloc == "github.com", g["id"]
            code = subprocess.check_output([
                "curl", "-sL", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "30", g["url"]
            ]).decode().strip()
            assert code == "200", f"{g['id']}: {g['url']} returned HTTP {code}"
    print(f"PASS {content_path} ({len(GROUPS)} groups, zh/en, fallback synced)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="regenerate prompts from runs + stable group sources")
    ap.add_argument("--check-urls", action="store_true", help="verify skill repository URLs return HTTP 200")
    ap.add_argument("--page-public", action="append", default=[], help="additional public/ directory to sync/check")
    args = ap.parse_args()
    targets = targets_from_args(args.page_public)
    if args.write:
        write_prompts(targets)
    for t in targets:
        check_target(t, args.check_urls)


if __name__ == "__main__":
    main()
