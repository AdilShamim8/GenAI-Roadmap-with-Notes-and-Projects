# GenAI Engineering Roadmap

<p align="center">
  <strong>The production-grade, evals-first, career-aware roadmap for GenAI engineers in 2026.</strong>
  <br/>
  <em>From "I can call the OpenAI API" to "I shipped a multi-agent system that runs in production with SLOs and an evals harness."</em>
</p>

<p align="center">
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License"/></a>
  <a href="./LAST_VERIFIED.md"><img src="https://img.shields.io/badge/claims%20last%20verified-2026--12-07-brightgreen.svg" alt="Last verified"/></a>
  <a href="./CHANGELOG.md"><img src="https://img.shields.io/badge/changelog-v1.1-orange.svg" alt="Changelog"/></a>
  <a href="https://github.com/AdilShamim8/GenAI-Roadmap-with-Notes-and-Projects/actions"><img src="https://img.shields.io/badge/CI-link--check%20%2B%20markdownlint-green.svg" alt="CI"/></a>
</p>

---

## What this is

A **rigorously-sourced, file-per-topic, evals-first** roadmap for becoming a production GenAI engineer. Every factual claim is cited and dated in [`LAST_VERIFIED.md`](./LAST_VERIFIED.md). Every topic follows a [consistent template](./CONTRIBUTING.md#topic-file-template). Every project ships with code, tests, and an evals harness.

This is **not** a link dump. This is **not** a single 600-line README. This is **not** LangChain-only. This is the roadmap a principal AI engineer would recommend without caveats.

## What this is not

- Not a tutorial. Topics assume you can read Python and understand HTTP.
- Not exhaustive. We picked one lane — **production GenAI engineering** — and go deep.
- Not a model leaderboard. We cover architectures and patterns that survive model releases.

## The 12-rung skill ladder

| Rung | Topic | Folder | Est. time |
|------|-------|--------|-----------|
| 0 | Foundations | [`00-foundations/`](./00-foundations) | 1 week |
| 1 | Applied LLM Calling | [`01-llm-calling/`](./01-llm-calling) | 1 week |
| 2 | Context Engineering | [`02-context-engineering/`](./02-context-engineering) | 2 weeks |
| 3 | Modern RAG | [`03-rag/`](./03-rag) | 3 weeks |
| 4 | Tools & MCP | [`04-tools-and-mcp/`](./04-tools-and-mcp) | 2 weeks |
| 5 | Single-Agent Engineering | [`05-agents/`](./05-agents) | 2 weeks |
| 6 | Multi-Agent Orchestration | [`06-multi-agent/`](./06-multi-agent) | 3 weeks |
| 7 | Evals & Test-Driven LLM Dev | [`07-evals/`](./07-evals) | 2 weeks |
| 8 | Production & Economics | [`08-production/`](./08-production) | 2 weeks |
| 9 | Fine-tuning & Self-Hosting | [`09-fine-tuning-and-self-hosting/`](./09-fine-tuning-and-self-hosting) | 2 weeks |
| 10 | Safety, Alignment & Red-Teaming | [`10-safety/`](./10-safety) | 1 week |
| 11 | Real-Time & Voice | [`11-realtime-voice/`](./11-realtime-voice) | 1 week |

Folders are numbered by rung — `00-foundations/` through `11-realtime-voice/` — so the order is always visible at a glance: work them in numerical order. Supporting material (learning paths, decision guides, projects, curated resources, career guide) lives outside the ladder in `docs/`, `projects/`, `awesome/`, and `field-guide/`.

## Pick your starting point

| Your background | Recommended path |
|-----------------|------------------|
| Backend engineer | [`docs/learning-paths/from-backend-engineer.md`](./docs/learning-paths/from-backend-engineer.md) |
| Frontend engineer | [`docs/learning-paths/from-frontend-engineer.md`](./docs/learning-paths/from-frontend-engineer.md) |
| Data engineer | [`docs/learning-paths/from-data-engineer.md`](./docs/learning-paths/from-data-engineer.md) |
| Data scientist | [`docs/learning-paths/from-data-scientist.md`](./docs/learning-paths/from-data-scientist.md) |
| ML engineer | [`docs/learning-paths/from-ml-engineer.md`](./docs/learning-paths/from-ml-engineer.md) |
| Starting from zero | [`docs/learning-paths/from-zero.md`](./docs/learning-paths/from-zero.md) |

## The GenAI Field Guide

Career and industry context — separate from the technical curriculum.

- [`field-guide/01-the-ai-engineer-role.md`](./field-guide/01-the-ai-engineer-role.md)
- [`field-guide/02-skills-that-get-you-hired.md`](./field-guide/02-skills-that-get-you-hired.md)
- [`field-guide/03-interview-loop-anatomy.md`](./field-guide/03-interview-loop-anatomy.md)
- [`field-guide/04-portfolio-strategy.md`](./field-guide/04-portfolio-strategy.md)
- [`field-guide/05-salary-bands.md`](./field-guide/05-salary-bands.md)
- [`field-guide/06-job-market-trends.md`](./field-guide/06-job-market-trends.md)

Interview practice — topic-by-topic question banks with senior-level model answers, plus four full system-design walkthroughs: [`docs/interview-prep/`](./docs/interview-prep/README.md).

## Portfolio projects

15 portfolio-grade builds, each with `README.md`, `src/`, `tests/`, `07-evals/`, `DEPLOYMENT.md`. See [`projects/`](./projects).

## Decision guides

When you hit a fork in the road, start here:

- [`docs/decision-guides/choosing-an-agent-sdk.md`](./docs/decision-guides/choosing-an-agent-sdk.md)
- [`docs/decision-guides/choosing-a-vector-db.md`](./docs/decision-guides/choosing-a-vector-db.md)
- [`docs/decision-guides/rag-vs-long-context.md`](./docs/decision-guides/rag-vs-long-context.md)
- [`docs/decision-guides/fine-tune-or-not.md`](./docs/decision-guides/fine-tune-or-not.md)
- [`docs/decision-guides/self-host-vs-api.md`](./docs/decision-guides/self-host-vs-api.md)
- [`docs/decision-guides/open-weight-model-selection.md`](./docs/decision-guides/open-weight-model-selection.md)

## Curated external resources

[`awesome/`](./awesome) — papers, books, courses, blogs, tools, communities. One-line reviews, not bare links.

## How to use this repo

1. **Read [`LAST_VERIFIED.md`](./LAST_VERIFIED.md)** to see when every factual claim was last checked.
2. **Pick a learning path** based on your background.
3. **Work the rungs in order.** Each rung links to the next.
4. **Build at least 3 projects** as you go. Code beats reading.
5. **Run the evals** that ship with each project. Internalize the evals-first mindset.

## Contributing

See [`CONTRIBUTING.md`](./CONTRIBUTING.md). The short version: every factual claim must be sourced and dated, every file must follow the topic template, every project must ship with tests.

## License

MIT — see [`LICENSE`](./LICENSE).

## Acknowledgements

- [`alexeygrigorev/ai-engineering-field-guide`](https://github.com/alexeygrigorev/ai-engineering-field-guide) for the field-guide playbook and the "data, not filler" philosophy.
- Every practitioner who has published a postmortem, evals harness, or agent architecture in public.

## Star history

If this roadmap helps you, star it. Stars keep the project maintained.

<div align="center">

### ✦ Connect With Me

<p>
  <a href="https://www.adilshamim.me">
    <img src="https://img.shields.io/badge/Portfolio-111111?style=for-the-badge&logo=About.me&logoColor=white" alt="Portfolio" />
  </a>
  <a href="https://linkedin.com/in/adilshamim8">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="https://adilshamim8.medium.com">
    <img src="https://img.shields.io/badge/Medium-000000?style=for-the-badge&logo=medium&logoColor=white" alt="Medium" />
  </a>
  <a href="https://adilshamim.substack.com">
    <img src="https://img.shields.io/badge/Substack-FF6719?style=for-the-badge&logo=substack&logoColor=white" alt="Substack" />
  </a>
</p>

<p>
  <a href="https://github.com/AdilShamim8">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  </a>
  <a href="https://www.kaggle.com/adilshamim8">
    <img src="https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle" />
  </a>
  <a href="https://leetcode.com/u/AdilShamim8">
    <img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=111111" alt="LeetCode" />
  </a>
  <a href="https://twitter.com/adil_shamim8">
    <img src="https://img.shields.io/badge/X-111111?style=for-the-badge&logo=x&logoColor=white" alt="X" />
  </a>
</p>

<sub>Building • Learning • Researching • Sharing</sub>

<br/>
⭐ <strong>If this repository helped you, consider giving it a star!</strong> ⭐
</div>


## Developer tools

[<img src="https://appjet.ai/assets/brand/appjet-logo-512.png" alt="AppJet" width="48">](https://appjet.ai)
