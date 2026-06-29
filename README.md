# RAG Chatbot - HCMUT Academic QA

Chatbot hỏi đáp học vụ HCMUT-VNU được xây dựng theo kiến trúc RAG
(Retrieval-Augmented Generation). Hệ thống đọc các file PDF trong thư mục
`data/`, tạo embedding, lưu vào ChromaDB và truy xuất các đoạn liên quan để
trả lời câu hỏi của người dùng bằng tiếng Việt.

## Chức năng chính

- Đọc tài liệu học vụ từ file PDF.
- Tách văn bản thành các chunk nhỏ để truy xuất.
- Tạo embedding bằng model `bge-m3` thông qua Ollama.
- Lưu vector vào ChromaDB để tái sử dụng sau khi khởi động lại app.
- Truy xuất các chunk liên quan nhất với câu hỏi của người dùng.
- Tinh chỉnh câu hỏi trước khi retrieve để tăng khả năng tìm đúng ngữ cảnh.
- Tạo câu trả lời bằng model `vicuna:7b-v1.5-q5_1`.
- Giao diện chat đơn giản bằng Streamlit.

## Pipeline RAG

```text
PDF files
   |
   v
PdfReader
   |
   |-- Đọc từng file PDF
   |-- Tách text theo từng trang
   |-- Lưu metadata: source, page
   v
Chunking
   |
   |-- Chia text thành các đoạn nhỏ
   |-- Giữ overlap để tránh mất ngữ cảnh giữa hai chunk
   v
Embedding
   |
   |-- Dùng Ollama model bge-m3
   |-- Chuyển mỗi chunk thành vector
   v
ChromaDB
   |
   |-- Lưu documents
   |-- Lưu embeddings
   |-- Lưu metadatas
   v
User Question
   |
   v
Question Refinement
   |
   |-- Viết lại câu hỏi rõ hơn
   |-- Thêm từ khóa liên quan nếu câu hỏi quá ngắn
   v
Retrieval
   |
   |-- Embed câu hỏi đã tinh chỉnh
   |-- Tìm top-k chunk gần nhất trong ChromaDB
   v
Prompt
   |
   |-- Gom history
   |-- Gom retrieved context
   |-- Gom câu hỏi gốc
   v
LLM Answer
   |
   v
Streamlit Chat UI
```

## Cấu trúc thư mục

```text
.
├── app.py
├── README.md
├── requirements.txt
├── data/
│   └── *.pdf
├── chroma_db/
└── src/
    ├── chatbot.py
    └── core/
        ├── chunking.py
        ├── embedding.py
        ├── input_processing.py
        ├── prompt.py
        └── retrieval.py
```

## Vai trò các file

- `app.py`: giao diện Streamlit, hiển thị chat và nhận input từ người dùng.
- `src/chatbot.py`: điều phối toàn bộ pipeline RAG.
- `src/core/input_processing.py`: đọc PDF, tách nội dung theo trang, tạo metadata.
- `src/core/chunking.py`: chia văn bản thành các chunk có overlap.
- `src/core/embedding.py`: gọi Ollama để tạo embedding bằng `bge-m3`.
- `src/core/retrieval.py`: tìm các chunk liên quan trong ChromaDB.
- `src/core/prompt.py`: chứa prompt trả lời, prompt nén ngữ cảnh và prompt tinh chỉnh câu hỏi.
- `chroma_db/`: nơi ChromaDB lưu vector local.

## Cài đặt

Tạo môi trường ảo:

```bash
python -m venv venv
source venv/bin/activate
```

Cài dependencies:

```bash
pip install -r requirements.txt
```

Cài và chạy Ollama, sau đó tải các model cần dùng:

```bash
ollama pull bge-m3
ollama pull vicuna:7b-v1.5-q5_1
```

## Chạy ứng dụng

Đặt các file PDF vào thư mục `data/`, sau đó chạy:

```bash
streamlit run app.py
```

Nếu gặp lỗi `inotify watch limit reached` trên Linux, có thể chạy:

```bash
streamlit run app.py --server.fileWatcherType none
```

## Cách hệ thống hoạt động

Lần đầu khởi động, chatbot sẽ đọc các PDF trong `data/`, chunk nội dung, tạo
embedding và lưu vào collection `rag` trong ChromaDB. Các lần chạy sau, nếu
collection đã có dữ liệu, hệ thống sẽ dùng lại vector đã lưu thay vì index lại
từ đầu.

Khi người dùng đặt câu hỏi, chatbot sẽ:

1. Lấy lịch sử hội thoại gần nhất.
2. Tinh chỉnh câu hỏi để câu truy vấn rõ nghĩa hơn.
3. Embed câu hỏi đã tinh chỉnh.
4. Truy xuất các chunk liên quan nhất trong ChromaDB.
5. Đưa context, history và câu hỏi gốc vào prompt.
6. Gọi LLM để tạo câu trả lời bằng tiếng Việt.

## Lưu ý khi cập nhật tài liệu

Nếu thay đổi file PDF, chunk size, metadata hoặc logic embedding, cần rebuild
vector database. Cách đơn giản khi phát triển là đổi tên collection trong
`src/chatbot.py`, ví dụ từ `rag` sang `rag_v2`, hoặc xóa thư mục `chroma_db/`
rồi chạy lại app.

## Hướng phát triển tiếp theo

- Làm sạch text PDF tốt hơn để loại bỏ số trang, header/footer và ký tự lỗi.
- Chunk theo cấu trúc điều/khoản thay vì chỉ theo độ dài ký tự.
- Hiển thị nguồn trả lời gồm tên file và số trang trên giao diện.
- Thêm nút rebuild vector database trong Streamlit.
- Thêm nút xóa lịch sử chat.
- Thử model instruction mới hơn nếu cần khả năng bám prompt tiếng Việt tốt hơn.
