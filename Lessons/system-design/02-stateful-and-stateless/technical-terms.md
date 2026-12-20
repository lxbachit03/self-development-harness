# Technical terms — Stateful và Stateless

Từ điển của chương này. Từ điển khóa học ở
[technical-terms.md](../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Stateless request** | Request có đủ ngữ cảnh để server xử lý độc lập với request trước. | [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) |
| **Stateful session** | Session mà server lưu hoặc tra cứu trạng thái giữa nhiều request. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) |
| **Session store** | Kho server-side chứa ánh xạ session identifier tới trạng thái session. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) |
| **JWT (JSON Web Token)** | Token mang claims giữa các bên; việc ký không làm claims trở nên bí mật. | [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html) |
| **Token revocation** | Vô hiệu hóa token trước khi hết hạn, thường tạo thêm state phía server. | [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#jwt-revocation) |
