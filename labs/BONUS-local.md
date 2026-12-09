# Bonus · Run OpenHands on your own machine

Everything in the labs runs in GitHub Actions. If you want to watch the agent work in a UI, run OpenHands locally against your fork.

Follow the current instructions in the [OpenHands README](https://github.com/OpenHands/OpenHands#readme). They change often, so the README is the source of truth. At the time of writing it offers an npm package, a Docker image, and running from source. You need Docker or Node.js and `uv`, and your own LLM key.

Then:
1. Clone your fork and open it as the workspace.
2. Give the agent the Lab 2 issue text and watch it read `AGENTS.md` and `docs/decisions/`.
3. Compare: what do you see locally that the Actions log didn't show you?
