# Practical Experience — 23/09: Debug 3DS, Bảo Mật Thẻ PCI & Giải Nghĩa Field API

> **Ngày thực hiện**: 23/09/2026  
> **Ngữ cảnh**: Xử lý trục trặc khi 3DS không kích hoạt, lỗi "Payment Denied", tuân thủ quy tắc bảo mật không gửi full PAN thẻ qua chat, xóa cache trình duyệt, và làm rõ các trường trong API payload / headers.

---

## 1. Hỏi xem có cần cấu hình lại gì từ phía bên mình không

* ❌ **Câu gốc**:  
  > *"May I ask, when 3DS is enabled, Do we need to re-confuration any ththings on our end?"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `re-confuration`: Sai từ loại & chính tả (sau need to là V-infinitive ➔ **reconfigure**).
  * `any ththings`: Sai chính tả ➔ **anything** hoặc **any settings**.
  * `Do`: Viết hoa sai vị trí giữa câu ➔ **do**.
  * Điểm cộng: Đã dùng cụm **on our end** rất chuẩn!
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn chat kỹ thuật - Khuyên dùng)**:  
    `"Quick question: once 3DS is enabled, do we need to reconfigure anything on our end?"`
  * **Option 2 (Lịch sự, trang trọng)**:  
    `"Could you let us know if any configuration changes are required on our end once 3DS is enabled?"`
* 💡 **Key Chunks**:
  * `reconfigure anything`: cấu hình lại bất cứ thứ gì.
  * `Quick question, ...`: Cho mình hỏi nhanh chút...
  * `Once [something is done], ...`: Một khi [việc gì xong], thì...

---

## 2. Báo test thẻ thành công nhưng bị lỗi "Payment Denied" & không hiện 3DS

* ❌ **Câu gốc**:  
  > *"We tested with Successful payment (card number: 4111111111111111) but we got 'Payment Denied!' as the result in the image. Btw, we cant see any 3DS required here"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `tested with Successful payment`: Không test với "sự thanh toán", mà test với **the successful test card**.
  * `as the result in the image`: Diễn đạt gượng ➔ **as shown in the attached screenshot**.
  * `Btw`: Quá xuề xòa ➔ **Additionally / Also**.
  * `any 3DS required here`: Thuật ngữ chuẩn trong thanh toán khi màn hình OTP không hiện lên là: **no 3DS prompt / challenge was triggered**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn Bug Report - Khuyên dùng)**:  
    `"We tested with the successful test card (4111111111111111), but received a 'Payment Denied!' error, as shown in the attached screenshot. Additionally, no 3DS prompt was triggered."`
  * **Option 2 (Gọn gàng trên Slack)**:  
    `"We tried the success test card (4111111111111111), but got a 'Payment Denied!' error (see attached image). Also, we didn't see any 3DS verification step here."`
* 💡 **Key Chunks**:
  * `as shown in the attached screenshot`: như hiển thị trong ảnh chụp đính kèm.
  * `3DS prompt / 3DS challenge`: màn hình/yêu cầu xác thực OTP 3DS.
  * `trigger [a flow]`: kích hoạt một tiến trình.

---

## 3. Nhờ kiểm tra kỹ lại một lần nữa

* ❌ **Câu gốc**:  
  > *"Could you please help us to check this again?"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `help us to check`: Thừa chữ `to` (sau help dùng V-bare: *help us check*).
  * `check this again`: Dùng động từ đắt giá hơn: **double-check this** hoặc **look into this on your end**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Tự nhiên nhất - Khuyên dùng)**:  
    `"Could you please double-check this for us?"`
  * **Option 2 (Nhờ điều tra hệ thống bên họ)**:  
    `"Could you please look into this on your end?"`
  * **Option 3 (Sửa gọn)**:  
    `"Could you please check this again?"`
* 💡 **Key Chunks**:
  * `double-check`: kiểm tra lại lần nữa thật kỹ.
  * `help someone [do] something`: giúp ai làm gì (không dùng to).

---

## 4. Xác nhận môi trường Sandbox

* ❌ **Câu gốc**:  
  > *"yes, it's on sandbox environment"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `on sandbox environment`:
    * Giới từ đi với environment luôn là **IN**, không dùng *on*.
    * Thiếu mạo từ **the**: *in the sandbox environment*.
    * Hoặc viết ngắn gọn bỏ luôn từ environment: **in Sandbox**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Slack nhanh gọn - Khuyên dùng)**:  
    `"Yes, it's in Sandbox."`
  * **Option 2 (Siêu ngắn)**:  
    `"Yes, in Sandbox."`
  * **Option 3 (Đầy đủ)**:  
    `"Yes, it's in the sandbox environment."`
* 💡 **Key Chunks**:
  * `in Sandbox / in Production`: ở môi trường Sandbox / Production (dùng giới từ **IN**).

---

## 5. Test thẻ mới nhưng vẫn lỗi cũ và không có 3DS

* ❌ **Câu gốc**:  
  > *"I tested with card number (5200000000002235), and still got this error "Payment Denied" and no 3DS required"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `card number (...)`: Viết gọn là `card 5200...` hoặc `card ending in 2235`.
  * `and still got`: Dùng liên từ đối lập **but** vì kết quả trái mong đợi.
  * `no 3DS required`: Đổi thành **no 3DS prompt was triggered**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn Bug Report - Khuyên dùng)**:  
    `"I tested with card 5200000000002235, but still received the 'Payment Denied' error. Additionally, no 3DS prompt was triggered."`
  * **Option 2 (Slack 1 câu gọn)**:  
    `"I tried card 5200000000002235, but still got the 'Payment Denied' error with no 3DS challenge showing up."`
* 💡 **Key Chunks**:
  * `still received the [Error Name] error`: vẫn nhận về lỗi...
  * `show up`: xuất hiện / hiện lên.

---

## 6. Cung cấp thông số thẻ và merchant token

* ❌ **Câu gốc**:  
  > *"Still got "Payment denied" with card number "4000000000002503" and merchant token: "CB4zq9BX" is sandbox"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `is sandbox`: **Sai cấu trúc ngữ pháp nghiêm trọng** (nhầm động từ to be *is* với giới từ chỉ môi trường *in*). Bắt buộc phải là: **in Sandbox**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Slack chuẩn mực - Khuyên dùng)**:  
    `"Still getting 'Payment Denied' with card 4000000000002503 and merchant token CB4zq9BX in Sandbox."`
  * **Option 2 (Dạng danh sách cực dễ đọc cho QA/Dev)**:  
    `"Still failing with 'Payment Denied' in Sandbox with the following details:`  
    `• Card: 4000000000002503`  
    `• Merchant Token: CB4zq9BX"`
* 💡 **Key Chunks**:
  * `still failing with [Error Name]`: vẫn đang bị fail với lỗi...
  * `in Sandbox`: ở môi trường Sandbox.

---

## 7. Phản hồi khi đối tác nhắc nhở bảo mật thẻ (PCI-DSS)

* 📩 **Tin nhắn của đối tác**:  
  > *"please do not send card number by chat, if needed send the last 4 digits only"*
* 🔍 **Cách phản hồi chuẩn**: Nhận lỗi ngắn gọn + Cảm ơn vì đã nhắc nhở quy định bảo mật + Cam kết từ nay chỉ gửi 4 số cuối.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Tự nhiên, chuẩn văn phòng - Khuyên dùng)**:  
    `"Got it, sorry about that! I'll make sure to only share the last 4 digits from now on."`
  * **Option 2 (Lịch sự, cảm ơn lời nhắc)**:  
    `"Noted, thanks for the reminder and apologies for the oversight! Will keep that in mind."`
* 💡 **Key Chunks**:
  * `the last 4 digits`: 4 chữ số cuối của thẻ.
  * `from now on / moving forward`: từ nay trở đi.
  * `apologies for the oversight`: xin lỗi vì sự sơ suất này.

---

## 8. Báo đã xóa cache và thử lại nhưng vẫn lỗi

* ❌ **Câu gốc**:  
  > *"I have emptied cache and make the transaction but still got "Payment Denied!""*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `emptied cache`: **Sai Collocation**. Trong IT luôn dùng **clear the cache** (empty chỉ dùng cho thùng rác).
  * `have emptied ... and make`: **Lệch thì** (make đang ở hiện tại). Chuỗi hành động quá khứ phải là: `cleared ... and made / retried`.
  * Thay vì "make the transaction", dùng **retried the transaction** chuẩn hơn.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn Tech - Khuyên dùng)**:  
    `"I cleared the cache and retried the transaction, but still got the 'Payment Denied!' error."`
  * **Option 2 (Nói rõ browser cache)**:  
    `"I've cleared my browser cache and attempted the payment again, but it's still failing with 'Payment Denied!'."`
* 💡 **Key Chunks**:
  * `clear the cache / clear browser cache`: xóa bộ nhớ đệm (dùng động từ **CLEAR**).
  * `retry the transaction`: thử lại giao dịch.

---

## 9. Báo Sandbox đã OK và nhờ bật 3DS trên Production để test

* ❌ **Câu gốc**:  
  > *"Hi, We have tested the 3DS in Sandbox environment and seem like it worked good from our end. Could you please enable 3DS for Production environment so we can double-check again. Thank you, team!"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `worked good`: **Sai tính từ vs trạng từ**. Bổ nghĩa cho động từ phải dùng **worked well** hoặc **worked properly / worked as expected**. Tuyệt đối không nói *worked good*.
  * `from our end`: Đổi thành **on our end**.
  * `seem like`: Thiếu chủ ngữ giả ➔ **it seems like**.
  * `double-check again`: **Lặp từ thừa** (double-check đã là check lại lần nữa).
  * `for Production environment`: Rút gọn thành **in Production**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn quốc tế - Khuyên dùng)**:  
    `"Hi team, we've tested 3DS in Sandbox and everything worked properly on our end. Could you please enable 3DS in Production so we can verify it there as well? Thank you!"`
  * **Option 2 (Súc tích trên Slack)**:  
    `"Hi team, 3DS testing in Sandbox was successful on our end. Could you please enable 3DS in Production so we can test it there? Thanks!"`
* 💡 **Key Chunks**:
  * `work well / work properly / work as expected`: hoạt động tốt / chuẩn xác.
  * `verify it there as well`: kiểm tra/xác thực lại tính năng ở đó nữa.

---

## 10. Báo Sandbox đã OK và sẽ báo lại khi nào cần bật trên Production

* ❌ **Câu gốc**:  
  > *"We've tested 3DS in Sandbox and everything worked properly on our end. We will notify you when we need to enable it in Production? Thank you!"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * Điểm cộng: Câu 1 đã áp dụng trọn vẹn ngữ pháp chuẩn (`worked properly`, `in Sandbox`, `on our end`)!
  * `...in Production?`: **Lỗi dấu câu**. Đây là câu khẳng định thông báo ý định, không được dùng dấu hỏi chấm `?`.
  * `when we need to enable it`: Dùng **once we're ready to enable it** nghe chủ động và chuyên nghiệp hơn.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Tự nhiên, chuẩn giao tiếp - Khuyên dùng)**:  
    `"We've tested 3DS in Sandbox and everything worked properly on our end. We'll let you know once we're ready to enable it in Production. Thank you!"`
  * **Option 2 (Hiện đại cho Slack)**:  
    `"We've tested 3DS in Sandbox and all looks good on our end. We'll reach out when we're ready to enable it in Prod. Thanks!"`
* 💡 **Key Chunks**:
  * `We'll let you know once we're ready to [do something]`: Bên mình sẽ báo lại ngay khi sẵn sàng [làm gì].
  * `reach out`: liên hệ lại.

---

## 11. Hỏi công dụng của trường "orderReference" trong API CustomerInfo

* ❌ **Câu gốc**:  
  > *"May I ask, "orderReference" in CustomerInfo used for? I dont see where it is displayed, either in the transaction in portal nor in callback webhook"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `orderReference in CustomerInfo used for?`: Thiếu từ để hỏi và to be ➔ **what the 'orderReference' field in CustomerInfo is used for?**.
  * `either ... nor`: **Sai cặp liên từ**. Chỉ có `either ... OR` hoặc `neither ... NOR`. Không bao giờ đi chung `either ... nor`.
  * `in transaction in portal`: Thiếu mạo từ ➔ **in the portal transactions**.
  * `callback webhook`: Đổi thành **webhook callback** hoặc **webhook payload**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn API Tech - Khuyên dùng)**:  
    `"May I ask what the 'orderReference' field in CustomerInfo is used for? We couldn't find where it appears, either in the transaction details on the portal or in the webhook callback."`
  * **Option 2 (Slack / Dev chat)**:  
    `"Quick question: what is the 'orderReference' field in CustomerInfo used for? I don't see it showing up in the portal transactions or the webhook payload."`
* 💡 **Key Chunks**:
  * `what is [X] used for?`: [cái gì] được dùng để làm gì?
  * `either A or B`: hoặc là A hoặc là B.
  * `show up in [place]`: hiển thị ở đâu.

---

## 12. Hỏi làm rõ vị trí trường trong HTTP Response Headers

* ❌ **Câu gốc**:  
  > *"This is the response of tx-verify. You mean "orderReference" in the headers of this HTTP response?"*
* 🔍 **Lỗi Grammar & Điểm chưa tự nhiên**:
  * `response of tx-verify`: Phản hồi trả về *từ* API dùng giới từ **from**: **response from tx-verify**.
  * `headers of this HTTP response`: Dùng cụm danh từ ghép ngắn gọn của dân công nghệ: **the HTTP response headers**.
  * `You mean...?`: Nâng cấp thành **Do you mean...?** hoặc **Are you referring to...?**.
* ✅ **Gợi ý viết lại**:
  * **Option 1 (Chuẩn xác định nghĩa - Khuyên dùng)**:  
    `"Here is the response from tx-verify. Are you referring to 'orderReference' in the HTTP response headers?"`
  * **Option 2 (Gọn gàng trên Slack)**:  
    `"This is the tx-verify response. Did you mean that 'orderReference' should be in the response headers?"`
* 💡 **Key Chunks**:
  * `response from [API/Endpoint]`: phản hồi từ API/Endpoint.
  * `response headers / request headers`: tiêu đề phản hồi / tiêu đề yêu cầu.
  * `Are you referring to [something]?`: Có phải bạn đang đề cập đến / ám chỉ cái gì không?
