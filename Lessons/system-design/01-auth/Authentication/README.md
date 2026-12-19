# Authentication — xác minh danh tính

## Mục tiêu

Giải thích được Authentication (AuthN) xác minh điều gì, authenticator khác digital identity ra sao, và session giúp server nối các request tiếp theo như thế nào.

## Nguồn và phạm vi

Đọc [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), tập trung vào Introduction, Session Management, re-authentication, authentication errors, automated attacks và Logging and Monitoring. Phần này là góc nhìn thiết kế; không hướng dẫn chọn thuật toán hash hay cấu hình nhà cung cấp identity.

## Ý chính

- AuthN kiểm tra một cá nhân, entity hoặc website có đúng như khai báo bằng cách xác minh một hay nhiều authenticator. Password, fingerprint và security token là ví dụ trong nguồn.
- Digital identity là định danh duy nhất trong ngữ cảnh của một dịch vụ; identity proofing là câu hỏi riêng về việc ràng buộc danh tính số với một người thật. Đừng mặc định mọi tài khoản ứng dụng đều đã chứng minh danh tính ngoài đời.
- Session Management giữ trạng thái của entity qua các request. Server duy trì session; session identifier được truyền qua lại giữa client và server, và OWASP khuyến nghị giá trị duy nhất theo user, khó đoán.
- Với thay đổi nhạy cảm hoặc sự kiện rủi ro như recovery/reset password hay hành vi đáng ngờ, nguồn khuyến nghị cân nhắc re-authentication. Đăng nhập ban đầu không phải lúc nào cũng đủ cho một thao tác nhạy cảm.
- MFA và login throttling giúp chống tấn công tự động dựa trên password. Một kiểm soát riêng lẻ không bảo đảm bảo vệ hoàn toàn; nguồn khuyến nghị cách tiếp cận defense-in-depth.
- Phản hồi login/recovery nên tránh tiết lộ account có tồn tại hay không. Logging và monitoring các lần thất bại giúp phát hiện và điều tra vấn đề.

## Hãy tự nhớ

Một phiên đăng nhập còn mở trên máy dùng chung; người khác thử đổi email tài khoản. Điều gì khiến session hiện có chưa đủ bằng chứng cho thao tác nhạy cảm? Server cần giữ loại trạng thái nào để nhận request tiếp theo?

## Thực hành 45 phút

Vẽ `client → login/authenticator → server session → session identifier → request tiếp theo`. Thêm bước re-authentication trước đổi email, một nhánh login thất bại với thông báo không tiết lộ account tồn tại, và một log event không ghi bí mật. Đối chiếu từng quyết định với các mục đã đọc trong OWASP.

## Hoàn tất khi

Bạn phân biệt được authentication, authenticator, digital identity và identity proofing; giải thích được session identifier; và nêu được khi nào nên re-authenticate, bảo vệ login và theo dõi thất bại.

## Technical terms

Tra [technical-terms.md](../../technical-terms.md): Authentication (AuthN), Authenticator, Digital identity, Identity proofing, Session management, Session identifier, MFA, Re-authentication, Account enumeration, Security logging.