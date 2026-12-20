# Technical terms — VPC và các ranh giới mạng ảo

Bảng này chỉ giải thích thuật ngữ được dùng trong chương. Đây là mô phỏng, không phải cấu hình triển khai.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md) · [Glossary toàn khóa](../../technical-terms.md)

| Technical term | Giải thích | Nguồn |
| :-- | :-- | :-- |
| **VPC** | Mạng ảo được cô lập logic trong cloud, nơi bạn định nghĩa dải địa chỉ, subnet, gateway và route. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html) |
| **Subnet** | Một phạm vi địa chỉ IP nằm trong VPC, nơi tài nguyên được đặt vào và route table được liên kết. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html) |
| **CIDR block** | Cách biểu diễn một phạm vi địa chỉ IP bằng địa chỉ mạng và độ dài prefix. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html) |
| **Route table** | Tập hợp route gồm destination và target để quyết định traffic rời subnet đi đâu. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html) |
| **Internet gateway** | Cổng gắn vào VPC để tài nguyên có route phù hợp giao tiếp với Internet. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/how-it-works.html) |
| **NAT gateway** | Dịch vụ cho phép kết nối đi ra từ private subnet mà kết nối vào không được khởi tạo tự do từ bên ngoài. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html) |
| **Public subnet** | Subnet có route tới internet gateway theo mô hình của AWS. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-getting-started.html) |
| **Private subnet** | Subnet không có đường trực tiếp tới internet gateway; có thể dùng NAT cho outbound. | [Tài liệu chính thức](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-getting-started.html) |
