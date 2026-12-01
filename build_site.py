#!/usr/bin/env python3
"""
Dual-language MkDocs build & verification pipeline for
Advanced Clinical Genetics & AI Portal (EN at / and VI at /vi/).

Steps:
1. Mirror docs/shared/{stylesheets,javascripts,assets} into docs/en/ and docs/vi/.
2. Run `mkdocs build --strict -f mkdocs.yml`   -> site/
3. Run `mkdocs build --strict -f mkdocs.vi.yml` -> site/vi/
4. Generate site/robots.txt.
5. Verify all 37 EN pages, 37 VI pages, and shared static assets exist.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS_SHARED = ROOT / "docs" / "shared"
DOCS_EN = ROOT / "docs" / "en"
DOCS_VI = ROOT / "docs" / "vi"
SITE_DIR = ROOT / "site"

SHARED_SUBDIRS = ("stylesheets", "javascripts", "assets")

EXPECTED_LESSONS = [
    "01-introduction-to-genetics/01-dna-gene-expression",
    "01-introduction-to-genetics/02-chromosomopathies",
    "01-introduction-to-genetics/03-mendelian-inheritance",
    "01-introduction-to-genetics/04-non-mendelian-epigenetics",
    "01-introduction-to-genetics/05-counseling-and-ethics",
    "02-diagnostic-techniques/01-fish-qfpcr-cgh-array",
    "02-diagnostic-techniques/02-sanger-dpcr-ngs",
    "02-diagnostic-techniques/03-mlpa-tppcr-cfdna",
    "03-cardiovascular-diseases/01-cardiomyopathies",
    "03-cardiovascular-diseases/02-aortic-aneurysms",
    "03-cardiovascular-diseases/03-channelopathies",
    "03-cardiovascular-diseases/04-congenital-cardiac",
    "04-hereditary-cancer/01-hboc",
    "04-hereditary-cancer/02-lynch-syndrome",
    "04-hereditary-cancer/03-polyposis-and-others",
    "05-sensory-organs/01-ocular-genetics",
    "05-sensory-organs/02-hearing-loss",
    "06-endocrine-diseases/01-diabetes-growth-gonadal",
    "06-endocrine-diseases/02-adrenal-metabolic-tumors",
    "07-neurological-diseases/01-neuropathies-ataxias-movement",
    "07-neurological-diseases/02-muscular-dystrophies",
    "07-neurological-diseases/03-dementia-als-cadasil",
    "08-nephrourological-diseases/01-renal-parenchymal-ahus",
    "08-nephrourological-diseases/02-malformations-gonadal-cancer",
    "09-pediatric-diseases/01-dysmorphology-neurodevelopment",
    "09-pediatric-diseases/02-metabolic-rasopathies",
    "09-pediatric-diseases/03-oi-leukodystrophies-cf",
    "10-miscellaneous/01-hematology-metabolic-immune",
    "10-miscellaneous/02-autoimmune-storage-vascular",
    "11-ai-in-diagnosis/01-tools-algorithms-multimodal",
    "11-ai-in-diagnosis/02-datasets-visualization-security",
    "11-ai-in-diagnosis/03-ml-imaging-nlp",
    "11-ai-in-diagnosis/04-validation-rare-challenges",
    "12-ai-patient-management/01-treatment-indicators-wearables",
    "12-ai-patient-management/02-procedures-adaptive-protocols",
    "12-ai-patient-management/03-services-emergencies-outcomes",
]

REQUIRED_STATIC_FILES = [
    "stylesheets/extra.css",
    "javascripts/lang-switcher.js",
    "javascripts/study-progress.js",
    "assets/images/logo-portal.jpg",
    "assets/images/hero-genetics-ai.jpg",
]


def mirror_shared_assets() -> None:
    print("[1/5] Mirroring docs/shared/{stylesheets,javascripts,assets} -> docs/en & docs/vi ...")
    for subdir in SHARED_SUBDIRS:
        src = DOCS_SHARED / subdir
        if not src.exists():
            raise FileNotFoundError(f"Missing shared source directory: {src}")
        for target_root in (DOCS_EN, DOCS_VI):
            dst = target_root / subdir
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
    print("      Shared assets mirrored cleanly.")


def run_mkdocs_build(config_name: str, step_label: str) -> None:
    print(f"{step_label} Running mkdocs build --strict -f {config_name} ...")
    cmd = [sys.executable, "-m", "mkdocs", "build", "--strict", "-f", str(ROOT / config_name)]
    env = os.environ.copy()
    env["NO_MKDOCS_2_WARNING"] = "1"
    result = subprocess.run(cmd, cwd=str(ROOT), env=env, capture_output=True, text=True)
    if result.stdout:
        print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip())
    if result.returncode != 0:
        raise RuntimeError(f"mkdocs build --strict failed for {config_name} (exit {result.returncode})")


def write_robots_txt() -> None:
    print("[4/5] Writing site/robots.txt ...")
    robots_path = SITE_DIR / "robots.txt"
    robots_path.write_text("User-agent: *\nAllow: /\n", encoding="utf-8")


def verify_output() -> None:
    print("[5/5] Verifying 37 EN pages, 37 VI pages, and shared static assets ...")
    missing: list[str] = []

    for lang_label, base in (("EN", SITE_DIR), ("VI", SITE_DIR / "vi")):
        # Home page
        home_html = base / "index.html"
        if not home_html.is_file():
            missing.append(f"[{lang_label}] {home_html.relative_to(ROOT)}")

        # 36 Lesson pages
        for slug in EXPECTED_LESSONS:
            lesson_html = base / slug / "index.html"
            if not lesson_html.is_file():
                missing.append(f"[{lang_label}] {lesson_html.relative_to(ROOT)}")

        # Required CSS, JS, and visual assets
        for rel_asset in REQUIRED_STATIC_FILES:
            asset_path = base / rel_asset
            if not asset_path.is_file():
                missing.append(f"[{lang_label}] {asset_path.relative_to(ROOT)}")

    if not (SITE_DIR / "robots.txt").is_file():
        missing.append("site/robots.txt")

    if missing:
        print("VERIFICATION FAILED — Missing output files:")
        for item in missing:
            print(f"  - {item}")
        sys.exit(1)

    en_pages = 1 + len(EXPECTED_LESSONS)
    vi_pages = 1 + len(EXPECTED_LESSONS)
    print(f"VERIFICATION PASSED: {en_pages} EN pages + {vi_pages} VI pages + all shared assets & robots.txt verified.")


def main() -> None:
    mirror_shared_assets()
    run_mkdocs_build("mkdocs.yml", "[2/5]")
    run_mkdocs_build("mkdocs.vi.yml", "[3/5]")
    write_robots_txt()
    verify_output()


if __name__ == "__main__":
    main()
