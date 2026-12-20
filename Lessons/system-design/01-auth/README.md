# Chương 1 — Auth: danh tính và quyền truy cập

## Mục tiêu

Thiết kế được luồng cơ bản của một request web: xác định khi nào cần Authentication (AuthN), nối các request bằng session, rồi kiểm tra Authorization (AuthZ) cho đúng action trên đúng resource. AuthN xác minh danh tính; AuthZ quyết định quyền, nên đăng nhập thành công không tự động cho phép mọi thao tác.

## Nguồn và phạm vi

Đọc phần Introduction, session, authentication errors, MFA/re-authentication và logging trong [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html); đọc phần Introduction, least privilege, deny by default, per-request checks, object identifiers, server-side checks, safe failures và logging trong [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). Cả hai được ghim tại revision `ad0e0e691f66a6cfb85f6146ce51174e770ceefc`, đọc ngày 18-12-2026.

## Bản đồ hệ thống

```mermaid
flowchart LR
    C[Client] --> R[Request]
    R --> P{Public resource?}
    P -->|No, needs identity| A[Authentication]
    A --> S[Session / identity state]
    P -->|May be anonymous| X[Request context]
    S --> X
    X --> Z[Authorization: entity + action + resource]
    Z -->|Permit| H[Resource or operation]
    Z -->|Deny| E[Safe failure response]
    Z --> L[Security logs]
```

Sơ đồ là mô hình tư duy, không phải mọi ứng dụng đều dùng cùng một kiến trúc. Một resource công khai có thể cho phép anonymous access; resource riêng tư cần quyết định quyền phù hợp. Authorization vẫn phải xét request và resource, không chỉ xem client đã đăng nhập hay chưa. [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#introduction) · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction)

## Sáu lăng kính

- **Mục đích:** xác minh danh tính khi cần và giới hạn thao tác trên dữ liệu/chức năng theo quyền.
- **Ranh giới:** AuthN kiểm tra danh tính; AuthZ xét một request cụ thể. Giao diện client không phải nơi quyết định cuối cùng.
- **Thành phần:** subject, authenticator, digital identity, session, resource, action và quy tắc permission.
- **Luồng:** request công khai có thể là anonymous; request cần danh tính đi qua AuthN/session; cả hai vẫn được xét theo chính sách truy cập.
- **Phản hồi:** phản hồi đăng nhập nên tránh tiết lộ account tồn tại; lỗi truy cập cần xử lý an toàn và có log phù hợp.
- **Điểm đòn bẩy:** lập ma trận user/resource/action từ lúc thiết kế; áp dụng quyền tối thiểu, deny by default và kiểm tra mọi request.

## Phần trong chương

1. [Authentication](Authentication/README.md): authenticator, digital identity, session, xác thực lại, MFA và phản hồi đăng nhập.
   - [JWT-based Authentication](Authentication/01-session-and-token/01-jwt-based-authentication/README.md)
   - [Session-based Authentication](Authentication/01-session-and-token/02-session-based-authentication/README.md)
   - [Single Sign-On (SSO)](Authentication/02-sso-and-delegation/03-single-sign-on/README.md)
   - [OAuth 2.0](Authentication/02-sso-and-delegation/04-oauth-2-0/README.md)
   - [OpenID Connect (OIDC)](Authentication/02-sso-and-delegation/05-openid-connect/README.md)
   - [Certificate Authentication / mTLS](Authentication/06-certificate-mtls/README.md)
2. [Authorization](Authorization/README.md): resource/action, least privilege, deny by default, kiểm tra object-level và xử lý từ chối.

## Hãy tự nhớ

Một user đã đăng nhập sửa `account_id` trong URL để xem tài khoản khác. Developer nói: “User đã qua màn login nên request này hợp lệ; frontend cũng đã ẩn nút sửa.” Hãy phân biệt điều mà AuthN đã xác nhận với quyết định AuthZ còn phải làm, rồi chỉ ra ở đâu cần kiểm tra quyền.

## Thực hành 45 phút

Vẽ luồng cho `GET /accounts/901` và `POST /accounts/901/transfers`. Với mỗi request, ghi subject, action, resource, có cần AuthN hay resource công khai, session nào nối request với user, điều kiện cho phép, quyết định mặc định khi không có rule, và sự kiện cần log. Thử đổi ID `901` thành `523`; đối chiếu thiết kế với khuyến nghị kiểm tra object cụ thể trong nguồn OWASP.

## Hoàn tất khi

Bạn giải thích được AuthN khác AuthZ thế nào; vẽ được session và kiểm tra quyền cho mỗi request; nhận ra kiểm tra ở client không đủ; và mô tả được least privilege, deny by default cùng xử lý lỗi an toàn.

## Technical terms

Tra [technical-terms.md](technical-terms.md): Authentication (AuthN), Authorization (AuthZ), Authenticator, Digital identity, Session management, Subject, Resource, Operation/action, Least privilege, Deny by default, Access control check, IDOR, Security logging.

Từ điển toàn khóa: [technical-terms.md](../technical-terms.md).

Bài tương tác sáu lăng kính và kế hoạch 7 ngày cho chương Auth: [system-design.html](../system-design.html), được tạo từ [lesson-data.json](../lesson-data.json).
