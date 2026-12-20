# Technical terms — OAuth 2.0

Từ điển của chuyên đề OAuth 2.0. Từ điển nhóm ở [technical-terms.md](../../technical-terms.md),
từ điển khóa học ở [technical-terms.md](../../../../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **OAuth 2.0** | Framework để client xin quyền truy cập giới hạn vào HTTP service; tự nó không phải protocol xác thực người dùng. | [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html) |
| **Resource Owner** | Bên có thể cấp quyền truy cập vào protected resource. | [RFC 6749 §1.1](https://www.rfc-editor.org/rfc/rfc6749.html#section-1.1) |
| **Client** | Ứng dụng thay mặt resource owner xin quyền truy cập. | [RFC 6749 §1.1](https://www.rfc-editor.org/rfc/rfc6749.html#section-1.1) |
| **Authorization Server** | Server xác thực resource owner, xử lý cấp quyền và phát authorization grant hoặc access token. | [RFC 6749 §1.1](https://www.rfc-editor.org/rfc/rfc6749.html#section-1.1) |
| **Resource Server** | Server lưu protected resource và chấp nhận access token. | [RFC 6749 §1.1](https://www.rfc-editor.org/rfc/rfc6749.html#section-1.1) |
| **Scope** | Phạm vi quyền client yêu cầu hoặc access token đại diện. | [RFC 6749 §3.3](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3) |
| **Authorization Code** | Grant trung gian được đổi lấy token tại token endpoint. | [RFC 6749 §4.1](https://www.rfc-editor.org/rfc/rfc6749.html#section-4.1) |
| **PKCE (Proof Key for Code Exchange)** | Ràng buộc authorization code với transaction client bằng `code_verifier` và `code_challenge`. | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) |
| **State parameter** | Giá trị nối authorization response với yêu cầu ban đầu và giảm CSRF khi được kiểm tra đúng. | [RFC 6749 §10.12](https://www.rfc-editor.org/rfc/rfc6749.html#section-10.12) |
