# Encapsulation và Decapsulation

[Mở bài tương tác](04-encapsulation.html) · [Dữ liệu bài học](lesson-data.json)

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

## Mục tiêu

Theo dấu cách dữ liệu ứng dụng được bọc qua các lớp thành `segment`, `packet`, `frame` và `bits`, rồi được mở theo chiều ngược lại ở máy nhận.

## Nguồn và phạm vi

Đọc ngày 20-12-2026 từ [CNP3 — The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html), [CNP3 — Connecting two hosts](https://beta.computer-networking.info/syllabus/default/principles/reliability.html) và [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html). Bài tập trung vào ranh giới dữ liệu và trách nhiệm từng lớp. Bỏ qua chi tiết mã hóa tín hiệu, bit stuffing và layout header của từng protocol.

## Ý chính

- `Encapsulation` là cách mỗi lớp nhận dữ liệu từ lớp trên, thêm thông tin điều khiển cần cho dịch vụ của mình rồi chuyển xuống lớp dưới.
- Theo mô hình năm lớp của CNP3, application data trở thành `segment` ở transport, `packet` ở network, `frame` ở datalink và `bits` ở physical.
- `Decapsulation` diễn ra ở máy nhận. Mỗi lớp xử lý phần mình rồi giao payload còn lại cho lớp trên.
- `Packet` có thể đi qua nhiều router, còn `frame` chỉ phục vụ một link trực tiếp tại từng chặng.

## Hãy tự nhớ

Một HTTP request đi xuống stack và qua hai router. Hãy đánh dấu đơn vị dữ liệu ở máy gửi, trên từng link và ở máy nhận. Header nào được tạo lại ở mỗi chặng?

## Thực hành 45 phút

Vẽ hai host với một router ở giữa. Bọc chuỗi `GET /` thành segment, packet, frame và bits. Sau đó vẽ chiều ngược lại ở máy nhận. Ghi rõ phần nào là payload của lớp kế tiếp và frame thay đổi ở chặng mới.

## Hoàn tất khi

Bạn giải thích đúng bốn lần bọc, phân biệt packet với frame, và mô tả được decapsulation mà không nói router mở nội dung ứng dụng ở mọi chặng.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).
