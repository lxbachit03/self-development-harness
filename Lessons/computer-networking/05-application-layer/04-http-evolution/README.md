# HTTP evolution — từ HTTP/1.1 tới HTTP/3

[Mở bài tương tác](http-evolution.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được phần semantics chung của HTTP, sự khác nhau về framing và transport giữa HTTP/1.1, HTTP/2 và HTTP/3, cùng lý do HTTP/2 và HTTP/3 cải thiện tính đồng thời.

## Nguồn và phạm vi

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html), đọc ngày 20-12-2026.
- [RFC 9112 — HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html), đọc ngày 20-12-2026.
- [RFC 9113 — HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html), đọc ngày 20-12-2026.
- [RFC 9114 — HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html), đọc ngày 20-12-2026.
- [RFC 9000 — QUIC](https://www.rfc-editor.org/rfc/rfc9000.html), đọc ngày 20-12-2026.

## Luồng học

1. HTTP semantics giữ lại ý nghĩa của request, response, method, status và representation qua các phiên bản.
2. HTTP/1.1 truyền message theo syntax text trên connection TCP.
3. HTTP/2 dùng binary frames, streams và multiplexing trên TCP.
4. HTTP/3 giữ semantics của HTTP nhưng dùng QUIC trên UDP để các stream độc lập hơn trước mất gói.

## Hãy tự nhớ

Một team nói “HTTP/3 thay đổi toàn bộ HTTP”. Hãy chỉ ra phần nào là semantics được giữ lại và phần nào là transport hoặc framing thay đổi.

## Thực hành 45 phút

Vẽ cùng một request qua ba cột HTTP/1.1, HTTP/2 và HTTP/3. Đặt vào mỗi cột transport, đơn vị framing và cách nhiều request dùng chung connection.

## Hoàn tất khi

Bạn giải thích được vì sao HTTP/2 có thể multiplex nhưng vẫn chịu ảnh hưởng của TCP head-of-line blocking, và vì sao HTTP/3 dùng QUIC để giảm phụ thuộc đó.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

[Quay lại nhóm](../README.md)
