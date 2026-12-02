# Colombian Import Freight Costs

DSAN 6000, team project. Fall 2026, ongoing.

## Jing Tan’s contribution

Developed PySpark freight-burden benchmarks for 2012–2024 using a shared input of 41.4 million eligible import declarations.

Constructed a fixed-basket index using 2019 product-mode weights to distinguish changes in freight burden from changes in import composition.

With product-mode weights held fixed, freight-to-FOB ratio rose from 4.50% in 2019 to 8.62% in 2022 and remained at 5.89% in 2024.

## Attribution

DSAN 6000 project team. Jing contributed Part B, the freight benchmark; data preparation, prediction, orchestration, and application components were shared or owned by other team members.

## Result and interpretation

The benchmark uses 41,380,303 eligible declarations from the shared cleaned input for 2012–2024. With 2019 product-by-transport-mode FOB weights held fixed, the freight-to-FOB ratio was 4.50% in 2019, 8.62% in 2022, and 5.89% in 2024.

This is a descriptive composition sensitivity analysis. It is not a causal estimate or a pure transport-price index. Missing base groups require weight-coverage reporting and renormalization, rather than treating missing groups as zero freight. [Full annual aggregate series](results/fixed_basket.csv).

[Original fixed-basket implementation](source/fixed_basket.py) is a PySpark module. It expects the upstream cleaned DataFrame schema (`fech_year`, group keys, `fob_usd`, `freight_usd`) and PySpark; the public portfolio does not contain the full upstream data pipeline.

## Scope of this page

This is a retrospective portfolio summary of project work, not a publication or a replacement for the original course submission. Responsibility statements distinguish Jing’s work from team outputs.

[Back to portfolio](../../README.md)
