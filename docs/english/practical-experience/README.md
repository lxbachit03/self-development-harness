# English Practical Experience

Nơi lưu trữ và đúc kết các bài học, trải nghiệm thực tế từ các tình huống giao tiếp tiếng Anh hàng ngày (chat Slack/Teams, viết ticket, email trao đổi với đối tác quốc tế, báo cáo lỗi kỹ thuật...).

Mục tiêu: Chuyển hóa tiếng Anh từ "dịch thô theo tư duy tiếng Việt" sang "chuẩn xác, tự nhiên (natural & fluent) theo phong cách bản xứ".

---

## 📌 Quy Tắc Quản Lý & Lưu Trữ (Rules)

### Quy tắc 1: Định dạng đặt tên file (Naming Convention)
Mỗi tài liệu trải nghiệm thực tế phải tuân thủ format đặt tên:
```text
{DD}-{MM}-*.md
```
* **`{DD}`**: Ngày diễn ra các tình huống giao tiếp (ví dụ: `21`).
* **`{MM}`**: Tháng (ví dụ: `09`).
* **`*`**: Tên mô tả ngắn gọn nội dung/ngữ cảnh chính bằng tiếng Anh (ví dụ: `payment-testing-and-support`).
* *Ví dụ*: `21-09-payment-testing-and-support.md`.

---

### Quy tắc 2: Cấu trúc ghi chép bài học (Content Structure)
Mỗi case giao tiếp được ghi lại bắt buộc phải có đầy đủ 4 phần:
1. ❌ **Câu gốc (Original)**: Câu người học tự viết hoặc dự định gửi.
2. 🔍 **Lỗi Grammar & Điểm chưa tự nhiên (Analysis)**:
   * Chỉ rõ lỗi ngữ pháp (chia thì, từ loại, mạo từ, giới từ, hòa hợp chủ-vị).
   * Phân tích các điểm dịch "word-by-word" từ tiếng Việt (Vietglish traps) hoặc cụm từ bị lặp nghĩa thừa (redundancy).
3. ✅ **Gợi ý viết lại (Rewrites)**:
   * **Option 1**: Chuẩn văn phong công việc/chuyên môn (Khuyên dùng).
   * **Option 2**: Ngắn gọn, hiện đại cho kênh chat nhanh (Slack/Teams).
   * **Option 3**: Sát với cấu trúc gốc nhất nhưng đã chuẩn hóa ngữ pháp.
4. 💡 **Cụm từ hay nên bỏ túi (Key Chunks & Collocations)**:
   * Rút ra các khối từ (lexical chunks) và cụm cố định (collocations) để áp dụng cho các tình huống tương tự.

---

### Quy tắc 3: Cập nhật thời gian thực & Tách theo ngày (Real-time & Daily Separation)
* **Cập nhật real-time**: AI Agent phải cập nhật các case thực tế vào tài liệu ngay trong phiên làm việc (real-time) khi được người dùng yêu cầu hoặc sau khi hoàn thành chuỗi phân tích.
* **Tách file theo ngày**: Vì một session làm việc có thể kéo dài qua nhiều ngày khác nhau, **mỗi khi bước sang ngày mới (theo mốc thời gian local time), AI Agent phải tự động tạo một file mới** theo format `{DD}-{MM}-*.md` cho ngày hôm đó, tuyệt đối không dồn nội dung của ngày mới vào file của ngày cũ.

---

### Quy tắc 4: Đối chiếu kiến thức & Ghi nhận thiếu sót (Cross-referencing & Lacking Knowledge)
Khi phân tích lỗi ngữ pháp trong câu của người học:
* 🔗 **Kiến thức ĐÃ CÓ trong repo**: AI Agent phải chèn **back-link** dẫn trực tiếp đến bài học tương ứng trong `docs/english/` (ví dụ: bài học 12 thì tại `../tenses/.../README.md` hoặc các mindsets tại `../mindsets/...`).
* 📋 **Kiến thức CHƯA CÓ trong repo**: AI Agent phải tự động ghi nhận chủ điểm ngữ pháp đó vào file [lacking-knowledge.md](lacking-knowledge.md) kèm link bài viết thực tế phát hiện lỗi, để làm backlog cho các phiên audit và xây dựng bài học mới trong tương lai.

---

## 📚 Danh Mục Trải Nghiệm Thực Tế (Index)

| STT | File | Mốc ngày | Ngữ cảnh & Chủ đề |
| :--- | :--- | :--- | :--- |
| 1 | [21-09-payment-testing-and-support.md](21-09-payment-testing-and-support.md) | 21/09/2026 | Báo lỗi ví/thanh toán, hỏi cách troubleshoot, thử nghiệm với Wallet ID khác nhau và xin dữ liệu thẻ test ban đầu. |
| 2 | [22-09-sandbox-currencies-and-3ds-request.md](22-09-sandbox-currencies-and-3ds-request.md) | 22/09/2026 | Test tiền tệ Sandbox, yêu cầu bật bảo mật 3DS trên môi trường Production cho merchant, và xử lý hiểu nhầm. |
| 3 | [23-09-3ds-troubleshooting-and-api-fields.md](23-09-3ds-troubleshooting-and-api-fields.md) | 23/09/2026 | Debug lỗi 3DS không kích hoạt, tuân thủ bảo mật thẻ PCI (chỉ gửi 4 số cuối), xóa cache, và giải nghĩa các trường API payload/headers. |
| 4 | [24-09-worldpay-schema-error.md](24-09-worldpay-schema-error.md) | 24/09/2026 | Báo lỗi schema Worldpay sau khi submit OTP và xác minh phạm vi ảnh hưởng tới môi trường Production. |
| 5 | [25-09-eta-follow-up.md](25-09-eta-follow-up.md) | 25/09/2026 | Follow-up tiến độ xử lý và lịch sự hỏi xin mốc thời gian hoàn thành (ETA) trước thứ Hai tuần tới. |
| ⭐ | **[lacking-knowledge.md](lacking-knowledge.md)** | *Backlog* | **Bảng theo dõi các lỗ hổng kiến thức ngữ pháp cần bổ sung bài học trong repo.** |
