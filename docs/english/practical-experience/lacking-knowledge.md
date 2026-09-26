# Lacking Knowledge — Danh Sách Kiến Thức Ngữ Pháp Cần Bổ Sung

> **Mục đích**: Bảng theo dõi (backlog) các chủ điểm ngữ pháp và quy tắc ngôn ngữ mà người học bị sai trong thực tế giao tiếp, nhưng trong repo `self-development-harness` **chưa có bài học hoặc tài liệu lý thuyết tương ứng**.  
> **Hướng xử lý (Audit)**: Dùng làm nguồn để AI agent tạo bài học mới trong các session cải tiến (`improve-self-development-harness`).

---

## 📊 Bảng Tổng Hợp Kiến Thức Cần Học (Grammar Backlog)

| STT | Chủ điểm ngữ pháp | Lỗi thực tế gặp phải | File phát hiện | Mức độ ưu tiên | Trạng thái |
| :---: | :--- | :--- | :--- | :---: | :---: |
| 1 | **Động từ khiếm khuyết (Modal Verbs + V-bare)** | *"Will this happened...?"* ➔ sau `will` phải là V nguyên mẫu `will this happen` | [24-09](24-09-worldpay-schema-error.md) | 🔴 Cao | ⏳ Cần tạo bài học |
| 2 | **Tính từ vs. Trạng từ (Adjective vs. Adverb)** | *"worked good"* ➔ bổ nghĩa cho động từ phải dùng trạng từ: `worked well / worked properly` | [23-09](23-09-3ds-troubleshooting-and-api-fields.md) | 🔴 Cao | ⏳ Cần tạo bài học |
| 3 | **Từ loại & Tính từ phân từ (Word Form & Participles)** | *"success transaction"* ➔ `successful transactions`; *"making you confuse"* ➔ `make you confused` | [22-09](22-09-sandbox-currencies-and-3ds-request.md) | 🔴 Cao | ⏳ Cần tạo bài học |
| 4 | **Phân biệt `Let's` vs `Let us` vs `Lets`** | *"lets us try"* và *"Let's me confirm"* ➔ nhầm lẫn tai hại giữa lời rủ rê, xin phép và chia động từ ngôi 3 | [21-09](21-09-payment-testing-and-support.md), [22-09](22-09-sandbox-currencies-and-3ds-request.md) | 🔴 Cao | ⏳ Cần tạo bài học |
| 5 | **Liên từ tương quan (Correlative Conjunctions)** | *"either ... nor"* ➔ chỉ có `either ... or` hoặc `neither ... nor` | [23-09](23-09-3ds-troubleshooting-and-api-fields.md) | 🟡 Trung bình | ⏳ Cần tạo bài học |
| 6 | **Giới từ trong môi trường phần mềm & hệ thống** | *"on sandbox environment"* ➔ `in the sandbox environment`; *"add card into account"* ➔ `add to account` | [21-09](21-09-payment-testing-and-support.md), [23-09](23-09-3ds-troubleshooting-and-api-fields.md) | 🟡 Trung bình | ⏳ Cần tạo bài học |
| 7 | **Mạo từ & Danh từ đếm được (Articles & Countable Nouns)** | *"with different wallet ID"* ➔ `a different wallet ID`; *"Any solution"* ➔ `Any solutions` | [21-09](21-09-payment-testing-and-support.md) | 🟡 Trung bình | ⏳ Cần tạo bài học |
| 8 | **Lỗi 2 động từ chính & Câu ghép (Run-on & Double Verbs)** | *"there is something went wrong"* ➔ `something went wrong`; câu ghép thiếu liên từ nối | [22-09](22-09-sandbox-currencies-and-3ds-request.md), [24-09](24-09-worldpay-schema-error.md) | 🟡 Trung bình | ⏳ Cần tạo bài học |
| 9 | **Cấu trúc động từ nguyên mẫu & Giúp đỡ (Verb Complements)** | *"need to re-confuration"* ➔ `need to reconfigure`; *"help us to check"* ➔ `help us check` | [23-09](23-09-3ds-troubleshooting-and-api-fields.md) | 🟢 Cơ bản | ⏳ Cần tạo bài học |
| 10 | **Cấu trúc câu hỏi gián tiếp & Hỏi công dụng** | *"orderReference used for?"* ➔ `what orderReference is used for` | [23-09](23-09-3ds-troubleshooting-and-api-fields.md) | 🟢 Cơ bản | ⏳ Cần tạo bài học |

---

## 📝 Chi Tiết Từng Chủ Điểm Cần Xây Dựng

### 1. Động từ khiếm khuyết (Modal Verbs: will, can, could, should, must)
* **Quy tắc cốt lõi**: `Modal Verb + Bare Infinitive` (động từ nguyên thể không chia, không thêm -s/es/ed).
* **Bẫy phổ biến**: Nghĩ về hành động tương lai hoặc giả định rồi chia động từ ở quá khứ: ❌ *"Will it happened?"* ➔ ✅ *"Will it happen?"*.

### 2. Phân biệt Tính từ (Adjective) & Trạng từ (Adverb)
* **Quy tắc cốt lõi**:
  * Tính từ bổ nghĩa cho danh từ (*a successful transaction*).
  * Trạng từ bổ nghĩa cho động từ, tính từ khác hoặc cả câu (*it worked properly / well*).
* **Bẫy phổ biến**: Dùng tính từ `good` để bổ nghĩa cho động từ hành động `work` (❌ *"worked good"* ➔ ✅ *"worked well / properly"*).

### 3. Phân biệt `Let's` vs `Let us` vs `Lets`
* **`Let's`** = *Let us* (rút gọn) = "Chúng ta hãy..." (rủ rê cùng làm, ví dụ: *Let's test this*).
* **`Let us`** = "Hãy để cho chúng tôi..." (xin phép, đề nghị đối phương cho phép mình làm gì).
* **`Lets`** = động từ *let* chia ngôi thứ ba số ít (ví dụ: *The system lets users pay via Apple Pay*).
* **Bẫy phổ biến**: ❌ *lets us try*, ❌ *Let's me confirm*.

### 4. Giới từ chuyên dụng trong IT & Thanh Toán
* Môi trường hệ thống: **`in Sandbox`**, **`in Production`**, **`in the test environment`** (dùng `IN`, không dùng *on*).
* Hành động với tài khoản: **`add [card/money] TO [account/wallet]`** (dùng `TO`, không dùng *into*).
* Nguồn phản hồi: **`response FROM [API/Endpoint]`** (dùng `FROM`, không dùng *of*).
