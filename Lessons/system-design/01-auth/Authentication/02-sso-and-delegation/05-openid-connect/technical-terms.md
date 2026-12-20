# Technical terms — OpenID Connect

Từ điển của chuyên đề OIDC. Từ điển nhóm ở [technical-terms.md](../../technical-terms.md),
từ điển khóa học ở [technical-terms.md](../../../../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **OIDC (OpenID Connect)** | Lớp identity trên OAuth 2.0 để client xác minh danh tính end-user. | [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) |
| **OpenID Provider (OP)** | Bên xác thực end-user và phát hành ID token cùng claims. | [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) |
| **Relying Party (RP)** | Ứng dụng tin cậy OP để xác minh end-user. | [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html) |
| **ID Token** | JWT chứa claims về sự kiện xác thực end-user, không thay thế access token gọi API. | [OpenID Connect Core — ID Token](https://openid.net/specs/openid-connect-core-1_0.html#IDToken) |
| **Access Token** | Token dùng để gọi protected resource theo scope được cấp. | [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html#section-1.4) |
| **Nonce** | Giá trị client đối chiếu trong ID token để ràng buộc token với yêu cầu đăng nhập hiện tại. | [OpenID Connect Core — Auth Request](https://openid.net/specs/openid-connect-core-1_0.html#AuthRequest) |
| **State parameter** | Giá trị nối response với yêu cầu ban đầu và giảm CSRF. | [RFC 6749 §10.12](https://www.rfc-editor.org/rfc/rfc6749.html#section-10.12) |
| **PKCE (Proof Key for Code Exchange)** | Cơ chế ràng buộc authorization code với transaction của client. | [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) |
