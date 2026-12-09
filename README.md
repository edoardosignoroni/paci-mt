# PacìMT: Eastern Lombard machine translation

*Named after Pacì Paciana, the brigand of Val Brembana: like him, these models take from the big (a large language model) and give to the small (models that run on a laptop).*

Translation models and parallel data for **Eastern Lombard** (Bergamasque and Brescian) ↔ Italian and English. The accompanying paper is forthcoming.

Small models trained on the output of a large language model can match the model that made their data: our 23M-parameter character model and our 582M ByT5 score above the Kimi K3.1 Pro setup that wrote their training data (Italian → Eastern Lombard, FLORES+ *devtest*).

## Downloads (release v1.0)

| File | What | Size |
|---|---|---:|
| `lmo-east-char23m-d.tar.gz` | Char23-D: 23M character model, runs on a CPU. [Model card](MODEL_CARD_Char23-D.md) | 85 MB |
| `lmo-east-byt5-d.tar` | ByT5-D: 582M ByT5, best scores. [Model card](MODEL_CARD_ByT5-D.md) | 1.2 GB |
| `lmo-east-gold-public.jsonl.gz` | 2,221 human-made pairs (1860 Gospel, sayings). [Data card](DATA_CARD.md) | 0.2 MB |
| `lmo-east-kimi-itwiki.jsonl.gz` | 199,888 Italian Wikipedia sentences with Kimi's Eastern Lombard and Opus-MT English | 39 MB |
| `lmo-east-kimi-bt.jsonl.gz` | 24,782 authentic Eastern Lombard sentences with Kimi's Italian and Opus-MT English | 3.7 MB |
| `SHA256SUMS` | checksums | |

Check the downloads with `sha256sum -c SHA256SUMS`.

Also on Hugging Face: [Audhwer/paci-mt-char23m](https://huggingface.co/Audhwer/paci-mt-char23m), [Audhwer/paci-mt-byt5](https://huggingface.co/Audhwer/paci-mt-byt5) (models) and [Audhwer/paci-mt-data](https://huggingface.co/datasets/Audhwer/paci-mt-data) (data, loadable with `datasets`).

## Scores

FLORES+ Eastern Lombard *devtest*, chrF++, beam 5:

| | ita→lmo | lmo→ita | eng→lmo | lmo→eng |
|---|---:|---:|---:|---:|
| Kimi K3.1 Pro, prompt used to make the data | 57.3 | | | |
| **Char23-D** (23M) | 58.4 | 70.7 | 32.6 | 39.7 |
| **ByT5-D** (582M) | 60.2 | 75.6 | 37.1 | 46.7 |

The Lombard → Italian scores are inflated, because the benchmark's Lombard side was translated from the Italian. BLEU and COMET are in the model cards.

## Quick start

```bash
pip install -r requirements.txt
tar -xzf lmo-east-char23m-d.tar.gz
echo "Il gatto dorme sul divano." | python translate.py --model lmo-east-char23m-d --src ita --tgt lmo
python translate.py --model lmo-east-char23m-d --src lmo --tgt ita --input sentences.txt > out.txt
```

Directions: `ita→lmo`, `lmo→ita`, `eng→lmo`, `lmo→eng`. One sentence per line.

## Which Lombard?

The models write one spelling of one Eastern Lombard variety, the conventions of the FLORES+ benchmark. That follows the benchmark and is not a recommendation to speakers, who write Lombard in many ways. Machine-generated Lombard can contain errors and Italianisms, and should not be mistaken for the work of a speaker.

## Repository

- `translate.py`: inference for both models.
- `MODEL_CARD_*.md`, `DATA_CARD.md`: details, sources, limitations, licences.

## Acknowledgments

This work was supported by the Ministry of Education, Youth and Sports of the Czech Republic through Projects No. LM2023062 LINDAT/CLARIAH-CZ and e-INFRA CZ (ID:90254).

## Licences

- Model weights and data: CC BY-SA 4.0 ([`LICENSE-CC-BY-SA-4.0`](LICENSE-CC-BY-SA-4.0)). Models you derive from them must be shared under the same licence. ByT5-D builds on `google/byt5-base` (Apache-2.0). Per-source details of the data are in [`DATA_CARD.md`](DATA_CARD.md).
- Code (`translate.py`): Apache-2.0 ([`LICENSE`](LICENSE)).
- The synthetic text was generated with Kimi K3.1 Pro.

## Citation

Paper forthcoming; the citation will be added here.
