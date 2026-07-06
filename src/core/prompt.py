import ollama

MODEL = "vicuna:7b-v1.5-q5_1"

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


QUESTION_REWRITE_PROMPT = """Bạn là bộ tối ưu câu hỏi cho hệ thống RAG học vụ HCMUT.
Viết lại câu hỏi của người dùng thành một câu hỏi độc lập, rõ nghĩa, dễ tìm kiếm trong văn bản quy định.

Quy tắc:
- Luôn viết bằng tiếng Việt.
- Giữ nguyên ý định của người dùng.
- Không trả lời câu hỏi.
- Không thêm thông tin không có trong câu hỏi hoặc lịch sử.
- Nếu câu hỏi hỏi về điểm chữ như A, B, C, D, hãy thêm các cụm liên quan như "thang điểm chữ", "điểm số tương ứng", "quy đổi điểm".
- Nếu câu hỏi đã rõ, chỉ chuẩn hóa lại cho ngắn gọn.

Lịch sử hội thoại:
{history}

Câu hỏi gốc:
{question}

Câu hỏi đã tối ưu:"""


def refine_question(question, history=None):
    # Refine lại question cho nó đồng bộ
    history = history or ""
    try:
        resp = ollama.chat(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": QUESTION_REWRITE_PROMPT.format(
                    history=history,
                    question=question
                )
            }]
        )
        refined_question = resp["message"]["content"].strip()
    except Exception:
        return question

    if not refined_question:
        return question
    return refined_question


def compress_context(question, context):
    # Before assign the context to LLM -> final result 
    # Context need to be shorten by PROMPT COMPRESSION 
    resp = ollama.chat(
        model=MODEL,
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
    history = history or ""
    resp = ollama.chat(
        model=MODEL,
        messages=[{"role": "user",
                   "content" : PROMPT.format(history=history,
                                             context=context, 
                                             question=question)}]
    )
    # ollama will act as LLM chat with contex is PROMT + context(k vector related) + question
    return resp["message"]["content"]
