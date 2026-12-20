# Technical terms — Service discovery

Bảng này chỉ giải thích thuật ngữ được dùng trong chương. Đây là mô phỏng, không phải cấu hình triển khai.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Service discovery** | Cơ chế phát hiện, theo dõi và kiểm tra health của service trong network. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/use-case/service-discovery) |
| **Service catalog** | Kho thông tin về service instance, địa chỉ, port, metadata và health checks. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/concept/catalog) |
| **Service registration** | Bước ghi một service instance và thông tin health vào catalog. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/fundamentals/service) |
| **Health check** | Phép kiểm tra cho biết instance có đủ khỏe để được trả về cho discovery hay không. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/troubleshoot) |
| **Service identity** | Tên logic dùng để tham chiếu service thay cho IP và port thay đổi. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/use-case/service-discovery) |
| **Client-side discovery** | Consumer truy vấn catalog rồi tự chọn instance và load balance. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/use-case/service-discovery) |
| **Server-side discovery** | Consumer gọi intermediary; intermediary truy vấn catalog và route tới instance. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/use-case/service-discovery) |
| **DNS discovery** | Dùng DNS query để ứng dụng lấy địa chỉ service mà không phải gọi API riêng. | [Tài liệu chính thức](https://developer.hashicorp.com/consul/docs/discover/dns) |
| **EndpointSlice** | Danh sách endpoint backing Kubernetes Service, được cập nhật theo Pod membership. | [Tài liệu chính thức](https://kubernetes.io/docs/concepts/services-networking/service/) |
