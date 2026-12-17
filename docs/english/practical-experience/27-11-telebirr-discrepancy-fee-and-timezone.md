# Practical Experience — 27/11: Giải Trình Chênh Lệch Số Tiền (Phí Giao Dịch) & Múi Giờ (UTC+3 vs UTC+0)

> **Ngày thực hiện**: 27/11/2026  
> **Ngữ cảnh**: ZerOne thắc mắc về sự chênh lệch trên biên lai (receipt) của giao dịch Telebirr so với hệ thống: thời gian lệch nhau (*9:05 vs 11:54*) và số tiền lệch nhau (*231 vs 233*). Người học cần giải trình rõ 2 nguyên nhân (do phí xử lý là 2 và lệch múi giờ UTC+3 sang UTC+0), đồng thời đưa ra bằng chứng đã từng làm tương tự thành công ở lần đầu tiên để yêu cầu ZerOne kiểm tra kỹ lại.

---

## 1. Giải trình về Processing Fee, Timezone và yêu cầu kiểm tra kỹ lại

* 📩 **Tin nhắn từ phía ZerOne**:
  > *"In this payment, the time is shown as 9:05, whereas the time of payment on the receipt is 11:54. The amounts also differ: it’s 231, but the receipt shows 233—there shouldn’t be any discrepancy in the amount."*

* 🇻🇳 **Ý định phản hồi (Intended Meaning)**:  
  > *"1. Sự khác biệt giữa 233 và 231 là vì processing fee của Telebirr là 2, chúng tôi tạo payment là 231 + 2 = 233.*  
  > *2. Sự khác biệt về thời gian là vì Supporter của chúng tôi có timezone là UTC+3 vì vậy lúc chuyển tiền convert sang UTC+0 theo dashboard là khoảng 8h50. Cho tôi hỏi dashboard của bạn có timezone là UTC+0 đúng không?*  
  > *Có 1 bằng chứng khác nữa là chúng tôi cũng làm tương tự và thanh toán thành công trong lần đầu tiên. Vậy hãy kiểm tra lại thật kỹ giúp chúng tôi."*

* 🔍 **Phân tích lỗi Vietglish & Điểm cần lưu ý (Analysis)**:
  * **Danh từ không đếm được `evidence` (Bằng chứng)**:
    * ❌ Tuyệt đối không dùng *"one evidence"* hoặc *"another evidence"* (vì `evidence` là danh từ không đếm được trong tiếng Anh).
    * ✅ Cụm chuẩn tự nhiên: **`As supporting evidence, ...`** / **`As further proof, ...`** hoặc nói trực tiếp bằng từ nối: **`Additionally, we followed the exact same flow...`**.
  * **Diễn đạt múi giờ (Timezone Conversion)**:
    * Tránh nói *"convert to UTC+0 according to dashboard"*. Cụm chuẩn kỹ thuật là: **`converting [time] (UTC+3) to UTC+0 gives around [time], which aligns with the dashboard`**.
    * Khi hỏi xác nhận múi giờ hệ thống: **`Does your dashboard display timestamps in UTC+0?`** (hoặc *use the UTC+0 timezone?*).
  * **Cách nói "trong lần đầu tiên"**:
    * ❌ Tránh dịch thô: *"in the first time"*.
    * ✅ Cụm chuẩn: **`on our first attempt`** hoặc **`on our first try`**.
  * **Cách nói "kiểm tra lại thật kỹ"**:
    * Dùng trạng từ mạnh: **`look into this thoroughly`** hoặc **`investigate this thoroughly`** (chuyên nghiệp hơn nhiều so với *check very carefully*).

* ✅ **Gợi ý viết lại (Rewrites)**:

  * **Option 1 (Slack / Teams - Mạch lạc, thuyết phục, chuẩn Tech Support - Khuyên dùng)**:  
    ```text
    Hi team, thanks for checking. Let us clarify both discrepancies:

    1. Amount (231 vs. 233): The difference of 2 is due to Telebirr's processing fee (231 + 2 = 233 on the receipt).
    2. Timestamp (9:05 vs. 11:54): Our supporter is in the UTC+3 timezone. Converting 11:54 (UTC+3) to UTC+0 gives around 8:54, which aligns with the dashboard time (~8:50–9:05). Could you confirm if your dashboard uses the UTC+0 timezone?

    Additionally, we followed the exact same process on our first attempt and the payment succeeded without issue. Given this, could you please look into this more thoroughly for us?
    ```

  * **Option 2 (Trang trọng - Cho Ticket / Email)**:  
    ```text
    Hi ZerOne team,

    Thank you for the update. We would like to clarify the two points you raised:

    1. Amount Discrepancy: The 2-unit difference between 231 and 233 is Telebirr's processing fee, making the total paid amount 233 (231 + 2).
    2. Time Discrepancy: Our supporter operates in the UTC+3 timezone. When the transfer was made at 11:54 (UTC+3), converting it to UTC+0 brings it to approximately 8:54, which matches your dashboard's timeframe. Could you please confirm whether your dashboard displays timestamps in UTC+0?

    Furthermore, as supporting evidence, we previously performed the exact same steps and completed the payment successfully on our first try. Therefore, we kindly ask that you investigate this case thoroughly on your end.

    Thank you!
    ```

  * **Option 3 (Ngắn gọn, súc tích cho chat nhanh)**:  
    ```text
    Thanks for checking! Here's the clarification:
    1. Amount: The extra 2 is Telebirr's processing fee (231 + 2 = 233).
    2. Time: Our supporter is in UTC+3, so 11:54 UTC+3 converts to ~8:54 UTC+0 on the dashboard. Does your dashboard use UTC+0?

    Also, we used the exact same flow on our first attempt and it succeeded. Please double-check this thoroughly for us!
    ```

* 💡 **Cụm từ hay nên bỏ túi (Key Chunks & Collocations)**:
  * `due to [X]'s processing fee`: do phí xử lý của bên X.
  * `align with / match the dashboard time`: khớp với thời gian trên dashboard.
  * `display timestamps in UTC+0`: hiển thị dấu thời gian theo múi giờ UTC+0.
  * `as supporting evidence / as further proof`: như một bằng chứng bổ sung *(nhớ `evidence` không có số nhiều/không dùng với `a/one`)*.
  * `on our first attempt / on our first try`: ngay ở lần thử đầu tiên.
  * `look into / investigate this thoroughly`: kiểm tra / điều tra vấn đề này thật kỹ lưỡng.
