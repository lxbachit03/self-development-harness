# System design — Authentication and session models

Lộ trình nhập môn thiết kế **xác thực danh tính**, **cấp quyền**, và cách quản lý trạng thái giữa các request web. Chương Auth được chia thành `Authentication` và `Authorization`; phần Authentication có các chương chuyên đề JWT và session.

Mentor của course: [MENTOR.md](MENTOR.md).

| Chương | Kết quả học tập |
| :-- | :-- |
| 1. [Auth — danh tính và quyền truy cập](01-auth/README.md) | Vẽ được request từ lúc xác định danh tính đến quyết định cho phép hoặc từ chối thao tác trên một resource. |
| 2. [Stateful và Stateless](02-stateful-and-stateless/README.md) | Phân biệt trạng thái của HTTP, trạng thái session của ứng dụng và các đánh đổi khi server giữ hoặc không giữ trạng thái xác thực. |

## Phần trong chương

- [Authentication](01-auth/Authentication/README.md): kiểm tra một người dùng hoặc entity có đúng là điều họ khai báo không, rồi duy trì session giữa các request.
  - [JWT-based Authentication](01-auth/Authentication/01-session-and-token/01-jwt-based-authentication/README.md)
  - [Session-based Authentication](01-auth/Authentication/01-session-and-token/02-session-based-authentication/README.md)
  - [Single Sign-On (SSO)](01-auth/Authentication/02-sso-and-delegation/03-single-sign-on/README.md)
  - [OAuth 2.0](01-auth/Authentication/02-sso-and-delegation/04-oauth-2-0/README.md)
  - [OpenID Connect (OIDC)](01-auth/Authentication/02-sso-and-delegation/05-openid-connect/README.md)
  - [Certificate Authentication / mTLS](01-auth/Authentication/06-certificate-mtls/README.md)
- [Authorization](01-auth/Authorization/README.md): quyết định một entity được làm thao tác nào trên resource cụ thể; áp dụng quyền tối thiểu, từ chối mặc định và kiểm tra từng request.

Từ điển chung: [technical-terms.md](technical-terms.md). Mỗi chương và chương con có từ điển theo ngữ cảnh, bắt đầu từ các liên kết trong bảng tổng hợp. Bài tương tác sáu lăng kính và lộ trình bảy ngày: [system-design.html](system-design.html), được tạo từ [lesson-data.json](lesson-data.json).

## Nguồn và phạm vi

Nguồn là hai tài liệu trong [OWASP Cheat Sheet Series](https://github.com/OWASP/CheatSheetSeries/tree/ad0e0e691f66a6cfb85f6146ce51174e770ceefc/cheatsheets), revision `ad0e0e691f66a6cfb85f6146ce51174e770ceefc`, đọc ngày 18-12-2026:

- [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

Các chương JWT, session và state management dùng thêm những nguồn chính thức sau, đã đọc ngày 19-12-2026:

- [OWASP JSON Web Token Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- [RFC 7519 — JSON Web Token](https://www.rfc-editor.org/rfc/rfc7519.html)
- [RFC 8725 — JSON Web Token Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725.html)
- [RFC 6749 — OAuth 2.0 Authorization Framework](https://www.rfc-editor.org/rfc/rfc6749.html)
- [RFC 9700 — Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700.html)
- [OpenID Connect Core 1.0, Errata Set 2](https://openid.net/specs/openid-connect-core-1_0.html)
- [OpenID Foundation: How OpenID Connect Works](https://openid.net/developers/how-connect-works/)
- [RFC 8705 — OAuth 2.0 Mutual-TLS Client Authentication](https://www.rfc-editor.org/rfc/rfc8705.html)
- [RFC 8446 — TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html)

Chương tập trung vào ranh giới giữa AuthN và AuthZ, session, quyền theo resource/action, xử lý thất bại và logging. Chương chưa đi sâu vào mật mã, cấu hình framework, thiết kế đầy đủ OAuth/OIDC, lưu mật khẩu hay các ngôn ngữ policy nâng cao.
