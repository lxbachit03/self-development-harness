# Kubernetes networking

[Mục lục nhóm](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

## Mục tiêu

Bạn sẽ hiểu Kubernetes tách địa chỉ Pod biến động khỏi endpoint ổn định của Service, rồi dùng DNS và policy để điều phối traffic.

## Nguồn và phạm vi

- [Nguồn chính thức 1](https://kubernetes.io/docs/concepts/services-networking/), đọc ngày 2026-12-20.
- [Nguồn chính thức 2](https://kubernetes.io/docs/concepts/services-networking/service/), đọc ngày 2026-12-20.
- [Nguồn chính thức 3](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/), đọc ngày 2026-12-20.
- [Nguồn chính thức 4](https://kubernetes.io/docs/concepts/services-networking/network-policies/), đọc ngày 2026-12-20.

Bài học dùng các tài liệu trên làm nguồn duy nhất. Đây là mô phỏng kiến trúc và luồng. Không chạy lệnh, không tạo tài nguyên cloud, không triển khai cluster.

## Ý chính

- Mỗi Pod có IP riêng trong cluster network và Pod có thể bị tạo/xóa.
- Service cung cấp endpoint ổn định cho nhóm Pod và theo dõi EndpointSlices.
- CoreDNS tạo record để workload tìm Service bằng tên.
- NetworkPolicy kiểm soát traffic giữa Pod hoặc với bên ngoài nếu plugin hỗ trợ.

## Hãy tự nhớ

Lần theo query giữa namespace, ClusterIP, EndpointSlice và Pod.

## Thực hành 45 phút

Vẽ frontend Pod gọi `orders` Service trong namespace khác, Service trỏ tới nhiều backend Pods. Thêm DNS query, EndpointSlice và một NetworkPolicy cho phép đúng port.

## Hoàn tất khi

Bạn giải thích được sáu lăng kính trong bài, vẽ được flow chính và nêu được một trade-off có điều kiện.

## Technical terms

Tra [technical-terms.md](technical-terms.md), [thuật ngữ nhóm](../technical-terms.md) và [glossary toàn khóa](../../technical-terms.md).

## Bài tương tác

Mở [lesson-data.json](lesson-data.json) hoặc [04-kubernetes-networking.html](04-kubernetes-networking.html).
