# TurBLiMP length check

Does the scoring method change how Turkish language models rank on [TurBLiMP](https://github.com/ezgibasar/TurBLiMP), a benchmark of grammatical / ungrammatical Turkish sentence pairs?

My first run used summed log-probability: a pair counts as correct when the grammatical sentence gets the higher total. Summed log-probability favours the shorter sentence, and every model splits the same pair into a different number of tokens. So this run scores every pair three ways in one pass:

- **Summed:** total log-probability of the sentence
- **Per token:** total divided by the model's own token count
- **Per character:** total divided by the character count, the same for every model

Full tables are in [results.md](results.md).

## Main result

Bilge-9B-base vs gemma-2-9b across 16 phenomena:

| Scoring | Won | Tied | Lost | Mean difference |
|---|---|---|---|---|
| Summed | 15 | 1 | 0 | +3.7 |
| Per token | 10 | 1 | 5 | +2.1 |
| Per character | 12 | 4 | 0 | +3.9 |

Bilge stays ahead on average under all three, but "15 of 16" only holds for summed scoring. Only 45–58% of pairs have the same token count on both sides.

## Caveat: no scoring is neutral on some phenomena

In `passives`, `island_effects` and `quantifiers` the grammatical sentence is the shorter one in every pair. Summed scoring partly gets these right for free, and length normalisation pushes the other way: under per-character scoring, `passives` drops to 0–2% for every model. Read those rows as a property of the scoring, not of the models.

## Caveat: one space changes the per-token result

The numbers above score each sentence without a space in front. lm-evaluation-harness adds one by default, unless the task turns it off (its built-in `turblimp` task does, the bilge-eval task files do not). With that space Bilge and gemma are level per token (82.3 and 82.6 instead of 85.3 and 83.3), while the summed scores stay the same. This reproduces the per-token averages of an independent evaluation, [arXiv 2612.28365](https://arxiv.org/abs/2612.28365). Details are in the last section of `results.md`.

## Setup

- Data: TurBLiMP at commit `297de13`, `data/base/augmented_*.csv`, first 1,000 pairs per phenomenon, pairs with identical sentences skipped: 15,980 pairs.
- Models: `BILGEM-AI/Bilge-9B-base`, `google/gemma-2-9b`, `vngrs-ai/Kumru-2B`, `Qwen/Qwen3-8B-Base`. Hugging Face `transformers`, float16 (bfloat16 for Gemma, which overflows in float16). Kaggle, 2× T4.
- A BOS token is prepended; the score is the sum of log-probabilities of the sentence's tokens. No sampling, so a rerun gives near-identical numbers (small differences come from batching in float16).
- Single run, one benchmark, one kind of skill (grammaticality). It says nothing about general ability.

## Running it

`kaggle_cell.py` is the exact cell that produced these numbers (variable names and log messages are in Turkish: `toplam` = summed, `token_basina` = per token, `karakter_basina` = per character). Paste it into a Kaggle notebook with a GPU and internet on, and add an `HF_TOKEN` secret (Gemma needs an accepted licence). Results are saved to `/kaggle/working/uzunluk.json`. Set the `MODELLER` environment variable to a comma-separated list to test other models.

`npi_token_cell.py` is the follow-up cell for npi_licensing only: it keeps the log-probability of every token and reports what the extra token costs each model (results at the end of `results.md`).

`npi_group_cell.py` splits npi_licensing by the NPI word (asla / sakın / hiç kimseye / other) for Qwen3-8B-Base and Kumru-2B, and reruns the "asla" pairs with the one-token NPI "hiç" (results near the end of `results.md`).

`island_equal_token_cell.py` compares Bilge and gemma on the island_effects pairs that have equal token counts (results near the end of `results.md`).

`leading_space_cell.py` repeats the main run for Bilge and gemma with a space before each sentence (last section of `results.md`).

`island_sentence_start_cell.py` rescores the 70 pairs that are equal for Bilge with the first word lowercased or with another word in front. Most of Bilge's lead on them disappears (results near the end of `results.md`).

## Credits

Sentence pairs: TurBLiMP by Ezgi Başar et al. This repository only contains the scoring script and results.

## License

MIT (scoring script and results). TurBLiMP data keeps its own license and is downloaded at run time, not stored here.
