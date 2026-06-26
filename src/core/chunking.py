# Chunking with 1000 word and 200 overlap -> not missing between 2 different parts
def chunk_text(text, size = 1000, overlap= 200):
    paras = [p.strip() for p in text.split("\n") if p.strip()]
    # Split the text with \n and each param will be reached via strip()
    chunks, cur = [], ""

    for p in paras:
        if len(cur) + len(p) + 1 <= size:
            cur += p + "\n"
        else:
            if cur:
                chunks.append(cur.strip())
            cur = (cur[-overlap:] + p + "\n") if overlap else (p + "\n")
    # cur + p whenever len(cur + p + 1) < size
    # if not then -> reach max size -> add to chunk
    # chunk add -> need a new cur = old cur[-overlap] + p (not lose the p when the size is full)
    if cur.strip():
        chunks.append(cur.strip())
    return chunks   