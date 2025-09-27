# So sánh các thuật ngữ bảo mật

## 1. Privacy & Secret & Confidential

### Định nghĩa
- **Privacy (Riêng tư)**: Quyền kiểm soát thông tin cá nhân và cách thức chia sẻ
- **Secret (Bí mật)**: Thông tin được giữ kín hoàn toàn, chỉ một số ít người biết
- **Confidential (Mật)**: Thông tin nhạy cảm được bảo vệ theo quy định/thỏa thuận

### Điểm giống nhau
- Đều liên quan đến bảo vệ thông tin
- Yêu cầu kiểm soát quyền truy cập
- Có giá trị cần được bảo vệ

### Điểm khác nhau
| Tiêu chí | Privacy | Secret | Confidential |
|----------|---------|---------|--------------|
| Phạm vi | Cá nhân | Tuyệt đối | Tổ chức/Pháp lý |
| Mức độ | Tùy chọn | Cao nhất | Theo cấp độ |
| Chủ thể | Cá nhân quyết định | Rất ít người | Nhóm được ủy quyền |
| Thời gian | Vĩnh viễn | Không giới hạn | Có thời hạn |

### Tác dụng
- **Privacy**: Bảo vệ quyền cá nhân, tự do
- **Secret**: Bảo vệ an ninh, lợi ích đặc biệt
- **Confidential**: Tuân thủ pháp luật, bảo vệ lợi ích kinh doanh

## 2. Encoding & Encrypting

### Định nghĩa
- **Encoding (Mã hóa)**: Chuyển đổi dữ liệu sang định dạng khác để truyền tải/lưu trữ
- **Encrypting (Mã hóa)**: Biến đổi dữ liệu thành dạng không đọc được mà không có khóa

### Điểm giống nhau
- Đều biến đổi dữ liệu gốc
- Có thể đảo ngược (reversible)
- Sử dụng thuật toán

### Điểm khác nhau
| Tiêu chí | Encoding | Encrypting |
|----------|----------|------------|
| Mục đích | Tương thích, truyền tải | Bảo mật |
| Bảo mật | Không | Có |
| Khóa | Không cần | Bắt buộc |
| Ví dụ | Base64, UTF-8 | AES, RSA |

### Tác dụng
- **Encoding**: 
  - Đảm bảo tương thích giữa các hệ thống
  - Tối ưu lưu trữ và truyền tải
  - Xử lý ký tự đặc biệt
- **Encrypting**:
  - Bảo vệ tính bí mật
  - Đảm bảo toàn vẹn dữ liệu
  - Xác thực nguồn gốc

## 3. Cryptology & Cryptography

### Định nghĩa
- **Cryptology (Mật mã học)**: Khoa học nghiên cứu về mã hóa và giải mã
- **Cryptography (Thuật mật mã)**: Nghệ thuật và kỹ thuật tạo mã bảo mật

### Điểm giống nhau
- Đều nghiên cứu về mã hóa
- Liên quan đến toán học
- Mục tiêu bảo mật thông tin

### Điểm khác nhau
| Tiêu chí | Cryptology | Cryptography |
|----------|------------|---------------|
| Phạm vi | Rộng hơn (bao gồm cả cryptanalysis) | Hẹp hơn (chỉ tạo mã) |
| Tính chất | Lý thuyết | Thực hành |
| Bao gồm | Cryptography + Cryptanalysis | Chỉ tạo mã |

### Tác dụng
- **Cryptology**:
  - Nghiên cứu toàn diện về mật mã
  - Phát triển lý thuyết mới
  - Phân tích và phá mã
- **Cryptography**:
  - Thiết kế hệ thống mã hóa
  - Bảo vệ thông tin thực tế
  - Ứng dụng trong công nghệ

## 4. Cryptanalysis & Codebreaking

### Định nghĩa
- **Cryptanalysis (Phân tích mật mã)**: Khoa học nghiên cứu phương pháp giải mã mà không có khóa
- **Codebreaking (Phá mã)**: Hành động thực tế giải mã thông tin được mã hóa

### Điểm giống nhau
- Đều nhằm giải mã thông tin
- Sử dụng toán học và logic
- Đối lập với cryptography

### Điểm khác nhau
| Tiêu chí | Cryptanalysis | Codebreaking |
|----------|---------------|--------------|
| Tính chất | Học thuật, lý thuyết | Thực hành |
| Phương pháp | Nghiên cứu thuật toán | Áp dụng kỹ thuật |
| Mục tiêu | Tìm điểm yếu hệ thống | Giải mã cụ thể |
| Hợp pháp | Thường hợp pháp | Có thể bất hợp pháp |

### Tác dụng
- **Cryptanalysis**:
  - Đánh giá độ an toàn hệ thống mã hóa
  - Phát triển phương pháp mã hóa mạnh hơn
  - Nghiên cứu học thuật
  - Cải thiện an ninh mạng
- **Codebreaking**:
  - Giải mã thông tin trong tình huống cụ thể
  - Ứng dụng trong an ninh, quốc phòng
  - Khôi phục dữ liệu bị mất khóa
  - Điều tra tội phạm

## Tổng kết
- **Privacy/Secret/Confidential**: Mức độ và cách thức bảo vệ thông tin
- **Encoding/Encrypting**: Phương pháp xử lý dữ liệu (tương thích vs bảo mật)
- **Cryptology/Cryptography**: Khoa học vs kỹ thuật về mật mã
- **Cryptanalysis/Codebreaking**: Lý thuyết vs thực hành phá mã