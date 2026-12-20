# Chương 3 — Packet và routing

[Mở bài tương tác](05-packets-and-routing.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích cách packet đi giữa hai host ở các mạng khác nhau qua router.

## Ý chính

- Network layer nối các host ở những mạng khác nhau bằng các hệ thống trung gian gọi là routers; packet là đơn vị dữ liệu của lớp này. [Building a network](https://beta.computer-networking.info/syllabus/default/principles/network.html)
- Trong datagram organization, packet chứa địa chỉ nguồn, địa chỉ đích và dữ liệu. [Building a network](https://beta.computer-networking.info/syllabus/default/principles/network.html)
- Router tra destination address trong forwarding table để chọn outgoing interface cho bước kế tiếp. [Building a network](https://beta.computer-networking.info/syllabus/default/principles/network.html)

## Hãy tự nhớ

Một packet tới router R1 nhưng host đích nằm sau R2. R1 cần đọc phần nào để quyết định bước tiếp theo, và đâu là đích cuối của packet?

## Thực hành 45 phút

Vẽ host A → R1 → R2 → host B. Trên packet ghi địa chỉ nguồn và đích. Tạo một forwarding-table entry đơn giản cho mỗi router, rồi lần theo next hop tới B.

## Hoàn tất khi

Bạn giải thích được vì sao địa chỉ đích khác với next hop, và vai trò của forwarding table.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): Network layer, Packet, Datagram, Router, Forwarding table, Network address.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
