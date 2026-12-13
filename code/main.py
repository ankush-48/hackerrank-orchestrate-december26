"""Command-line runner for deterministic or OpenAI-assisted campaign planning."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from pathlib import Path

from campaign_agent.agent import CampaignAgent
from campaign_agent.llm import LLMGateway
from campaign_agent.loaders import load_requests
from campaign_agent.validate import validate_output, write_output


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--requests", default="dataset/marketing_requests.csv",
        help="Request CSV path relative to repository root unless absolute",
    )
    parser.add_argument("--output", default="output.csv", help="Generated output CSV path")
    parser.add_argument("--no-llm", action="store_true", help="Use deterministic fallbacks only")
    parser.add_argument(
        "--cache-only",
        action="store_true",
        help="Use validated cache entries; never call the API",
    )
    parser.add_argument("--benchmark", action="store_true", help="Compare with sample_output.csv")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent
    code_dir = Path(__file__).resolve().parent

    def rooted(path: str) -> Path:
        value = Path(path)
        return value if value.is_absolute() else repo_root / value

    requests_path = rooted(args.requests)
    output_path = rooted(args.output)
    requests = load_requests(requests_path)
    gateway = LLMGateway(
        code_dir,
        enabled=not args.no_llm,
        cache_only=args.cache_only,
        require_real_client=not args.no_llm and not args.cache_only,
    )
    agent = CampaignAgent(repo_root / "dataset", code_dir, gateway)
    output_rows, sources = agent.run(requests)
    write_output(output_path, output_rows)
    validate_output(output_path, requests, source_ids_by_case=sources)
    print(f"Wrote and validated {len(output_rows)} rows: {output_path}")

    if args.benchmark:
        from campaign_agent.sample_benchmark import compare_sample

        report = compare_sample(output_path, repo_root / "dataset" / "sample_output.csv")
        report_path = code_dir / "evaluation" / "sample_benchmark.md"
        report_path.write_text(report, encoding="utf-8", newline="\n")
        print(f"Sample benchmark: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
