# sources.md

The tutor teaches only from these. Every claim it makes cites one, e.g. `[S3]`.
If a claim is not in here, the tutor says "not in my sources" instead of guessing.
Refreshed 17 Dec 2026. Every Anthropic article below was published between Oct and Dec 2026,
except the exam guide (v1.1, Nov 2026) and live docs and course pages.

## The 10 that matter, ranked

| # | Source | By | Date | What it teaches | Free? |
|---|---|---|---|---|---|
| S1 | [Claude Certified Architect – Foundations Exam Guide v1.1 (PDF)](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) | Anthropic | v1.1, Nov 2026 | 5 domains, 30 task statements, 6 scenarios, 12 sample questions. The syllabus spine | Yes (public PDF) |
| S2 | [How Anthropic's engineers turn ideas into AI agents](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents) | Abby Sticha, Anthropic | 7 Dec 2026 | The forward deployed engineers' 5 phases and 13 steps: should this be an agent at all, acceptance criteria, golden datasets, hillclimbing, shadow mode, sign-off, ownership | Yes |
| S3 | [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) | Lance Martin, Anthropic | 8 Dec 2026 | 9 harness habits that now add cost with no gain, with measurements; what to keep (hard limits, completion checks); `/claude-api harness-audit` and `prompt-audit` | Yes |
| S4 | [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/) | Lydia Hallie, Anthropic | 16 Dec 2026 | Short CLAUDE.md, hard rules as deny rules and hooks, a Stop hook that runs checks, acceptance tests Claude can't edit, a `verify` skill | Yes |
| S5 | [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) | Addy Osmani, Anthropic | 16 Nov 2026 | E2E, property and differential tests; stop after 3 failed rounds and bring in a human; checks the change can't edit | Yes |
| S6 | [Building effective agent automations](https://claude.dev/blog/building-effective-agent-automations/) | Lance Martin and CJ Avilla, Anthropic | 8 Oct 2026 | Scheduled agents: read-only access, run records, report failed reads as unreadable, spending caps at 3-5x a normal run | Yes |
| S7 | [Building always-on agents](https://claude.com/resources/articles/building-always-on-agents) | William Hu, Anthropic | 13 Nov 2026 | Event inbox, timers, memory, unattended permissions, outbox | Yes |
| S8 | [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) | Lance Martin, Anthropic | 6 Nov 2026 | Transcripts, memory notes, wikis, injected context (keep it small), "dreaming" | Yes |
| S9 | Anthropic Academy: [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101), [Tool use with the Messages API](https://academy.claude.com/courses/tool-use-with-the-messages-api), [Introduction to MCP](https://academy.claude.com/courses/introduction-to-model-context-protocol), [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals) | Anthropic Academy | catalogue checked 17 Dec 2026 | The agent loop, tool_use round trips, MCP servers in Python, a minimum viable eval | No price shown on the pages |
| S10 | [Claude Code hooks docs](https://code.claude.com/docs/en/hooks) + [MCP docs](https://modelcontextprotocol.io/docs/getting-started/intro) (spec 2026-07-28) | Anthropic, MCP project | live pages | Blocking a tool call in code; MCP concepts and server tutorial | Yes |

## Supporting sources

| # | Source | What for |
|---|---|---|
| S11 | [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | v2 uses `MCPServer` (was `FastMCP` in v1). Confirmed by installing mcp 2.3.0 on 17 Dec 2026 |
| S12 | [Claude Agent SDK for Python](https://github.com/anthropics/claude-agent-sdk-python) | `allowed_tools`, `disallowed_tools`, `permission_mode`, `can_use_tool`, hooks |
| S13 | [anthropics/skills, claude-api skill](https://github.com/anthropics/skills/tree/main/skills/claude-api) | Where the harness-audit and prompt-audit guides live [S3] |
| S14 | [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents), [MCP: Advanced topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics), [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action) | Extra Academy courses for weeks 2-3 |
| S15 | Week 0: [CS50P](https://cs50.harvard.edu/python/) (free; lectures 0-3 and 5), [Python tutorial](https://docs.python.org/3/tutorial/), [The Missing Semester 2026](https://missing.csail.mit.edu/), [Learn Git Branching](https://learngitbranching.js.org/) | Reading Python, the terminal, Git |
| S16 | More Academy courses: [Claude Code 101](https://academy.claude.com/courses/claude-code-101), [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills) | Week 0 set-up; week 3 skills |
| S17 | Claude API docs: [tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview.md), [define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools.md), [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md), [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md), [batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing.md), [develop tests](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md), [pricing](https://platform.claude.com/docs/en/about-claude/pricing) | The live reference. When a course and the docs disagree, the docs win |
| S18 | Claude Code docs: [quickstart](https://code.claude.com/docs/en/quickstart.md), [permission modes](https://code.claude.com/docs/en/permission-modes.md), [permissions](https://code.claude.com/docs/en/permissions.md), [hooks guide](https://code.claude.com/docs/en/hooks-guide.md), [memory](https://code.claude.com/docs/en/memory.md), [skills](https://code.claude.com/docs/en/skills.md), [subagents](https://code.claude.com/docs/en/sub-agents.md), [MCP](https://code.claude.com/docs/en/mcp.md), [GitHub Actions](https://code.claude.com/docs/en/github-actions.md), [headless](https://code.claude.com/docs/en/headless.md) | Every Claude Code feature the course uses |
| S19 | [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) | Debugging your MCP server (runs via npx, needs a recent Node.js) |

## Cut list (skip these, or read them only as history)

- **Anthropic engineering posts from 2024-2025** ("Building effective agents", Dec 2024; "Writing effective tools for agents" and "Effective context engineering", Sep 2025). Still on the site, but the Dec 2026 playbooks (S2-S5) supersede the practical advice. "Building effective agents" itself now says much of its tooling has changed.
- **Old harness habits:** "double-check your work" rituals, a reviewer on every tool call, forced hand-offs to subagents, IMPORTANT/MUST in capitals. S3 measured each one adding cost with no accuracy gain.
- **Claude Code advice that says "put your rules in CLAUDE.md".** Hard rules go in deny rules, hooks and CI [S4].
- **anthropics/courses on GitHub:** archived since Aug 2026. Use Anthropic Academy.
- **Paid "1,500 real exam questions" dumps:** not from Anthropic, often AI-written, and the exam content is confidential. Use the 12 sample questions in S1.
- **Agent frameworks in month one:** build the loop in plain Python first so you can see every moving part.

## Exam facts (Anthropic sources)

- Name: Claude Certified Architect – Foundations (code CCAR-F). 60 multiple-choice and multiple-response questions, 120 minutes (plan ~135 with check-in), pass mark 720 on a 100–1,000 scale, $125 USD per attempt, valid 12 months. [S1] [FAQ]
- **Who can sit it:** "people at Claude Partner Network organizations." Registration needs a partner company email. [FAQ]
- Delivery: Pearson, online proctored or at a test centre. English (FAQ). UK availability: not stated by Anthropic [SOURCE NEEDED].
- Retakes: wait 14 days after a first fail, 30 after a second, 90 after a third; up to 4 attempts in 12 months; full fee each time. [FAQ]
- The guide describes the ideal candidate as having 6+ months of hands-on experience with the Claude API, Agent SDK, Claude Code and MCP. [S1]
- FAQ: https://anthropic-partners.skilljar.com/page/faq-certifications
