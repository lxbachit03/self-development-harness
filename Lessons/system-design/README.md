# System design — Auth

Lộ trình nhập môn thiết kế **xác thực danh tính** và **cấp quyền** trong một ứng dụng web. Học một chương theo thứ tự; chương Auth được chia thành hai phần để bạn có thể đọc riêng `Authentication` và `Authorization`.

Mentor của course: [MENTOR.md](MENTOR.md).

| Chương | Kết quả học tập |
| :-- | :-- |
| 1. [Auth — danh tính và quyền truy cập](01-auth/README.md) | Vẽ được request từ lúc xác định danh tính đến quyết định cho phép hoặc từ chối thao tác trên một resource. |

## Phần trong chương

- [Authentication](01-auth/Authentication/README.md): kiểm tra một người dùng hoặc entity có đúng là điều họ khai báo không, rồi duy trì session giữa các request.
- [Authorization](01-auth/Authorization/README.md): quyết định một entity được làm thao tác nào trên resource cụ thể; áp dụng quyền tối thiểu, từ chối mặc định và kiểm tra từng request.

Từ điển chung: [technical-terms.md](technical-terms.md). Bài tương tác sáu lăng kính và lộ trình bảy ngày: [system-design.html](system-design.html), được tạo từ [lesson-data.json](lesson-data.json).

## Nguồn và phạm vi

Nguồn là hai tài liệu trong [OWASP Cheat Sheet Series](https://github.com/OWASP/CheatSheetSeries/tree/ad0e0e691f66a6cfb85f6146ce51174e770ceefc/cheatsheets), revision `ad0e0e691f66a6cfb85f6146ce51174e770ceefc`, đọc ngày 18-12-2026:

- [Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)

Chương tập trung vào ranh giới giữa AuthN và AuthZ, session, quyền theo resource/action, xử lý thất bại và logging. Chương chưa đi sâu vào mật mã, cấu hình framework, thiết kế đầy đủ OAuth/OIDC, lưu mật khẩu hay các ngôn ngữ policy nâng cao.