# Chương 9 — VPN: đường hầm và ranh giới tin cậy

[Mở bài tương tác](04-vpn.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Vẽ đường đi từ thiết bị qua ISP tới VPN server rồi ra website; chỉ ra đoạn nào là VPN tunnel, địa chỉ IP nào website nhìn thấy, và vì sao VPN không đồng nghĩa với ẩn danh tuyệt đối.

## Nguồn và phạm vi

Nguồn chính: Cloudflare Learning Center, [What is a VPN?](https://www.cloudflare.com/learning/access-management/what-is-a-vpn/), đọc ngày 18-12-2026. Chương này tập trung vào luồng client–server và giới hạn của VPN; không đi vào thuật toán mã hóa hoặc cấu hình tunnel.

## Ý chính

- VPN (Virtual Private Network) cho phép người dùng truy cập Internet như thể họ đang kết nối với mạng riêng. Các tình huống nêu trong nguồn gồm bảo vệ kết nối ở public Wi-Fi và truy cập mạng nội bộ khi làm việc từ xa. [What is a VPN?](https://www.cloudflare.com/learning/access-management/what-is-a-vpn/)
- VPN client trên thiết bị tạo kết nối được mã hóa tới VPN server qua hạ tầng ISP. VPN server giải mã dữ liệu từ client rồi kết nối tiếp tới web server; website nhìn thấy địa chỉ IP của VPN server. [What is a VPN?](https://www.cloudflare.com/learning/access-management/what-is-a-vpn/)
- VPN tunnel kết thúc ở VPN server. ISP có thể nhìn thấy thiết bị đang kết nối tới VPN server nhưng không đọc được dữ liệu bên trong tunnel; điều đó không có nghĩa mọi chặng sau VPN server cũng được mã hóa bởi chính tunnel này. [What is a VPN?](https://www.cloudflare.com/learning/access-management/what-is-a-vpn/)
- VPN không tự bảo đảm bảo mật hay riêng tư tuyệt đối: người dùng phải tin VPN provider, và một server quá tải hoặc ở xa có thể làm tăng độ trễ hoặc giảm tốc độ. [What is a VPN?](https://www.cloudflare.com/learning/access-management/what-is-a-vpn/)

## Hãy tự nhớ

Laptop đang mở một website qua VPN. Website nhìn thấy địa chỉ IP của ai? ISP nhìn thấy điều gì? Hãy vẽ đường đi và đánh dấu ranh giới kết thúc của VPN tunnel trước khi đọc lại phần ý chính.

## Thực hành 45 phút

Vẽ `laptop → ISP → VPN server → web server`. Dùng một nét viền để khoanh đoạn VPN tunnel được mã hóa. Ghi dưới mỗi chặng bên trung gian nào nhìn thấy kết nối, website sẽ thấy IP nào, và điểm nào người dùng phải tin cậy.

## Hoàn tất khi

Bạn phân biệt được VPN client, VPN server và VPN tunnel; giải thích được VPN che gì khỏi ISP, website thấy IP nào và vì sao phải tin provider.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): VPN (Virtual Private Network), VPN client, VPN server, VPN tunnel, VPN provider, ISP (Internet Service Provider), Encryption.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
