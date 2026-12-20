# Chương — Load Balancing

[Mở bài tương tác](load-balancing.html) · [Dữ liệu bài học](lesson-data.json)

## Mục tiêu

Giải thích được vì sao một dịch vụ đặt nhiều application instance phía sau một điểm vào, và so sánh được `round-robin`, `least-connected` và `ip-hash`.

## Nguồn và phạm vi

Nguồn chính là tài liệu NGINX, [Using nginx as HTTP load balancer](https://nginx.org/en/docs/http/load_balancing.html), đọc ngày 20-12-2026. Chương tập trung vào mục tiêu phân phối tải và các phương pháp chọn upstream. Nó không hướng dẫn cấu hình production hoặc chọn một nhà cung cấp cụ thể.

## Ý chính

- Load balancing phân phối request tới nhiều application instance để sử dụng tài nguyên tốt hơn, tăng throughput, giảm latency và hỗ trợ cấu hình chịu lỗi.
- `Round-robin` lần lượt phân phối request giữa các upstream server.
- `Least-connected` gửi request tiếp theo tới server đang có ít kết nối hoạt động nhất.
- `IP-hash` dùng hàm băm từ địa chỉ IP client để chọn server. Cách chọn này có thể giữ tính ổn định tương đối theo client, nhưng không thay thế session design hoặc health policy.
- Load balancer là một điểm trong luồng request. Nó không tự làm backend stateless, không tự bảo đảm dữ liệu đồng nhất và không thay thế việc quan sát lỗi.

## Hãy tự nhớ

Một API có ba instance. Một instance đang chậm vì có nhiều kết nối dài, còn hai instance kia rảnh hơn. Hãy chọn một phương pháp phân phối phù hợp và giải thích điều gì phương pháp đó biết, điều gì nó không biết.

## Thực hành 45 phút

Vẽ `client → load balancer → app-1/app-2/app-3`. Với 12 request, đánh dấu kết quả của `round-robin`, `least-connected` trong trường hợp app-1 có 8 kết nối đang mở, và `ip-hash` với ba client khác nhau. Ghi rõ giả định của từng sơ đồ.

## Hoàn tất khi

Bạn giải thích được load balancer đứng ở đâu, chọn đúng kết quả của ba phương pháp, và nêu được ít nhất một giới hạn của việc chỉ dựa vào phương pháp phân phối.

## Technical terms

Tra [technical-terms.md](technical-terms.md) và [glossary nhóm](../technical-terms.md): Load balancer, upstream server, round-robin, least-connected, IP-hash, throughput, latency.

[Nhóm chủ đề](../README.md) · [Thuật ngữ nhóm](../technical-terms.md)

## Tình huống mở rộng

Hai yêu cầu HTTPS cùng đi tới port 443 nhưng cần chuyển /images và /orders tới hai nhóm backend khác nhau. Thành phần nào có thể đọc đường dẫn sau khi giải mã TLS? Nếu backend đang giữ phiên ngừng hoạt động, liệu việc chọn lại theo IP có khôi phục được dữ liệu phiên?

Đối chiếu câu trả lời với [thuật ngữ và nguồn của bài](technical-terms.md).
