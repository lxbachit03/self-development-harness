# Stateful và Stateless

## Mục tiêu

Phân biệt HTTP stateless với state của ứng dụng; so sánh session-based và token-based auth theo nơi lưu trạng thái, khả năng revoke, scale và độ phức tạp vận hành.

## Nguồn và phạm vi

- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), đọc ngày 19-12-2026.
- [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), đọc ngày 19-12-2026.
- [OWASP JSON Web Token Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html), đọc ngày 19-12-2026.

## Ý chính

- HTTP request/response không tự nhớ tương tác trước đó. Ứng dụng có thể thêm session management để nối nhiều request thành một phiên. [OWASP Session Management — Introduction](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html#introduction)
- Stateful session: browser gửi opaque identifier; server tra trạng thái trong session store. Server dễ revoke hoặc cập nhật session, nhưng cần quản lý kho, thời hạn và chia sẻ state giữa các instance. [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- Stateless request: request được xử lý độc lập với request trước; điều này không có nghĩa resource, database hay cấu hình hệ thống không có state. [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- JWT không đồng nghĩa stateless. Nếu mỗi request kiểm tra denylist, session status hoặc database, kiến trúc vẫn phụ thuộc state phía server. Signed JWT cũng không làm claims bí mật. [OWASP JWT](https://cheatsheetseries.owasp.org/cheatsheets/JSON_Web_Token_Cheat_Sheet.html#jwt-revocation) · [REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- Stateless API không có nghĩa bỏ Authorization; mỗi request vẫn cần được kiểm tra cho đúng subject, action và resource. [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
- Chọn theo yêu cầu: nhu cầu revoke ngay, dữ liệu cần cập nhật, nơi chạy verifier, số service nhận token, kích thước token, vận hành key/store và hậu quả khi token bị lộ.

| Câu hỏi thiết kế | Stateful session | Token tự xác minh |
| :-- | :-- | :-- |
| Server giữ gì? | Bản ghi session và trạng thái liên quan. | Có thể không lookup session cho mỗi request; vẫn cần key và policy tin cậy. |
| Revoke một phiên? | Hủy bản ghi server-side. | Cần denylist, trạng thái revoke, key rotation hoặc thời hạn ngắn; mỗi cách có đánh đổi. |
| Scale ngang? | Cần store dùng chung hoặc chiến lược định tuyến phù hợp. | Dễ tránh session-local lookup, nhưng key rotation, revoke và consistency vẫn cần thiết kế. |
| JWT có luôn stateless? | Không áp dụng. | Không; cách dùng quanh token mới quyết định state. |

## Hãy tự nhớ

Một hệ thống dùng JWT nhưng tra bảng `revoked_tokens` cho mọi request. Nó còn stateless theo nghĩa “không có state server-side” không? Giải thích sự khác nhau giữa HTTP stateless và state của authentication.

## Thực hành 45 phút

Vẽ cùng một luồng `GET /accounts/42` theo session store và theo JWT. Đánh dấu state ở client, server, key store và database. So sánh logout, revoke, đổi quyền giữa hai cách. Chọn một phương án cho app nhỏ có yêu cầu thu hồi phiên ngay khi user đổi mật khẩu; nêu chi phí phải chấp nhận.

## Hoàn tất khi

Bạn phân biệt được HTTP stateless và app stateful, không đồng nhất JWT với stateless, và chọn được session model theo yêu cầu revoke/scale/vận hành.

## Technical terms

Tra [technical-terms.md](technical-terms.md): Stateless request, Stateful session, Session store, JWT, Token revocation.

Từ điển toàn khóa: [technical-terms.md](../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [Stateful và Stateless — bài tương tác](02-stateful-and-stateless.html), được tạo từ [lesson-data.json](lesson-data.json).
