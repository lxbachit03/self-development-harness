# Authorization — quyết định quyền truy cập

## Mục tiêu

Thiết kế được một quyết định AuthZ dựa trên entity, resource, operation và ngữ cảnh cần thiết; bảo đảm user chỉ nhận quyền tối thiểu và mọi request được kiểm tra ở server-side hoặc boundary đáng tin cậy.

## Nguồn và phạm vi

Đọc [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), tập trung vào Introduction, least privilege, deny by default, validation on every request, object identifiers, location of checks, safe failures và logging. Phần này giới thiệu tư duy hệ thống; không chọn framework hay xây policy language hoàn chỉnh.

## Ý chính

- Authorization quyết định một action/service có được chấp thuận cho entity cụ thể không. User đã authenticated vẫn có thể không được phép đọc mọi resource hoặc thực hiện mọi operation; một resource công khai cũng có thể cho anonymous user truy cập.
- Khi thiết kế, liệt kê loại user, resource và operation như read/write/update/delete; quyết định user nào có thể làm gì trên resource nào. Nếu policy phụ thuộc attributes, hãy xác định các nhóm attribute cần xét.
- Least privilege cấp đúng những quyền tối thiểu cần cho công việc, cả giữa các resource khác nhau và giữa các mức quyền. Deny by default từ chối request không có rule cho phép rõ ràng.
- Kiểm tra permission trên mọi request, cho đúng object/functionality. Không dựa vào việc ID khó đoán: user đổi ID trong URL không được phép xem object của người khác nếu không có permission.
- Kiểm tra ở client chỉ giúp giao diện; logic quyết định quyền cần ở server-side, gateway hoặc serverless function. Khi check thất bại, xử lý an toàn, gom logic xử lý lỗi hợp lý và tránh đưa dữ liệu nhạy cảm vào phản hồi.
- Log truy cập cần đủ để phát hiện và điều tra, đồng thời không ghi thừa dữ liệu nhạy cảm.

## Hãy tự nhớ

Một user có role `customer` gọi `GET /accounts/523`, dù tài khoản `523` thuộc về người khác. Vì sao role hợp lệ chưa đủ để cấp quyền? Hãy nêu resource cụ thể và nơi quyết định truy cập phải diễn ra.

## Thực hành 45 phút

Lập ma trận nhỏ gồm `customer`, `support`, `admin`; các resource `own account`, `other account`, `support note`; và operation `read`, `update`, `transfer`. Đánh dấu quyền cần thiết theo yêu cầu kinh doanh. Viết mặc định khi không có rule; sau đó sửa object ID trong một request và kiểm tra thiết kế vẫn từ chối truy cập chéo user. Dùng nguồn để đối chiếu least privilege, per-request checks và server-side enforcement.

## Hoàn tất khi

Bạn xây được ma trận entity/resource/action, giải thích được least privilege và deny by default, nhận ra IDOR, và chỉ ra vì sao từng request phải được kiểm tra bên server.

## Technical terms

Tra [technical-terms.md](technical-terms.md): Authorization (AuthZ), Subject, Resource, Operation/action, Least privilege, Deny by default, Access control check, Trust boundary, IDOR, Privilege escalation, RBAC, ABAC.

Từ điển chương Auth: [technical-terms.md](../technical-terms.md). Từ điển toàn khóa: [technical-terms.md](../../technical-terms.md).

Bài tương tác sáu lăng kính và lộ trình bảy ngày: [Authorization — quyết định quyền truy cập — bài tương tác](authorization.html), được tạo từ [lesson-data.json](lesson-data.json).
