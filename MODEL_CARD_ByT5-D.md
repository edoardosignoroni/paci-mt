# PacìMT ByT5-D: Italian/English ↔ Eastern Lombard (582M)

A byte-level ByT5-base model that translates between Eastern Lombard (Bergamasque and Brescian) and Italian or English. It was trained by distillation: an LLM (Kimi K3.1 Pro) translated 200k Italian Wikipedia sentences into Eastern Lombard, and the model learned from those translations together with a small amount of human-made data.

## Scores

FLORES+ Eastern Lombard *devtest* (1,012 sentences), beam 5:

| Direction | chrF++ | BLEU | COMET (wmt22-da) |
|---|---:|---:|---:|
| Italian → Eastern Lombard | 60.2 | 31.9 | 0.678 |
| Eastern Lombard → Italian | 75.6 | 57.8 | 0.804 |
| English → Eastern Lombard | 37.1 | 11.2 | 0.574 |
| Eastern Lombard → English | 46.7 | 18.6 | 0.679 |

For comparison, Kimi K3.1 Pro with the prompt that produced the training data scores 57.3 chrF++ (Italian → Eastern Lombard). The Lombard → Italian scores are inflated: the benchmark's Lombard side was translated from the Italian. COMET was not trained on Lombard; treat it as a rough signal.

## Use

```bash
tar -xf lmo-east-byt5-d.tar
echo "Il gatto dorme sul divano." | python translate.py --model lmo-east-byt5-d --src ita --tgt lmo
```

The archive holds our pretrained ByT5 (`base/`, bfloat16) and a LoRA adapter (`adapter/`). `translate.py` loads the base and merges the adapter in bfloat16 on GPU, as in our evaluation (float32 on CPU). Input prompt: `Translate Italian to Eastern Lombard: <text>` (language names `Italian`, `English`, `Eastern Lombard`). A GPU is strongly recommended.

## Training

1. **Pretraining** from `google/byt5-base`: one pass of denoising (10% of the words removed, local shuffling) over 490,860 lines: Eastern Lombard (each sentence 8 times), Western Lombard, Venetian, Ligurian, Ladin, Friulian. All weights trained.
2. **Distillation** from that model with LoRA (rank 16, alpha 32, dropout 0.05, attention layers), learning rate 3e-4, at most 3 epochs, checkpoint chosen by chrF++ on FLORES+ *dev*. Training data:
   - human-made gold pairs (dictionaries, sayings, a Gospel translation); sentence pairs repeated 4 times;
   - Kimi's Italian translations of 25,209 authentic Eastern Lombard sentences (back-translation);
   - Kimi's Eastern Lombard translations of 199,888 Italian Wikipedia sentences.

   The English side of the synthetic pairs was machine-translated from the Italian with Opus-MT (`Helsinki-NLP/opus-mt-it-en`). The synthetic data is released with the models (see `DATA_CARD.md`); the dictionary pairs are not.

## Limitations

- The model writes one spelling of one Eastern Lombard variety: the conventions of the FLORES+ references and of the grammar card used to prompt Kimi. Speakers write Lombard in many ways; the output is not a standard.
- English directions are weak; all English training text is machine-translated.
- The training text contains some Emilian and other neighbouring varieties that our language filters missed (about 5% of the back-translation pairs are flagged by our classifier).
- Trained once; small score differences against other systems may be within run-to-run variation.
- Like any MT system it can produce fluent but wrong translations. Do not use it where errors matter without a speaker checking the output.

## Licence

Weights: CC BY-SA 4.0 (`LICENSE-CC-BY-SA-4.0`): models derived from them must be shared under the same licence. Built on `google/byt5-base` (Apache-2.0, Google). Training data: see `DATA_CARD.md` in the repository.

## Citation

Paper forthcoming; the citation will be added here.
