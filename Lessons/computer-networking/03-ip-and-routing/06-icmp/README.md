# Chương — ICMP và tín hiệu chẩn đoán

[Mở bài tương tác](06-icmp.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được ICMP nằm cạnh IP để báo lỗi và phản hồi điều khiển, hiểu `echo request/reply`, `Destination Unreachable` và giới hạn của `ping`.

## Nguồn và phạm vi

- [RFC 792 — Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792.html), đọc ngày 20-12-2026.
- [RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812.html), đọc ngày 20-12-2026.

## Ý chính

- ICMP dùng nền IP để gửi thông báo điều khiển và lỗi, nhưng không biến IP thành giao thức tin cậy.
- `Echo Request` và `Echo Reply` hỗ trợ kiểm tra reachability, còn `Destination Unreachable` mô tả một số lý do datagram không đi tới đích.
- ICMP message có type và code để diễn tả loại tình huống; router hoặc host phát sinh message trong phạm vi trách nhiệm của nó.
- `ping` thành công chỉ chứng minh một loại phản hồi đã đi qua. Nó không chứng minh TCP port, DNS, TLS hoặc ứng dụng đang hoạt động.

## Hãy tự nhớ

`ping` tới host thành công nhưng `curl` bị timeout. Kết quả đó đã chứng minh những gì, và còn những ranh giới nào cần kiểm tra?

## Thực hành 45 phút

Vẽ một đường đi có host, router và đích. Gắn `Echo Request`, `Echo Reply` và một lỗi `Destination Unreachable` vào các bước phù hợp. Viết một kết luận mà `ping` không cho phép bạn suy ra.

## Hoàn tất khi

Bạn phân biệt được ICMP feedback với cơ chế reliability của TCP và không dùng `ping` như bằng chứng cho toàn bộ web path.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): ICMP, Echo Request, Echo Reply, Destination Unreachable, type, code, reachability.

[Nhóm chủ đề](../README.md)
