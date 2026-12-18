# Bài N3: trả lời

| Quy tắc | Bộ chọn | Số phần tử khớp | Vì sao không dùng bộ chọn rộng hơn |
|---|---|---|---|
| Tiêu đề: Tahoma, dự phòng sans-serif, màu `#1b4f72` | `h1, h2` | 4 (1 `h1` + 3 `h2`) | Đề chỉ yêu cầu hai loại tiêu đề này; bộ chọn rộng hơn (như `body`) sẽ đổi phông và màu của cả đoạn văn, liên kết và danh sách. |
| Mốc giờ: đậm 700, màu `#1b4f72` | `.schedule > li` | 4 (7 giờ, 7 giờ 30, 9 giờ, 10 giờ 30) | `.schedule li` hay `li` còn khớp cả các trận lồng bên trong, còn `li` trần sẽ đổi luôn danh sách giải thưởng và lưu ý, vốn phải giữ nguyên. |
| Các trận: chữ thường 400, màu `#3d3d3d` | `.schedule > li > ul > li` | 4 (Tổ 1 gặp Tổ 2, Tổ 3 gặp Tổ 4, Nhóm thiếu nhi, Nhóm người lớn) | `ul li` hay `li li` có thể khớp ngoài lịch; giới hạn trong `.schedule` và đúng cấp 2 thì chỉ chạm các trận, và độ ưu tiên cao hơn `.schedule > li` nên thắng khi đặt lại 400 và màu xám. |

## Kiểm ở ngăn Computed

| Phần tử | Kiểu tính toán |
|---|---|
| "7 giờ 30: Kéo co" | `font-weight: 700`, `color: rgb(27, 79, 114)` |
| "Tổ 1 gặp Tổ 2" | `font-weight: 400`, `color: rgb(61, 61, 61)` |
| "Đội nhất kéo co..." | `font-weight: 400`, `color: rgb(0, 0, 0)` |

Ghi chú: các trận là con của mốc giờ nên nếu không đặt lại sẽ kế thừa đậm 700 và màu xanh; vì thế quy tắc cấp 2 phải khai báo rõ `font-weight: 400` và `color`. Hai danh sách giải thưởng và lưu ý không có quy tắc nào chạm tới nên giữ 400 và đen mặc định.