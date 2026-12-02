# Urban Change Detection

DSAN 6600, team project. Spring 2026.

## Jing Tan’s contribution

Implemented U-Net and model-comparison notebooks for the SYSU-CD study; developed preprocessing, configuration files, and shared data and plotting utilities.

Contributed technical report and presentation sections comparing U-Net, DeepLabV3+, and SegFormer using IoU, F1, precision, and recall.

## Attribution

Fangzhou Wang, Jing Tan, Yuhua Pang, Yanmin Gui, and Yuxi Shen.

## Saved model comparison

| Model | IoU | F1 | Precision | Recall |
| --- | ---: | ---: | ---: | ---: |
| U-Net | 0.5876 | 0.7402 | 0.7512 | 0.7296 |
| DeepLabV3+ | 0.6033 | 0.7525 | 0.7432 | 0.7621 |
| SegFormer | 0.5126 | 0.6778 | 0.7500 | 0.6183 |

These are saved team experiment outputs on SYSU-CD, not an external leaderboard claim. Jing implemented the U-Net and comparison notebooks and shared preprocessing/utilities. DeepLabV3+ and SegFormer were team contributions. [Dataset source](https://github.com/liumency/SYSU-CD). Raw satellite imagery, labels, model weights, and machine-specific timing claims are omitted.

## Scope of this page

This is a retrospective portfolio summary of project work, not a publication or a replacement for the original course submission. Responsibility statements distinguish Jing’s work from team outputs.

[Back to portfolio](../../README.md)
