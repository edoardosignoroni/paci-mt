# PacìMT v1.0: Eastern Lombard translation models and data

First release of the PacìMT models and data. The accompanying paper is forthcoming.

**Models** (CC BY-SA 4.0; Italian/English ↔ Eastern Lombard; chrF++ on FLORES+ devtest, Italian → Eastern Lombard)
- `lmo-east-char23m-d.tar.gz`: 23M-parameter character model, 58.4.
- `lmo-east-byt5-d.tar`: 582M ByT5 (pretrained base + LoRA adapter), 60.2.

Both beat the Kimi K3.1 Pro setup that wrote their training data (57.3). Use them with `translate.py` (see README).

**Data** (JSONL, gzipped; CC BY-SA 4.0)
- `lmo-east-gold-public.jsonl.gz`: 2,221 human-made pairs: the 1860 Bergamasque Gospel of Matthew with Italian and English, Bergamasque and Brescian sayings.
- `lmo-east-kimi-itwiki.jsonl.gz`: 199,888 Italian Wikipedia sentences with Kimi's Eastern Lombard translation and Opus-MT English.
- `lmo-east-kimi-bt.jsonl.gz`: 24,782 authentic Eastern Lombard sentences with Kimi's Italian translation and Opus-MT English.

The dictionary pairs used in training are not included. Details, sources and known issues are in `DATA_CARD.md`.

Verify downloads with `sha256sum -c SHA256SUMS`.
