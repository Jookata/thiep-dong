# Thiệp Tết Việt Nam (tetviet, nhóm Năm mới)
Hình thật do anh gửi: bìa đỏ viền vàng (`cover.webp`) và trang trong hoa mai, hoa đào, đèn lồng, bánh chưng (`inside.webp`).
1. Mở thiệp: bìa hiện từ từ, chữ "Gửi: tên" hiện sau ~1,2 giây; sau ~7 giây hiện gợi ý chạm.
2. Chạm bìa: trang lật (3,2 giây) sang trang trong.
3. Chờ 6 giây: chuông, pháo hoa bắn (canvas dưới lớp chữ), nhạc Tết tự soạn (ngũ cung, đàn gảy + trống, không dính bản quyền), rồi hiện "Chúc mừng năm mới" + tên + lời chúc riêng + "Thương gửi".
Pháo hoa có mặt nạ `assets/fwmask.png` để không đè lên hai lồng đèn. Chỉnh nhanh: thời gian chờ trong `flip()` (`sleep(6000)`), vị trí chữ `#tx{top:33%}`, vùng bắn trong `launch()`.
