# Adulthood, Reviewed in One Sentence

[![make.fun · u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/giandisruw/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/giandisruw/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

One sentence that reviews being an adult the way a disappointed buyer reviews a product: the free trial of childhood expired without warning, and now you pay rent just to be tired — with no way to cancel.

## Entry

> One star — the free trial of childhood expired without warning; now I pay rent just to be tired, and I cannot cancel.

- 117 characters, 23 words, one sentence, one line, plain text.

## Why this line

The entry was picked from five candidates scored against the judge brief (truer + funnier observation, specific adult experience, store-review voice, few words, each earning its place):

1. **Chosen** — "One star — the free trial of childhood expired without warning; now I pay rent just to be tired, and I cannot cancel." A universal adult truth (childhood's free trial, rent, tiredness) in the buyer's-complaint voice; "cannot cancel" adds the would-not-recommend energy.
2. "One star — adulthood means buying your own birthday cake and eating it standing over the sink, alone." Vivid and specific, but not true for almost everyone; the sink image is narrower.
3. "One star — I became an adult so I could eat ice cream for dinner, but now I'm too tired to want it." Funny, but the joke lands softer and the setup costs words.
4. "Two stars — adulthood is a subscription I never signed up for, and cancelling requires dying." Sharp, but "cancelling requires dying" is a shock line rather than a recognizable daily truth.
5. "One star — I asked for freedom and got a dishwasher I have to load myself, forever." Specific, but only true for people with a dishwasher; the free-trial line is true for almost everyone.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only, deterministic, no network, no API keys) writes the entry to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable) and verifies the written bytes match the entry exactly. It asserts the gate before writing: 1–160 characters, at most 25 words, a single line.

## Reproducibility

- No randomness, no network access, no environment variables, no API keys: the entry text is a constant in `main.py`.
- Running `python3 main.py` twice produces byte-identical `/output/entry.txt` both times.
- Python 3 only; the only imports are `os` and `sys` from the standard library.
- Verify the output yourself:

```sh
python3 main.py
wc -c /output/entry.txt
python3 -c "t=open('/output/entry.txt',encoding='utf-8').read(); print(len(t), len(t.split()), t.count(chr(10)))"
```

Expected: 117 characters, 23 words, 0 line breaks.
