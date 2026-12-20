# Địa chỉ IP và định tuyến

[Toàn khóa](../README.md) · [Thuật ngữ nhóm](technical-terms.md)

Chia subnet, chọn next hop rồi theo dấu địa chỉ và port qua NAT.

- [IPv4 và IPv6](01-ipv4-and-ipv6/README.md) · [Bài tương tác](01-ipv4-and-ipv6/01-ipv4-and-ipv6.html)
- [Subnetting và CIDR](02-subnetting-and-cidr/README.md) · [Bài tương tác](02-subnetting-and-cidr/02-subnetting-and-cidr.html)
- [DHCP](03-dhcp/README.md) · [Bài tương tác](03-dhcp/03-dhcp.html)
- [NAT và PAT](04-nat-and-pat/README.md) · [Bài tương tác](04-nat-and-pat/04-nat-and-pat.html)
- [Packet và routing](05-packets-and-routing/README.md) · [Bài tương tác](05-packets-and-routing/05-packets-and-routing.html)
- [ICMP và tín hiệu chẩn đoán](06-icmp/README.md) · [Bài tương tác](06-icmp/06-icmp.html)
- [Routing protocols và BGP](07-routing-protocols-and-bgp/README.md) · [Bài tương tác](07-routing-protocols-and-bgp/07-routing-protocols-and-bgp.html)

## Tình huống tự kiểm tra

Máy A có địa chỉ `192.168.10.35/27` và gateway `192.168.10.33`. Với từng đích `192.168.10.60` và `192.168.10.64`, hãy tính dải địa chỉ và quyết định gửi trực tiếp hay qua gateway. Giả sử chỉ có tuyến cục bộ và tuyến mặc định.
