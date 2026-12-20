# Chương — NAT và PAT

[Mở bài tương tác](04-nat-and-pat.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được vì sao mạng private cần dịch địa chỉ, phân biệt Basic NAT với NAPT/PAT và lần theo một mapping cho request outbound.

## Nguồn và phạm vi

- [RFC 3022 — Traditional NAT](https://www.rfc-editor.org/rfc/rfc3022.html), đọc ngày 20-12-2026.
- [RFC 3235 — NAT-friendly application design](https://www.rfc-editor.org/rfc/rfc3235.html), đọc ngày 20-12-2026.

## Ý chính

- Basic NAT ánh xạ địa chỉ IP giữa hai realm; NAPT mở rộng mapping tới TCP/UDP port hoặc ICMP query ID.
- PAT là cách gọi phổ biến cho NAPT khi nhiều host private dùng chung một public address nhờ các port khác nhau.
- NAT giữ state của mapping và thường hỗ trợ kết nối outbound từ private realm; inbound cần static mapping hoặc cơ chế được cấu hình rõ.
- NAT không thay thế firewall. Nó thay đổi địa chỉ hoặc transport identifier và có thể làm hỏng giao thức nhúng địa chỉ trong payload.

## Hãy tự nhớ

Ba máy `10.0.0.2:51500`, `10.0.0.3:51501` và `10.0.0.4:51502` cùng truy cập một server. Gateway cần lưu những trường nào để response quay về đúng máy?

## Thực hành 45 phút

Vẽ bảng mapping gồm private address, private port, public address và public port. Lần theo request và response, sau đó thêm một inbound connection để chỉ ra vì sao cần static mapping.

## Hoàn tất khi

Bạn phân biệt được Basic NAT, NAPT/PAT và firewall; giải thích được mapping state và giới hạn của NAT.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): NAT, NAPT, PAT, private address, public address, mapping state, port translation.

[Nhóm chủ đề](../README.md)
