# Behavioral Insights MCP

A small independent AI product prototype exploring how an agent can turn behavioral data into a product experiment. Built with Python and the official Model Context Protocol SDK. This AI-assisted portfolio exercise is not a Synerise integration or a production system.

## Product question

How can a product manager identify friction in a customer journey without manually comparing dashboards, and draft an evidence-based experiment while keeping the decision with a human?

## Architecture

MCP host / agent → MCP client (stdio) → FastMCP server → synthetic funnel data.

Deterministic Python calculations produce the evidence, and an external agent can interpret it. No API key, LLM provider, customer identifiers or network service is required for the local demo.

| Tool | Purpose |
| --- | --- |
| get_funnel(segment) | Unique visitor counts and stage-to-stage conversion/drop-off rates. |
| compare_segments | Compare volume and purchase conversion across segments. |
| propose_experiment(segment) | Draft an A/B test for the largest relative drop-off, including metrics and guardrails. |

## Run locally

Python 3.11+ (tested with Python 3.12).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest -v test_mcp.py
```

Configure a compatible MCP host using stdio:

```json
{
  "mcpServers": {
    "behavioral-insights": {
      "command": "/absolute/path/.venv/bin/python",
      "args": ["/absolute/path/server.py"]
    }
  }
}
```

Example agent prompt: "Compare customer segments, inspect the new visitor funnel, and draft an experiment. Cite observed counts and rates; distinguish the synthetic baseline from a hypothesis. Do not execute anything."

## Example output

| Segment | Visitors | Purchases / visitors |
| --- | ---: | ---: |
| New | 1,200 | 7.0% |
| Returning | 800 | 22.5% |
| Loyal | 400 | 40.0% |

For new visitors, 720 viewed a product and 240 added to cart: 33.33% stage conversion, or 66.67% drop-off. The prototype suggests testing clearer value and delivery information on product pages. Primary metric: add-to-cart conversion. Secondary: purchases. Guardrails: refunds, complaints and performance.

No uplift or causal relationship has been established. All counts are synthetic, distinct visitors in a nested ordered funnel. Segment comparisons are descriptive.

## Human-in-the-loop by design

All tools are read-only; the experiment is returned as DRAFT_ONLY. There is deliberately no campaign execution or write tool. A human must review the experiment, eligibility/consent, sample size, feasibility and metrics before any independent implementation. The review flag is informational; the absence of an execution path is the actual safety boundary.

## Validation and product decisions

- Acceptance criteria: tools discoverable via MCP, metrics reproducible, invalid segments rejected, recommendations anchored in evidence, drafts never trigger side effects.
- Integration test: starts the actual server subprocess, initializes MCP, lists tools, calls each tool, checks three conversions and the experiment output, rejects an invalid segment.
- Trade-off: aggregate synthetic data keeps scope small and privacy-preserving; real segmentation, event deduplication, identity resolution, time windows, authentication and statistical inference remain out of scope.
- Next: validate event semantics with analysts, test real anonymized event aggregates, measure time-to-insight and task accuracy against manual analysis, then decide whether to add human-approved write actions.

This is a deterministic tool server and protocol demo, not an autonomous LLM agent. An MCP host is needed to exercise model-selected tool calling.

SDK: [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk).
