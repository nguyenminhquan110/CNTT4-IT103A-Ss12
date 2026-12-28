# Câu trả lời bài N4

1. Bề rộng thẻ được ước tính:
   - 390 px: 358 px (một thẻ mỗi dòng).
   - 768 px: 360 px (hai thẻ mỗi dòng).
   - 1024 px: 236 px (bốn thẻ mỗi dòng).
   - 1280 px: 300 px (bốn thẻ mỗi dòng).

2. Nếu đặt `flex-basis: 50%` ở khối 768 px, mỗi dòng chỉ có một thẻ. Vì phần trăm này tính theo toàn bộ chiều rộng của `.tour-list`; khi cộng thêm `gap: 1rem` vào, 50% + 50% + 1rem luôn vượt quá bề ngang, nên thẻ thứ hai buộc phải xuống dòng.
