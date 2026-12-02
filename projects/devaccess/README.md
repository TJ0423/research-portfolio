# DevAccess: Evidence-Grounded Question Answering

DSAN 6725, team project. Fall 2026, ongoing.

## Jing Tan’s contribution

Implemented bounded query planning, claim verification, and multi-turn supervision in a LangGraph system for Swahili questions using public statistics and English-language development reports.

Documented a team development evaluation covering 50 single questions and 15 conversations, identifying document-retrieval and multi-turn context failures separately from orchestration regression checks.

## Attribution

DSAN 6725 Team 03. The agent system, retrieval components, and evaluation are team work.

## Development evaluation

A saved post-review development run contained 48 successes among 50 single questions (96%) and 9 successful conversations among 15 conversations (60%). At the conversation-turn level, 29 of 38 turns succeeded (76.3%). These are different units and must not be combined into a single accuracy claim. The same record reports Wilson intervals of 86.5–98.9% for single questions and 35.7–80.2% for conversations.

An earlier development snapshot reported 49/50 and 11/15 respectively. The later run is not evidence of improvement; retrieval failures, context handling, and stochastic model behavior remain limitations. Software regression checks do not establish answer accuracy. The benchmark is small and developmental, not an independently held-out production evaluation.

[Aggregate evaluation record](results/development-evaluation.json). Raw prompts, conversational records, and service configuration are excluded.

## Scope of this page

This is a retrospective portfolio summary of project work, not a publication or a replacement for the original course submission. Responsibility statements distinguish Jing’s work from team outputs.

[Back to portfolio](../../README.md)
