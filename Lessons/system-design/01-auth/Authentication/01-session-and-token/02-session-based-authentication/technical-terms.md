# Technical terms — Session-based Authentication

Từ điển của chuyên đề session. Từ điển nhóm ở [technical-terms.md](../../technical-terms.md),
từ điển khóa học ở [technical-terms.md](../../../../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Session management** | Cơ chế server duy trì trạng thái entity giữa nhiều request. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#introduction) |
| **Session identifier** | Giá trị nối request của client với bản ghi session tương ứng. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#session-id-properties) |
| **Session cookie** | Cookie mang session identifier giữa browser và server; nó không phải bản ghi session. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#cookies) |
| **Session store** | Kho server-side ánh xạ session identifier tới dữ liệu session. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) |
| **Session rotation** | Thay session identifier sau login hoặc đổi quyền để giảm session fixation. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) |
| **Session expiration** | Thời điểm hoặc điều kiện làm session mất hiệu lực. | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#automatic-session-expiration) |
