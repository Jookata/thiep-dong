# Thiệp bocau: Bồ câu đưa thư năm mới
1. Màn mở (tên người nhận/gửi), chạm "Mở thiệp".
2. Nền xám mùa đông, tuyết nhẹ. Bồ câu vỗ cánh bay qua bay lại, ngậm thiệp bìa năm mới thu nhỏ ở mỏ. Sau 6 giây chưa chạm: nhắc "Chạm vào chú chim bồ câu nhé!".
3. Chạm chim: thiệp rơi khỏi mỏ, phóng to đầy màn hình thành bìa "Gửi: {to}". Chim bay đi.
4. Chờ 2 giây mới chạm được hộp quà (góc dưới trái của bìa). Sau 9 giây chưa chạm: nhắc + vòng sáng quanh hộp quà.
5. Chạm hộp quà: thiệp lật sang ảnh nền đỏ (`assets/red.webp`), bokeh mờ bay lên.
6. Chờ 2 giây, chạm vào thiệp (nhắc sau 6 giây): nhạc Auld Lang Syne, lời chúc hiện dần (tên người nhận, lời nhắn riêng, người gửi, link tải).

Hình thật: 3 dáng bồ câu (anh gửi), bìa `assets/cover.webp` lấy từ thiệp `newyear`, ảnh đỏ `assets/red.webp`. Hình tạm: nền xám + mây vẽ bằng CSS.
Chỉnh nhanh: tốc độ bay `ph=t*.5`, nhịp vỗ cánh `.11` giây/khung, vùng hộp quà `BOXG`, chờ bấm 2000 ms (`armed`), thời gian nhắc 6000/9000/6000 ms trong `begin()`/`drop()`/`flip()`.
