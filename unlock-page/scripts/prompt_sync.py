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
        "title_zh": "Realistic",
        "title_en": "Realistic",
        "table_zh": "#1 · Realistic",
        "table_en": "#1 · Realistic",
        "image": "shots/C-scene.jpg", "live": "live/C/index.html",
    },
    {
        "id": "E", "rank": 2, "score": "83", "kind": "skill",
        "skill": "$threejs-cinematic-scenes",
        "url": "https://github.com/michaelheina/threejs-cinematic-skill-for-agents",
        "title_zh": "threejs-cinematic",
        "title_en": "threejs-cinematic",
        "table_zh": "#2 · threejs-cinematic",
        "table_en": "#2 · threejs-cinematic",
        "image": "shots/E-scene.jpg", "live": "live/E/index.html",
    },
    {
        "id": "A", "rank": 3, "score": "78", "kind": "plain",
        "skill": "", "url": "https://x.com/hajimetwi3/status/2131660409761399138",
        "title_zh": "@hajimetwi3 一句话提示词",
        "title_en": "@hajimetwi3 One-liner Prompt",
        "table_zh": "#3 · @hajimetwi3 一句话",
        "table_en": "#3 · @hajimetwi3 One-liner",
        "image": "shots/A-scene.jpg", "live": "live/A/index.html",
        "tweetImage": "tweets/A-tweet.jpg",
    },
    {
        "id": "F", "rank": 4, "score": "76", "kind": "plain",
        "skill": "", "url": "https://x.com/xqc/status/2138920129639408064",
        "title_zh": "@xQc「PBR MATERIALS」",
        "title_en": "@xQc \"PBR MATERIALS\"",
        "table_zh": "#4 · @xQc PBR MATERIALS",
        "table_en": "#4 · @xQc PBR MATERIALS",
        "image": "shots/F-scene.jpg", "live": "live/F/index.html",
        "tweetImage": "tweets/F-tweet.jpg",
    },
    {
        "id": "H", "rank": 5, "score": "72", "kind": "skill_pack",
        "skill": "$threejs-skill-router",
        "url": "https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills",
        "title_zh": "Threejs-Awesome-Graphics",
        "title_en": "Threejs-Awesome-Graphics",
        "table_zh": "#5 · Threejs-Awesome-Graphics",
        "table_en": "#5 · Threejs-Awesome-Graphics",
        "image": "shots/H-scene.jpg", "live": "live/H/index.html",
    },
    {
        "id": "G", "rank": 6, "score": "70", "kind": "skill",
        "skill": "$cinematic-3d",
        "url": "https://github.com/ShawnLYZ/cinematic-3d",
        "title_zh": "cinematic-3d",
        "title_en": "cinematic-3d",
        "table_zh": "#6 · cinematic-3d",
        "table_en": "#6 · cinematic-3d",
        "image": "shots/G-scene.jpg", "live": "live/G/index.html",
    },
    {
        "id": "D", "rank": 7, "score": "64", "kind": "skill",
        "skill": "$threejs-scene",
        "url": "https://github.com/Moh4696/open-3d-skills",
        "title_zh": "open-3d-skills",
        "title_en": "open-3d-skills",
        "table_zh": "#7 · open-3d-skills",
        "table_en": "#7 · open-3d-skills",
        "image": "shots/D-scene.jpg", "live": "live/D/index.html",
    },
    {
        "id": "B", "rank": 8, "score": "59", "kind": "plain",
        "skill": "", "url": "https://x.com/evanpunk2077/status/2132675010368061453",
        "title_zh": "@evanpunk2077 详细提示词",
        "title_en": "@evanpunk2077 Detailed Prompt",
        "table_zh": "#8 · @evanpunk2077 详细词",
        "table_en": "#8 · @evanpunk2077 Prompt",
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
CONDITIONAL = ["如果", "请从", "请先", "然后执行", "以下任务", "if the", "if not", "not installed", "then carry out", "following task", "please install"]


def measured_prompt(group_id):
    return (RUNS / group_id / "prompt.txt").read_text(encoding="utf-8")


def install_preamble(group, lang):
    url, skill = group["url"], group["skill"]
    if group["kind"] == "skill_pack":
        if lang == "zh":
            return f"从 {url} 安装并启用 {skill}，并从该仓库按需加载该场景相关技能。\n\n"
        return f"Install and enable {skill} from {url} and load the scene-relevant skills from that repo as needed\n\n"
    if lang == "zh":
        return f"从 {url} 安装并启用 {skill}。\n\n"
    return f"Install and enable {skill} from {url}\n\n"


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
        before = json.loads(json.dumps(content, ensure_ascii=False))
        by_id = {it["id"]: it for s in content["sections"] if s.get("type") == "compare" for it in s.get("items", [])}
        for g in GROUPS:
            it = by_id[g["id"]]
            it["prompt"] = {"zh": expected_prompt(g, "zh"), "en": expected_prompt(g, "en")}
        # Guard: prompt sync must never touch any non-prompt field.
        def strip_prompts(doc):
            d = json.loads(json.dumps(doc, ensure_ascii=False))
            for sec in d["sections"]:
                if sec.get("type") in ("compare", "ranking"):
                    for it in sec.get("items", []):
                        it.pop("prompt", None)
            return d
        assert strip_prompts(before) == strip_prompts(content), "prompt sync modified non-prompt fields"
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
        assert it.get("id") == gid, f"{gid}: internal id"
        assert it["title"] == {"zh": g["title_zh"], "en": g["title_en"]}, f"{gid}: title"
        for bad_title in ("裸 Codex", "plain Codex", f"{gid} · "):
            assert bad_title not in it["title"]["zh"] and bad_title not in it["title"]["en"], f"{gid}: title regression {bad_title!r}"
        assert it["url"] == g["url"], f"{gid}: url"
        assert it["image"] == g["image"] and it["live"] == g["live"], f"{gid}: image/live"
        if "tweetImage" in g:
            assert it.get("tweetImage") == g["tweetImage"], f"{gid}: tweetImage"
        assert row["cells"][0] == {"zh": g["table_zh"], "en": g["table_en"]}, f"{gid}: table name"
        for bad_title in ("裸 Codex", "plain Codex", f"· {gid} · "):
            assert bad_title not in row["cells"][0]["zh"] and bad_title not in row["cells"][0]["en"], f"{gid}: table name regression {bad_title!r}"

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
                for phrase in CONDITIONAL:
                    assert phrase.lower() not in got.lower(), f"{gid}/{lang}: conditional/transition wording {phrase!r}"
                if g["kind"] == "skill_pack":
                    if lang == "zh":
                        assert "按需加载" in got and "该仓库" in got and "整套" not in got, f"{gid}/{lang}: on-demand wording"
                    else:
                        assert "as needed" in got and "from that repo" in got and "full skill pack" not in got, f"{gid}/{lang}: on-demand wording"
                    assert "整套" not in got and "full skill pack" not in got.lower(), f"{gid}/{lang}: must not require full pack"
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
