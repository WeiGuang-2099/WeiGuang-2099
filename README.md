<p><a href="https://weiguang-2099.github.io/en/"><img alt="缉熙 Dawning. A night sky over the year from December 2025 to December 2026, brightening toward dawn at the right edge, which is now. Each project is a star at the month its repository began: EcoCart; Smart Code Assistant, recall 0.10 to 0.36; pdf2md; GraphRAG IT Ops; AgentForge; RAG-it; CRUD demo; MovieWhisper; Production-RAG, refusals 31.8% to 4.7%; Multi-Agent Research; Auction Platform, 100 reserved, 0 oversold; LaunchRail; DFilterForge, 35 of 75 repaired; the blog begins in October; The Road We Came." src="./assets/sky.svg" width="100%"></a></p>

**WeiGuang**, software engineer, writing as 缉熙 (Dawning). The name comes from the Shijing, 日就月将，学有缉熙于光明: day by day, month by month, learning gathers into light. The sky above is that year so far. Each project sits at the month it began, and faint lines join three threads of work: retrieval, agents and evaluation, and backend systems. The four brightest, up close:

<p align="center">
<a href="https://github.com/WeiGuang-2099/Smart_Code_Assistant"><img src="./assets/card-smart-code.svg" width="410" alt="Smart Code Assistant, begun January 2026. LLM code generation and review, plus code analysis over an AST-built Neo4j code graph and ChromaDB search. 0.36 graph-neighbor recall on a 50-question golden set, up from 0.10. Still well under 1."></a>
<a href="https://github.com/WeiGuang-2099/Production-RAG"><img src="./assets/card-production-rag.svg" width="410" alt="Production-RAG, begun April 2026. Question answering over a team's own documents that cites its passages, or says the documents don't answer. 4.7% of answerable questions refused, down from 31.8% as first shipped. 27 of 27 unanswerable questions declined, in every run."></a>
</p>
<p align="center">
<a href="https://github.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System"><img src="./assets/card-auction.svg" width="410" alt="Auction Platform, begun May 2026. Java and Spring Cloud microservices for flash auctions and ticket rushes, with an atomic Redis Lua stock check. 0 tickets oversold: all 100 reserved, from 2,000 attempts by 200 users. 0 server errors."></a>
<a href="https://github.com/WeiGuang-2099/DFilterForge"><img src="./assets/card-dfilterforge.svg" width="410" alt="DFilterForge, begun August 2026. An LLM writes Wireshark display filters; pinned tshark catches the ones that run but select the wrong frames. 35 of 75 failed answers repaired in one turn when shown the frames that disprove them; 21 of 75 when told only incorrect, 4 of 75 when asked again."></a>
</p>

**Conditions**
- <sub>**Smart Code Assistant:** live Neo4j and ChromaDB, questions about the repo's own code. [Evaluation](https://github.com/WeiGuang-2099/Smart_Code_Assistant#evaluation) / [CI retrieval gate](https://github.com/WeiGuang-2099/Smart_Code_Assistant/actions/workflows/ci.yml)</sub>
- <sub>**Production-RAG:** offline eval, 70 questions, 3 passes, gpt-4o judge, 6 public ML papers. 4.7% is 2 / 43. The fix was mainly a prompt that answers in part: about 1 in 4 answers judged only partly correct, under 1% wrong. Not yet served real users. [Case study](https://github.com/WeiGuang-2099/Production-RAG/blob/main/docs/CASE_STUDY.md) / [Evaluation results](https://github.com/WeiGuang-2099/Production-RAG/blob/main/evaluation/results/README.md)</sub>
- <sub>**Auction platform:** k6 on one laptop, service under test in isolation. Redis Lua ran about 1.5x the throughput of `SELECT ... FOR UPDATE`, both with 0 oversold. [Load test report](https://github.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System/blob/main/loadtest/REPORT.md) / [Architecture decisions](https://github.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System/tree/main/docs/adr)</sub>
- <sub>**DFilterForge:** pooled over four hosted models (conclusive per model for one), frozen test split, synthetic captures only. Separately, QLoRA fine-tuning raised Qwen3-1.7B from 6% to 40% exactly-right filters on 40 test requests (mean of 3 seeds; training reused the test's predicates in new combinations). [Live site](https://weiguang-2099.github.io/DFilterForge/) / [Locked test result](https://github.com/WeiGuang-2099/DFilterForge/blob/main/docs/results/locked-test-v1.md)</sub>

## The rest of the sky

**Retrieval**
- [GraphRAG IT Ops Assistant](https://github.com/WeiGuang-2099/graphRAG) <sub>Feb 2026</sub>: a demo. An LLM picks out the services named in a question, fixed Cypher queries walk their dependencies in a small Neo4j graph, and the LLM suggests a likely root cause.
- [RAG-it](https://github.com/WeiGuang-2099/RAG-it) <sub>Apr 2026</sub>: turns a codebase into an explorable dependency graph and answers questions with graph-expanded retrieval.

**Agents and evaluation**
- [AgentForge](https://github.com/WeiGuang-2099/AgentForge) <sub>Mar 2026</sub>: self-hosted multi-agent framework with YAML agent and team presets, tools, memory and auth.
- [Multi-Agent Research Assistant](https://github.com/WeiGuang-2099/Multi-Agent-system) <sub>Apr 2026</sub>: a LangGraph supervisor routes research tasks to search, sandboxed-code and writer agents, in-process or over A2A.

**Backend systems**
- [LaunchRail](https://github.com/WeiGuang-2099/LaunchRail) <sub>Jul 2026</sub>: internal developer platform, first milestone: a service catalog behind an OpenAPI 3.1 contract.

**Other projects**
- [The Road We Came 来时路](https://weiguang2099.itch.io/the-road-we-came) <sub>Nov 2026</sub>: a five-minute browser game. Write down why you set out, let the people on the road retell it, and at the summit write it back from memory.
- [EcoCart](https://github.com/WeiGuang-2099/ecoCart) <sub>Dec 2025</sub>: barcode-scanning PWA that estimates a grocery product's carbon footprint and flags greenwashing risk (Australia).
- [pdf2md](https://github.com/WeiGuang-2099/pdf2md) <sub>Feb 2026</sub>: converts a PDF to Markdown with the Marker library and shows both side by side.
- [MovieWhisper](https://github.com/WeiGuang-2099/MovieWhisper) <sub>Apr 2026</sub>: movie recommender on MovieLens 100K that blends collaborative and content filtering and explains every pick.
- [CRUD-Demo-Project](https://github.com/WeiGuang-2099/CRUD-Demo-Project) <sub>Apr 2026</sub>: teaching app that visualizes CRUD, REST request flow, CORS preflight, transactions and WebSocket.

## Writing and next

[缉熙 Dawning](https://weiguang-2099.github.io) is my engineering notebook, in Chinese with an [English edition](https://weiguang-2099.github.io/en/): reading notes, agent engineering, and retrospectives on the projects above. Next: self-served baselines, then verifier-labelled preference training (DPO), for DFilterForge; the identity milestone (OIDC sign-in, team-scoped authorization) for LaunchRail.

<p align="center"><sub>日就月将，学有缉熙于光明。</sub></p>
