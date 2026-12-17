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
| 7 | **Mạo từ & Lượng từ (Articles & Quantifiers: a few vs few)** | *"with different wallet ID"* ➔ `a different wallet ID`; *"wait few minutes"* ➔ `wait a few minutes`; *"Any solution"* ➔ `Any solutions` | [21-09](21-09-payment-testing-and-support.md), [28-09](28-09-unlimit-prod-currency-errors.md) | 🟡 Trung bình | ⏳ Cần tạo bài học |
| 8 | **Lỗi 2 động từ chính & Câu ghép (Run-on & Double Verbs)** | *"there is something went wrong"* ➔ `something went wrong`; câu ghép thiếu liên từ nối | [22-09](22-09-sandbox-currencies-and-3ds-request.md), [24-09](24-09-worldpay-schema-error.md) | 🟡 Trung bình | ⏳ Cần tạo bài học |
| 9 | **Cấu trúc động từ nguyên mẫu & Giúp đỡ (Verb Complements)** | *"need to re-confuration"* ➔ `need to reconfigure`; *"help us to check"* ➔ `help us check` | [23-09](23-09-3ds-troubleshooting-and-api-fields.md) | 🟢 Cơ bản | ⏳ Cần tạo bài học |
| 10 | **Cấu trúc câu hỏi gián tiếp & Mệnh đề danh ngữ (whether/if)** | *"orderReference used for?"* ➔ `what orderReference is used for`; *"requests sent to one or different"* ➔ `whether requests were sent to...` | [23-09](23-09-3ds-troubleshooting-and-api-fields.md), [28-09](28-09-unlimit-prod-currency-errors.md) | 🟢 Cơ bản | ⏳ Cần tạo bài học |
| 11 | **Đại từ nhân xưng vs. Tính từ sở hữu (`it` vs `its` vs `their`)** | *"it methods"* ➔ đứng trước danh từ để chỉ sở hữu của số nhiều `currencies` phải là `their methods` hoặc `its methods` | [28-09](28-09-unlimit-prod-currency-errors.md) | 🔴 Cao | ⏳ Cần tạo bài học |
| 12 | **Thể bị động trong môi trường kỹ thuật (Passive Voice)** | *"requests sent to"* ➔ `requests were sent to`; dữ liệu/request phải chia bị động | [28-09](28-09-unlimit-prod-currency-errors.md) | 🔴 Cao | ⏳ Cần tạo bài học |
| 13 | **Lỗi sai lệch Chủ ngữ - Thể bị động (Subject - Passive Mismatch)** | *"Tester no longer can be added"* ➔ đối tượng bị add là cái thẻ (`card can be added`), không phải tester (`tester can add`) | [02-10](02-10-sandbox-card-binding-issue.md) | 🔴 Cao | ⏳ Cần tạo bài học |
| 14 | **Cụm từ chuyển ý & Liên từ đối lập (Contrastive Transitions)** | *"On the opposite"* ➔ `Conversely / On the flip side / In contrast` | [18-11](18-11-overpayment-underpayment-webhooks.md) | 🟡 Trung bình | ⏳ Cần tạo bài học |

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

### 5. Đại từ nhân xưng vs. Tính từ sở hữu (`it` vs `its` vs `it's` vs `their`)
* **Quy tắc cốt lõi**:
  * `it`: Đại từ tân ngữ/chủ ngữ (Ví dụ: *We checked it*).
  * `its`: Tính từ sở hữu số ít (Ví dụ: *The error and its cause* — KHÔNG có dấu nháy đơn `'`).
  * `it's`: Dạng viết tắt của *it is* hoặc *it has* (Ví dụ: *It's working*).
  * `their`: Tính từ sở hữu số nhiều (Ví dụ: *currencies and their payment methods*).
* **Bẫy phổ biến**: Dùng đại từ `it` đứng trước danh từ như tính từ sở hữu: ❌ *"it methods"* ➔ ✅ *"their methods"* hoặc *"its methods"*.

### 6. Thể bị động trong ngữ cảnh hệ thống (Passive Voice)
* **Quy tắc cốt lõi**: `S + be + V3/ed` (dùng khi chủ ngữ là dữ liệu, request, transaction được hệ thống hoặc người dùng tác động).
  * Ví dụ: *The request was sent*, *The error was triggered*, *Transactions are processed*.
* **Bẫy phổ biến**: Dùng động từ dạng chủ động hoặc V-ed trơ trọi thiếu `to be`: ❌ *"requests sent to the wallet"* ➔ ✅ *"requests were sent to the wallet"*.

### 7. Lỗi sai lệch Chủ ngữ - Thể bị động (Subject - Passive Mismatch)
* **Quy tắc cốt lõi**: Xác định rõ đâu là chủ thể hành động (Doer) và đâu là đối tượng chịu tác động (Receiver).
  * Doer (Chủ động): `Our tester can no longer add the card`.
  * Receiver (Bị động): `The card can no longer be added`.
* **Bẫy phổ biến**: Do ảnh hưởng cấu trúc câu tiếng Việt ("Cái thẻ này, tester không add được"), người học ghép nhầm: ❌ *"Tester cannot be added"* (Tester bị thêm vào) thay vì *"Tester cannot add the card"*.

### 8. Cụm từ chuyển ý & Liên từ đối lập (Contrastive Transitions)
* **Quy tắc cốt lõi**:
  * Khi muốn diễn tả ý "ngược lại / mặt khác" ở đầu câu để nối tiếp hai kịch bản đối lập, các liên từ chuẩn là:
    * **`Conversely, [Clause]`**: Trang trọng, chính xác cao trong văn bản kỹ thuật, logic, so sánh hệ thống.
    * **`In contrast, [Clause]`**: Dùng khi làm nổi bật sự khác biệt giữa hai đối tượng.
    * **`On the other hand, [Clause]`**: Phổ biến, cân bằng giữa hai khía cạnh.
    * **`On the flip side, [Clause]`**: Tự nhiên, văn phong trò chuyện công việc / chat nhanh (Slack, Teams).
* **Bẫy phổ biến**: Dịch thô từ tiếng Việt "Ở chiều đối diện / Ngược lại" thành ❌ *"On the opposite"* (trong tiếng Anh không có cụm này làm liên từ đầu câu).
