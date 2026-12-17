# What Your Smart Fridge Judges You For at 2 AM

[![make.fun competition](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/imusic-487/smart-fridge-2am-20261217/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/imusic-487/smart-fridge-2am-20261217/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A tiny deterministic Python program that writes the message a smart fridge
would send to the family group chat after watching someone open its door for
the fourth time at 2 AM.

## Run

```sh
python3 main.py
```

The sentence is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt`, with a
repo-relative `entry.txt` fallback if that location is not writable.
