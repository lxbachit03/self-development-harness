# Single Sign-On (SSO)

## Mục tiêu

Vẽ được một luồng SSO qua Identity Provider, phân biệt SSO với một protocol cụ thể, và chỉ ra session nào thuộc IdP, session nào thuộc từng ứng dụng.

## Nguồn và phạm vi

- [OpenID Foundation: How OpenID Connect Works](https://openid.net/developers/how-connect-works/), đọc ngày 19-12-2026.
- [OpenID Connect Core 1.0, Errata Set 2](https://openid.net/specs/openid-connect-core-1_0.html), đọc ngày 19-12-2026.

Chương này dạy mục tiêu SSO qua OIDC ở mức thiết kế. SAML và cấu hình của một nhà cung cấp cụ thể nằm ngoài phạm vi.

## Ý chính

- SSO là khả năng người dùng xác thực một lần tại Identity Provider (IdP) rồi mở nhiều ứng dụng tin cậy mà không phải nhập lại thông tin đăng nhập mỗi lần; SSO là mục tiêu trải nghiệm/kiến trúc, không phải tên một protocol. [OpenID Foundation](https://openid.net/developers/how-connect-works/) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)
- Trong OIDC, ứng dụng đóng vai trò Relying Party (RP). RP chuyển browser tới OpenID Provider (OP); OP xác thực user và trả kết quả để RP kiểm tra. [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html#introduction)
- Mỗi RP vẫn phải kiểm tra token/response rồi tạo session cục bộ của ứng dụng. Một phiên IdP còn hiệu lực có thể giúp lần đăng nhập tiếp theo diễn ra không cần nhập lại credential, nhưng không đồng nghĩa mọi ứng dụng chia sẻ cùng một session cookie. [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)
- SSO làm trải nghiệm thuận tiện nhưng tăng tác động nếu tài khoản hoặc IdP bị chiếm. Thiết kế cần xét MFA, thời hạn phiên, logout, thu hồi quyền, audience của token và quy trình khi IdP không sẵn sàng. [OpenID Connect Core — Security Considerations](https://openid.net/specs/openid-connect-core-1_0.html#Security)
- Logout khỏi một RP không tự động chứng minh mọi RP hay IdP session đã bị logout; cần xác định rõ phạm vi logout và cơ chế phối hợp.

## Sơ đồ luồng OIDC SSO

```text
Browser → RP A → OP/IdP → authenticate or reuse IdP session
        ← authorization code ← OP/IdP
RP A exchanges code, validates ID token, creates local session
Browser → RP B → OP/IdP session may avoid another credential prompt
RP B validates its own response and creates its own local session
```

## Hãy tự nhớ

User đã đăng nhập App A, rồi mở App B. Vì sao App B vẫn phải xác minh response của OP và tạo session riêng, thay vì tin cookie của App A?

## Thực hành 45 phút

Vẽ SSO cho hai ứng dụng và một OP. Ghi rõ redirect URI, authorization code, ID token, session IdP và hai session ứng dụng. Thêm nhánh IdP session hết hạn, logout ở một ứng dụng, và IdP mất kết nối. Chỉ ra tài nguyên nào còn truy cập được ở từng nhánh.

## Hoàn tất khi

Bạn giải thích được SSO là mục tiêu chứ không phải protocol, phân biệt được OP với RP, và vẽ được các session độc lập qua một flow OIDC.

## Technical terms

Tra [technical-terms.md](technical-terms.md): SSO, Identity Provider, OpenID Provider, Relying Party, OIDC, ID Token.

Từ điển nhóm Authentication: [technical-terms.md](../../technical-terms.md). Từ điển toàn khóa: [technical-terms.md](../../../../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [Single Sign-On (SSO) — bài tương tác](03-single-sign-on.html), được tạo từ [lesson-data.json](lesson-data.json).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
