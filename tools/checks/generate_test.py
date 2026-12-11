#!/usr/bin/env python3
"""generator test: builds a throwaway token file where every `current` set is filled in, one colour is n/a in one theme only,
and checks that CSS and Swift agree (a role n/a in one theme stays in both outputs as an optional in Swift); that a per-theme TODO fails
before anything is written; and that target-wide n/a leaves the role out."""

import copy, json, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import ROOT, Report, load_json


def run(tokens, out, target="apple"):
    return subprocess.run(
        [
            sys.executable,
            str(ROOT / "tools" / "generate"),
            "--tokens",
            str(tokens),
            "--look",
            "current",
            "--target",
            target,
            "--out",
            str(out),
        ],
        capture_output=True,
        text=True,
    )


def main():
    rep = Report("generator-test")
    base = load_json(ROOT / "tokens" / "tokens.json")
    t = copy.deepcopy(base)
    for sec in ("dimensions", "colors", "shadows"):
        for e in t[sec].values():
            for tgt in ("web", "apple"):
                e["current"][tgt] = copy.deepcopy(e["new"])
    t["colors"]["kind.notice"]["current"]["apple"]["light"] = (
        "n/a"  # concrete dark only
    )
    t["colors"]["kind.task"]["current"]["apple"]["dark"] = "n/a"  # concrete light only
    t["colors"]["usage.ring"]["current"]["apple"] = "n/a"  # whole target n/a
    t["shadows"]["shadow.float"]["current"]["apple"]["light"] = "n/a"
    # Deliberately different current values exercise units independently of
    # the published new-look metrics.
    for role, value in (
        ("tracking.page-title", -0.025),
        ("duration.running-ring", 1.75),
        ("line.chat", 1.6),
        ("line.composer", 19),
        ("count.composer-lines", 8),
    ):
        t["dimensions"][role]["current"]["apple"] = value
    with tempfile.TemporaryDirectory() as tmp:
        tok, out = Path(tmp) / "tokens.json", Path(tmp) / "out"
        tok.write_text(json.dumps(t))
        r = run(tok, out)
        if r.returncode != 0:
            rep.error("generate failed on a filled-in current set: " + r.stderr.strip())
            return rep.finish()
        swift = (out / "swift" / "MatronTokens.swift").read_text()
        css = (out / "css" / "matron-tokens.css").read_text()
        # Font-relative tracking, animation time, line boxes and multipliers
        # must retain their units in CSS and live in the right Swift enums.
        for prop, value in (
            ("tracking-page-title-em", "-0.025em"),
            ("duration-running-ring-seconds", "1.75s"),
            ("line-chat-ratio", "1.6"),
            ("line-composer", "19px"),
            ("count-composer-lines", "8"),
        ):
            if f"--matron-{prop}:{value};" not in css:
                rep.error(f"CSS: {prop} lost its unit or value")
        for enum, declaration in (
            ("MatronEms", "trackingPageTitleEm: CGFloat = -0.025"),
            ("MatronSeconds", "durationRunningRingSeconds: CGFloat = 1.75"),
            ("MatronRatios", "lineChatRatio: CGFloat = 1.6"),
            ("MatronMetrics", "lineComposer: CGFloat = 19"),
            ("MatronNumbers", "countComposerLines: CGFloat = 8"),
        ):
            block = swift.partition(f"public enum {enum} {{")[2].partition("\n}")[0]
            if f"public static let {declaration}" not in block:
                rep.error(f"Swift: {declaration} is absent from {enum}")
        if (
            "kindNotice: MatronColor?" not in swift
            or "kindTask: MatronColor?" not in swift
        ):
            rep.error("a role that is n/a in one theme must be optional in Swift")
        light = swift.split("public static let light")[1].split(
            "public static let dark"
        )[0]
        dark = swift.split("public static let dark")[1]
        if "kindNotice: nil" not in light or "kindNotice: MatronColor(" not in dark:
            rep.error("kindNotice should be nil in light and concrete in dark")
        if "kindTask: nil" not in dark or "kindTask: MatronColor(" not in light:
            rep.error("kindTask should be concrete in light and nil in dark")
        if "shadowFloat: nil" not in light:
            rep.error("shadowFloat should be nil in light")
        if "usageRing" in swift or "--matron-usage-ring" in css:
            rep.error("a target-wide n/a role must be left out of both outputs")
        light_css = css.split(':root[data-theme="dark"]')[0]
        dark_css = css.split(':root[data-theme="dark"]')[1]
        if "--matron-kind-notice:initial;" not in light_css or "--matron-kind-notice:#" not in dark_css and "--matron-kind-notice:rgba" not in dark_css:
            rep.error("CSS: kind-notice is n/a in light, so light must reset it with initial and dark must set it")
        if dark_css.count("--matron-kind-task:initial;") != 2 or "--matron-kind-task:initial;" in light_css:
            rep.error("CSS: kind-task is n/a in dark, so both dark rules (theme attribute and media query) must reset it, and light must not")
        if "--matron-shadow-float:initial;" not in light_css:
            rep.error("CSS: shadow-float is n/a in light, so light must reset it")
        # a TODO in one theme stops generation and writes nothing
        t2 = copy.deepcopy(t)
        t2["colors"]["text.primary"]["current"]["apple"]["dark"] = "TODO"
        tok2, out2 = Path(tmp) / "tokens2.json", Path(tmp) / "out2"
        tok2.write_text(json.dumps(t2))
        r2 = run(tok2, out2)
        if r2.returncode == 0 or out2.exists():
            rep.error("a per-theme TODO must fail before anything is written")
    return rep.finish()


sys.exit(main())
