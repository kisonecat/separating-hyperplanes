from wordfreq import top_n_list
from transformers import AutoTokenizer, AutoModel
import torch
import numpy as np
from better_profanity import profanity

profanity.load_censor_words()
profanity.add_censor_words(['ukraine', 'syria', 'isis', 'racist','disney','pope','sucks','breast','turkish'])


# 1) Get the top 50 000 English words, then filter to length 5–8
common_words = [
    w for w in top_n_list("en", 5_000)
    if 4 <= len(w) <= 8 and not profanity.contains_profanity(w) and not ("'" in w)
]

# 2) Load BERT
tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased')
model     = AutoModel.from_pretrained('bert-base-uncased')
model.eval()

# 3) Embed in batches (mean‐pooling subtoken embeddings, ignoring [CLS]/[SEP])
batch_size = 128
embs = []

with torch.no_grad():
    for i in range(0, len(common_words), batch_size):
        batch = common_words[i:i+batch_size]
        inputs = tokenizer(batch, padding=True, truncation=True, return_tensors='pt')
        out = model(**inputs).last_hidden_state             # (B, L, H)
        mask = (inputs.input_ids != tokenizer.cls_token_id) & (inputs.input_ids != tokenizer.sep_token_id)
        summed = (out * mask.unsqueeze(-1)).sum(dim=1)      # sum over tokens
        lengths = mask.sum(dim=1).unsqueeze(-1)             # #subtokens per word
        mean_pooled = summed / lengths                      # (B, H)
        embs.append(mean_pooled)

embs = torch.cat(embs, dim=0)     # (N, H)
embs = embs.cpu().numpy()         # to numpy

# 4) Save everything to one file for fast reload
#    - words: 1D array of dtype <U8
#    - embeddings: 2D float32 array (N×768)
np.savez_compressed(
    'bert_embeddings_5to8.npz',
    words=np.array(common_words, dtype=f'<U{max(map(len,common_words))}'),
    embeddings=embs.astype(np.float32)
)

print("Saved",len(common_words),"words")
