<h2 align="center">WeiGuang</h2>

<p align="center">
  Software Engineer<br>
  AI systems (RAG, LLM evaluation, multi-agent) &middot; distributed backends &middot; full-stack products
</p>

<p align="center">
  <a href="https://weiguang-2099.github.io"><img src="https://img.shields.io/badge/Blog-weiguang--2099.github.io-1F2328?logo=astro&amp;logoColor=white" alt="Blog: weiguang-2099.github.io"></a>
  <a href="https://weiguang-2099.github.io/en/"><img src="https://img.shields.io/badge/Blog-English_edition-1F2328?logo=astro&amp;logoColor=white" alt="Blog, English edition"></a>
</p>

## Featured

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/WeiGuang-2099/DFilterForge"><img src="https://raw.githubusercontent.com/WeiGuang-2099/DFilterForge/main/docs/media/reel.gif" alt="DFilterForge disproof reel: tshark sweeps a probe capture and stops at the frame that disproves the model's filter" width="100%"></a>
<p><b><a href="https://github.com/WeiGuang-2099/DFilterForge">DFilterForge</a></b><br>
An LLM writes a Wireshark display filter; pinned tshark runs it on labelled synthetic captures and catches filters that run but select the wrong frames.</p>
<p>Shown the frames that disprove its filter (or the error it raised), models repaired <b>35 / 75</b> failed answers in one turn, vs <b>21 / 75</b> when told only "incorrect" and <b>4 / 75</b> when simply asked again.<br>
<sub>Pooled over four hosted models (conclusive per model for one), frozen test split, synthetic captures only. Separately, QLoRA fine-tuning raised Qwen3-1.7B from 6% to 40% exactly-right filters on 40 test requests (mean of 3 seeds; training reused the test's predicates in new combinations).</sub></p>
<p>
<img src="https://img.shields.io/badge/Python-3776AB?logo=python&amp;logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/Wireshark-1679A7?logo=wireshark&amp;logoColor=white" alt="Wireshark">
<img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&amp;logoColor=white" alt="Docker">
<img src="https://img.shields.io/badge/QLoRA-FFD21E?logo=huggingface&amp;logoColor=black" alt="QLoRA">
<img src="https://img.shields.io/badge/Next.js-000000?logo=nextdotjs&amp;logoColor=white" alt="Next.js">
</p>
<p><a href="https://weiguang-2099.github.io/DFilterForge/">Live site</a> &middot; <a href="https://github.com/WeiGuang-2099/DFilterForge/blob/main/docs/results/locked-test-v1.md">Locked test result</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/WeiGuang-2099/Production-RAG"><img src="https://raw.githubusercontent.com/WeiGuang-2099/Production-RAG/main/docs/screenshots/demo.gif" alt="Production-RAG demo: a cited answer, a rewritten follow-up, a refused question and the Agent mode trace" width="100%"></a>
<p><b><a href="https://github.com/WeiGuang-2099/Production-RAG">Production-RAG</a></b><br>
Question answering over a team's own documents that cites the passages it used, or says the documents don't answer.</p>
<p>Answerable questions refused: <b>31.8%</b> as first shipped, <b>4.7%</b> (2 / 43) now, while <b>27 / 27</b> unanswerable questions were declined in every run.<br>
<sub>Offline eval: 70 questions, 3 passes, gpt-4o judge, 6 public ML papers. The fix was mainly a prompt that answers in part: about 1 in 4 answers judged only partly correct, under 1% wrong. Not yet served real users.</sub></p>
<p>
<img src="https://img.shields.io/badge/Python-3776AB?logo=python&amp;logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&amp;logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/LangGraph-1C3C3C?logo=langchain&amp;logoColor=white" alt="LangGraph">
<img src="https://img.shields.io/badge/Qdrant-DC244C?logo=qdrant&amp;logoColor=white" alt="Qdrant">
<img src="https://img.shields.io/badge/Cohere_Rerank-39594D" alt="Cohere Rerank">
</p>
<p><a href="https://github.com/WeiGuang-2099/Production-RAG/blob/main/docs/CASE_STUDY.md">Case study</a> &middot; <a href="https://github.com/WeiGuang-2099/Production-RAG/blob/main/evaluation/results/README.md">Evaluation results</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System"><img src="https://raw.githubusercontent.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System/main/docs/screenshots/home.png" alt="High-Concurrency Auction Platform home page" width="100%"></a>
<p><b><a href="https://github.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System">High-Concurrency Auction Platform</a></b><br>
Java / Spring Cloud microservices for flash auctions and ticket rushes, with an atomic Redis Lua stock check against overselling under contention.</p>
<p><b>2,000</b> reserve attempts from 200 concurrent users on <b>100</b> tickets: exactly <b>100 reserved, 0 oversold</b>, 0 server errors.<br>
<sub>k6 on one laptop, service under test in isolation. Redis Lua ran ~1.5x the throughput of <code>SELECT ... FOR UPDATE</code>, both with 0 oversold.</sub></p>
<p>
<img src="https://img.shields.io/badge/Java_17-ED8B00?logo=openjdk&amp;logoColor=white" alt="Java 17">
<img src="https://img.shields.io/badge/Spring_Boot-6DB33F?logo=springboot&amp;logoColor=white" alt="Spring Boot">
<img src="https://img.shields.io/badge/Kafka-231F20?logo=apachekafka&amp;logoColor=white" alt="Kafka">
<img src="https://img.shields.io/badge/Redis-DC382D?logo=redis&amp;logoColor=white" alt="Redis">
<img src="https://img.shields.io/badge/k6-7D64FF?logo=k6&amp;logoColor=white" alt="k6">
</p>
<p><a href="https://github.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System/blob/main/loadtest/REPORT.md">Load test report</a> &middot; <a href="https://github.com/WeiGuang-2099/High-concurrency-Distributed-Event-Driven-System/tree/main/docs/adr">Architecture decisions</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/WeiGuang-2099/Smart_Code_Assistant"><img src="https://raw.githubusercontent.com/WeiGuang-2099/Smart_Code_Assistant/main/docs/screenshots/11-code-graph.png" alt="Smart Code Assistant code knowledge graph" width="100%"></a>
<p><b><a href="https://github.com/WeiGuang-2099/Smart_Code_Assistant">Smart Code Assistant</a></b><br>
LLM code generation and review, plus code analysis over an AST-built Neo4j code graph and ChromaDB search.</p>
<p>Graph traversal and type-aware seeding raised graph-neighbor recall (the share of expected related code found through the graph) from <b>0.10</b> to <b>0.36</b> on a 50-question golden set.<br>
<sub>Live Neo4j and ChromaDB, questions about the repo's own code; recall is still well under 1. CI gates retrieval on a 12-question smoke set.</sub></p>
<p>
<img src="https://img.shields.io/badge/Python-3776AB?logo=python&amp;logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&amp;logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/Neo4j-4581C3?logo=neo4j&amp;logoColor=white" alt="Neo4j">
<img src="https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&amp;logoColor=white" alt="LangChain">
<img src="https://img.shields.io/badge/React_19-087EA4?logo=react&amp;logoColor=white" alt="React 19">
</p>
<p><a href="https://github.com/WeiGuang-2099/Smart_Code_Assistant#evaluation">Evaluation</a> &middot; <a href="https://github.com/WeiGuang-2099/Smart_Code_Assistant/actions/workflows/ci.yml">CI retrieval gate</a></p>
</td>
</tr>
</table>

## More projects

<table>
<tr>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/LaunchRail">LaunchRail</a></b><br>
Internal developer platform, first milestone: a service catalog behind an OpenAPI 3.1 contract.<br>
<img src="https://img.shields.io/badge/Go-00ADD8?logo=go&amp;logoColor=white" alt="Go">
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&amp;logoColor=white" alt="PostgreSQL">
<img src="https://img.shields.io/badge/React-087EA4?logo=react&amp;logoColor=white" alt="React">
</td>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/Multi-Agent-system">Multi-Agent Research Assistant</a></b><br>
A LangGraph supervisor routes research tasks to search, sandboxed-code and writer agents, in-process or over A2A.<br>
<img src="https://img.shields.io/badge/LangGraph-1C3C3C?logo=langchain&amp;logoColor=white" alt="LangGraph">
<img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&amp;logoColor=white" alt="Docker">
</td>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/AgentForge">AgentForge</a></b><br>
Self-hosted multi-agent framework with YAML agent and team presets, tools, memory and auth.<br>
<img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&amp;logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/LiteLLM-4B5563" alt="LiteLLM">
<img src="https://img.shields.io/badge/Next.js-000000?logo=nextdotjs&amp;logoColor=white" alt="Next.js">
</td>
</tr>
<tr>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/ecoCart">EcoCart</a></b><br>
Barcode-scanning PWA that estimates a grocery product's carbon footprint and flags greenwashing risk (Australia).<br>
<img src="https://img.shields.io/badge/React-087EA4?logo=react&amp;logoColor=white" alt="React">
<img src="https://img.shields.io/badge/Node.js-5FA04E?logo=nodedotjs&amp;logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/ONNX_Runtime-005CED?logo=onnx&amp;logoColor=white" alt="ONNX Runtime">
</td>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/RAG-it">RAG-it</a></b><br>
Turns a codebase into an explorable dependency graph and answers questions with graph-expanded retrieval.<br>
<img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&amp;logoColor=white" alt="FastAPI">
<img src="https://img.shields.io/badge/NetworkX-2C6DAB" alt="NetworkX">
<img src="https://img.shields.io/badge/React-087EA4?logo=react&amp;logoColor=white" alt="React">
</td>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/graphRAG">GraphRAG IT Ops Assistant</a></b><br>
Demo: an LLM picks out the services named in a question, fixed Cypher queries walk their dependencies in a small Neo4j graph, and the LLM suggests a likely root cause.<br>
<img src="https://img.shields.io/badge/Neo4j-4581C3?logo=neo4j&amp;logoColor=white" alt="Neo4j">
<img src="https://img.shields.io/badge/Vue_3-4FC08D?logo=vuedotjs&amp;logoColor=white" alt="Vue 3">
</td>
</tr>
<tr>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/MovieWhisper">MovieWhisper</a></b><br>
Movie recommender on MovieLens 100K that blends collaborative and content filtering and explains every pick.<br>
<img src="https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&amp;logoColor=white" alt="scikit-learn">
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&amp;logoColor=white" alt="Streamlit">
</td>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/CRUD-Demo-Project">CRUD-Demo-Project</a></b><br>
Teaching app that visualizes CRUD, REST request flow, CORS preflight, transactions and WebSocket.<br>
<img src="https://img.shields.io/badge/React-087EA4?logo=react&amp;logoColor=white" alt="React">
<img src="https://img.shields.io/badge/Express-000000?logo=express&amp;logoColor=white" alt="Express">
</td>
<td width="33%" valign="top">
<b><a href="https://github.com/WeiGuang-2099/pdf2md">pdf2md</a></b><br>
Converts a PDF to Markdown with the Marker library and shows both side by side.<br>
<img src="https://img.shields.io/badge/Next.js-000000?logo=nextdotjs&amp;logoColor=white" alt="Next.js">
<img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&amp;logoColor=white" alt="FastAPI">
</td>
</tr>
</table>

## Writing

**[Dawning / 缉熙](https://weiguang-2099.github.io)** is my engineering notebook, written in Chinese with an [English edition](https://weiguang-2099.github.io/en/). So far: reading notes on *Designing Data-Intensive Applications*, chapters 1-9.

**Next:** self-served baselines, then verifier-labelled preference training (DPO), for DFilterForge; the identity milestone (OIDC sign-in, team-scoped authorization) for LaunchRail.

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/engineering-loop-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/engineering-loop-light.svg">
    <img alt="Engineering loop: make it work, make it right, make it fast, prove it with an eval." src="./assets/engineering-loop-light.svg" width="720">
  </picture>
</div>
