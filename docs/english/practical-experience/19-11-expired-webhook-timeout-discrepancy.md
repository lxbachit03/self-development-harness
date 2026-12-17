# Practical Experience — 19/11: Hỏi Về Thời Gian Webhook Expired & Độ Lệch Countdown UI

> **Ngày thực hiện**: 19/11/2026  
> **Ngữ cảnh**: Hỏi đối tác / bên cổng thanh toán về thời gian kích hoạt webhook callback khi giao dịch hết hạn (`status: expired`), đồng thời làm rõ sự chênh lệch (discrepancy) khi webhook gửi về sau 15 phút nhưng giao diện trang thanh toán (checkout page) lại hiển thị đếm ngược 1 tiếng.

---

## 1. Hỏi về thời gian webhook `expired` và sự không đồng nhất giữa Webhook vs. UI

* 🇻🇳 **Ý định giao tiếp (Intended Meaning)**:  
  > *"Hỏi giúp tôi là: sau khoảng bao lâu thì webhook callback `status: expired` về vì hiện tại tôi thấy sau 15 phút nhưng trên trang thanh toán hiển thị sau 1 tiếng sẽ expired"*

* 🔍 **Phân tích từ vựng & Cấu trúc kỹ thuật (Key Expressions & Pitfalls)**:
  * **"Sau khoảng bao lâu thì..."**:
    * Trong giao tiếp kỹ thuật, hỏi thời gian hệ thống kích hoạt callback thường dùng:
      * `What is the expected timeframe / timeout window for [something] to happen?`
      * `How long does it usually take for the webhook to be triggered/sent?`
    * Tránh dịch thô: ❌ *"After how long the webhook callback comes back?"*.
  * **"Webhhok callback về"**:
    * Động từ chuẩn cho webhook: **be sent**, **be triggered**, **arrive**, hoặc **fire**.
    * Tránh dùng từ "come back" (nghe như người quay trở lại).
  * **"Trang thanh toán hiển thị sau 1 tiếng sẽ expired"**:
    * Dùng cụm từ: **the checkout page / payment page indicates/displays a 1-hour expiration time** hoặc **shows that it expires in 1 hour**.
  * **"Sự mâu thuẫn / chênh lệch số liệu"**:
    * Từ vựng đắt giá trong kỹ thuật: **discrepancy** (sự khác biệt, không khớp giữa 2 nguồn thông tin: UI vs. Backend Webhook).

* ✅ **Gợi ý câu hỏi (Rewrites / Drafts)**:

  * **Option 1 (Slack / Teams - Tự nhiên, chuẩn phong cách Chat Kỹ Thuật - Khuyên dùng)**:  
    ```text
    Hi team, could you clarify the expected timeframe for receiving the webhook with status: expired? 

    Currently, we're seeing the callback arrive after about 15 minutes, but the checkout page displays a 1-hour expiration countdown. Is this discrepancy expected?
    ```

  * **Option 2 (Ticket / Email - Rõ ràng, trang trọng, chuyên nghiệp)**:  
    ```text
    Hi team,

    We have a question regarding the expiration timeframe for transactions:
    Could you confirm how long it takes for your system to trigger the webhook callback with status: expired? We noticed that the webhook is received after 15 minutes, whereas the payment page indicates that the session expires in 1 hour.

    Could you please advise if this is the expected behavior?
    ```

  * **Option 3 (Ngắn gọn, trực diện)**:  
    ```text
    Quick question: How long does it usually take for the status: expired webhook callback to be sent? We noticed it triggers after 15 minutes, even though the payment page says it will expire in 1 hour.
    ```

* 💡 **Cụm từ hay nên bỏ túi (Key Chunks & Collocations)**:
  * `expected timeframe / timeout window`: khoảng thời gian dự kiến / khung thời gian timeout.
  * `trigger a webhook / the webhook is triggered`: kích hoạt webhook.
  * `discrepancy between A and B`: sự sai lệch, không khớp giữa A và B.
  * `checkout page / payment page`: trang thanh toán.
  * `expiration countdown`: đồng hồ đếm ngược thời gian hết hạn.
  * `Is this discrepancy expected?`: Sự chênh lệch này có phải là hành vi mặc định/dự kiến không?

---

## 2. Xác nhận luồng Redirect khi thanh toán hết hạn (redirectFailUrl & Blank Screen)

* 🇻🇳 **Ý định giao tiếp (Intended Meaning)**:  
  > *"Do sau khi payment expire, cổng không redirect theo redirectFailUrl mà mình gửi dẫn tới thiếu field &transaction=EXAMPLE_TX nên bị trắng á, nhờ anh Bách Lê confirm với cổng giúp em khi payment expired thì họ có dùng redirectFailUrl của mình ko nha"*

* 🔍 **Phân tích từ vựng & Cấu trúc kỹ thuật (Key Expressions & Pitfalls)**:
  * **"Khi payment expired thì họ có dùng redirectFailUrl của mình không?"**:
    * Trong tích hợp cổng thanh toán: `does ZerOne redirect users to our provided redirectFailUrl upon session/payment expiration?`.
    * Cụm từ "dùng redirectFailUrl của mình": **honor / use / redirect to our provided redirectFailUrl**.
  * **"Dẫn tới thiếu field &transaction=... nên bị trắng màn hình"**:
    * "thiếu field": **missing the required query parameter** (`&transaction=EXAMPLE_TX`).
    * "bị trắng màn hình": Trong phát triển phần mềm/frontend, hiện tượng này được gọi là **causes a blank page / results in a blank screen (hoặc white screen)**.
    * "hệ thống có giữ lại query params không": **preserve / append our query parameters**.

* ✅ **Gợi ý câu hỏi (Rewrites / Drafts)**:

  * **Option 1 (Slack / Teams cho bên hỗ trợ ZerOne - Đầy đủ ngữ cảnh & Khuyên dùng)**:  
    ```text
    Hi @ZerOne Support team,

    We are seeing an issue with the redirection flow when a payment expires:

    It seems the gateway doesn't redirect users to our provided `redirectFailUrl`. As a result, our required query parameters (such as `&transaction=EXAMPLE_TX`) are missing, which causes a blank page on our end.

    Could you please help confirm:
    1. When a payment session expires, does ZerOne redirect users to our provided `redirectFailUrl`?
    2. Does your system preserve or append our custom query parameters upon redirect?

    Thank you!
    ```

  * **Option 2 (Ticket / Email - Trang trọng, chuyên nghiệp)**:  
    ```text
    Hi ZerOne Support Team,

    We are investigating a redirection issue regarding expired transactions:

    Currently, after a payment expires, users are not being redirected to our specified `redirectFailUrl`. Consequently, necessary query parameters (e.g., `&transaction=EXAMPLE_TX`) are absent, resulting in a blank screen on our application.

    Could you please clarify whether ZerOne utilizes the merchant's `redirectFailUrl` upon payment expiration, and whether our original query parameters are expected to be retained in the redirect URL?

    Thanks for your support!
    ```

  * **Option 3 (Ngắn gọn cho chat nhanh)**:  
    ```text
    Hi ZerOne team, could you confirm if ZerOne redirects users to our `redirectFailUrl` when a payment expires? 
    We noticed that on expired payments, the gateway doesn't seem to trigger our `redirectFailUrl`, causing missing parameters (`&transaction=...`) and leading to a blank screen on our side.
    ```

* 💡 **Cụm từ hay nên bỏ túi (Key Chunks & Collocations)**:
  * `redirection flow / behavior`: luồng / hành vi chuyển hướng URL.
  * `upon payment expiration`: khi thanh toán hết hạn (trang trọng, gãy gọn hơn *after the payment expires*).
  * `provided / specified redirectFailUrl`: URL chuyển hướng thất bại đã cung cấp / chỉ định.
  * `missing required query parameters`: thiếu các tham số truy vấn bắt buộc.
  * `cause a blank page / result in a blank screen`: gây ra hiện tượng trắng trang.
  * `preserve / retain query parameters`: giữ lại các tham số trên URL khi chuyển hướng.

