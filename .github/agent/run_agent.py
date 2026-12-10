#!/usr/bin/env python3
"""Run an OpenHands agent on one GitHub issue.

MODE=plan   the agent reads the repo and writes a plan to .agent/plan.md (no code changes)
MODE=build  the agent changes the code and writes a short summary to .agent/summary.md

Environment: LLM_API_KEY, LLM_MODEL, optional LLM_BASE_URL, ISSUE_NUMBER, ISSUE_TITLE,
ISSUE_BODY, optional APPROVED_PLAN, optional MAX_BUDGET_USD (default 2).
Built on the OpenHands software-agent-sdk (MIT): https://github.com/OpenHands/software-agent-sdk
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from openhands.sdk import LLM, AgentContext, Conversation, get_logger
from openhands.tools.preset.default import get_default_agent

log = get_logger(__name__)

PLAN_PROMPT = """You are working in this repository on GitHub issue #{number}: {title}

Issue description:
{body}

Do NOT change any code yet. Read the repository first, including docs/decisions/.
Then write a short plan to the file .agent/plan.md with these sections:
1. What I understood (one paragraph, in plain words)
2. Questions for a person (only questions whose answer would change the code; write "None" if there are none)
3. Files I expect to change
4. How I will show it works (which tests, which users, which cases)
Keep it under 300 words. Do not create or edit any other file.
"""

BUILD_PROMPT = """You are working in this repository on GitHub issue #{number}: {title}

Issue description:
{body}
{plan}
Make the change. When you are done, write a short summary for the reviewer to the file
.agent/summary.md: what you changed, which files, and what evidence shows it works.
Do not commit, push or open a pull request yourself; the workflow does that.
Do not create or change anything under .github/: the workflow cannot push those files.
"""


def main() -> int:
    mode = os.environ.get("MODE", "build")
    api_key = os.environ.get("LLM_API_KEY")
    if not api_key:
        log.error("LLM_API_KEY is not set. Add it under Settings > Secrets and variables > Actions.")
        return 1

    fields = {
        "number": os.environ.get("ISSUE_NUMBER", "?"),
        "title": os.environ.get("ISSUE_TITLE", ""),
        "body": os.environ.get("ISSUE_BODY", "") or "(no description)",
    }
    approved = os.environ.get("APPROVED_PLAN", "").strip()
    fields["plan"] = f"\nA person approved this plan. Follow it:\n{approved}\n" if approved else ""
    prompt = (PLAN_PROMPT if mode == "plan" else BUILD_PROMPT).format(**fields)

    llm_cfg = {"model": os.environ.get("LLM_MODEL", "anthropic/claude-sonnet-5-5"), "api_key": api_key,
               "usage_id": "factory-agent", "drop_params": True}
    if os.environ.get("LLM_BASE_URL"):
        llm_cfg["base_url"] = os.environ["LLM_BASE_URL"]
    llm = LLM(**llm_cfg)

    cwd = os.getcwd()
    Path(cwd, ".agent").mkdir(exist_ok=True)
    agent = get_default_agent(llm=llm, cli_mode=True)
    # Load the repository's own guidance: AGENTS.md and .agents/skills/ (added in Lab 2).
    agent = agent.model_copy(update={"agent_context": AgentContext(load_project_skills=True)})

    budget = float(os.environ.get("MAX_BUDGET_USD", "2"))
    conversation = Conversation(agent=agent, workspace=cwd, max_budget_per_run=budget)
    conversation.send_message(prompt)
    guidance = [f for f in ("AGENTS.md", ".agents/skills") if Path(cwd, f).exists()]
    print(f"Project guidance loaded: {', '.join(guidance) or 'none (no AGENTS.md yet)'}")
    try:
        conversation.run()
    finally:
        # Report what the run really cost, for the PR body or plan comment.
        cost = conversation.conversation_stats.get_combined_metrics().accumulated_cost
        print(f"Agent cost: ${cost:.2f} (cap ${budget:.2f})")
        if os.environ.get("GITHUB_ENV"):
            with open(os.environ["GITHUB_ENV"], "a") as f:
                f.write(f"AGENT_COST={cost:.2f}\n")
    log.info("Agent finished (mode=%s)", mode)
    return 0


if __name__ == "__main__":
    sys.exit(main())
