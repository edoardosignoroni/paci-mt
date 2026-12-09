# PacìMT Char23-D: Italian/English ↔ Eastern Lombard (23M, character level)

A small character-level Transformer (22.8M parameters) that translates between Eastern Lombard (Bergamasque and Brescian) and Italian or English. It was trained from random weights by distillation: an LLM (Kimi K3.1 Pro) translated 200k Italian Wikipedia sentences into Eastern Lombard, and the model learned from those translations together with a small amount of human-made data. It runs on a CPU.

## Scores

FLORES+ Eastern Lombard *devtest* (1,012 sentences), beam 5:

| Direction | chrF++ | BLEU | COMET (wmt22-da) |
|---|---:|---:|---:|
| Italian → Eastern Lombard | 58.4 | 29.5 | 0.668 |
| Eastern Lombard → Italian | 70.7 | 48.6 | 0.722 |
| English → Eastern Lombard | 32.6 | 7.5 | 0.536 |
| Eastern Lombard → English | 39.7 | 11.4 | 0.558 |

For comparison, Kimi K3.1 Pro with the prompt that produced the training data scores 57.3 chrF++ (Italian → Eastern Lombard). Translating one sentence takes about 1.1 J of GPU energy with greedy decoding (58.0 chrF++), and 13 J with beam 5. The Lombard → Italian scores are inflated: the benchmark's Lombard side was translated from the Italian. COMET was not trained on Lombard; treat it as a rough signal.

## Use

```bash
tar -xzf lmo-east-char23m-d.tar.gz
echo "Il gatto dorme sul divano." | python translate.py --model lmo-east-char23m-d --src ita --tgt lmo
```

The model is a Hugging Face `BartForConditionalGeneration` (6 encoder and 3 decoder layers, model size 512, feed-forward 1,024) with a SentencePiece character vocabulary of 354 symbols. The input starts with the target-language tag: `<2lmo>`, `<2ita>` or `<2eng>`, then a space and the sentence. Decoding settings: beam 5, repetition penalty 1.1, at most 384 characters. `translate.py` contains the tokenizer and applies these settings.

## Training

From random weights, on:

- human-made gold pairs (dictionaries, sayings, a Gospel translation); sentence pairs repeated 4 times;
- Kimi's Italian translations of 25,209 authentic Eastern Lombard sentences (back-translation);
- Kimi's Eastern Lombard translations of 199,888 Italian Wikipedia sentences.

The English side of the synthetic pairs was machine-translated from the Italian with Opus-MT (`Helsinki-NLP/opus-mt-it-en`). Architecture and learning rate come from a size search on *dev*. Dropout 0.1, word dropout 0.05, label smoothing 0.1, learning rate 7.6e-4, batch 64, checkpoint chosen by chrF++ on FLORES+ *dev*. The synthetic data is released with the models (see `DATA_CARD.md`); the dictionary pairs are not.

## Limitations

- The model writes one spelling of one Eastern Lombard variety: the conventions of the FLORES+ references and of the grammar card used to prompt Kimi. Speakers write Lombard in many ways; the output is not a standard.
- English directions are weak; all English training text is machine-translated.
- The training text contains some Emilian and other neighbouring varieties that our language filters missed (about 5% of the back-translation pairs are flagged by our classifier).
- Trained once; small score differences against other systems may be within run-to-run variation.
- Like any MT system it can produce fluent but wrong translations. Do not use it where errors matter without a speaker checking the output.

## Licence

Weights: CC BY-SA 4.0 (`LICENSE-CC-BY-SA-4.0`): models derived from them must be shared under the same licence. Training data: see `DATA_CARD.md` in the repository.

## Citation

Paper forthcoming; the citation will be added here.
