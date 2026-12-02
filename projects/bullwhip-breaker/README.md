# Bullwhip Breaker: Inventory Decisions and Information Sharing

DSAN 6650, team project. Fall 2026, ongoing.

## Jing Tan’s contribution

Implemented the base-stock baseline and tabular Q-learning for a four-echelon inventory simulation, including target search, state discretization, and greedy policy evaluation.

Separated baseline tuning from held-out evaluation; the team’s current normal-demand simulations showed lower cost for tuned base-stock and higher customer fill rate for selective-sharing DQN.

## Attribution

DSAN 6650 team: Bo, Jing, Yanmin, and Yanzhen (names as listed in the team plan). Environment, DQN, and evaluation work have separate team owners.

## Saved experiment results

The stored normal-demand comparison reports the following team results. Model counts and episode counts differ, so these are descriptive experiment summaries, not a significance test or a universal policy ranking.

| Policy and information | Models | Episodes | Mean total cost | Mean customer fill rate |
| --- | ---: | ---: | ---: | ---: |
| Tuned base-stock, local | 1 | 5 | 552.72 | 80.45% |
| DQN, selective | 3 | 15 | 1,037.86 | 85.35% |
| Tabular Q-learning, selective | 3 | 15 | 1,165.09 | 70.79% |

Base-stock had lower cost while DQN achieved higher fill rate in this configuration. Jing implemented the base-stock and tabular Q-learning components; the DQN implementation belongs to another teammate. [Saved aggregate CSV](results/normal-demand-comparison.csv).

## Scope of this page

This is a retrospective portfolio summary of project work, not a publication or a replacement for the original course submission. Responsibility statements distinguish Jing’s work from team outputs.

[Back to portfolio](../../README.md)
