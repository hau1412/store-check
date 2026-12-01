# Quy định tại Việt Nam ảnh hưởng tới app di động

Cập nhật: 30/11/2026.

> Tài liệu này tóm tắt để lập trình viên biết cần để ý điều gì. Nó không phải tư vấn pháp lý. Phần lớn nội dung được tổng hợp từ bản tin pháp luật và trang tra cứu văn bản, chưa đối chiếu từng điều khoản với văn bản gốc. Trước khi quyết định việc quan trọng, hãy đọc văn bản gốc hoặc hỏi luật sư.

## Tổng quan

| Văn bản | Hiệu lực | Ảnh hưởng tới app nào | Quy tắc |
|---|---|---|---|
| Nghị định 147/2024/NĐ-CP về Internet và thông tin trên mạng | 25/12/2024 | Game, mạng xã hội, kho ứng dụng | VN-001, VN-002, VN-003, VN-010 |
| Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 | 01/01/2026 | Mọi app có thu thập dữ liệu người dùng | VN-004 đến VN-009 |
| Nghị định 356/2025/NĐ-CP hướng dẫn Luật Bảo vệ dữ liệu cá nhân | 01/01/2026 | Như trên | VN-006, VN-008 |
| Luật Trí tuệ nhân tạo 134/2025/QH15 | 01/03/2026 | App có chatbot, tạo ảnh, video, giọng nói bằng AI | VN-012 |
| Luật An ninh mạng 116/2025/QH15 | 01/07/2026 | Dịch vụ trực tuyến có dữ liệu người dùng Việt Nam | VN-010, VN-014 |
| Luật Thương mại điện tử 122/2025/QH15 và Nghị định 248/2026/NĐ-CP | 01/07/2026 | App bán hàng, sàn giao dịch, livestream bán hàng | VN-011 |
| Nghị định 174/2026/NĐ-CP xử phạt trong viễn thông, công nghệ thông tin | 01/07/2026 | Game, dịch vụ trực tuyến | VN-002 |
| Nghị định 330/2026/NĐ-CP xử phạt về an ninh mạng và bảo vệ dữ liệu cá nhân | 19/08/2026 | Mọi app có thu thập dữ liệu người dùng | VN-004, VN-007 |

## Game

Đây là nhóm bị gỡ khỏi kho nhiều nhất tại Việt Nam.

- **Phải có giấy phép.** Game G1 (nhiều người chơi tương tác qua máy chủ) cần giấy phép cung cấp dịch vụ và quyết định phát hành cho từng game. Game G2, G3, G4 cần giấy chứng nhận cung cấp dịch vụ và giấy xác nhận phát hành.
- **Kho ứng dụng kiểm tra giấy phép.** Nghị định 147 buộc kho ứng dụng yêu cầu nhà phát hành xuất trình giấy phép và gỡ game khi cơ quan chức năng yêu cầu. Apple đã công bố quy trình: lấy giấy phép, rồi điền số giấy phép và đường dẫn liên quan vào phần mô tả của bản địa hóa hiển thị tại Việt Nam, sau đó gửi bản cập nhật để duyệt.
- **Nhà phát hành nước ngoài** không được cung cấp game xuyên biên giới; cần pháp nhân tại Việt Nam hoặc đối tác phát hành trong nước.
- **Không cấp phép** cho game mô phỏng trò chơi có thưởng trong casino và game dùng hình ảnh lá bài.
- **Xác thực người chơi** bằng số điện thoại di động tại Việt Nam. Người dưới 16 tuổi do cha mẹ hoặc người giám hộ đăng ký.
- **Giới hạn giờ chơi** cho người dưới 18 tuổi: không quá 60 phút mỗi ngày cho một game, không quá 180 phút mỗi ngày cho tất cả game. Tháng 07/2026 có dự thảo sửa đổi đề xuất siết thêm với người dưới 16 tuổi; hãy theo dõi.

Nếu chưa có giấy phép, cách an toàn là bỏ Việt Nam khỏi danh sách quốc gia phát hành trong App Store Connect và Play Console.

## Dữ liệu cá nhân

Luật Bảo vệ dữ liệu cá nhân thay thế cách tiếp cận của Nghị định 13/2023/NĐ-CP và áp dụng cho cả tổ chức nước ngoài xử lý dữ liệu của người Việt Nam.

Việc app phải làm:

1. **Xin đồng ý rõ ràng trước khi thu thập.** Người dùng phải được biết mục đích, loại dữ liệu, bên nhận. Ô đánh dấu sẵn hoặc im lặng không tính là đồng ý. Với app, điều này nghĩa là SDK phân tích và quảng cáo chỉ nên bắt đầu thu thập sau khi người dùng bấm đồng ý.
2. **Cho người dùng thực hiện quyền của mình**: xem, sửa, yêu cầu xóa dữ liệu, rút lại sự đồng ý. Yêu cầu "xóa tài khoản trong app" của Apple và Google đi cùng hướng với quy định này.
3. **Dữ liệu nhạy cảm** (vị trí, sinh trắc học, sức khỏe, tài chính, tôn giáo, quan điểm chính trị...) phải được thông báo là nhạy cảm và bảo vệ ở mức cao hơn.
4. **Trẻ em**: cần sự đồng ý của người đại diện theo pháp luật; với trẻ từ đủ 7 tuổi cần cả sự đồng ý của trẻ.
5. **Chuyển dữ liệu ra nước ngoài**: dùng Firebase, AWS ở nước ngoài, dịch vụ AI, SDK phân tích quốc tế đều có thể là chuyển dữ liệu xuyên biên giới. Phải lập hồ sơ đánh giá tác động và gửi cơ quan chuyên trách trong 60 ngày kể từ ngày đầu tiên chuyển, trừ trường hợp được miễn.
6. **Thông báo vi phạm** cho cơ quan chuyên trách chậm nhất 72 giờ khi sự cố có nguy cơ gây hại.
7. **Không mua bán dữ liệu cá nhân.** Mạng xã hội không được yêu cầu ảnh hoặc video giấy tờ tùy thân làm yếu tố xác thực tài khoản.

Mức phạt theo Nghị định 330/2026/NĐ-CP có thể tới 3 tỷ đồng với một số hành vi; riêng mua bán dữ liệu trái phép có thể bị phạt theo bội số khoản thu bất hợp pháp.

## Mạng xã hội và nội dung người dùng tạo

- Chỉ tài khoản đã xác thực bằng số điện thoại di động tại Việt Nam (hoặc số định danh cá nhân khi không có số điện thoại) mới được đăng bài, bình luận, livestream.
- Nội dung vi phạm phải gỡ trong 24 giờ khi có yêu cầu; Luật An ninh mạng 2025 quy định thời hạn ngắn hơn cho trường hợp khẩn cấp.
- Mạng xã hội trong nước có nghĩa vụ xin giấy phép hoặc thông báo tùy quy mô.
- Tháng 07/2026 có dự thảo sửa Nghị định 147 đề xuất hạn chế tài khoản mạng xã hội của người dưới 16 tuổi.

## Thương mại điện tử

Từ 01/07/2026, Luật Thương mại điện tử và Nghị định 248/2026/NĐ-CP thay cho các nghị định cũ (52/2013 và 85/2021).

- Chủ quản nền tảng phải công khai thông tin về mình, hàng hóa, giá, điều kiện giao dịch.
- Nền tảng trung gian phải đăng ký, xác thực người bán, gỡ thông tin hàng hóa vi phạm trong 24 giờ khi có yêu cầu.
- Nền tảng có livestream bán hàng phải công khai quy chế và xác thực danh tính người livestream.
- Nền tảng nước ngoài có hoạt động tại Việt Nam phải đăng ký với Bộ Công Thương theo điều kiện luật định.
- App đã được xác nhận thông báo hoặc đăng ký trước 01/07/2026 được tiếp tục hoạt động theo nội dung đã xác nhận.

## Trí tuệ nhân tạo

Luật Trí tuệ nhân tạo có hiệu lực từ 01/03/2026.

- Cho người dùng biết khi họ đang tương tác với hệ thống AI.
- Gắn dấu hiệu nhận biết cho nội dung do AI tạo ra (hình ảnh, video, âm thanh).
- Không dùng AI để lừa dối hoặc thao túng.
- Hệ thống được phân loại theo mức rủi ro, mức cao có thêm nghĩa vụ.

Quy định này đi cùng hướng với hướng dẫn 5.1.2(i) của Apple: phải công bố và xin phép trước khi gửi dữ liệu cá nhân cho AI bên thứ ba.

## An ninh mạng và lưu trữ dữ liệu

Luật An ninh mạng 2025 hợp nhất các quy định trước đây. Điểm đáng chú ý với app là nghĩa vụ lưu trữ dữ liệu người dùng tại Việt Nam đối với doanh nghiệp cung cấp dịch vụ trên mạng viễn thông, Internet và dịch vụ gia tăng, và yêu cầu doanh nghiệp nước ngoài thuộc diện áp dụng đặt chi nhánh hoặc văn phòng đại diện. Phạm vi cụ thể do nghị định hướng dẫn quy định, nên store-check để mục này ở dạng tự xác nhận (VN-014).

## Nội dung bị cấm đáng lưu ý với app

- Bản đồ thiếu quần đảo Hoàng Sa, Trường Sa hoặc có "đường lưỡi bò" (VN-013). Kiểm tra cả hình minh họa và hình trong game.
- Đánh bạc, cá cược trực tuyến (VN-003).
- Dịch vụ ví điện tử, trung gian thanh toán, cho vay khi chưa có giấy phép của Ngân hàng Nhà nước (VN-015).

## Tra cứu văn bản gốc

- Luật Bảo vệ dữ liệu cá nhân: <https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx>
- Nghị định 356/2025/NĐ-CP: <https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx>
- Luật An ninh mạng 2025: <https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-An-ninh-mang-2025-so-116-2025-QH15-666020.aspx>
- Luật Thương mại điện tử 2025: <https://thuvienphapluat.vn/van-ban/Thuong-mai/Luat-Thuong-mai-dien-tu-2025-so-122-2025-QH15-662035.aspx>
- Luật Trí tuệ nhân tạo (bản tiếng Anh): <https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Law-134-2025-QH15-Artificial-Intelligence/689735/tieng-anh.aspx>
- Tin liên quan Nghị định 147/2024/NĐ-CP: <https://luatvietnam.vn/bai-viet-lien-quan/147-2024-nd-cp-372523.html>
- Thông báo của Apple về game tại Việt Nam: <https://developer.apple.com/news/?id=06h4gf33>
- Cổng thông tin về game của cơ quan quản lý: <https://game.gov.vn>
