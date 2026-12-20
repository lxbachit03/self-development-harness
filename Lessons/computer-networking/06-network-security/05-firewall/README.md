# Firewall và firewall policy

## Mục tiêu

Phân biệt firewall host-based, network firewall và packet filtering; viết được policy theo boundary, default action, logging và testing thay vì chỉ mở port theo cảm tính.

## Nguồn và phạm vi

Nguồn chính là [NIST SP 800-41 Rev. 1 — Guidelines on Firewalls and Firewall Policy](https://csrc.nist.gov/pubs/sp/800/41/r1/final), xuất bản tháng 09-2009, đọc ngày 20-12-2026. Chương dùng khung policy và khả năng của firewall để học system thinking; không đưa cấu hình cho môi trường thật.

## Ý chính

- Firewall là thiết bị hoặc chương trình kiểm soát flow traffic giữa các network hoặc host có security posture khác nhau.
- Policy cần mô tả boundary, traffic được phép, traffic bị chặn, logging, test và quản lý thay đổi.
- Packet filtering, stateful inspection, proxy và host-based firewall có khả năng và trade-off khác nhau.
- Firewall không thay thế authentication, application authorization, patching hay monitoring.

## Hãy tự nhớ

Một database chỉ cần nhận kết nối từ backend. Hãy xác định boundary, source, destination, protocol, port, default action và log. Sau đó nêu điều firewall không thể chứng minh về user identity.

## Thực hành 45 phút

Viết policy table cho Internet, load balancer, backend và database. Mỗi rule ghi lý do, owner, log và cách test; thêm một rule deny mặc định.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md): firewall, firewall policy, packet filtering, stateful inspection, proxy firewall, host-based firewall, security posture.

[Bài tương tác](05-firewall.html) · [Dữ liệu bài học](lesson-data.json)
