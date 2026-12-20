# Technical terms — Load Balancing

[Quay lại chương](README.md) · [Thuật ngữ toàn khóa](../../technical-terms.md)

| Term | Giải thích trong chương | Nguồn |
| :-- | :-- | :-- |
| **Load balancer** | Thành phần nhận lưu lượng rồi chọn một application instance để xử lý request. | [NGINX HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) |
| **Upstream server** | Một application server nằm trong nhóm mà load balancer có thể chọn. | [NGINX HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) |
| **Round-robin** | Phương pháp lần lượt phân phối request tới các upstream server. | [NGINX HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) |
| **Least-connected** | Phương pháp chọn server có ít kết nối hoạt động nhất tại thời điểm chọn. | [NGINX HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) |
| **IP-hash** | Phương pháp dùng hàm băm từ địa chỉ IP client để chọn server. | [NGINX HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) |
| **Throughput** | Lượng dữ liệu hoặc công việc được xử lý trong một khoảng thời gian. | [NGINX HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) |
| **Latency** | Thời gian chờ từ lúc request được gửi tới lúc có phản hồi hoặc tiến triển cần thiết. | [NGINX HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) |
| **Layer 4 load balancing** | Chọn đích dựa trên thông tin mạng và giao vận như IP, giao thức và port. Bộ chuyển tiếp TCP thuần không đọc đường dẫn URL. | [AWS](https://aws.amazon.com/compare/the-difference-between-the-difference-between-application-network-and-gateway-load-balancing/) |
| **Layer 7 load balancing** | Định tuyến theo dữ liệu ứng dụng, ví dụ host hoặc đường dẫn HTTP khi bộ cân bằng tải đọc được yêu cầu. | [AWS](https://aws.amazon.com/compare/the-difference-between-the-difference-between-application-network-and-gateway-load-balancing/) |
| **Sticky session** | Cố gắng đưa các yêu cầu liên quan về cùng backend. Cơ chế này không tự sao lưu dữ liệu phiên. | [NGINX](https://nginx.org/en/docs/http/load_balancing.html) |
