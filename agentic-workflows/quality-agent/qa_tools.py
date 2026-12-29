"""Offline citation exercise for the bundled fictional notice."""
import argparse
import json
from pathlib import Path


def load_demo():
    return json.loads(Path(__file__).with_name("demo.json").read_text(encoding="utf-8"))


def locate(segments, segment_id, quote):
    if not isinstance(segment_id, str) or segment_id not in segments:
        raise ValueError("Unknown segment")
    if not isinstance(quote, str) or not quote.strip() or len(quote) > 100:
        raise ValueError("Expected a nonblank quotation of at most 100 characters")
    offset = segments[segment_id].find(quote)
    if offset < 0:
        raise ValueError("No exact match in the cited segment")
    return offset


def submit(demo, candidate):
    if not isinstance(candidate, dict) or candidate.get("human_review") != "pending":
        raise ValueError("Human review must remain pending")
    findings = candidate.get("findings")
    if not isinstance(findings, list):
        raise ValueError("Expected a list of findings")
    remaining = set(demo["claims"])
    count = 0
    for finding in findings:
        if not isinstance(finding, dict):
            raise ValueError("Invalid finding")
        key = finding.get("claim_id")
        if not isinstance(key, str) or key not in remaining:
            raise ValueError("Unknown or duplicate claim")
        remaining.remove(key)
        if finding.get("status") not in ("PASS", "REVIEW"):
            raise ValueError("Expected PASS or REVIEW")
        assessment = finding.get("assessment")
        if not isinstance(assessment, str) or not assessment.strip():
            raise ValueError("Missing assessment")
        citations = finding.get("citations")
        if not isinstance(citations, list) or not citations:
            raise ValueError("Missing citations")
        for item in citations:
            if not isinstance(item, dict):
                raise ValueError("Invalid citation")
            locate(demo["segments"], item.get("segment_id"), item.get("quote"))
            count += 1
    if remaining:
        raise ValueError("Missing claim")
    return {"verified_citations": count, "human_review": "pending"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("inspect")
    commands.add_parser("submit").add_argument("candidate", type=Path)
    commands.add_parser("read").add_argument("segment")
    search = commands.add_parser("locate")
    search.add_argument("segment")
    search.add_argument("quote")
    args = parser.parse_args()
    demo = load_demo()
    segments = demo["segments"]
    try:
        if args.command == "inspect":
            result = {"claims": demo["claims"], "segments": demo["topics"]}
        elif args.command == "read":
            if args.segment not in segments:
                parser.error("Unknown segment")
            result = segments[args.segment]
        elif args.command == "locate":
            result = {"offset": locate(segments, args.segment, args.quote)}
        else:
            candidate = json.loads(args.candidate.read_text(encoding="utf-8"))
            result = submit(demo, candidate)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
