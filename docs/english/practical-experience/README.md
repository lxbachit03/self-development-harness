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
| 6 | [28-09-unlimit-prod-currency-errors.md](28-09-unlimit-prod-currency-errors.md) | 28/09/2026 | Báo lỗi Production tiền tệ/phương thức (Unlimit), phản hồi xin ID mẫu (Bitolo), xác minh quyền portal, và thảo luận go-live PROD (Unblock). |
| 7 | [29-09-unlimit-wallet-id-correction.md](29-09-unlimit-wallet-id-correction.md) | 29/09/2026 | Đính chính nhầm lẫn Wallet ID (chế độ Gateway vs Payment Page) và lịch sự đề nghị Unlimit kiểm tra lại log lỗi. |
| 8 | [30-09-prod-readiness-confirmation.md](30-09-prod-readiness-confirmation.md) | 30/09/2026 | Phản hồi thông báo tính năng/cấu hình đã sẵn sàng trên Production, xác nhận chạy test live và cam kết cập nhật kết quả. |
| 9 | [02-10-sandbox-card-binding-issue.md](02-10-sandbox-card-binding-issue.md) | 02/10/2026 | Báo lỗi thẻ test Sandbox không add được, cập nhật kết quả re-test thành công, và hỏi xin ETA ví Apple Pay trên Production. |
| 10 | [08-10-production-status-check-in.md](08-10-production-status-check-in.md) | 08/10/2026 | Phản hồi câu hỏi check-in tình trạng Production của đối tác theo 3 kịch bản: chạy mượt mà, đang theo dõi, hoặc có lỗi. |
| 11 | [09-10-deposit-limits-inquiry.md](09-10-deposit-limits-inquiry.md) | 09/10/2026 | Hỏi đối tác về hạn mức nạp tiền tối thiểu (min) và tối đa (max) của cổng thanh toán. |
| 12 | [18-11-overpayment-underpayment-webhooks.md](18-11-overpayment-underpayment-webhooks.md) | 18/11/2026 | Hỏi cách xử lý và cấu trúc webhook khi khách thanh toán thừa hoặc thiếu (overpayment/underpayment). |
| 13 | [19-11-expired-webhook-timeout-discrepancy.md](19-11-expired-webhook-timeout-discrepancy.md) | 19/11/2026 | Hỏi độ lệch giữa webhook `expired` (15 phút) và đồng hồ đếm ngược trên UI (1 tiếng), luồng redirect khi hết hạn. |
| 14 | [20-11-security-steps-follow-up-acknowledgement.md](20-11-security-steps-follow-up-acknowledgement.md) | 20/11/2026 | Xác nhận tiến độ checklist bảo mật và follow-up về redirect khi giao dịch hết hạn. |
| 15 | [23-11-expired-redirection-feature-request.md](23-11-expired-redirection-feature-request.md) | 23/11/2026 | Đề xuất redirect về `redirectFailUrl` khi expired và hỏi cách test webhook overpayment. |
| 16 | [25-11-prod-security-setup-escalation.md](25-11-prod-security-setup-escalation.md) | 25/11/2026 | Báo sẽ nhờ người có quyền setup bảo mật trên PROD, hỏi URL portal giữa Test và Production. |
| 17 | [26-11-prod-live-test-real-money-clarification.md](26-11-prod-live-test-real-money-clarification.md) | 26/11/2026 | Làm rõ đang test live trên PROD bằng tiền thật, đổi Private Key, báo lỗi không redirect sau khi thanh toán. |
| 18 | [27-11-telebirr-discrepancy-fee-and-timezone.md](27-11-telebirr-discrepancy-fee-and-timezone.md) | 27/11/2026 | Giải trình chênh lệch số tiền (phí xử lý) và thời gian (UTC+3 vs UTC+0) của giao dịch Telebirr. |
| 19 | [30-11-gateway-outage-and-testing-readiness.md](30-11-gateway-outage-and-testing-readiness.md) | 30/11/2026 | Hỏi giao dịch lỗi có phải do sự cố cổng không và hệ thống đã ổn định để test tiếp chưa. |
| 20 | [03-12-disputed-transactions-approved-confirmation.md](03-12-disputed-transactions-approved-confirmation.md) | 03/12/2026 | Xác nhận giao dịch tranh chấp đã `approved` và báo 2 vấn đề chặn go-live trên PROD. |
| 21 | [04-12-webhook-resend-timestamp-inquiry.md](04-12-webhook-resend-timestamp-inquiry.md) | 04/12/2026 | Hỏi thời điểm đối tác gửi lại webhook, ý nghĩa dispute + approved, và cách resend. |
| 22 | [07-12-case1-case2-webhook-resend-clarification.md](07-12-case1-case2-webhook-resend-clarification.md) | 07/12/2026 | Làm rõ Case 1 và Case 2 giữa dispute webhook do đối tác gửi và webhook tự resend từ portal. |
| 23 | [08-12-clarifying-which-transaction-for-dispute-webhook.md](08-12-clarifying-which-transaction-for-dispute-webhook.md) | 08/12/2026 | Hỏi lại giao dịch nào đã được gửi dispute webhook và Telebirr đã hết bảo trì chưa. |
| ⭐ | **[lacking-knowledge.md](lacking-knowledge.md)** | *Backlog* | **Bảng theo dõi các lỗ hổng kiến thức ngữ pháp cần bổ sung bài học trong repo.** |
