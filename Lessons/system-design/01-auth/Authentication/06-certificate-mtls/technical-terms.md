# Technical terms — Certificate authentication / mTLS

Từ điển của chuyên đề certificate. Từ điển nhóm ở [technical-terms.md](../technical-terms.md),
từ điển khóa học ở [technical-terms.md](../../../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Certificate authentication** | Xác minh client bằng X.509 certificate và bằng chứng sở hữu private key trong TLS handshake. | [RFC 8446 §4.3.2](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.3.2) |
| **CertificateRequest** | Thông điệp TLS server dùng để yêu cầu client gửi certificate. | [RFC 8446 §4.3.2](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.3.2) |
| **mTLS (Mutual TLS)** | Kết nối TLS xác thực certificate ở cả hai phía. | [RFC 8705](https://www.rfc-editor.org/rfc/rfc8705.html) |
| **X.509 certificate** | Chứng thư chứa public key và danh tính theo định dạng X.509. | [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html) · [RFC 8705](https://www.rfc-editor.org/rfc/rfc8705.html) |
| **Certificate-bound access token** | Access token gắn với client certificate để kiểm tra bên trình token có private key tương ứng. | [RFC 8705 §3](https://www.rfc-editor.org/rfc/rfc8705.html#section-3) |
