# PacìMT data card: Eastern Lombard parallel data, v1.0

Three files of parallel text between Eastern Lombard (Bergamasque and Brescian; ISO 639-3 `lmo`) and Italian, most of them also with English. They are the training data of the released models, apart from the parts we may not redistribute (see *What is not included*).

| File | Records | Lombard side | Italian side | English side |
|---|---:|---|---|---|
| `lmo-east-gold-public.jsonl.gz` | 2,221 | human (historical texts) | human | human (Gospel only) |
| `lmo-east-kimi-itwiki.jsonl.gz` | 199,888 | **synthetic** (Kimi K3.1 Pro) | human (Italian Wikipedia) | machine (Opus-MT) |
| `lmo-east-kimi-bt.jsonl.gz` | 24,782 | human (web text, Wikipedia) | **synthetic** (Kimi K3.1 Pro) | machine (Opus-MT, from the Italian) |

Every line is one JSON object, UTF-8, NFC. Fields: `id`, `lmo`, `ita`, `eng` (`null` when absent); the gold file adds `source` and `variety`, the Wikipedia file adds `wiki_title`.

## 1. `lmo-east-gold-public.jsonl.gz`: human-made pairs

| `source` | Records | Origin |
|---|---:|---|
| `gospel_bg_1860` | 1,069 verses | Lombard: P. Locatelli, *Il Vangelo di S. Matteo volgarizzato in dialetto bergamasco* (London, 1860), from [Wikisource](https://it.wikisource.org/wiki/Il_Vangelo_di_S._Matteo_volgarizzato_in_dialetto_bergamasco); missing verses added by hand. Italian and English: [Open Translation Bible](https://openbible.uk) (CC BY-SA 4.0). `id` = `gospel_mt:<chapter>.<verse>`. |
| `tiraboschi_sayings_bg` | 710 | A. Tiraboschi, *Raccolta di proverbi bergamaschi* (Bergamo, 1875), partial transcription on [Wikisource](https://it.wikisource.org/wiki/Raccolta_di_proverbi_bergamaschi). |
| `sayings_bs_web` | 442 | Traditional Brescian sayings with Italian glosses, from the website [*Proverbi di Brescia*](https://www.bresciainvetrina.it/bresciaproverbi01.htm) (pages `bresciaproverbi01.htm` to `bresciaproverbi18.htm`). |

The text is as used in training (whitespace normalised). Verse alignment of the Gospel follows the 1860 edition; a few verses differ in extent from the modern Italian and English.

## 2. `lmo-east-kimi-itwiki.jsonl.gz`: Wikipedia sentences translated by an LLM

- **Italian:** 199,888 sentences from the Italian Wikipedia dump of 2026-02-01: random articles (at most 8 sentences each), sentences of 8–40 words, no markup, deduplicated. Sentences sharing 8 consecutive words with the FLORES+ dev/devtest Italian were removed beforehand. `id` = `itwiki:<page id>:<sentence index>`, `wiki_title` = article title (attribution).
- **Eastern Lombard:** written by Kimi K3.1 Pro (temperature 0) with a one-page grammar card of Eastern Lombard conventions and example fragments retrieved from the gold data (no benchmark sentences). Outputs that copied the Italian input (85) and outputs sharing 8 consecutive words with the FLORES+ Lombard references (27) were removed. On the FLORES+ devtest, this setting scores 57.3 chrF++.
- **English:** translated from the Italian with Opus-MT (`Helsinki-NLP/opus-mt-it-en`).

**This Lombard is machine-generated.** It follows one written convention (that of FLORES+ and the card), contains errors and Italianisms, and must not be used as evidence of how Lombard is spoken or written.

## 3. `lmo-east-kimi-bt.jsonl.gz`: authentic Lombard translated back by an LLM

- **Eastern Lombard:** sentences from the Lombard Wikipedia (via LombardoGraphia) and from web corpora labelled as Lombard (HPLT 3.0, Glot500-c, CulturaX), filtered by our language classifier and for repetitive bot-generated text; sentences with Emilian-only letters (ś ṅ ṿ ż ẓ) removed. `id` = `pool:<number>`.
- **Italian:** Kimi K3.1 Pro, zero-shot, temperature 0. **English:** Opus-MT, from Kimi's Italian.

Known issues: the Lombard side is web text, with some noise (coordinates, fragments, cut-off sentences) and spellings of many writers. Our classifier with Emilian and Piedmontese classes flags 5.8% of the training pairs as not Lombard (mostly Emilian); allowing for its error rate, about 4–5% are probably other varieties. Rights in the original web text remain with its authors; see *Takedown*.

## What is not included

- **Dictionary pairs** (about 75,000 word and phrase entries from a Bergamasque and a Brescian dictionary), 97% of the gold training pairs, because the dictionaries may be protected.
- The pretraining text (Lombard and neighbouring languages, about 490k lines).
- The FLORES+ Eastern Lombard benchmark: get it from the [FLORES+ repository](https://huggingface.co/datasets/openlanguagedata/flores_plus).

## Licence

- `lmo-east-gold-public` and `lmo-east-kimi-itwiki`: **CC BY-SA 4.0**, as required by the Open Translation Bible and Wikipedia text they contain. The 19th-century Lombard texts are in the public domain.
- `lmo-east-kimi-bt`: **CC BY-SA 4.0** for our contribution (selection, Italian and English translations). The Lombard sentences come from third-party web pages, whose rights remain with their authors; they are shared for research, as in the corpora they come from.
- The synthetic sides were generated with Kimi K3.1 Pro.

## Takedown

If you hold rights in any text here and want it removed, open an issue or write to e.signoroni@mail.muni.cz. We will remove it in the next version.
