# Technical terms — VLAN và 802.1Q

[Quay lại nhóm](../README.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Technical term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **VLAN (Virtual LAN)** | LAN logic được tạo trên hạ tầng bridge để tách nhóm thiết bị và broadcast domain. | [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1q/10323/) |
| **VLAN ID (VID)** | Giá trị nhận diện VLAN mà bridge dùng để phân loại frame. | [IEEE 802.1Q](https://www.ieee802.org/1/pages/802.1Q.html) |
| **802.1Q tag** | Phần metadata được thêm vào frame trên đường VLAN-aware để mang thông tin VLAN. | [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1q/10323/) |
| **Access port** | Port gắn end host vào một VLAN cụ thể, thường không yêu cầu host tự xử lý nhiều VLAN tag. | [IEEE 802.1Q](https://www.ieee802.org/1/pages/802.1Q.html) |
| **Trunk port** | Port mang frame của nhiều VLAN giữa các bridge hoặc thiết bị mạng. | [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1Q.html) |
| **Inter-VLAN routing** | Routing giữa các VLAN, vì broadcast của một VLAN không tự đi sang VLAN khác. | [IEEE 802.1Q](https://standards.ieee.org/ieee/802.1q/10323/) |
