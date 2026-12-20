# Connection pooling

[Mở bài tương tác](03-connection-pooling.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Bạn sẽ nhìn connection pool như một nguồn tài nguyên có giới hạn, liên hệ persistent connections của HTTP và multiplexing của HTTP/2.

## Nguồn và phạm vi

Nguồn chính: [RFC 9112 — HTTP/1.1; RFC 9113 — HTTP/2](https://www.rfc-editor.org/rfc/rfc9112.html), RFC 9112 and RFC 9113 (June 2022); accessed 2026-12-20. Chương này dùng các metric và nguyên tắc trong nguồn để xây mô hình chẩn đoán; không thay thế tài liệu triển khai của từng vendor.

## Ý chính

- Connection pooling giữ một nhóm connection đã mở để request có thể mượn và trả lại.
- HTTP/1.1 mặc định hỗ trợ persistent connection, nên nhiều request có thể dùng lại một connection.
- HTTP/2 multiplexes nhiều stream trong một connection TCP; stream và connection là hai lớp khái niệm khác nhau.
- Pool phải có giới hạn, timeout và quy tắc khi không còn connection rảnh.

## Hãy tự nhớ

Một đồng nghiệp nói: “Tạo connection mới cho mọi request luôn đơn giản và nhanh hơn pool.” Hãy nêu chi phí và trade-off khiến pool hữu ích.

## Thực hành 45 phút

Vẽ pool có 3 connection, 5 request và trạng thái idle/in-use. Thêm trường hợp request thứ tư phải chờ, rồi so sánh với HTTP/2 có nhiều stream trên một connection.

## Hoàn tất khi

Bạn giải thích được các khái niệm chính bằng sơ đồ path, nhận diện được một nhầm lẫn phổ biến và nêu được cách kiểm tra bằng metric phù hợp.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
