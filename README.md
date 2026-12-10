# Software Factory · starter repo

The hands-on labs for the **Software Factory** course by [Senora.dev](https://senora.dev).

You fork this repo, connect an AI coding agent ([OpenHands](https://github.com/OpenHands/OpenHands), open source, MIT), and over four labs turn it into a factory that brings agent-made changes to review with the evidence your team needs.

**Taskboard** is a deliberately tiny Python app: projects, tasks, notifications you can pause, and a weekly CSV digest. Small enough to read in five minutes, and it already has a few problems that tests don't catch.

## What you need
- A GitHub account.
- **Your own** API key for an LLM provider supported by OpenHands (for example Anthropic or OpenAI). Secrets are not copied to forks, so every learner adds their own key, and the usage is billed to that key.
- **Cost:** each agent run stops at $2 by default (`MAX_BUDGET_USD`). The four labs use about 6 to 8 agent runs plus 2 reviews, so with the default cap your spend can't go over about $20, and is usually well below it. Lower the cap if you want.
- No local setup. Everything runs in GitHub Actions. Running OpenHands on your own machine is an optional bonus (see [labs/BONUS-local.md](labs/BONUS-local.md)).

## Set up (10 minutes)
1. **Fork** this repo to your account.
2. In your fork, open the **Actions** tab and click **I understand my workflows, go ahead and enable them**.
3. **Settings > Actions > General > Workflow permissions:** choose **Read and write permissions** and tick **Allow GitHub Actions to create and approve pull requests**. Save.
4. **Settings > General > Features:** tick **Issues** (forks start with issues off).
5. **Settings > Secrets and variables > Actions > New repository secret:** name `LLM_API_KEY`, value your key.
6. Optional, on the **Variables** tab: `LLM_MODEL` (default `anthropic/claude-sonnet-5-5`, any [LiteLLM model name](https://docs.litellm.ai/docs/providers)), `LLM_BASE_URL`, `MAX_BUDGET_USD`.
7. **Actions > Set up the factory > Run workflow.** It creates the labels and checks your key. A green run means you're ready.

## How the factory works
| You do | The factory does |
|---|---|
| Add the `agent-plan` label to an issue | The agent reads the repo and comments a plan. No code. |
| Comment `/approve` and add the `agent` label | The agent builds the change, following the approved plan, and opens a pull request. |
| Add the `agent` label without a plan | The agent goes straight to building. |
| Add `review-this` to a PR (from Lab 3) | An OpenHands reviewer comments, using your team's review rules. |

## The labs
| Lab | Course unit | Time | You leave with |
|---|---|---|---|
| [Lab 1 · Where does the time really go?](labs/LAB-1.md) | Unit 1 | ~25 min | A timing log of your first agent PR |
| [Lab 2 · Build a verification loop](labs/LAB-2.md) | Unit 2 | ~30 min | AGENTS.md and CI, so the agent brings evidence |
| [Lab 3 · One feature through the factory](labs/LAB-3.md) | Unit 3 | ~35 min | A plan gate, a review agent, and a working agreement |
| [Lab 4 · Green in CI, broken in production](labs/LAB-4.md) | Unit 4 | ~25 min | A closed gap and your responsibility map |

Write your answers in [labs/my-factory.md](labs/my-factory.md). It becomes the page you take back to your team.

## Repo map
```
taskboard/            the app (models, permissions, notifications, weekly digest)
tests/                the tests CI runs
docs/decisions/       decision records: the team's shared memory (D-7, D-12)
scripts/prod_check.py what real, non-admin users actually receive
.github/agent/        the agent runner (OpenHands software-agent-sdk)
.github/workflows/    agent, setup, production-like check
labs/                 lab guides and the kit you copy from
```

OpenHands components are MIT-licensed. Taskboard and the labs © Senora.dev.
