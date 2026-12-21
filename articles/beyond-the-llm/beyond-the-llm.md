---
title: "Beyond the LLM: What Actually Separates Agents, Harnesses, and Bots"
date: 2026-12-21
tags: [ai, agents, harness, llm, prompt-caching, opencode, claude-code, antigravity, t3-code, grok-bot, openmausbot]
source: https://www.linkedin.com/pulse/beyond-llm-what-actually-separates-agents-harnesses-bots-aidasani-onfwf
---

# Beyond the LLM: What Actually Separates Agents, Harnesses, and Bots

In my last article, [Agentix in the Real World](/articles/agentix-in-the-real-world), I stopped at a simple realization: once you strip away the hype, almost every agent framework runs on the same tool-calling loop, and the real problem quickly becomes trust. What do you let an agent change on its own, and what still needs a human to sign off?

Recently, I was talking through the next layer of this with my friend [Hetav Shah](https://in.linkedin.com/in/hetav2106). We started with a question we assumed would have an easy answer online: if you look past which LLM is running underneath, what measurable parameters actually separate tools like Claude App, Claude Code, Claude Duet, OpenCode, Antigravity (agy), T3 Code, Grok Bot, and OpenMausBot?

We went looking for clean comparisons on token usage, latency, and trade-offs, and came up mostly empty. Almost every public benchmark compares models. Very few compare the scaffolding wrapped around them. Once we dug into the mechanics and actual benchmark data, it became clear why two tools running the exact same model can produce completely different bills and behavior.

## Four Layers People Keep Mixing Up

Part of the confusion comes from treating every AI coding or assistant tool as the same category, when they actually sit on four different layers.

At the simplest layer are chat surfaces like the Claude desktop or web app. They operate as reactive request-response loops where nothing enters the context window unless you paste it, upload it, or store it in a project. You trigger every turn, and you act as the manual router between files.

One layer down are agent harnesses like Claude Code, OpenCode, and Google Antigravity (agy). A harness is the execution shell around the model: system prompts, tool registries, terminal and file access, permission gates, and context compaction. It turns a stateless text predictor into something that can read a repo, run tests, inspect errors, and iterate.

Above or beside those sit always-on proactive bots like Claude Duet, Grok Bot, and OpenMausBot. Instead of waiting for you to open a terminal and type a prompt, they live in persistent environments with memory, scheduled routines, and external event triggers.

Finally, control planes like T3 Code sit one layer above individual harnesses. T3 Code is not a model or a harness itself; it is an air-traffic controller that launches, monitors, and coordinates the CLI harnesses already installed on your machine. Comparing T3 Code directly against Claude Code, or Claude Duet against OpenCode, misses the fact that they solve problems at completely different layers of the stack.

## The Numbers Behind the "Harness Tax"

When Hetav and I wanted proof of how much the harness alone changes token consumption, the clearest data came from the HarnessTax study by researchers at UC Berkeley Sky Computing Lab and Arena, alongside independent CLI token audits. The UC Berkeley study evaluated 8 models across 3 production harnesses (Claude Code, Codex CLI, and Pi, a minimalist open-source harness with only 4 core tools: read, write, edit, and bash) on 4 coding benchmarks including SWE-bench Lite and Terminal-Bench.

The headline result was striking. Swapping harnesses while holding the model fixed produced no statistically significant difference in task success rates, moving pass rates by only a couple of percentage points. Yet execution costs swung wildly. Across equivalent runs, the median cost overhead was 1.33x, and extreme pairings stretched up to 5.1x more expensive for the exact same model. On Terminal-Bench 4.0 with the same underlying Claude model, for example, Claude Code averaged $26.26 per run at roughly 28.6% success, while the minimalist Pi harness averaged $12.24 per run at roughly 33.3% success. More than double the cost, with zero accuracy gain. In another slice on Terminal-Bench 2.0, enabling subagents inside Codex pushed costs up by 3.0x without improving final pass rates.

The math behind why this happens comes down to stateless replay. An LLM API has no memory of the previous turn, so on every step of an agent loop, the harness has to resend the system prompt, the tool schemas, and the accumulated history. Audits of Turn-0 startup payloads (the tokens sent before you even type a task) show huge spreads: minimalist harnesses like Pi start around 1,900 to 2,600 tokens, OpenCode starts around 7,000 tokens with roughly 10 built-in tools, and Claude Code routinely starts between 21,000 and 33,000 tokens with over 25 built-in tools and CLAUDE.md instructions, climbing toward 65,000 tokens once custom rules and MCP servers are attached. In comparative multi-config runs, Antigravity (agy) hit roughly 97,000 tokens on routine tasks depending on active rules and tool definitions. Across CLI harnesses like Codex, OpenCode, and Antigravity, more than 80% of all input tokens read on sequential turns come from repeating system prompts and tool schemas rather than new user input.

Follow that arithmetic over a 20-turn coding session. Replaying a 7,000-token static prefix 20 times totals 140,000 input tokens of baseline scaffolding; replaying a 33,000-token prefix 20 times totals 660,000 input tokens, a 4.7x gap before counting a single file read or error trace.

## Why Prompt Caching (and Breaking It) Changes Everything

The reason heavy harnesses don't bankrupt users on every session is provider-side prompt caching. On platforms like Anthropic's, cache reads are billed at a 90% discount (0.1x the regular input rate), while writing a fresh cache prefix costs 1.25x. Using that pricing math on a 33,000-token static prefix over 20 turns, a session with a clean cache pays (1.25 × 33,000) + (19 × 0.1 × 33,000), which comes out to roughly 104,000 token-equivalents instead of 660,000.

The catch is that prompt caching is strictly prefix-based and time-limited. If a harness injects changing text into the system prompt (like a live timestamp, shifting memory recall, or reordered tool definitions), or if a developer pauses for 6 minutes to review a diff and exceeds an ephemeral 5-minute cache TTL, the prefix breaks. Every break forces another 1.25x cache write instead of a 0.1x read. A session that breaks cache even four or five times across pauses and tool changes quickly lands back in that 2x to 5x real-world cost multiplier.

This explains a lot of subtle engineering choices you don't see on a marketing page. It is why Claude Code uses tiered 1-hour cache TTLs on primary context blocks, why OpenCode added configurable keep-alive pings to warm caches before expiry, and why OpenMausBot explicitly places dynamic per-turn memory recall inside the user message stream rather than mutating the system prompt.

## The Hidden Parameter in Proactive Bots: Idle Drain

For always-on bots, there is a second cost curve that coding benchmarks never capture: what the system spends when nothing happened.

Suppose a proactive background bot wakes up every 2 hours (12 times a day, or 360 times a month) with a 30,000-token context made up of system rules, connector schemas, and recent feed state just to check your inbox or Slack. If 10 out of those 12 daily checks find nothing worth acting on, you are burning 300 × 30,000 = 9,000,000 input tokens a month purely on empty polling, before counting output reasoning tokens. If the harness instead runs a deterministic script check first (cost: 0 tokens) and only wakes the LLM on the 2 checks where something actually changed, monthly polling volume drops to 60 × 30,000 = 1,800,000 tokens, an instant 5x reduction with identical responsiveness.

## What Makes Each System Unique Apart From the LLM

Looking across the specific tools Hetav and I compared, the differences have very little to do with model weights and almost everything to do with these architectural choices.

### Anthropic's Lineup: Claude App, Claude Code, Claude Duet

Within Anthropic's own lineup, the split is stark. The Claude desktop app keeps baseline overhead tiny because context only enters when you bring it, making it predictable for bounded thinking but tedious for multi-file engineering where you become the copy-paste bridge. Claude Code absorbs a heavy 21k to 33k+ Turn-0 payload in exchange for deep out-of-the-box tooling, tight Anthropic cache alignment, CLAUDE.md rules, /compact, and native OpenTelemetry cost exports, though it locks you into Anthropic's stack and still balloons if terminal outputs go unchecked. Claude Duet moves execution onto a cloud VM with its own browser and app connectors so it can message you first, trading manual effort for convenience while exposing you to background polling drain on heavyweight models.

### OpenCode

OpenCode takes an open-source, model-agnostic client-server design, decoupling its terminal UI from the core runtime. Its strengths are practical developer primitives: native LSP diagnostics that feed real compiler errors back into the loop, MCP support, Git-backed local snapshots for zero-token undo/redo, scoped subagents, and autoCompact near context limits (around 95%) alongside a lean ~7,000-token Turn-0 footprint. Its main trade-off is that supporting many providers cleanly means you rely on your own API keys or gateway settings and manage per-provider caching differences yourself.

### Google Antigravity (agy)

Google Antigravity (agy) spans a CLI, an IDE, a parallel desktop app, and an SDK built around multi-agent workflows, on-demand skills, and explicit sandbox and execution policies (always-proceed, request-review, directory and command allowlists). That structure shines when a task genuinely benefits from parallel subagents and strict permission boundaries, though its rich default rules and orchestration layers generate high input-token velocity if you don't scope directories and compact deliberately.

### T3 Code

T3 Code sits above all of them as an open-source, Bring-Your-Own-Subscription control plane. Instead of replacing Claude Code, OpenCode, Antigravity, or Codex, it wraps them with zero token markup, giving every thread its own isolated Git worktree, inline diffs, cross-harness handoffs, and web or mobile approval controls. Its limitation is simply that it inherits the token habits, rate limits, and quirks of whichever CLI is running underneath.

### Grok Bot and OpenMausBot

Grok Bot and OpenMausBot solve the persistent multi-agent problem from opposite ends. Grok Bot puts multiple named bots inside one persistent cloud Linux VM sharing the same filesystem and browser session, so you authenticate once and specialist bots collaborate in the cloud even when your laptop is asleep, at the cost of being tied to its hosted environment and xAI stack. OpenMausBot takes a local-first (or self-hosted VPS) approach shaped like a team messaging app, acting as a driver layer over existing CLIs and custom ACP engines with zero proxy markup. Its design directly targets the harness parameters above: isolated per-bot workspaces and markdown memory (MEMORY.md plus on-demand recall kept out of the static system prompt), toggleable tool groups per bot to shrink Turn-0 payloads, and scriptable routine pre-checks so idle schedules cost zero tokens. The trade-off is operational: you own the host setup, engine logins, and subscription limits yourself.

## Where This Leaves Me

In Agentix in the Real World, I wrote that an agent without tools is just a chatbot. After looking closely at the numbers behind these systems, I would add a second takeaway: once models cross the "good enough" bar, the harness is the product.

The LLM sets the intelligence ceiling, but the harness decides your Turn-0 tax, whether your prompt cache holds or breaks, how fast context rots across turns, how safely work is isolated in sandboxes or Git worktrees, and whether background checks cost zero tokens or millions. Those are the parameters worth measuring next, long before arguing over which model won this week's leaderboard.
