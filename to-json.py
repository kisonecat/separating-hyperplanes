#!/usr/bin/env python3
import numpy as np
import json
import sys
from pathlib import Path

def main(npz_path='bert_embeddings_5to8.npz'):
    data = np.load(npz_path)
    words = data['words']               # shape (N,)
    embs  = data['embeddings']          # shape (N, D), dtype float32

    out_dir = Path('.')
    # 1) words.json
    with (out_dir / 'words.json').open('w', encoding='utf-8') as f:
        json.dump(words.tolist(), f, ensure_ascii=False)

    # 2) embeddings.bin
    #   flatten row-major, little-endian float32
    embs32 = embs.astype('<f4')
    with (out_dir / 'embeddings.bin').open('wb') as f:
        f.write(embs32.tobytes())

    # 3) meta.json
    meta = {"num_words": len(words), "dim": embs.shape[1]}
    with (out_dir / 'meta.json').open('w', encoding='utf-8') as f:
        json.dump(meta, f)

    print(f"Wrote {len(words)} words → words.json, embeddings.bin, meta.json")

if __name__ == '__main__':
    main(*sys.argv[1:])

