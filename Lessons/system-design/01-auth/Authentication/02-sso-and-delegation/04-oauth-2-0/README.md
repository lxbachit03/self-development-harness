# OAuth 2.0

## Mục tiêu

Vẽ được Authorization Code Flow với PKCE và phân biệt OAuth 2.0 authorization với Authentication và OIDC.

## Nguồn và phạm vi

- [RFC 6749 — OAuth 2.0 Authorization Framework](https://www.rfc-editor.org/rfc/rfc6749.html), đọc ngày 19-12-2026.
- [RFC 9700 — Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700.html), đọc ngày 19-12-2026.

Phần này tập trung vào các role và luồng authorization cơ bản; không cấu hình một Identity Provider cụ thể.

## Ý chính

- OAuth 2.0 cho phép client xin quyền truy cập giới hạn tới protected resource thay mặt resource owner hoặc cho chính client. Nó tự thân không định nghĩa cách xác minh danh tính người dùng. [RFC 6749 Abstract](https://www.rfc-editor.org/rfc/rfc6749.html#section-1)
- Các role chính là resource owner, client, authorization server và resource server. Một sản phẩm có thể triển khai nhiều role ở cùng một hệ thống, nhưng trách nhiệm khái niệm vẫn khác nhau. [RFC 6749 §1.1](https://www.rfc-editor.org/rfc/rfc6749.html#section-1.1)
- Scope biểu diễn phạm vi quyền được yêu cầu/cấp; resource server vẫn quyết định có cho phép action cụ thể trên resource cụ thể hay không. [RFC 6749 §3.3](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3)
- Trong Authorization Code Flow, client nhận code qua redirect rồi đổi code ở token endpoint. Access token được gửi tới resource server; không dùng nó thay cho ID token hoặc bằng chứng đăng nhập trừ khi protocol/profile quy định. [RFC 6749 §4.1](https://www.rfc-editor.org/rfc/rfc6749.html#section-4.1)
- Public clients MUST dùng PKCE theo RFC 9700; confidential clients được khuyến nghị dùng PKCE. Dùng redirect URI đã đăng ký chính xác, kiểm tra `state`/transaction binding, và tránh legacy flows không phù hợp. [RFC 9700 §2.1.1](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1)
- Không yêu cầu ứng dụng bên thứ ba thu thập password của user để gọi API thay họ. OAuth dùng authorization grant/token để tách credential user khỏi client.

## Sơ đồ Authorization Code + PKCE

```text
Client creates code_verifier / code_challenge
Browser → Authorization Server: authorize + scope + state + challenge
User approves → Authorization Server returns authorization code
Client → Token Endpoint: code + code_verifier
Client receives access token → calls Resource Server
```

## Hãy tự nhớ

Một ứng dụng nhận access token và nói: “OAuth đã đăng nhập user nên tôi biết danh tính của họ.” Phần nào trong kết luận này chưa được OAuth 2.0 tự bảo đảm?

## Thực hành 45 phút

Vẽ một ứng dụng ghi chú muốn đọc danh bạ từ API khác. Đặt bốn role vào sơ đồ, chọn scope tối thiểu, vẽ code exchange với PKCE, rồi chỉ ra resource server kiểm tra gì cho `GET /contacts`. Thêm nhánh code bị chặn trước khi đổi token.

## Hoàn tất khi

Bạn nêu được bốn role OAuth, phân biệt access token với kết quả Authentication, và giải thích được code + PKCE bảo vệ luồng authorization ra sao.

## Technical terms

Tra [technical-terms.md](technical-terms.md): OAuth 2.0, Resource Owner, Client, Authorization Server, Resource Server, Scope, Authorization Code, PKCE, State parameter.

Từ điển nhóm Authentication: [technical-terms.md](../../technical-terms.md). Từ điển toàn khóa: [technical-terms.md](../../../../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [OAuth 2.0 — bài tương tác](04-oauth-2-0.html), được tạo từ [lesson-data.json](lesson-data.json).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
