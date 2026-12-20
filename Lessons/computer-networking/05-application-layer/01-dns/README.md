# Chương 4 — Tên miền và DNS

[Mở bài tương tác](01-dns.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Phân biệt tên người dùng nhớ được với địa chỉ kỹ thuật mà mạng cần để chuyển packet.

## Ý chính

- Network và transport layers dùng addresses; người dùng thường chọn names khi truy cập dịch vụ. Name service ánh xạ tên sang địa chỉ. [Naming and addressing](https://beta.computer-networking.info/syllabus/default/principles/naming.html)
- DNS là cơ sở dữ liệu phân tán: mỗi nameserver giữ một phần dữ liệu và trả lời truy vấn thuộc phạm vi của nó. [Naming and addressing](https://beta.computer-networking.info/syllabus/default/principles/naming.html)
- Việc ánh xạ tên có thể thay đổi khi dịch vụ chuyển máy chủ hoặc cần chia tải; người dùng vẫn dùng tên quen thuộc. [Naming and addressing](https://beta.computer-networking.info/syllabus/default/principles/naming.html)

## Hãy tự nhớ

Khi bạn nhập một domain name, vì sao ứng dụng cần hỏi name service trước khi gửi yêu cầu tới server?

## Thực hành 45 phút

Vẽ chuỗi `domain name → DNS query → address → packet`. Ghi rõ phần nào là tên, phần nào là địa chỉ, và host nào sẽ dùng địa chỉ để chuyển tiếp dữ liệu.

## Hoàn tất khi

Bạn giải thích được DNS dùng để làm gì và nói được vì sao tên miền không giống địa chỉ mạng.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): Domain name, DNS, Network address, Name server.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
