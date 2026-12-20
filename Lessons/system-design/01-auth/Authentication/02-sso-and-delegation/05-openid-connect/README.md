# OpenID Connect (OIDC)

## Mục tiêu

Vẽ được OIDC Authorization Code Flow và biết client kiểm tra ID token nào trước khi tạo session cho user.

## Nguồn và phạm vi

- [OpenID Connect Core 1.0, Errata Set 2](https://openid.net/specs/openid-connect-core-1_0.html), đọc ngày 19-12-2026.
- [RFC 9700 — Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700.html), đọc ngày 19-12-2026.

## Ý chính

- OIDC là identity layer trên OAuth 2.0. Client yêu cầu authentication bằng scope `openid`; OIDC trả ID Token chứa claims về sự kiện xác thực end-user. [OIDC Core §1](https://openid.net/specs/openid-connect-core-1_0.html#Introduction)
- ID Token và Access Token khác nhau: ID Token nói về Authentication cho client; Access Token được dùng để gọi protected resource. Đừng gửi ID Token tới API như thể nó là access token. [OIDC Core §2](https://openid.net/specs/openid-connect-core-1_0.html#IDToken)
- Theo Authorization Code Flow, RP nhận code qua redirect rồi đổi code tại token endpoint; sau đó kiểm tra ID Token trước khi tạo session cục bộ. [OIDC Core §3.1](https://openid.net/specs/openid-connect-core-1_0.html#CodeFlowAuth)
- Client kiểm tra chữ ký, `iss`, `aud`, `exp` và `nonce` khi được gửi; mỗi claim gắn với yêu cầu bảo vệ khác nhau. RFC 9700 khuyến nghị PKCE cho public clients và yêu cầu transaction-specific binding. [OIDC Core §3.1.3.7](https://openid.net/specs/openid-connect-core-1_0.html#IDTokenValidation) · [RFC 9700 §2.1.1](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.1.1)
- OIDC có thể dùng để xây SSO qua OP/IdP và nhiều RP, nhưng mỗi RP vẫn phải xác minh response và quản lý session của mình. [OIDC Core](https://openid.net/specs/openid-connect-core-1_0.html)

## Sơ đồ luồng

```text
RP → OP/IdP: authorization request + openid scope + state + nonce + PKCE
User authenticates → OP returns authorization code
RP exchanges code → ID Token + Access Token
RP validates ID Token → creates local application session
Access Token → Resource Server (when API access is needed)
```

## Hãy tự nhớ

Client nhận `id_token` và `access_token`. Token nào xác nhận sự kiện Authentication cho client? Token nào dùng cho API? Hãy nêu ba claim cần kiểm tra trên ID token.

## Thực hành 45 phút

Vẽ OIDC login cho một web app và một API. Đánh dấu OP, RP, authorization endpoint, token endpoint, redirect URI, code, PKCE, `state`, `nonce`, ID Token và Access Token. Thêm nhánh `aud` không khớp; quyết định client phải làm gì.

## Hoàn tất khi

Bạn giải thích được OIDC khác OAuth 2.0 thế nào, phân biệt hai token, và liệt kê được các kiểm tra chính trước khi tạo app session.

## Technical terms

Tra [technical-terms.md](technical-terms.md): OIDC, OpenID Provider, Relying Party, ID Token, Access Token, Nonce, State parameter, PKCE.

Từ điển nhóm Authentication: [technical-terms.md](../../technical-terms.md). Từ điển toàn khóa: [technical-terms.md](../../../../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [OpenID Connect (OIDC) — bài tương tác](05-openid-connect.html), được tạo từ [lesson-data.json](lesson-data.json).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
