
# PHAN TICH - MOBIFONE CALL QUEUE CLI

## 1. Mục tiêu

Xây dựng chương trình quản lý cuộc gọi đến tổng đài Mobifone bằng hàng đợi liên kết đơn LinkedQueue.

Hàng đợi hoạt động theo nguyên tắc FIFO:
- Cuộc gọi đến trước được nhận trước.
- Cuộc gọi mới được thêm vào cuối hàng.
- Cuộc gọi được nhận ở đầu hàng.

## 2. Input và Output

### Chức năng 1: Xem hàng chờ

Input:
- Người dùng chọn 1.

Output:
- Hiển thị mã cuộc gọi và số điện thoại.
- Hiển thị tổng số cuộc gọi đang chờ.
- Nếu hàng đợi rỗng, thông báo hàng chờ trống.

### Chức năng 2: Có cuộc gọi đến

Input:
- Người dùng chọn 2.
- Nhập số điện thoại.

Điều kiện:
- Có đúng 10 chữ số.
- Bắt đầu bằng số 0.
- Chỉ chứa chữ số.
- Không được trùng với số điện thoại đang chờ.

Output:
- Nếu hợp lệ, tạo mã cuộc gọi mới và thêm vào cuối hàng.
- Nếu không hợp lệ hoặc bị trùng, hiển thị thông báo lỗi.

### Chức năng 3: Nhận cuộc gọi

Input:
- Người dùng chọn 3.

Output:
- Lấy cuộc gọi đầu hàng.
- Hiển thị mã và số điện thoại.
- Nếu hàng đợi rỗng, thông báo lỗi và tiếp tục chương trình.

### Chức năng 4: Xem cuộc gọi tiếp theo

Input:
- Người dùng chọn 4.

Output:
- Hiển thị cuộc gọi ở đầu hàng.
- Không xóa cuộc gọi.
- Nếu hàng đợi rỗng, thông báo lỗi.

### Chức năng 5: Thoát

Input:
- Người dùng chọn 5.

Output:
- Hiển thị thông báo thoát chương trình.

## 3. Cấu trúc dữ liệu

### Node

Mỗi Node lưu:
- value: thông tin cuộc gọi.
- next: liên kết đến Node tiếp theo.

### LinkedQueue

Các thuộc tính:
- head: Node đầu tiên.
- tail: Node cuối cùng.
- _size: số lượng cuộc gọi đang chờ.

Các phương thức:
- enqueue(value): thêm vào cuối.
- dequeue(): lấy phần tử đầu.
- peek(): xem phần tử đầu.
- is_empty(): kiểm tra rỗng.
- size(): lấy số lượng phần tử.

## 4. Xử lý trường hợp biên

### Trường hợp 1: Nhận hết cuộc gọi

Khi lấy Node cuối cùng:
- head được gán None.
- tail được gán None.
- _size giảm về 0.

Khi có cuộc gọi mới:
- head và tail cùng trỏ đến Node mới.

### Trường hợp 2: Xem cuộc gọi tiếp theo

Sử dụng peek() để lấy dữ liệu đầu hàng.

Không thay đổi head, tail và _size.

Gọi peek() hai lần sẽ trả về cùng một cuộc gọi.

### Trường hợp 3: Số điện thoại gọi lại

Nếu số điện thoại đang nằm trong hàng chờ, không thêm cuộc gọi mới.

Nếu cuộc gọi đã được nhận và xóa khỏi hàng chờ, số điện thoại đó được phép gọi lại.

Mã cuộc gọi vẫn tăng liên tục và không tái sử dụng mã cũ.

### Trường hợp 4: Dữ liệu không hợp lệ

Từ chối số điện thoại:
- Thiếu chữ số.
- Thừa chữ số.
- Không bắt đầu bằng 0.
- Có ký tự không phải số.

Nếu nhận cuộc gọi hoặc xem cuộc gọi tiếp theo khi hàng rỗng, chương trình bắt lỗi IndexError.

Nếu nhập lựa chọn menu không hợp lệ, chương trình thông báo và hiển thị lại menu.

## 5. Minh họa head và tail

Ban đầu:

head -> CG001 -> CG002 -> CG003 <- tail

Nhận CG001:

head -> CG002 -> CG003 <- tail

Nhận CG002:

head -> CG003 <- tail

Nhận CG003:

head = None
tail = None
_size = 0

Thêm CG004:

head -> CG004 <- tail
_size = 1

## 6. Độ phức tạp Big-O

| Phương thức | Độ phức tạp |
|---|---|
| enqueue | O(1) |
| dequeue | O(1) |
| peek | O(1) |
| is_empty | O(1) |
| size | O(1) |
| waiting | O(n) |
| valid_phone | O(1) |
| add_call | O(n) |

add_call có độ phức tạp O(n) do phải duyệt hàng đợi để kiểm tra số điện thoại trùng.

## 7. Vì sao cần head và tail?

head giúp lấy cuộc gọi đầu tiên trong O(1).

tail giúp thêm cuộc gọi mới vào cuối trong O(1).

Nếu không có tail, chương trình phải duyệt từ head đến Node cuối cùng mỗi lần thêm cuộc gọi, mất O(n).

## 8. Vì sao không dùng list.pop(0)?

list.pop(0) phải dịch chuyển các phần tử còn lại sau khi xóa phần tử đầu.

Với n cuộc gọi, lấy hết hàng chờ có thể tốn O(n²).

LinkedQueue chỉ thay đổi liên kết Node khi dequeue, mỗi lần O(1), lấy hết n cuộc gọi tốn O(n).

## 9. Kết luận

LinkedQueue phù hợp với hệ thống tổng đài vì:
- Đảm bảo nguyên tắc FIFO.
- Thêm và nhận cuộc gọi ở hai đầu trong O(1).
- Không phải dịch chuyển dữ liệu.
- Xử lý được trường hợp hàng đợi rỗng và thêm lại sau khi đã nhận hết.
