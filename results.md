# Results (12 Dec 2026, single run)

Accuracy (%) = share of pairs where the grammatical sentence scores higher. 15,980 pairs, 16 phenomena.

Pairs where both sentences have the same token count: Bilge-9B-base 57.5%, gemma-2-9b 45.0%, Kumru-2B 55.0%, Qwen3-8B-Base 51.5%.

## Bilge-9B-base vs gemma-2-9b, per phenomenon

| Scoring | Won | Tied | Lost | Mean difference |
|---|---|---|---|---|
| Summed log-prob | 15 | 1 | 0 | +3.7 |
| Per token | 10 | 1 | 5 | +2.1 |
| Per character | 12 | 4 | 0 | +3.9 |

## Summed log-prob

| Phenomenon | Bilge-9B-base | gemma-2-9b | Kumru-2B | Qwen3-8B-Base |
|---|---|---|---|---|
| anaphor_agreement | 93.2 | 90.9 | 93.8 | 52.3 |
| argument_structure_ditransitive | 99.4 | 96.6 | 99.3 | 60.5 |
| argument_structure_transitive | 99.1 | 91.8 | 98.5 | 53.6 |
| binding | 98.4 | 97.8 | 98.6 | 19.4 |
| determiners | 95.9 | 91.5 | 94.0 | 39.4 |
| ellipsis | 69.1 | 57.9 | 56.0 | 37.5 |
| irregular_forms | 100.0 | 99.9 | 100.0 | 97.8 |
| island_effects | 89.1 | 75.9 | 81.2 | 95.3 |
| nominalization | 97.4 | 95.7 | 99.2 | 78.0 |
| npi_licensing | 97.8 | 97.2 | 98.3 | 94.2 |
| passives | 99.7 | 99.3 | 99.8 | 99.9 |
| quantifiers | 100.0 | 99.8 | 99.9 | 99.8 |
| relative_clauses | 88.7 | 80.6 | 89.0 | 55.6 |
| scrambling | 100.0 | 100.0 | 100.0 | 92.9 |
| subject_verb_agreement | 96.9 | 90.7 | 97.4 | 60.6 |
| suspended_affixation | 99.9 | 99.5 | 99.8 | 78.9 |
| **Mean** | **95.3** | **91.6** | **94.1** | **69.7** |

## Per token (summed log-prob / number of tokens)

| Phenomenon | Bilge-9B-base | gemma-2-9b | Kumru-2B | Qwen3-8B-Base |
|---|---|---|---|---|
| anaphor_agreement | 93.2 | 85.6 | 91.5 | 54.5 |
| argument_structure_ditransitive | 96.9 | 90.9 | 98.3 | 58.7 |
| argument_structure_transitive | 97.8 | 90.2 | 97.1 | 55.6 |
| binding | 98.4 | 99.6 | 98.6 | 22.1 |
| determiners | 100.0 | 99.9 | 96.9 | 97.6 |
| ellipsis | 69.1 | 57.9 | 58.6 | 37.5 |
| irregular_forms | 93.7 | 96.8 | 97.4 | 97.8 |
| island_effects | 36.7 | 48.5 | 35.9 | 47.0 |
| nominalization | 92.0 | 83.3 | 95.8 | 70.9 |
| npi_licensing | 84.1 | 82.8 | 84.2 | 72.8 |
| passives | 43.4 | 33.7 | 66.3 | 17.9 |
| quantifiers | 84.4 | 92.7 | 94.7 | 80.9 |
| relative_clauses | 80.3 | 79.5 | 81.2 | 55.3 |
| scrambling | 100.0 | 100.0 | 100.0 | 93.9 |
| subject_verb_agreement | 96.9 | 91.2 | 96.8 | 71.2 |
| suspended_affixation | 98.6 | 100.0 | 99.5 | 99.0 |
| **Mean** | **85.3** | **83.3** | **87.1** | **64.5** |

## Per character (summed log-prob / number of characters)

| Phenomenon | Bilge-9B-base | gemma-2-9b | Kumru-2B | Qwen3-8B-Base |
|---|---|---|---|---|
| anaphor_agreement | 94.8 | 92.9 | 95.2 | 54.3 |
| argument_structure_ditransitive | 98.7 | 96.3 | 99.2 | 55.3 |
| argument_structure_transitive | 99.4 | 93.3 | 98.9 | 58.2 |
| binding | 100.0 | 100.0 | 100.0 | 72.5 |
| determiners | 100.0 | 100.0 | 99.9 | 99.8 |
| ellipsis | 69.1 | 57.9 | 56.0 | 37.5 |
| irregular_forms | 100.0 | 99.9 | 100.0 | 97.8 |
| island_effects | 38.9 | 30.9 | 32.9 | 51.4 |
| nominalization | 97.0 | 95.6 | 98.8 | 79.3 |
| npi_licensing | 83.7 | 71.6 | 86.9 | 46.5 |
| passives | 1.8 | 0.6 | 2.0 | 0.0 |
| quantifiers | 88.1 | 80.4 | 93.4 | 32.9 |
| relative_clauses | 88.6 | 82.3 | 89.3 | 57.7 |
| scrambling | 100.0 | 100.0 | 100.0 | 93.2 |
| subject_verb_agreement | 94.9 | 91.1 | 96.7 | 76.6 |
| suspended_affixation | 100.0 | 100.0 | 100.0 | 99.9 |
| **Mean** | **84.7** | **80.8** | **84.3** | **63.3** |

## Where the three scorings disagree

Spread = highest minus lowest accuracy across summed, per-token and per-character scoring, in points. Spreads over 10 are in bold.

| Phenomenon | Bilge-9B-base | gemma-2-9b | Kumru-2B | Qwen3-8B-Base | Kind |
|---|---|---|---|---|---|
| passives | **97.9** | **98.7** | **97.8** | **99.9** | length, all models |
| island_effects | **52.4** | **45.0** | **48.3** | **48.3** | length, all models |
| npi_licensing | **14.1** | **25.6** | **14.1** | **47.7** | length, much larger for Qwen |
| quantifiers | **15.6** | **19.4** | 6.5 | **66.9** | length, much larger for Qwen |
| determiners | 4.1 | 8.5 | 5.9 | **60.4** | Qwen only |
| binding | 1.6 | 2.2 | 1.4 | **53.1** | Qwen only |
| suspended_affixation | 1.4 | 0.5 | 0.5 | **21.0** | Qwen only |
| subject_verb_agreement | 2.0 | 0.5 | 0.7 | **16.0** | Qwen only |
| nominalization | 5.4 | **12.4** | 3.4 | 8.4 | gemma only |
| the other 7 phenomena | ≤ 8.4 | ≤ 7.3 | ≤ 8.1 | ≤ 5.2 | agree |

Two kinds of disagreement show up. In passives and island_effects every model swings by 45-100 points, because the grammatical sentence is shorter in every pair: that is the length of the test items, not the models. In determiners, binding, suspended_affixation and subject_verb_agreement only Qwen swings, which points at its tokenizer (as in the npi_licensing check below, where swapping one word Qwen splits moved it from 70.0 to 96.7 per token). A per-token benchmark therefore partly ranks vocabularies: a model that splits the key word pays for it on every pair.

## Mean over 13 phenomena (passives, island_effects, quantifiers excluded)

In these three phenomena the grammatical sentence is the shorter one in every pair, so summed scoring rewards length and normalised scoring penalises it. They are reported above, but left out of this average.

| Scoring | Bilge-9B-base | gemma-2-9b | Kumru-2B | Qwen3-8B-Base |
|---|---|---|---|---|
| Summed log-prob | 95.1 | 91.5 | 94.1 | 63.1 |
| Per token | 92.4 | 89.1 | 92.0 | 68.2 |
| Per character | 94.3 | 90.8 | 93.9 | 71.4 |

The ranking is the same under all three scorings: Bilge > Kumru > gemma > Qwen.

## Ceiling phenomena (Bilge and gemma both at 100)

A phenomenon where both models score 100.0 cannot separate them, but it still counts in the mean. How many sit there depends on the scoring. They stay in every average on this page; this table shows the count and the mean without them. Means here are computed from the rounded per-phenomenon tables above.

| Scoring | At 100 vs 100 | Bilge / gemma, all 16 | Bilge / gemma, ceiling removed | Gap, all 16 | Gap, ceiling removed |
|---|---|---|---|---|---|
| Summed log-prob | 1 (scrambling) | 95.3 / 91.6 | 95.0 / 91.0 (15) | +3.7 | +4.0 |
| Per token | 1 (scrambling) | 85.3 / 83.3 | 84.4 / 82.2 (15) | +2.0 | +2.2 |
| Per character | 4 (binding, determiners, scrambling, suspended_affixation) | 84.7 / 80.8 | 79.6 / 74.4 (12) | +3.9 | +5.2 |

Removing the ties only widens the gap, because they add zero to it. Per character Bilge never loses to gemma: 12 won, 4 tied (all at 100), 0 lost. Thanks to Vladimir Beskorovainyi for raising this.

## Length balance per phenomenon (characters)

Share of pairs where the grammatical sentence is shorter, longer or the same length as the ungrammatical one. Script: `length_balance.py` (dataset only, no model). This counts characters; token counts depend on each tokenizer.

| Phenomenon | Grammatical shorter | Grammatical longer | Same length |
|---|---|---|---|
| anaphor_agreement | 12.1 | 28.3 | 59.6 |
| argument_structure_ditransitive | 21.0 | 2.0 | 77.0 |
| argument_structure_transitive | 2.0 | 14.0 | 84.0 |
| binding | 0.0 | 100.0 | 0.0 |
| determiners | 0.0 | 100.0 | 0.0 |
| ellipsis | 0.0 | 0.0 | 100.0 |
| irregular_forms | 0.0 | 0.0 | 100.0 |
| island_effects | 100.0 | 0.0 | 0.0 |
| nominalization | 5.0 | 6.0 | 89.0 |
| npi_licensing | 96.0 | 4.0 | 0.0 |
| passives | 100.0 | 0.0 | 0.0 |
| quantifiers | 100.0 | 0.0 | 0.0 |
| relative_clauses | 42.0 | 42.0 | 16.0 |
| scrambling | 0.0 | 1.0 | 99.0 |
| subject_verb_agreement | 18.0 | 52.0 | 30.0 |
| suspended_affixation | 0.0 | 100.0 | 0.0 |
| **13 phenomena (three above excluded)** | **15.1** | **34.6** | **50.3** |

Across the 13 phenomena the grammatical sentence is more often the longer one, so summed scoring, if anything, works against the correct answer there. npi_licensing is a fourth phenomenon tilted the other way (grammatical shorter in 96% of pairs); binding, determiners and suspended_affixation are tilted against the grammatical sentence in every pair.

## npi_licensing: what one extra token costs each model

Follow-up question: on npi_licensing per-token scoring drops every model by about 14 points but Qwen by 21. Qwen's tokens are the shortest, so is an extra token cheaper or more expensive for it? Script: `npi_token_cell.py` (same 1000 pairs, log-probability kept per token).

| | Bilge-9B-base | gemma-2-9b | Kumru-2B | Qwen3-8B-Base |
|---|---|---|---|---|
| Tokens, grammatical / ungrammatical | 7.19 / 7.93 | 11.10 / 11.92 | 8.12 / 9.02 | 13.16 / 14.20 |
| Characters per token | 5.15 | 3.38 | 4.54 | 2.85 |
| Mean log-prob per token | -6.39 | -5.13 | -5.28 | -6.59 |
| Summed gap (grammatical - ungrammatical) | 8.77 | 8.97 | 9.28 | 9.19 |
| Accuracy, summed / per token | 97.8 / 84.1 | 97.2 / 82.8 | 98.3 / 84.2 | 94.1 / 72.8 |
| Pairs where the ungrammatical sentence is exactly 1 token longer | 688 | 618 | 512 | 428 |
| Cost of the differing span in those pairs (ungrammatical - grammatical) | -7.3 | -6.9 | -7.3 | -9.1 |

Qwen's shorter pieces are not cheaper: its average token is the most expensive of the four.

Per-token scoring picks the grammatical sentence only when the summed gap is larger than the grammatical sentence's average token cost times the number of extra tokens. On pairs where the ungrammatical sentence is exactly one token longer, that bar is about the per-token cost itself: roughly 6.5 for Bilge, 5.0 for gemma, 5.4 for Kumru and 6.6 for Qwen, against summed gaps of 9.4 / 8.8 / 9.9 / 9.3. Bilge and Qwen have almost the same bar there, and per-token accuracy on those pairs is close (81.1 / 83.8 / 89.5 / 78.7).

What separates Qwen is the length distribution: in 300 of its 1000 pairs the ungrammatical sentence is two tokens longer (Bilge 10, gemma 100, Kumru 181), so the bar doubles on almost a third of its pairs. (An earlier version of this section multiplied the average token cost by the average number of extra tokens; that mixes pairs with no extra token and pairs with one, and understated the bar. Thanks to Vladimir Beskorovainyi for catching it.)

Caveat: in npi_licensing the ungrammatical sentence adds the NPI itself ("asla", "sakın", "hiç kimseye" ...), so length and the error sit on the same tokens. Per-token scoring partly divides away the signal it is meant to measure. The next section shows which words.

## npi_licensing: which words Qwen splits, and a one-token rewrite

Follow-up question: Qwen's 300 two-token pairs come almost entirely from two words. A tokenizer-only check shows 170 are "asla" (" as" + "la"), 80 are "sakın" (" sak" + "ın") and 38 are "hiç kimseye"; Qwen keeps " hiç" as one token, Kumru keeps "asla" whole. Two checks (script: `npi_group_cell.py`, same 1000 pairs, Qwen3-8B-Base and Kumru-2B):

1. Rewrite the 180 "asla" pairs with " hiç", an NPI with the same licensing that Qwen keeps as one token (e.g. "Bu sırrı ona hiç söyleyebilirsin."). The grammatical sentence is unchanged.
2. Score the 38 "hiç kimseye" pairs on their own.

Accuracy, summed / per token (extra tokens in the ungrammatical sentence in brackets):

| Pairs | n | Qwen3-8B-Base | Kumru-2B |
|---|---|---|---|
| asla | 180 | 100.0 / 70.0 (+1.94) | 100.0 / 95.6 (+0.95) |
| **asla rewritten as hiç** | 180 | **100.0 / 96.7** (+0.94) | 100.0 / 95.6 (+1.01) |
| sakın | 90 | 97.8 / 44.4 (+1.78) | 100.0 / 60.0 (+1.89) |
| hiç kimseye | 38 | 100.0 / 18.4 (+2.00) | 92.1 / 71.1 (+0.89) |
| everything else | 692 | 91.9 / 80.2 (+0.65) | 98.0 / 85.1 (+0.76) |
| +1 token, all | | 98.4 / 78.7 (428) | 99.4 / 89.5 (512) |
| +2 tokens, all | | 99.7 / 51.7 (300) | 100.0 / 48.1 (181) |
| +2 tokens, asla and sakın excluded | | 98.0 / 14.0 (50) | 100.0 / 43.3 (90) |
| all npi_licensing | 1000 | 94.2 / 72.8 | 98.3 / 84.2 |

- With a one-token NPI, Qwen's per-token accuracy on the "asla" pairs goes from 70.0 to 96.7, level with Kumru. The drop came from how "asla" is split, not from Qwen missing the negation: summed accuracy is 100 either way.
- "sakın" has no one-token synonym in either tokenizer, and both models drop on it (44.4 / 60.0).
- The 38 "hiç kimseye" pairs behave like the rest of Qwen's two-token pairs, and are the worst group: the summed gap is about 8.6, while two extra tokens cost about 2 × 6.2 = 12.4. In Kumru the same pairs are mostly one token longer, because inside the sentence it keeps both "birine" and "kimseye" as single tokens (Qwen: " bir" + "ine" vs " hiç" + " kim" + "sey" + "e"), and per-token accuracy is 71.1.

So on npi_licensing, the gap between Qwen and the others under per-token scoring is mostly a property of two words in Qwen's tokenizer combined with the normalization. Thanks to Vladimir Beskorovainyi for suggesting the rewrite test.

## island_effects: pairs with equal token counts

Follow-up question: in island_effects the grammatical sentence always has fewer characters, but some pairs have the same number of tokens on both sides. Does Bilge or gemma lead on those? Script: `island_equal_token_cell.py` (same 1000 pairs).

"Equal" depends on the tokenizer, and no pair is equal for both models:

| Pairs | n | Extra tokens in the ungrammatical sentence, Bilge | Extra tokens, gemma |
|---|---|---|---|
| equal for gemma | 351 | +1 in every pair | 0 |
| equal for Bilge | 70 | 0 | +1 (39 pairs), +2 (17), +3 (14) |
| equal for both | 0 | | |

Accuracy:

| Pairs | n | Summed, Bilge / gemma | Per token, Bilge / gemma | Only Bilge right / only gemma right (summed) |
|---|---|---|---|---|
| all | 1000 | 89.1 / 75.9 | 36.8 / 48.5 | 188 / 56 |
| equal for gemma | 351 | 93.4 / 86.0 | 29.3 / 86.0 | 45 / 19 |
| equal for Bilge | 70 | 97.1 / 52.9 | 97.1 / 12.9 | 31 / 0 |

- On the 351 pairs the leader depends on the scoring. The extra token helps Bilge when summed and hurts it per token, so this set does not settle the comparison.
- On the 70 pairs the extra tokens are on gemma's side, so summed scoring should favour gemma. Bilge still leads, 97.1 to 52.9.

The lead on the 70 pairs turned out to be mostly about the capital letter at the start of the sentence, see the next section. Thanks to Vladimir Beskorovainyi for the question.

## island_effects: the 70 pairs without the capital letter (20 Dec 2026)

In all 70 pairs that are equal for Bilge, the grammatical sentence starts with "Kimin" (37) or "Neyi" (33), which Bilge splits (K + imin, N + eyi). Follow-up question: does its lead survive if the word is lowercased, or if another word comes first? Script: `island_sentence_start_cell.py` (single run).

| Version | n | Summed, Bilge / gemma | Per token, Bilge / gemma | Only Bilge right / only gemma right (summed) | Exact McNemar p | Mean extra tokens in the ungrammatical sentence, Bilge / gemma |
|---|---|---|---|---|---|---|
| original | 70 | 97.1 / 52.9 | 97.1 / 12.9 | 31 / 0 | 1e-9 | 0 / +1.64 |
| lowercase | 70 | 98.6 / 90.0 | 98.6 / 47.1 | 7 / 1 | 0.07 | 0 / +1.17 |
| lowercase, equal for both | 18 | 94.4 / 66.7 | 94.4 / 66.7 | 6 / 1 | 0.125 | 0 / 0 |
| "Peki" in front | 70 | 94.3 / 85.7 | 40.0 / 61.4 | 9 / 3 | 0.15 | +1 / +0.64 |
| "Acaba" in front | 70 | 80.0 / 95.7 | 24.3 / 75.7 | 2 / 13 | 0.007 | +1 / +0.64 |
| "Ama" in front | 70 | 98.6 / 90.0 | 37.1 / 58.6 | 7 / 1 | 0.07 | +1 / +0.64 |

Summed accuracy by first word, Bilge / gemma:

| Version | Kimin (37) | Neyi (33) |
|---|---|---|
| original | 100.0 / 91.9 | 93.9 / 9.1 |
| lowercase | 100.0 / 100.0 | 97.0 / 78.8 |
| "Peki" in front | 100.0 / 83.8 | 87.9 / 87.9 |
| "Acaba" in front | 97.3 / 94.6 | 60.6 / 97.0 |
| "Ama" in front | 100.0 / 100.0 | 97.0 / 78.8 |

- Most of the original gap comes from gemma failing on a sentence-initial, capitalised "Neyi": 9.1, against 78.8 once it is lowercase. It is not a general lead on island effects.
- With "Acaba" in front gemma leads, even though the extra token in the ungrammatical sentence helps Bilge there under summed scoring.
- Lowercasing does not stop the split in Bilge (k + imin), so its counts stay equal. A word in front does stop it, and then the ungrammatical sentence is one token longer for Bilge in every pair.
- The 18 lowercase pairs that are equal for both models are the only set here where length favours neither, and they are too few to settle it.
- The pairs share templates, so they are not independent and the p-values are probably too optimistic.

TurBLiMP does not need the wh word first: 69 of the 70 pairs already have a version in the dataset with a word such as "Peki" or "Acaba" in front. Thanks to Vladimir Beskorovainyi for suggesting the check.

## A space before the sentence (20 Dec 2026)

An independent evaluation of Bilge ([arXiv 2612.28365](https://arxiv.org/abs/2612.28365), data in [bilge-eval](https://github.com/oguzhankatar/bilge-eval)) scored the same 15,980 pairs with lm-evaluation-harness. Its summed scores match the ones above, but its per-token order is reversed. Their task files leave the harness's default separator on, which puts a space before each sentence; this repository did not have one. (Corrected 20 Dec: an earlier version said the harness always does this. Its built-in `turblimp` task sets `target_delimiter: ""`, so it adds no space.) Adding that space to my script (`leading_space_cell.py`, single run) gives their averages:

| Run | Summed, Bilge / gemma | Per token, Bilge / gemma | Per character, Bilge / gemma |
|---|---|---|---|
| no space (12 Dec) | 95.3 / 91.6 | 85.3 / 83.3 | 84.7 / 80.8 |
| with a space (20 Dec) | 95.4 / 91.7 | 82.3 / 82.6 | 83.6 / 80.3 |
| bilge-eval | 95.4 / 91.7 | 82.3 / 82.7 | - |

- Per token, every one of the 16 phenomena is within 0.7 points of the paper's value for both models.
- The space changes how the first word is split. Bilge reads "Kimin" as K + imin without it and as one token with it.
- Summed scores barely move. Per-token scores do, because the token count is the divisor. The biggest drops for Bilge are passives (43.4 to 29.1), irregular_forms (93.7 to 84.4) and quantifiers (84.4 to 75.7).
- With the space the two models are 0.3 points apart per token, so I would call that a tie rather than a win for gemma.
- Neither setup is wrong, but per-token TurBLiMP numbers are only comparable if both runs treat the start of the sentence the same way.
