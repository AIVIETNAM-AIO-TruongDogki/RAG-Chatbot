import ollama

PROMPT = """Bạn là trợ lý hỏi đáp. Dùng các đoạn ngữ cảnh dưới đây để trả lời câu hỏi.
Nếu ngữ cảnh không có thông tin, hãy nói là bạn không biết, đừng bịa.
Trả lời ngắn gọn, chính xác, bằng tiếng Việt.

Ngữ cảnh:
{context}

Câu hỏi: {question}

Trả lời:"""

def rag_answering(question, context, k = 4):
    resp = ollama.chat(
        model="vicuna:7b-v1.5-q5_1",
        messages=[{"role": "user",
                   "content" : PROMPT.format(context=context, question=question)}]
    )
    # ollama will act as LLM chat with contex is PROMT + context(k vector related) + question
    return resp["message"]["content"]