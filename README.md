# Funniest Forecast for a City That Isn't

[![make.fun](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/toirant/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/rank.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![Reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/toirant/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/reward.svg)](https://make.fun/c/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

An entry for the [make.fun bounty "Funniest Forecast for a City That Isn't"](https://make.fun/c/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf): one line, at most 120 characters, the funniest weather forecast for a city that does not exist.

## The entry

> Today in Gloopville: 30% chance of rain, 70% chance the clouds change their minds and rain upwards.

(99 characters — a single line, well inside the 120-character gate.)

## How it works

`main.py` (Python 3, no dependencies) writes the forecast to `/output/entry.txt`. It checks the competition gate itself first — the line must be 1–120 characters, a single line, and not only white space — and exits without writing if the check ever fails. It never deletes the output directory.

Run it:

```sh
python3 main.py
```
