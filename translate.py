#!/usr/bin/env python3
"""Translate with the released Eastern Lombard models.

    python translate.py --model lmo-east-char23m-d --src ita --tgt lmo < input.txt > output.txt
    echo "Il gatto dorme sul divano." | python translate.py --model lmo-east-byt5-d --src ita --tgt lmo

Languages: ita (Italian), eng (English), lmo (Eastern Lombard). Supported directions:
ita->lmo, lmo->ita, eng->lmo, lmo->eng. One sentence per input line, one translation per output line.
The defaults reproduce the settings behind the reported scores (beam 5; ByT5 in bfloat16 on GPU).
"""
import argparse, json, os, sys
from pathlib import Path

import torch

NAMES = {"ita": "Italian", "eng": "English", "lmo": "Eastern Lombard"}
TAGS = {"lmo": "<2lmo>", "ita": "<2ita>", "eng": "<2eng>"}
DIRECTIONS = {("ita", "lmo"), ("lmo", "ita"), ("eng", "lmo"), ("lmo", "eng")}


def char_tokenizer(model_dir):
    import sentencepiece as spm
    from transformers import PreTrainedTokenizer

    class CharTokenizer(PreTrainedTokenizer):
        """SentencePiece character model; ids 0-6 = <pad> <unk> <s> </s> <2lmo> <2ita> <2eng>."""
        def __init__(self, sp_model_path, **kw):
            self.sp = spm.SentencePieceProcessor()
            self.sp.load(str(sp_model_path))
            super().__init__(bos_token="<s>", eos_token="</s>", unk_token="<unk>", pad_token="<pad>",
                             additional_special_tokens=list(TAGS.values()), **kw)

        @property
        def vocab_size(self):
            return self.sp.get_piece_size()

        def _tokenize(self, text):
            return self.sp.encode(text, out_type=str)

        def _convert_token_to_id(self, token):
            return self.sp.piece_to_id(token)

        def _convert_id_to_token(self, index):
            return self.sp.id_to_piece(index)

        def convert_tokens_to_string(self, tokens):
            return self.sp.decode(tokens)

        def get_vocab(self):
            return {self.sp.id_to_piece(i): i for i in range(self.vocab_size)}

    return CharTokenizer(Path(model_dir) / "sp_unigram.model")


def load(model_dir, device):
    model_dir = Path(model_dir)
    meta = json.loads((model_dir / "release_meta.json").read_text())
    if meta["family"] == "byt5":
        from peft import PeftModel
        from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
        # As in our evaluation: bfloat16 on GPU, float32 on CPU
        dtype = torch.bfloat16 if str(device).startswith("cuda") else torch.float32
        tok = AutoTokenizer.from_pretrained(model_dir / "base")
        base = AutoModelForSeq2SeqLM.from_pretrained(model_dir / "base", dtype=dtype)
        model = PeftModel.from_pretrained(base, model_dir / "adapter").merge_and_unload()
    else:
        from transformers import BartForConditionalGeneration
        tok = char_tokenizer(model_dir)
        model = BartForConditionalGeneration.from_pretrained(model_dir)
    return meta, tok, model.to(device).eval()


@torch.no_grad()
def translate(lines, meta, tok, model, src, tgt, batch_size, num_beams, device):
    out = []
    for i in range(0, len(lines), batch_size):
        batch = lines[i:i + batch_size]
        if meta["family"] == "byt5":
            prompts = [f"Translate {NAMES[src]} to {NAMES[tgt]}: {t}" for t in batch]
            enc = tok(prompts, return_tensors="pt", padding=True, truncation=True, max_length=meta["max_length"]).to(device)
            gen = model.generate(**enc, max_new_tokens=meta["max_length"], num_beams=num_beams)
            out += tok.batch_decode(gen, skip_special_tokens=True)
        else:
            prompts = [f"{TAGS[tgt]} {t}" for t in batch]
            enc = tok(prompts, return_tensors="pt", padding=True, truncation=True, max_length=meta["max_length"]).to(device)
            gen = model.generate(**enc, decoder_start_token_id=model.config.decoder_start_token_id,
                                 num_beams=num_beams, max_length=meta["max_length"], length_penalty=1.0,
                                 repetition_penalty=meta["repetition_penalty"], early_stopping=True)
            dec = tok.batch_decode(gen, skip_special_tokens=True)
            out += [d.replace("<2lmo>", "").replace("<2ita>", "").replace("<2eng>", "").strip() for d in dec]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, help="unpacked model folder (lmo-east-byt5-d or lmo-east-char23m-d)")
    ap.add_argument("--src", required=True, choices=NAMES)
    ap.add_argument("--tgt", required=True, choices=NAMES)
    ap.add_argument("--input", default="-", help="text file, one sentence per line (default: stdin)")
    ap.add_argument("--batch_size", type=int, default=None, help="default: 8 for ByT5, 16 for the character model")
    ap.add_argument("--num_beams", type=int, default=5)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    a = ap.parse_args()
    if (a.src, a.tgt) not in DIRECTIONS:
        ap.error(f"unsupported direction {a.src}->{a.tgt}; use one of {sorted(DIRECTIONS)}")
    meta, tok, model = load(a.model, a.device)
    bs = a.batch_size or (8 if meta["family"] == "byt5" else 16)
    f = sys.stdin if a.input == "-" else open(a.input, encoding="utf-8")
    lines = [l.rstrip("\n").strip() for l in f]
    for t in translate(lines, meta, tok, model, a.src, a.tgt, bs, a.num_beams, a.device):
        print(t)


if __name__ == "__main__":
    main()
