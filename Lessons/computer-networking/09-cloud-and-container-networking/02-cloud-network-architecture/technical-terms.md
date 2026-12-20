# Technical terms — Kiến trúc mạng cloud

Bảng này chỉ giải thích thuật ngữ được dùng trong chương. Đây là mô phỏng, không phải cấu hình triển khai.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **Cloud VPC network** | Mạng ảo cung cấp kết nối cho tài nguyên cloud và được cô lập logic. | [Tài liệu chính thức](https://docs.cloud.google.com/vpc/docs/overview) |
| **Region** | Khu vực địa lý chứa hạ tầng cloud; nhiều dịch vụ dùng region làm ranh giới triển khai. | [Tài liệu chính thức](https://docs.cloud.google.com/vpc/docs/overview) |
| **Zone** | Vùng triển khai nhỏ hơn trong region, thường dùng để phân bố tài nguyên và tăng khả năng chịu lỗi. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-getting-started.html) |
| **Firewall rule** | Quy tắc cho phép hoặc chặn packet theo hướng, nguồn, đích, protocol hoặc port. | [Tài liệu chính thức](https://docs.cloud.google.com/vpc/docs/overview) |
| **Ingress** | Traffic đi vào một ranh giới hoặc workload. | [Tài liệu chính thức](https://docs.cloud.google.com/vpc/docs/overview) |
| **Egress** | Traffic đi ra khỏi một ranh giới hoặc workload. | [Tài liệu chính thức](https://docs.cloud.google.com/vpc/docs/overview) |
| **East-west traffic** | Traffic giữa các workload hoặc subnet trong cùng hệ thống. | [Tài liệu chính thức](https://docs.cloud.google.com/architecture/best-practices-vpc-design) |
| **North-south traffic** | Traffic giữa hệ thống và bên ngoài như Internet hoặc on-premises. | [Tài liệu chính thức](https://docs.cloud.google.com/architecture/best-practices-vpc-design) |
| **VPC peering** | Kết nối logic giữa các VPC để trao đổi traffic theo route và policy. | [Tài liệu chính thức](https://docs.cloud.google.com/vpc/docs/overview) |
