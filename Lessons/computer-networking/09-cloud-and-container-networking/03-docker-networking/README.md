# Docker networking

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

## Mục tiêu

Bạn sẽ mô hình hóa container như process có network namespace, interface, route và DNS, rồi phân biệt kết nối nội bộ với port được publish ra host.

## Nguồn và phạm vi

- [Nguồn chính thức 1](https://docs.docker.com/engine/network/), đọc ngày 2026-12-20.
- [Nguồn chính thức 2](https://docs.docker.com/engine/network/drivers/bridge/), đọc ngày 2026-12-20.
- [Nguồn chính thức 3](https://docs.docker.com/engine/network/port-publishing), đọc ngày 2026-12-20.
- [Nguồn chính thức 4](https://docs.docker.com/engine/network/drivers/host/), đọc ngày 2026-12-20.

Bài học dùng các tài liệu trên làm nguồn duy nhất. Đây là mô phỏng kiến trúc và luồng. Không chạy lệnh, không tạo tài nguyên cloud, không triển khai cluster.

## Ý chính

- Container có network interface, IP, gateway, route table và DNS view.
- User-defined bridge cho container cùng mạng giao tiếp bằng tên.
- Port publishing map host port tới container port và có thể dùng NAT/PAT.
- Host network bỏ network isolation nên port mapping không còn tác dụng.

## Hãy tự nhớ

Lần theo request host:8080 → container:80 và frontend → database trên bridge.

## Thực hành 45 phút

Vẽ frontend và database trên user-defined bridge, publish frontend ra localhost, rồi đánh dấu vì sao database không cần publish port ra ngoài.

## Hoàn tất khi

Bạn giải thích được sáu lăng kính trong bài, vẽ được flow chính và nêu được một trade-off có điều kiện.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

## Bài tương tác

Mở [lesson-data.json](lesson-data.json) hoặc [03-docker-networking.html](03-docker-networking.html).
