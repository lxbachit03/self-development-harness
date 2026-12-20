# Chương — Routing protocols và BGP

[Mở bài tương tác](07-routing-protocols-and-bgp.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Phân biệt static routing với dynamic routing, hiểu longest-prefix match và mô tả BGP như giao thức trao đổi reachability giữa các Autonomous System.

## Nguồn và phạm vi

- [RFC 1812 — Requirements for IPv4 Routers](https://www.rfc-editor.org/rfc/rfc1812.html), đọc ngày 20-12-2026.
- [RFC 4271 — BGP-4](https://www.rfc-editor.org/rfc/rfc4271.html), đọc ngày 20-12-2026.
- [RFC 4632 — Classless Inter-domain Routing](https://www.rfc-editor.org/rfc/rfc4632.html), đọc ngày 20-12-2026.

## Ý chính

- Static route do người quản trị đặt và dễ dự đoán, nhưng không tự thích nghi khi topology đổi.
- Dynamic routing protocol trao đổi thông tin reachability để router học và chọn route; control plane tạo thông tin cho forwarding plane.
- Khi nhiều route khớp destination, router ưu tiên prefix cụ thể hơn theo longest-prefix match trước các tiêu chí lựa chọn tiếp theo.
- BGP là inter-Autonomous System routing protocol. Nó trao đổi prefix và AS path, giúp tránh loop ở cấp AS và hỗ trợ quyết định theo policy.
- BGP không tự nói rằng route tốt nhất theo latency. Route selection phụ thuộc thuộc tính và policy của hệ thống.

## Hãy tự nhớ

Routing table có `10.0.0.0/8` qua R1 và `10.2.0.0/16` qua R2. Packet tới `10.2.3.4` đi đâu? Nếu prefix cụ thể bị rút, điều gì thay đổi?

## Thực hành 45 phút

Tạo một routing table nhỏ có default route, hai prefix chồng lấn và một next hop. Chọn route cho ba destination, rồi vẽ thêm một AS path BGP và chỉ ra điểm mà policy có thể loại route.

## Hoàn tất khi

Bạn giải thích được static/dynamic routing, longest-prefix match, next hop, AS path và ranh giới policy của BGP.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md): static route, dynamic routing, routing protocol, longest-prefix match, prefix, next hop, Autonomous System, AS path, BGP, policy.

[Nhóm chủ đề](../README.md)
