"""Offline, deterministic job matching. No network or personal data required."""
import argparse
import json
from pathlib import Path

def rank_jobs(jobs, profile):
    keywords = [str(k).strip().lower() for k in profile.get("keywords", []) if str(k).strip()]
    results = []
    for job in jobs:
        text = " ".join(str(job.get(k, "")) for k in ("title", "description", "skills")).lower()
        matched = [k for k in keywords if k in text]
        results.append({"title": job.get("title", ""), "url": job.get("url", ""),
                        "score": len(matched), "matched": matched,
                        "status": "needs_review"})
    return sorted(results, key=lambda x: x["score"], reverse=True)

def main():
    root = Path(__file__).parent
    parser = argparse.ArgumentParser()
    parser.add_argument("--jobs", type=Path, default=root / "jobs.json")
    parser.add_argument("--profile", type=Path, default=root / "profile.json")
    args = parser.parse_args()
    jobs = json.loads(args.jobs.read_text(encoding="utf-8"))
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    if not isinstance(jobs, list) or not isinstance(profile, dict):
        parser.error("Expected a job list and profile object")
    print(json.dumps(rank_jobs(jobs, profile), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
