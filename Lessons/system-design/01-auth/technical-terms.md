# Technical terms — Auth

Thuật ngữ riêng của chương Auth. Từ điển hợp nhất của khóa học ở
[technical-terms.md](../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Authentication (AuthN)** | Kiểm tra một cá nhân, entity hoặc website có đúng như họ khai báo hay không bằng một hay nhiều authenticator. | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#introduction) |
| **Authorization (AuthZ)** | Quyết định entity cụ thể có được phép thực hiện action hoặc dùng resource đang yêu cầu hay không. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction) |
| **Authenticator** | Thông tin hoặc vật chứng hỗ trợ xác minh danh tính, như password, fingerprint hoặc security token. | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#introduction) |
| **Digital identity** | Biểu diễn duy nhất của một subject trong phạm vi dịch vụ số. | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#introduction) |
| **Session management** | Cách server giữ trạng thái entity để xử lý các request tiếp theo trong cùng giao dịch. | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#introduction) |
| **Subject** | Cá nhân hoặc entity được xét trong một giao dịch hay quyết định truy cập. | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#introduction) |
| **Resource** | Dữ liệu hoặc chức năng mà request muốn đọc, tạo, sửa, xóa hoặc sử dụng. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction) |
| **Operation / action** | Việc request muốn thực hiện trên resource, như read, update hoặc delete. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |
| **Least privilege** | Chỉ cấp quyền tối thiểu cần thiết cho công việc và resource cụ thể. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |
| **Deny by default** | Request không có rule cho phép rõ ràng sẽ bị từ chối. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#deny-by-default) |
| **Access control check** | Kiểm tra permission cho đúng request, object và functionality ở server-side hoặc boundary tin cậy. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request) |
| **Trust boundary** | Ranh giới xác định nơi và quy tắc cần áp dụng cho user, resource và operation. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |
| **IDOR (Insecure Direct Object Reference)** | Lỗi cho phép đổi object identifier để đọc hoặc sửa resource của người khác mà không kiểm tra quyền. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#ensure-lookup-ids-are-not-accessible-even-when-guessed-or-cannot-be-tampered-with) |
| **Privilege escalation** | User nhận thêm quyền ngoài phạm vi được phép, theo chiều ngang hoặc chiều dọc. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction) |
| **RBAC (Role-Based Access Control)** | Gắn quyền với role rồi xét role của user khi quyết định truy cập. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#prefer-attribute-and-relationship-based-access-control-over-rbac) |
| **ABAC (Attribute-Based Access Control)** | Quyết định truy cập dựa trên thuộc tính của user, resource hoặc môi trường. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |
| **Security logging** | Ghi nhận sự kiện authentication và access control để phát hiện, điều tra và xem lại quyết định. | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#logging-and-monitoring) · [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#implement-appropriate-logging) |

Các nhóm chi tiết: [Authentication](Authentication/technical-terms.md) · [Authorization](Authorization/technical-terms.md).
