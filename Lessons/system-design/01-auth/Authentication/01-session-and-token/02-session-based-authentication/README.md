# Session-based Authentication

## Mục tiêu

Vẽ được cách server tạo và tra session qua nhiều request, phân biệt session với session cookie, và nêu cách bảo vệ vòng đời session.

## Nguồn và phạm vi

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), đọc ngày 19-12-2026.
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), đọc ngày 19-12-2026.

## Ý chính

- Authentication xác minh danh tính ban đầu. Sau đó server tạo session và nối các request tiếp theo với session đó. [OWASP Session Management — Introduction](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#introduction)
- Session là trạng thái do ứng dụng quản lý. Session identifier là giá trị opaque mà server dùng để tra bản ghi. Session cookie là cách browser gửi identifier; cookie không phải bản ghi session. [OWASP Session Management — Session ID](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#session-id-properties)
- Server-side session store có thể nằm trong process hoặc kho chia sẻ. Dùng kho chia sẻ vẫn là stateful design dù nhiều instance có thể phục vụ request. [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- Bảo vệ cookie bằng thuộc tính phù hợp như `Secure`, `HttpOnly` và `SameSite`; không đặt session identifier vào URL. Cookie được gửi tự động theo quy tắc browser nên cần xét cả CSRF. [OWASP Session Management — Cookies](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#cookies)
- Tạo session identifier khó đoán, đổi ID sau đăng nhập hoặc thay đổi privilege, đặt idle/absolute expiry, và hủy session phía server khi logout hoặc khi cần revoke. [OWASP Session Management — Session ID Life Cycle](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#session-id-life-cycle)
- Authentication thành công không đồng nghĩa Authorization cho mọi object. Server vẫn kiểm tra permission trên từng request. [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request)

## Hãy tự nhớ

Người dùng đăng nhập xong, browser gửi `Cookie: session_id=...` ở request sau. Phần nào là cookie, phần nào là session, và server dùng ID đó làm gì?

## Thực hành 45 phút

Vẽ `login → server creates session → Set-Cookie → next request → session lookup → authorization`. Thêm đổi session ID sau đăng nhập, logout/revoke, cookie flags và tình huống hai instance cùng cần tra một session. Đánh dấu điểm nào lưu state và điểm nào kiểm tra quyền.

## Hoàn tất khi

Bạn phân biệt được session với cookie, mô tả được lookup server-side, và giải thích được rotate, expiry, revoke cùng cookie protections.

## Technical terms

Tra [technical-terms.md](technical-terms.md): Session management, session identifier, session cookie, session store, session rotation, session expiration.

Từ điển nhóm Authentication: [technical-terms.md](../../technical-terms.md). Từ điển toàn khóa: [technical-terms.md](../../../../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [Session-based Authentication — bài tương tác](02-session-based-authentication.html), được tạo từ [lesson-data.json](lesson-data.json).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
