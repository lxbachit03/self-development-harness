# Technical terms — Authorization

Thuật ngữ riêng của Authorization. Từ điển khóa học ở
[technical-terms.md](../../technical-terms.md).

| Term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Authorization (AuthZ)** | Quyết định entity có được phép thực hiện action trên resource cụ thể hay không. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction) |
| **Subject** | Entity được xét trong quyết định truy cập. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction) |
| **Resource** | Dữ liệu hoặc chức năng mà request muốn sử dụng. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction) |
| **Operation / action** | Hành động request muốn làm trên resource. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |
| **Least privilege** | Chỉ cấp quyền tối thiểu cần thiết cho từng công việc và resource. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |
| **Deny by default** | Không có rule cho phép rõ ràng thì từ chối request. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#deny-by-default) |
| **Access control check** | Kiểm tra quyền trên từng request, object và functionality ở server-side. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request) |
| **Trust boundary** | Ranh giới xác định nơi kiểm tra và áp dụng quy tắc truy cập. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |
| **IDOR (Insecure Direct Object Reference)** | Lỗi kiểm soát truy cập khi user đổi ID để chạm vào object của người khác. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#ensure-lookup-ids-are-not-accessible-even-when-guessed-or-cannot-be-tampered-with) |
| **Privilege escalation** | User có quyền ngoài phạm vi được phép, theo chiều ngang hoặc chiều dọc. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#introduction) |
| **RBAC (Role-Based Access Control)** | Mô hình gắn permission với role của user. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#prefer-attribute-and-relationship-based-access-control-over-rbac) |
| **ABAC (Attribute-Based Access Control)** | Mô hình dùng thuộc tính của user, resource hoặc môi trường để quyết định. | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#enforce-least-privileges) |

Từ điển của chương Auth: [01-auth/technical-terms.md](../technical-terms.md).
