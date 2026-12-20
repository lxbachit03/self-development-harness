# TCP/IP Model và ánh xạ với mô hình năm lớp

[Mở bài tương tác](03-tcp-ip-model.html) · [Dữ liệu bài học](lesson-data.json)

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

## Mục tiêu

Phân biệt TCP/IP protocol suite với mô hình năm lớp CNP3, rồi ánh xạ application, transport, internet/network, link và physical vào một flow web.

## Nguồn và phạm vi

Đọc ngày 20-12-2026 từ [RFC 1122 — Communication Layers](https://www.rfc-editor.org/rfc/rfc1122.html), [RFC 9293 — TCP](https://www.rfc-editor.org/rfc/rfc9293.html) và [CNP3 — The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html). Bài giải thích các ranh giới kiến trúc và trách nhiệm giao thức. Bỏ qua lịch sử đầy đủ của OSI, routing protocol và chi tiết TCP header.

## Ý chính

- RFC 1122 mô tả Internet protocol suite với application, transport, internet và link layers; RFC 1123 bổ sung application/support requirements.
- CNP3 dùng mô hình năm lớp để học: application, transport, network, datalink và physical. Mô hình này là phiên bản giản lược của OSI.
- Internet layer/IP chuyển datagram giữa host và không tự bảo đảm end-to-end delivery. Transport như TCP cung cấp dịch vụ end-to-end đáng tin cậy khi ứng dụng cần.
- Link layer phục vụ mạng kết nối trực tiếp. Physical layer truyền bits qua môi trường vật lý.

## Hãy tự nhớ

Nếu một người nói “TCP/IP chỉ có TCP và IP”, bạn sẽ dùng bốn lớp của RFC 1122 và năm lớp CNP3 để sửa cách hiểu đó thế nào?

## Thực hành 45 phút

Vẽ hai cột. Cột một ghi RFC 1122: application, transport, internet, link. Cột hai ghi CNP3: application, transport, network, datalink, physical. Nối các phần gần tương ứng và đánh dấu nơi CNP3 tách link thành datalink và physical.

## Hoàn tất khi

Bạn giải thích được TCP/IP là protocol suite và kiến trúc, phân biệt IP với TCP, và ánh xạ được một request web qua hai cách chia lớp.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).
