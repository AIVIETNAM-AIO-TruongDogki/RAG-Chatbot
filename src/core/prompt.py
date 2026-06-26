import ollama

PROMPT = """Bạn là trợ lý hỏi đáp. Dùng các đoạn ngữ cảnh dưới đây để trả lời câu hỏi.
Nếu ngữ cảnh không có thông tin, hãy nói là bạn không biết, đừng bịa.
Trả lời ngắn gọn, chính xác, bằng tiếng Việt.

Lịch sử hội thoại:
{history}

Ngữ cảnh:
{context}

Câu hỏi: {question}

Trả lời:"""

COMPRESSION_PROMPT = """Bạn là bộ lọc ngữ cảnh cho hệ thống RAG.
Chỉ giữ lại thông tin trong ngữ cảnh có liên quan trực tiếp đến câu hỏi.
Tóm tắt ngắn gọn bằng tiếng Việt.
Không thêm kiến thức ngoài ngữ cảnh.
Nếu ngữ cảnh không có thông tin liên quan, trả lời đúng: KHONG_CO_THONG_TIN

Ngữ cảnh:
{context}

Câu hỏi: {question}

Ngữ cảnh đã nén:"""


def compress_context(question, context):
    # Before assign the context to LLM -> final result 
    # Context need to be shorten by PROMPT COMPRESSION
    resp = ollama.chat(
        model="vicuna:7b-v1.5-q5_1",
        messages=[{
            "role": "user",
            "content": COMPRESSION_PROMPT.format(
                context=context,
                question=question
            )
        }]
    )
    return resp["message"]["content"]


def rag_answering(question, context, history=None, k = 4):
    resp = ollama.chat(
        model="vicuna:7b-v1.5-q5_1",
        messages=[{"role": "user",
                   "content" : PROMPT.format(history=history,
                                             context=context, 
                                             question=question)}]
    )
    # ollama will act as LLM chat with contex is PROMT + context(k vector related) + question
    return resp["message"]["content"]
