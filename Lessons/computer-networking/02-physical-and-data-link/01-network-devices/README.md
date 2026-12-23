# Chương 14 — Thiết bị mạng: switch, router và các thiết bị lân cận

[Mở bài tương tác](network-devices.html) · [Dữ liệu bài học](lesson-data.json)

### Thử nghiệm Anatomy · Một hộp, ba chức năng

[Mở mô hình tương tác](anatomy.html) hoặc [làm câu 4 ở Level 1](network-devices.html#level-1) để đối chiếu bằng thanh trượt. Dự đoán trước khi phát. Giữ nguyên đích và đổi trạng thái WAN, sau đó giữ nguyên WAN và đổi đích. Chỉ ra nơi hai đường đi bắt đầu khác nhau.

Hình cắt lớp minh họa chức năng, không mô tả cấu tạo của một mẫu router. Xem [WAN là gì?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-a-wan-wide-area-network.html). Cả hai bản lấy bốn tình huống từ cùng dữ liệu. Khi cập nhật, chạy trình tạo Lesson Path với `--require-visual` rồi chạy `python -I assets/build_anatomy.py` từ thư mục chương.

## Mục tiêu

Nhìn một mạng gia đình hoặc văn phòng nhỏ và phân biệt chức năng của switch, router, access point, modem và firewall; nhận ra một thiết bị vật lý có thể gộp nhiều chức năng.

## Nguồn và phạm vi

Nguồn chính: Cisco, [What is computer networking?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-computer-networking.html), [What is Network Switching?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-network-switching.html), [How does a switch work?](https://www.cisco.com/site/us/en/learn/topics/small-business/network-switch-how.html), [What is a router?](https://www.cisco.com/site/us/en/learn/topics/small-business/what-is-a-router.html), [How does a router work?](https://www.cisco.com/site/us/en/learn/topics/small-business/how-does-a-router-work.html), [What is a wireless access point?](https://www.cisco.com/site/us/en/learn/topics/small-business/what-is-an-access-point.html), [What is a firewall?](https://www.cisco.com/site/us/en/learn/topics/security/what-is-a-firewall.html) và [What is Wi-Fi?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-wi-fi.html), đọc ngày 18-12-2026. Chương này giới thiệu chức năng cơ bản; không hướng dẫn chọn mẫu thiết bị hoặc cấu hình hãng cụ thể.

## Ý chính

- Switch nối các computers, printers và servers trong cùng LAN. Switch kiểu phổ biến ở lớp liên kết dữ liệu học MAC addresses từ các switch ports rồi chuyển frame tới cổng phù hợp; một số switch hiện đại cũng có chức năng routing. [What is Network Switching?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-network-switching.html) · [The reference models](https://beta.computer-networking.info/syllabus/default/principles/referencemodels.html) · [What is computer networking?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-computer-networking.html)
- Router nối các mạng và chuyển packets theo IP address đích. Router tra routing table để chọn đường; modem có vai trò đưa thiết bị hoặc router tới dịch vụ Internet của ISP. [How does a router work?](https://www.cisco.com/site/us/en/learn/topics/small-business/how-does-a-router-work.html)
- Access point đưa wireless clients vào mạng có dây: thiết bị Wi-Fi kết nối tới AP, AP chuyển tín hiệu qua mạng dây. AP không nhất thiết tự quyết định đường đi giữa các mạng như router. [What is a wireless access point?](https://www.cisco.com/site/us/en/learn/topics/small-business/what-is-an-access-point.html)
- Firewall áp dụng rules để cho phép hoặc chặn traffic vào/ra. Nó có thể là một appliance riêng, software, cloud service hoặc một chức năng được tích hợp trong router; không phải lúc nào cũng là một hộp riêng. [What is a firewall?](https://www.cisco.com/site/us/en/learn/topics/security/what-is-a-firewall.html) · [How does a router work?](https://www.cisco.com/site/us/en/learn/topics/small-business/how-does-a-router-work.html)
- Hộp thiết bị và vai trò mạng không phải lúc nào cũng tương ứng một-một. Một wireless router gia đình có thể gộp router và access point; thiết bị router cũng có thể kèm switch ports hoặc firewall software. Switch nâng cao cũng có thể định tuyến. [What is Wi-Fi?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-wi-fi.html) · [What is a router?](https://www.cisco.com/site/us/en/learn/topics/small-business/what-is-a-router.html) · [What is Network Switching?](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-network-switching.html)

## Sơ đồ mẫu

```mermaid
flowchart LR
    W[Phones and laptops] -->|Wi-Fi| AP[Access point]
    C[Computers and printers] -->|Wired link| SW[Switch]
    AP --> SW
    SW --> R[Router]
    R --> M[Modem]
    M --> ISP[ISP]
    FW[Firewall rules] -. may be built into .-> R
```

## Hãy tự nhớ

Điện thoại muốn truy cập printer cùng LAN rồi mở một website bên ngoài. Vai trò nào giúp điện thoại vào mạng không dây, vai trò nào chuyển frame trong LAN, và vai trò nào đưa packet sang mạng khác? Firewall có nhất thiết phải là một thiết bị riêng không?

## Thực hành 45 phút

Vẽ laptop, printer, access point, switch, router, modem và ISP. Thêm đường đi của một frame trong LAN và một packet đi ra Internet. Ghi cạnh từng thiết bị địa chỉ hoặc quyết định quan trọng mà nó xử lý: Wi-Fi connection, MAC address và switch port, destination IP/route, ISP link hoặc firewall rule. Cuối cùng, khoanh những chức năng có thể nằm chung trong router gia đình.

## Hoàn tất khi

Bạn phân biệt được switch với router, nêu được vai trò của AP, modem và firewall, giải thích được switch port khác Port number của transport layer, và nhận ra vì sao một router gia đình có thể gộp nhiều chức năng vào cùng một hộp.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): Switch, Switch port, Router, MAC address, MAC address table, Access point (AP), Wi-Fi, Modem, Firewall, NIC (Network Interface Card), LAN (Local Area Network).

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)
