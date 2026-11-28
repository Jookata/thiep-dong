# Mẫu 13: tranhve (Vẽ tranh chúc năm mới, nhóm Năm mới)
Hình: `s1.webp` (phong cảnh + giá vẽ trắng), `s2.webp` (bản vẽ kiểu Van Gogh), cả hai do anh gửi, 720x1280.
1. Vào thiệp: `s1` hiện từ từ (2,2 giây); 3 giây sau (tức ~5,2 giây) hiện chữ gợi ý `draw` + ngón tay 👆 chạy qua lại trên bảng trắng (mất khi chạm vẽ).
2. Vẽ: quẹt trên bảng trắng thì lộ dần `s2` (cắt cover vào khung bảng). Đủ ~60% diện tích thì hiện trọn bức tranh trên giá, chuông ba nốt, chữ khen `praise` (Van Gogh). Chờ 6 giây mới bấm được; lúc đó hiện `tap` + vòng sáng quanh tranh.
3. Chạm bức tranh: tranh bay từ giá, lớn dần thay `s1` thành toàn màn hình (chưa có pháo giấy). Ngắm 6 giây rồi mới hiện lại chữ nhắc `tap` + vòng sáng (trạng thái `full`).
4. Chạm tranh toàn màn hình: pháo giấy 3 đợt + chớp sáng, sau ~2,4 giây gong + nhạc Auld Lang Syne + khung chữ: Chúc mừng năm mới, {to}! + lời nhắn + Thương gửi + link + Xem lại (`wishes()`).
Chỉnh nhanh trong `index.html`: `QD` (4 góc bảng trắng, khung 360x640), `R` (cỡ cọ), `.6` trong `handleDraw` (ngưỡng phủ), `6000` (chờ bấm), `5200` (gợi ý), `max` trong `showText`.
Khoá i18n: `title,titleTo,hb,draw,praise,tap` (`i18n_src_m.py`).
