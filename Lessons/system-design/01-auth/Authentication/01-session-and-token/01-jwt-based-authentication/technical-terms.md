# Technical terms — JWT-based Authentication

Từ điển của chuyên đề JWT. Từ điển nhóm ở [technical-terms.md](../../technical-terms.md),
từ điển khóa học ở [technical-terms.md](../../../../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **JWT (JSON Web Token)** | Định dạng gọn mang claims giữa các bên; chữ ký bảo vệ toàn vẹn, còn mã hóa là cơ chế riêng. | [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html) · [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html) |
| **JWS (JSON Web Signature)** | Dạng có chữ ký hoặc MAC để kiểm tra toàn vẹn và nguồn phát hành. | [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html) |
| **JWE (JSON Web Encryption)** | Dạng mã hóa để bảo vệ bí mật của claims. | [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#using-jwe) |
| **JWT claim** | Tên/giá trị trong JWT như `iss`, `sub`, `aud`, `exp`, `nbf` hoặc `iat`. | [RFC 7519 §4](https://www.rfc-editor.org/rfc/rfc7519.html#section-4) |
| **Issuer (`iss`)** | Claim nhận diện bên phát hành token. | [RFC 7519 §4.1.1](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1.1) |
| **Audience (`aud`)** | Claim chỉ ra bên nhận dự kiến của token. | [RFC 7519 §4.1.3](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1.3) |
| **Access Token** | Token client gửi để xin truy cập protected resource. | [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#introduction) |
| **Token revocation** | Vô hiệu hóa token trước khi hết hạn, thường cần state hoặc key rotation phía server. | [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#jwt-revocation) |
