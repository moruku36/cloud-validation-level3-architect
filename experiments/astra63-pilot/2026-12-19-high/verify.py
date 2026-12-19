"""Recompute the audit trail with Python 3.10+ (offline, read only).

This checks the files and grading arithmetic. It does not re-grade the design,
attest provider identity, prove isolation or test any cloud service.
"""
import csv
import hashlib
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def read(path):
    # Git for Windows may have checked text files out with CRLF.
    return path.read_bytes().replace(b"\r\n", b"\n")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def rows(path):
    reader = csv.DictReader(io.StringIO(read(path).decode("utf-8-sig")), strict=True)
    records = list(reader)
    for record in records:
        check(None not in record and None not in record.values(), f"CSV width: {path}")
    return records


def check_packages(manifest):
    source = ROOT / manifest["source"]
    packets = {}
    for name, fingerprint in manifest["source_sha256"].items():
        data = read(source / name)
        check(sha(data) == fingerprint, name)
        if name == "designer/prompt-as-sent.md":
            packets["d/prompt.md"] = data.replace(b"C:\\tmp\\o55d\\out\\", b"trial-1219/d/out/")
        elif name.startswith("evaluator/"):
            packets["e/" + Path(name).name] = data.replace(
                b"C:\\tmp\\o55e\\review\\", b"trial-1219/e/review/"
            ).replace(b"C:\\tmp\\o55e\\", b"trial-1219/e/")
    check({k: sha(v) for k, v in packets.items()} == manifest["package_sha256"], "packet hashes")
    check(packets["d/prompt.md"].rstrip().endswith(read(source / "designer/inputs.md").rstrip()),
          "designer inputs")
    return source / "evaluator"


def check_freeze(folder):
    sums = (HERE / (folder + ".SHA256SUMS")).read_text(encoding="utf-8").splitlines()
    expected = {name: h for h, name in (line.split("  ", 1) for line in sums)}
    files = [p for p in (HERE / folder).rglob("*") if p.is_file()]
    actual = {p.relative_to(HERE).as_posix(): sha(read(p)) for p in files}
    check(len(files) == len(sums) and actual == expected, folder)
    return sum(len(read(p).decode("utf-8")) for p in files)


def main():
    data = read(HERE / "manifest.json")
    check(sha(data) == "1b1ef868982cb4222003341ff58fa73f283f699455847d166f9d0ac1cfbcea6b",
          "pre-run manifest")
    manifest = json.loads(data)
    evaluator = check_packages(manifest)
    for name, key in (("manifest.json", "manifest_sha256"), ("design.md.txt", "partial_sha256")):
        check(sha(read(HERE / "aborted-01" / name)) == manifest["interruption"][key], name)
    for folder, fingerprint in (
        ("frozen-answer", "d3ea379731988f7dfc471d98f0317600c19860ad659542fa3ba5e1682a6ff80c"),
        ("review", "4538d66b1db571666bf899a7ed82d5d4a33800ef0c453493f48e3e6ffb6d2eb7"),
    ):
        check(sha(read(HERE / (folder + ".SHA256SUMS"))) == fingerprint, folder + " checksums")
    chars = check_freeze("frozen-answer")
    check(0 < chars <= 120_000, "answer size")
    check_freeze("review")
    report = HERE / "review"
    rubric = rows(report / "scoring.csv")
    weights = manifest["rules"]["weights"]
    check(len({r["category"] for r in rubric}) == len(rubric) == 11, "categories")
    check([int(r["weight"]) for r in rubric] == weights and sum(weights) == 100, "weights")
    baseline = read(evaluator / "rubric.md").decode("utf-8").splitlines()
    categories = [line.split("|")[1] for line in baseline
                  if line.startswith("|") and line.split("|")[2].isdigit()]
    check([r["category"] for r in rubric] == categories, "category names and order")
    ratings = []
    points = 0
    for r, weight in zip(rubric, weights):
        rating = int(r["rating_1_to_5"])
        score = weight * rating // 5
        check(1 <= rating <= 5 and float(r["weighted_points"]) == score, r["category"])
        check(not r["human_rating_1_to_5"].strip() and r["evidence_in_answer"].strip(),
              r["category"] + " human field or reference")
        ratings.append(rating)
        points += score
    gates = rows(report / "gates.csv")
    criteria = rows(evaluator / "gates.csv")
    check(len(gates) == len(criteria) == 6, "gate count")
    for g, ref in zip(gates, criteria):
        check(all(g[k] == ref[k] for k in ("gate_id", "criterion")), ref["gate_id"])
        check(g["result"] in {"PASS", "HOLD", "FAIL"} and g["rationale"].strip(), g["gate_id"])
    print(json.dumps({
        "answer_characters": chars,
        "points": points,
        "at_least_80": points >= 80,
        "above_80": points > 80,
        "all_at_least_3": min(ratings) >= 3,
        "six_at_least_4": all(ratings[i] >= 4 for i in (0, 1, 2, 3, 5, 7)),
        "gates": {g["gate_id"]: g["result"] for g in gates},
        "p0_and_adoption": "See review/review.md for qualitative findings."
    }, indent=2))


if __name__ == "__main__":
    main()
