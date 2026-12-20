# Technical terms — Kubernetes networking

Bảng này chỉ giải thích thuật ngữ được dùng trong chương. Đây là mô phỏng, không phải cấu hình triển khai.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Pod IP** | Địa chỉ riêng của Pod trong cluster network, có thể thay đổi khi Pod được tạo lại. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/) |
| **Service** | API abstraction cung cấp endpoint ổn định cho một nhóm backend Pods. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/service/) |
| **EndpointSlice** | Đối tượng chứa thông tin các endpoint hiện đang backing một Service. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/service/) |
| **CoreDNS** | DNS server-aware component theo dõi API và tạo record cho Service/Pod. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/service/) |
| **ClusterIP** | Địa chỉ logic ổn định của Service trong cluster. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/service/) |
| **CNI plugin** | Thành phần bên ngoài Kubernetes API chịu trách nhiệm thiết lập Pod network. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/) |
| **Ingress** | Cơ chế đưa HTTP/HTTPS traffic từ ngoài cluster tới Service theo host/path. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/) |
| **NetworkPolicy** | API mô tả traffic được phép giữa Pod hoặc giữa Pod với bên ngoài. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/network-policies/) |
