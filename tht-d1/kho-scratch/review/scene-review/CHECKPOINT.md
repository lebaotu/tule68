# Rà phối cảnh 500 bài — nhóm 1 / checkpoint S001–S020 (26/12)
Thầy Tú đã duyệt giữ nguyên nhân vật chibi; nền 2D đúng hoạt động, không cần đẹp cầu kỳ. Bản 500 gốc trên main edae7195 giữ nguyên. Đây là nhánh thử, chưa phát hành.

## Kết quả rà hình và dữ liệu
- S001: giữ nguyên nền mặt nước 2D và đường đi.
- S002: sân trường 2D với bậc thang thật, giữ tọa độ và chuông.
- S003: đồng cỏ, nhà đặt cạnh Thỏ, cùng mặt đất; đường ngang 130 và về đúng x=0.
- S004: nền sơ đồ bờ/nước, trục y=0 rõ; vị trí đầu ở bờ, giữ phép đối xứng.
- S005: hai nhân vật cùng hàng ngang, Thỏ đứng sát điểm đến thay vì bị đè.
- S006: nền sân có một dốc thật (sprite), không chồng vào hình cầu trượt ảnh.
- S007: lớp học có sàn phẳng; hai bạn đổi chỗ cùng hàng.
- S008: sơ đồ quỹ đạo r=100 đúng tâm, bỏ nền thiên thể cạnh tranh.
- S009: khe nước và hai bờ thật, cá hiển thị trước suối và nằm trong nước, không chắn dòng chân.
- S010: vùng bay mở phía trên vườn.
- S011: sân phẳng, hai chân và cờ cùng mặt đất, giữ bước 50.
- S012: đường ngang y=40, trục đối xứng x=0, hai nhân vật đúng tầng bay.
- S013: vườn nhìn phẳng, vật thể Hoa có hình hoa thật (variant riêng, không thay asset dùng chung).
- S014: vỉa hè, đường ngang, trạm/robot trên vỉa hè; giữ x, quãng đi và nút Chạy.
- S015: mặt nước kín vùng kéo, phao tròn riêng, thuyền hiển thị trước phao.
- S016: ao 2D có bờ tại đúng chỗ Ếch xuất phát, cá bơi trong nước và lá đặt trên nước.
- S017: sân nhìn từ trên, bóng tròn đúng nghĩa, vùng lăn không bị cảnh nền che; hai bạn giữ hình gốc.
- S018: sân trường 2D, hai bạn tỏa ở cùng sàn.
- S019: bản đồ đồi phẳng có lưới và đường đồng mức nhẹ, giữ nét gấp góc tọa độ.
- S020: vùng bay mở, hình minh họa dùng phản chiếu ngang cho kiểu xoay left-right của Scratch, không lộn ngược Chim; không đổi direction/logic.
Ghi chú: lớp hiển thị vật thể có thể thay đổi chỉ khi che sai nhân vật; bộ ảnh chibi gốc và kế hoạch nội dung giữ nguyên. 1 bài giữ, 19 bài chỉnh nền; không tuyên bố đã nghiệm thu đủ 50.

## Tiếp theo S021–S050
S021 vườn/hoa quỹ đạo; S022 đường có làn xe & vạch qua đường đúng tọa độ; S023 nước phẳng; S024 ao/lá; S025 sân bóng có tường/bounds; S026 ngã tư theo đúng điểm rẽ; S027 bản đồ phẳng hai đường; S028 vùng bay; S029 tam giác hoa nhìn từ trên; S030 bến tuyến đường; S031 sơ đồ mặt nước/bến; S032 ao lá trôi; S033 cung bóng/đỉnh và mặt đất; S034 bản đồ phố cấm; S035 đường tiếp sức; S036 trục tọa độ nghiêng; S037 hoa/cánh quanh tâm; S038 xe làn ngang; S039 dải nước hai bờ; S040 sóng và lá trên mặt nước; S041 sân chuyền; S042 sân trường top-down hình chữ nhật; S043 lưới tìm đường; S044 trục đối xứng; S045 vườn dạng bản đồ; S046 tuyến xe + trạm; S047 sơ đồ luồng nước; S048 ao/bến; S049 sân bóng gió và đường đất; S050 bản đồ đường đi. Đọc kịch bản và vùng thao tác của từng bài trước đổi; đây là đề xuất phân loại, không phải nghiệm thu.

## Gate S001–S020 (10:34 ICT)
- VM 20/20 đạt (S001–010, S011/014/015 và S012/013/016–020), 23 lỗi chủ đích lộ đúng.
- GUI 20/20 có tương tác thực: S001 PASS; S002 dựng độc lập Blockly, chạm đích (100,58); S003–S010 8 ca click/sensor + đối chứng; S011 dựng Blockly, thử hai lần và lỗi; S012–016, S018–020 25 ca gesture + 8 lỗi GUI; S017 2 ca vuốt đối chứng, thử hai lần, lỗi GUI. Harness round_stage không phù hợp gesture S014/S015, đã kiểm đúng bằng stage_dot2 và tất cả đạt.
- 80 trang A4 (40 sáng + 40 tối, đúng 20×2 phiếu mỗi chế độ) kiểm sau sửa renderer left-right; không thiếu mã, không vượt trang. Chưa in giấy thật/Windows.
- Đã xem khung đầu/cuối 20/20; tất cả sprite nhân vật nguồn giữ nguyên (git diff không có đường dẫn nhan-vat).
- Tiếp nhóm 1 S021–030, rồi 31–40 và 41–50. Chưa phát hành. Khi đủ 50, full regression 500, kiểm 200 A4 của nhóm 1, so diff và minh chứng, draft PR.

## Rà hình S021–S050 (26/12)
- S021: vườn phẳng, bông hoa có tâm và quỹ đạo bán kính 80 đúng tọa độ.
- S022: đường ngang, vạch sang đường thật; nút Qua đường riêng ngoài làn xe để lần bấm thứ hai không bị xe che. Xe đi hết mới bước, giữ vị trí đích.
- S023: toàn vùng nước, phao tròn chỉ cột x, cá điều chỉnh dòng trong nước.
- S024: ao, các lá dọc hàng nhảy, lá đang thao tác có tạo hình sen riêng. Ếch ở trên lá, cá trong nước.
- S025: sân phẳng hai tường tại x=±100. Sửa thứ tự sprite/names vốn gắn nhầm bóng và bạn đồng hành: người chọn hướng, bóng thật chạy và bật; bạn đón. Giữ phép đảo bước ngang, lỗi chủ đích và các kết quả tọa độ.
- S026: ngã tư nhìn từ trên, cổng trường trên hai nhánh, xe đỗ đúng cổng và không chồng vào cả ngôi nhà.
- S027: bản đồ phẳng, hai lối thật. Màu nét lấy từ VM (không vẽ minh họa khác kết quả).
- S028: bầu trời và trục giao điểm (0,0), không có mặt đất bị bay vào.
- S029: vườn phẳng, ba hoa là ba tâm thực, nét tam giác nối đúng.
- S030: đường ngang, ba bến đúng x=-65,35,135; biển chọn bến riêng khỏi đường.
- S031: vùng nước đủ khoảng kéo phao, hai bến thật và phao tròn.
- S032: ao với bờ xuất phát bên trái, lá trôi qua nước.
- S033: sơ đồ chiều cao và vạch độ cao, bóng tròn, hai bạn quan sát cùng sàn.
- S034: đường phố dạng bản đồ, các ngã vào tuyến đường vòng đúng tọa độ, dời nút rô-bốt khỏi tuyến xe.
- S035: đường tiếp sức và vùng chờ/chuyền tại x=0, cờ đi theo nhân vật thật.
- S036: lưới tọa độ, đường chéo được vẽ bởi bút thật, không phải ảnh nền tĩnh.
- S037: vườn phẳng, cánh/nhụy xoay thực; giữ tài nguyên cánh.
- S038: xe trên đường, cờ đích gần làn; rô-bốt và bậc tốc độ tách vùng điều khiển.
- S039: mặt nước và hai giới hạn động do Cá vẽ, không có bờ tĩnh sai khi kéo phao.
- S040: lá trên ao, Ếch ở bờ, hai đường nhịp mảnh không che lá.
- S041: sân chuyền có lối đổi chỗ, hai nền ngày/đêm đều cùng tọa độ.
- S042: lưới sân trường, vùng kéo góc đúng x=0..140 y=20..100; nhà nằm trong cả sân nhỏ nhất.
- S043: lưới bước 10 (phù hợp 20/30), dời/thu Đồng hồ để khỏi đè cờ.
- S044: lưới đối xứng tâm, thu các đỉnh để dễ quan sát nét; giữ điều khiển kéo.
- S045: vườn lưới đúng vùng bay; 3 bông có đúng 1/2/3 cánh, màu nhạt lên/đỏ sang phải. Thu và dời bộ hiển thị khỏi ong.
- S046: tuyến xe ngang, ba trạm đúng x và Đồng hồ ngoài làn.
- S047: sơ đồ mặt nước, giữ bảng mũi tên A/B/C là vật thể điều khiển thực.
- S048: hai bờ đúng nơi Ếch bắt đầu/kết thúc, bảng lá bán trong suốt để thấy dấu chìm.
- S049: đường mặt đất ngay dưới bóng, thẻ gió ở vùng trên và hai bạn ở cạnh sân.
- S050: bản đồ lưới, giới hạn x±180/y±100, trường ở trên cổng, đường đi/về có màu nét VM thật.
S001 giữ nguyên, S002–050 chỉnh nền. Không sửa ảnh nhân vật chibi. Không thay ngân hàng D1/A/M1, không đổi giao diện; main và bản 500 vẫn nguyên.

## Gate nhóm 1, FINAL 50/500 — 11:35 ICT
- 50/50 bài được kiểm cảnh đầu/kết quả, 1 giữ nền, 49 chỉnh. Mọi ảnh nguồn nhân vật chibi giữ nguyên. Scope chỉ kho Scratch.
- 50/50 thực GUI Scratch: 20 từ checkpoint trước; S021–050 thực tế 30/30, 96 lượt gesture theo harness D2B + các ca tương tác tốt/đối chứng riêng S024/S033/S043, 30/30 lỗi cài sẵn bị phát hiện. S022 ban đầu thất bại ca bấm lại do vạch bị xe che; đã tách nút và test lại 3/3 + lỗi chủ đích. S025 đã sửa đúng vai trò sprite; S045 đã kiểm 3 loại hoa. Không hạ tiêu chí test.
- Hồi quy bản cuối 500/500 VM, 7.477 điều kiện và 548 lỗi chủ đích; weak/repeated/quiet/failed rỗng, đối chiếu frame mở đầu 500/500, exit 0. Lần chạy trước cập nhật frame S043 giữa chừng bị lệch, bản cuối chạy lại toàn bộ đã qua.
- 200/200 trang A4 ở nhóm 1 (100 sáng, 100 tối; phiếu HS/GV), mã và phần cuối/khung chữ không thiếu, không ra lề. Đã dựng 100 cảnh đầu/cuối từ dữ liệu VM. Chưa in giấy thật/Windows.
- Checkpoint code f0e75f01dc2290154fc9263fdfaec966232d7244; tree f68ab92c39a80eccfca45825e2c459c6c69fcba6 (chỉ bổ sung báo cáo sau đó). Tiếp S051–S100; chưa phát hành.
