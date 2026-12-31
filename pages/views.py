from django.shortcuts import render, get_object_or_404
from django.http import Http404

# Project data store - can be moved to a database model later
PROJECTS = {
    'khach-san-muong-thanh-xala': {
        'slug': 'khach-san-muong-thanh-xala',
        'name': 'Khách Sạn Mường Thanh Xala',
        'category': 'Khách Sạn',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC và TAHK cho khách sạn cao cấp 15 tầng.',
        'location': 'Số 66 Phúc La, Phường Hà Đông, TP Hà Nội',
        'client': 'Khách sạn Mường Thanh Xala – chi nhánh Công ty Cổ phần Tập đoàn Mường Thanh',
        'year': '2024',
        'role': 'Nhà thầu độc lập',
        'scale': '15 tầng nổi và 01 tầng hầm',
        'scope': 'Tư vấn thiết kế hệ thống PCCC và TAHK, thẩm duyệt về PCCC. Cung cấp và lắp đặt hệ thống PCCC và TAHK; tổ chức nghiệm thu về PCCC',
        'description': 'Dự án KHÁCH SẠN MƯỜNG THANH XALA nằm trong khu đô thị Xala, được thiết kế với quy mô 15 tầng và 01 tầng hầm. Dự án là 1 khách sạn cao cấp trong khu vực với Chủ Đầu tư là tập đoàn có tiếng trong ngành khách sạn Việt Nam.',
        'highlights': [
            {
                'title': 'Tiêu chuẩn cao cấp',
                'icon': 'fa-star',
                'content': 'Nằm trong chuỗi khách sạn của Tập đoàn Mường Thanh – một trong những thương hiệu khách sạn hàng đầu Việt Nam, dự án đòi hỏi sự khắt khe về tính an toàn tuyệt đối và sự phối hợp nhịp nhàng giữa hệ thống PCCC với kiến trúc sang trọng của tòa nhà.'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2024.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn và Pháp lý PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC) và hệ thống Tạo áp cầu thang - Hút khói (TAHK).',
                    'Thực hiện thủ tục, hồ sơ và đại diện Chủ đầu tư làm việc với cơ quan chức năng để Thẩm duyệt thiết kế về PCCC.',
                ]
            },
            {
                'title': 'Cung cấp và Thi công',
                'icon': 'fa-wrench',
                'tasks': [
                    'Cung cấp vật tư, thiết bị đạt chuẩn cho hệ thống PCCC & TAHK.',
                    'Trực tiếp lắp đặt, đấu nối và vận hành thử nghiệm hệ thống tại hiện trường, đảm bảo đúng tiêu chuẩn kỹ thuật và tính thẩm mỹ của khách sạn cao cấp.',
                ]
            },
            {
                'title': 'Nghiệm thu và Bàn giao',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Tổ chức thực hiện công tác Nghiệm thu về PCCC với Cục/Phòng Cảnh sát PCCC & CNCH.',
                    'Hoàn thiện hồ sơ hoàn công và bàn giao hệ thống đi vào hoạt động chính thức.',
                ]
            },
        ],
        'images': [
            {'src': 'images/muongthanh_1.jpg', 'alt': 'Khách Sạn Mường Thanh Xala'},
            {'src': 'images/muongthanh_2.jpg', 'alt': 'Khách Sạn Mường Thanh Xala'},
            {'src': 'images/muongthanh_4.jpg', 'alt': 'Khách Sạn Mường Thanh Xala'},
            {'src': 'images/muongthanh_6.jpg', 'alt': 'Khách Sạn Mường Thanh Xala'},
        ],
    },
    'khu-do-thi-yen-binh': {
        'slug': 'khu-do-thi-yen-binh',
        'name': 'Nhà ở cao tầng TT-01 thuộc dự án Khu đô thị Yên Bình',
        'category': 'Chung Cư',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC và TAHK cho tòa nhà 20 tầng.',
        'location': 'Ô đất ký hiệu TT-01 thuộc KĐT Yên Bình, phường Vạn Xuân, Tỉnh Thái Nguyên',
        'client': 'Công ty Cổ phần phát triển đô thị Yên Bình',
        'year': '2025-2026',
        'role': 'Nhà thầu độc lập',
        'scale': '20 tầng nổi và 02 tầng hầm',
        'scope': 'Tư vấn thiết kế hệ thống PCCC và TAHK, thẩm duyệt về PCCC. Cung cấp và lắp đặt hệ thống PCCC và TAHK; tổ chức nghiệm thu về PCCC',
        'description': 'Dự án Nhà ở cao tầng TT-01 thuộc dự án Khu đô thị Yên Bình, được thiết kế với quy mô 20 tầng và 02 tầng hầm. Dự án là tòa nhà chung cư tại KĐT Yên Bình, phường Vạn Xuân, Tỉnh Thái Nguyên',
        'highlights': [
            {
                'title': 'Tiêu chuẩn cao cấp',
                'icon': 'fa-star',
                'content': 'Nằm trong chuỗi tòa nhà chung cư cao tầng thuộc dự án khu đô thị Yên Bình, dự án đòi hỏi sự khắt khe về tính an toàn tuyệt đối và sự phối hợp nhịp nhàng giữa hệ thống PCCC với không gian quần thể của khu đô thị.'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2026.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn và Pháp lý PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC) và hệ thống Tạo áp cầu thang - Hút khói (TAHK).',
                    'Thực hiện thủ tục, hồ sơ và đại diện Chủ đầu tư làm việc với cơ quan chức năng để Thẩm duyệt thiết kế về PCCC.',
                ]
            },
            {
                'title': 'Cung cấp và Thi công',
                'icon': 'fa-wrench',
                'tasks': [
                    'Cung cấp vật tư, thiết bị đạt chuẩn cho hệ thống PCCC & TAHK.',
                    'Trực tiếp lắp đặt, đấu nối và vận hành thử nghiệm hệ thống tại hiện trường, đảm bảo đúng tiêu chuẩn kỹ thuật và tính thẩm mỹ của khách sạn cao cấp.',
                ]
            },
            {
                'title': 'Nghiệm thu và Bàn giao',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Tổ chức thực hiện công tác Nghiệm thu về PCCC với Cục/Phòng Cảnh sát PCCC & CNCH.',
                    'Hoàn thiện hồ sơ hoàn công và bàn giao hệ thống đi vào hoạt động chính thức.',
                ]
            },
        ],
        'images': [
            {'src': 'images/cc_yenbinh_1.jpg', 'alt': 'Nhà ở cao tầng TT-01 thuộc dự án Khu đô thị Yên Bình'},
            {'src': 'images/cc_yenbinh_2.jpg', 'alt': 'Nhà ở cao tầng TT-01 thuộc dự án Khu đô thị Yên Bình'},
            {'src': 'images/cc_yenbinh_3.jpg', 'alt': 'Nhà ở cao tầng TT-01 thuộc dự án Khu đô thị Yên Bình'},
        ],
    },
    'khu-do-thi-yen-binh_1': {
        'slug': 'khu-do-thi-yen-binh_1',
        'name': 'Nhà ở cao tầng TT-03 thuộc dự án Khu đô thị Yên Bình',
        'category': 'Chung Cư',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC và TAHK cho tòa nhà 20 tầng.',
        'location': 'Ô đất ký hiệu TT-03 thuộc KĐT Yên Bình, phường Vạn Xuân, Tỉnh Thái Nguyên',
        'client': 'Công ty Cổ phần phát triển đô thị Yên Bình',
        'year': '2026',
        'role': 'Nhà thầu độc lập',
        'scale': '20 tầng nổi và 02 tầng hầm',
        'scope': 'Tư vấn thiết kế hệ thống PCCC và TAHK, thẩm duyệt về PCCC. Cung cấp và lắp đặt hệ thống PCCC và TAHK; tổ chức nghiệm thu về PCCC',
        'description': 'Dự án Nhà ở cao tầng TT-03 thuộc dự án Khu đô thị Yên Bình, được thiết kế với quy mô 20 tầng và 02 tầng hầm. Dự án là tòa nhà chung cư tại KĐT Yên Bình, phường Vạn Xuân, Tỉnh Thái Nguyên',
        'highlights': [
            {
                'title': 'Tiêu chuẩn cao cấp',
                'icon': 'fa-star',
                'content': 'Nằm trong chuỗi tòa nhà chung cư cao tầng thuộc dự án khu đô thị Yên Bình, dự án đòi hỏi sự khắt khe về tính an toàn tuyệt đối và sự phối hợp nhịp nhàng giữa hệ thống PCCC với không gian quần thể của khu đô thị.'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2026.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn và Pháp lý PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC) và hệ thống Tạo áp cầu thang - Hút khói (TAHK).',
                    'Thực hiện thủ tục, hồ sơ và đại diện Chủ đầu tư làm việc với cơ quan chức năng để Thẩm duyệt thiết kế về PCCC.',
                ]
            },
            {
                'title': 'Cung cấp và Thi công',
                'icon': 'fa-wrench',
                'tasks': [
                    'Cung cấp vật tư, thiết bị đạt chuẩn cho hệ thống PCCC & TAHK.',
                    'Trực tiếp lắp đặt, đấu nối và vận hành thử nghiệm hệ thống tại hiện trường, đảm bảo đúng tiêu chuẩn kỹ thuật và tính thẩm mỹ của khách sạn cao cấp.',
                ]
            },
            {
                'title': 'Nghiệm thu và Bàn giao',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Tổ chức thực hiện công tác Nghiệm thu về PCCC với Cục/Phòng Cảnh sát PCCC & CNCH.',
                    'Hoàn thiện hồ sơ hoàn công và bàn giao hệ thống đi vào hoạt động chính thức.',
                ]
            },
        ],
        'images': [
            {'src': 'images/cc_yenbinh_1.jpg', 'alt': 'Nhà ở cao tầng TT-03 thuộc dự án Khu đô thị Yên Bình'},
            {'src': 'images/cc_yenbinh_2.jpg', 'alt': 'Nhà ở cao tầng TT-03 thuộc dự án Khu đô thị Yên Bình'},
            {'src': 'images/cc_yenbinh_3.jpg', 'alt': 'Nhà ở cao tầng TT-03 thuộc dự án Khu đô thị Yên Bình'},
        ],
    },
    'nhom_viet_dung': {
        'slug': 'nhom_viet_dung',
        'name': 'Nhà máy Công ty cổ phần nhôm Việt Dũng',
        'category': 'Khu Công Nghiệp',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC và TAHK cho nhà xưởng.',
        'location': 'KCN Quang Minh, TP Hà Nội',
        'client': 'Công ty cổ phần nhôm Việt Dũng',
        'year': '2026',
        'role': 'Nhà thầu độc lập',
        'scale': 'Cụm nhà xưởng sản xuất nhôm',
        'scope': 'Tư vấn thiết kế, thẩm duyệt PCCC; Cung cấp và lắp đặt hệ thống PCCC',
        'description': 'Dự án nhà máy sản xuất nhôm của Công ty cổ phần nhôm Việt Dũng tại KCN Quang Minh, TP Hà Nội',
        'highlights': [
            {
                'title': 'Tiêu chuẩn KCN',
                'icon': 'fa-star',
                'content': 'Nằm trong KCN Quang Minh, dự án đòi hỏi sự khắt khe về tính an toàn tuyệt đối và sự phối hợp nhịp nhàng giữa hệ thống PCCC với không gian quần thể của khu công nghiệp.'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2026.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn và Pháp lý PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC) và hệ thống Tạo áp cầu thang - Hút khói (TAHK).',
                    'Thực hiện thủ tục, hồ sơ và đại diện Chủ đầu tư làm việc với cơ quan chức năng để Thẩm duyệt thiết kế về PCCC.',
                ]
            },
            {
                'title': 'Cung cấp và Thi công',
                'icon': 'fa-wrench',
                'tasks': [
                    'Cung cấp vật tư, thiết bị đạt chuẩn cho hệ thống PCCC & TAHK.',
                    'Trực tiếp lắp đặt, đấu nối và vận hành thử nghiệm hệ thống tại hiện trường, đảm bảo đúng tiêu chuẩn kỹ thuật và tính thẩm mỹ của khách sạn cao cấp.',
                ]
            },
            {
                'title': 'Nghiệm thu và Bàn giao',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Tổ chức thực hiện công tác Nghiệm thu về PCCC với Cục/Phòng Cảnh sát PCCC & CNCH.',
                    'Hoàn thiện hồ sơ hoàn công và bàn giao hệ thống đi vào hoạt động chính thức.',
                ]
            },
        ],
        'images': [
            {'src': 'images/nhom_vietdung_1.jpg', 'alt': 'Nhà máy Công ty cổ phần nhôm Việt Dũng'},
            {'src': 'images/nhom_vietdung_2.jpg', 'alt': 'Nhà máy Công ty cổ phần nhôm Việt Dũng' },
            {'src': 'images/nhom_vietdung_3.jpg', 'alt': 'Nhà máy Công ty cổ phần nhôm Việt Dũng' },
        ],
    },
    'chung_cu_hesco': {
        'slug': 'chung_cu_hesco',
        'name': 'Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco',
        'category': 'Tòa nhà cao tầng',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC và TAHK cho tòa nhà thương mại - văn phòng.',
        'location': 'Số 135, Trần Phú, Quận Hà Đông, TP. Hà Nội',
        'client': 'Công ty thiết bị Thủy Lợi',
        'year': '2026',
        'role': 'Nhà thầu độc lập',
        'scale': 'Tòa nhà thương mại - Văn phòng',
        'scope': 'Tư vấn thiết kế, thẩm duyệt PCCC; Cung cấp và lắp đặt hệ thống PCCC',
        'description': 'Dự án Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco tại Số 135, Trần Phú, Quận Hà Đông, TP. Hà Nội',
        'highlights': [
            {
                'title': 'Tiêu chuẩn Tòa nhà thương mại - Văn phòng',
                'icon': 'fa-star',
                'content': 'Dự án Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco tại Số 135, Trần Phú, Quận Hà Đông, TP. Hà Nội'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2026.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn thiết kế hệ thống PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC).',
                    'Tư vấn thiết kế hệ thống Tăng áp - Hút khói và cấp bù khí (TAHK).',
                ]
            },
            {
                'title': 'Tư vấn kiến trúc',
                'icon': 'fa-wrench',
                'tasks': [
                    'Tư vấn giải pháp về lối thoát nạn, khoang cháy, giao thông cho xe chữa cháy, ngăn chặn cháy lan...',
                ]
            },
            {
                'title': 'Thẩm định về phòng cháy chữa cháy',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Làm việc với cơ quan chức năng để thẩm định thiết kế về PCCC.',
                ]
            },
        ],
        'images': [
            {'src': 'images/hesco_1.png', 'alt': 'Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco'},
            {'src': 'images/hesco_2.png', 'alt': 'Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco' },
            {'src': 'images/hesco_3.png', 'alt': 'Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco'},
            {'src': 'images/hesco_4.png', 'alt': 'Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco' },
            {'src': 'images/hesco_5.png', 'alt': 'Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco'},
        ],
    },
    'oxh_01': {
        'slug': 'oxh_01',
        'name': 'Nhà ở xã hội cao tầng OXH-01 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)',
        'category': 'Tòa nhà cao tầng',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC cho tòa nhà chung cư.',
        'location': 'Phường Nếnh, tỉnh Bắc Ninh',
        'client': 'Công ty Cổ phần Đầu tư và phát triển đô thị HMS',
        'year': '2025-2026',
        'role': 'Nhà thầu độc lập',
        'scale': 'Tòa nhà chung cư',
        'scope': 'Tư Vấn Thiết Kế, Thẩm duyệt PCCC',
        'description': 'Dự án Nhà ở xã hội cao tầng OXH-01 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)',
        'highlights': [
            {
                'title': 'Tiêu chuẩn Tòa nhà thương mại - Văn phòng',
                'icon': 'fa-star',
                'content': 'Dự án Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco tại Số 135, Trần Phú, Quận Hà Đông, TP. Hà Nội'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2026.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn thiết kế hệ thống PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC).',
                    'Tư vấn thiết kế hệ thống Tăng áp - Hút khói và cấp bù khí (TAHK).',
                ]
            },
            {
                'title': 'Tư vấn kiến trúc',
                'icon': 'fa-wrench',
                'tasks': [
                    'Tư vấn giải pháp về lối thoát nạn, khoang cháy, giao thông cho xe chữa cháy, ngăn chặn cháy lan...',
                ]
            },
            {
                'title': 'Thẩm định về phòng cháy chữa cháy',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Làm việc với cơ quan chức năng để thẩm định thiết kế về PCCC.',
                ]
            },
        ],
        'images': [
            {'src': 'images/project_oxh_011.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-01 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)'},
            {'src': 'images/project_oxh_012.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-01 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)' },
            {'src': 'images/project_oxh_013.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-01 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)'},
        ],
    },
     'oxh_04': {
        'slug': 'oxh_04',
        'name': 'Nhà ở xã hội cao tầng OXH-04 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)',
        'category': 'Tòa nhà cao tầng',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC cho tòa nhà chung cư.',
        'location': 'Phường Nếnh, tỉnh Bắc Ninh',
        'client': 'Công ty Cổ phần Đầu tư và phát triển đô thị HMS',
        'year': '2025-2026',
        'role': 'Nhà thầu độc lập',
        'scale': 'Tòa nhà chung cư',
        'scope': 'Tư Vấn Thiết Kế, Thẩm duyệt PCCC',
        'description': 'Dự án Nhà ở xã hội cao tầng OXH-04 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)',
        'highlights': [
            {
                'title': 'Tiêu chuẩn Tòa nhà thương mại - Văn phòng',
                'icon': 'fa-star',
                'content': 'Dự án Tòa nhà thương mại - Văn phòng thuộc dự án Trung tâm thương mại - văn phòng chung cư cao tầng Hesco tại Số 135, Trần Phú, Quận Hà Đông, TP. Hà Nội'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2026.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn thiết kế hệ thống PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC).',
                    'Tư vấn thiết kế hệ thống Tăng áp - Hút khói và cấp bù khí (TAHK).',
                ]
            },
            {
                'title': 'Tư vấn kiến trúc',
                'icon': 'fa-wrench',
                'tasks': [
                    'Tư vấn giải pháp về lối thoát nạn, khoang cháy, giao thông cho xe chữa cháy, ngăn chặn cháy lan...',
                ]
            },
            {
                'title': 'Thẩm định về phòng cháy chữa cháy',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Làm việc với cơ quan chức năng để thẩm định thiết kế về PCCC.',
                ]
            },
        ],
        'images': [
            {'src': 'images/project_oxh_041.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-04 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)'},
            {'src': 'images/project_oxh_042.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-04 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)' },
            {'src': 'images/project_oxh_043.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-04 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)'},
            {'src': 'images/project_oxh_044.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-04 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)'},
            {'src': 'images/project_oxh_045.jpg', 'alt': 'Nhà ở xã hội cao tầng OXH-04 thuộc KĐT và NOXH Vân Trung, Huyện Việt Yên (Nay là phường Nếnh, tỉnh Bắc Ninh)'},
        ],
    },
     'hanam_palace': {
        'slug': 'hanam_palace',
        'name': 'Khách sạn Hà Nam Palace, Phủ Lý, Hà Nam',
        'category': 'Khách sạn',
        'category_icon': 'fa-hotel',
        'category_color': '#0F3B6C',
        'short_desc': 'Tư vấn, thiết kế, thi công & nghiệm thu hệ thống PCCC cho khách sạn.',
        'location': 'Phủ Lý, tỉnh Hà Nam',
        'client': 'Hà nam Palace',
        'year': '2025-2026',
        'role': 'Nhà thầu độc lập',
        'scale': 'Tòa nhà khách sạn',
        'scope': 'Tư Vấn Thiết Kế, Thẩm duyệt PCCC',
        'description': 'Dự án Khách sạn Hà Nam Palace, Phủ Lý, Hà Nam',
        'highlights': [
            {
                'title': 'Tiêu chuẩn khách sạn cao cấp',
                'icon': 'fa-star',
                'content': 'Dự án Khách sạn Hà Nam Palace, Phủ Lý, Hà Nam'
            },
            {
                'title': 'Tiến độ thần tốc',
                'icon': 'fa-clock',
                'content': 'Với tư cách nhà thầu độc lập, chúng tôi đã tối ưu hóa quy trình từ khâu thiết kế đến nghiệm thu để đáp ứng tiến độ khẩn trương của dự án trong năm 2026.'
            },
        ],
        'work_items': [
            {
                'title': 'Tư vấn thiết kế hệ thống PCCC',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Tư vấn thiết kế hệ thống Phòng cháy chữa cháy (PCCC).',
                    'Tư vấn thiết kế hệ thống Tăng áp - Hút khói và cấp bù khí (TAHK).',
                ]
            },
            {
                'title': 'Tư vấn kiến trúc',
                'icon': 'fa-wrench',
                'tasks': [
                    'Tư vấn giải pháp về lối thoát nạn, khoang cháy, giao thông cho xe chữa cháy, ngăn chặn cháy lan...',
                ]
            },
            {
                'title': 'Thẩm định về phòng cháy chữa cháy',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Làm việc với cơ quan chức năng để thẩm định thiết kế về PCCC.',
                ]
            },
        ],
        'images': [
            {'src': 'images/hanam_palace_1.png', 'alt': 'Khách sạn Hà Nam Palace, Phủ Lý, Hà Nam'},
            {'src': 'images/hanam_palace_2.png', 'alt': 'Khách sạn Hà Nam Palace, Phủ Lý, Hà Nam' },
            {'src': 'images/hanam_palace_3.png', 'alt': 'Khách sạn Hà Nam Palace, Phủ Lý, Hà Nam'},
        ],
    },
    'aeon_mall_hadong': {
        'slug': 'aeon_mall_hadong',
        'name': 'TTTM AEON MALL HÀ ĐÔNG',
        'category': 'Trung Tâm Thương Mại',
        'category_icon': 'fa-store',
        'category_color': '#0F3B6C',
        'short_desc': 'Thi công cải tạo hệ thống PCCC các gian hàng.',
        'location': 'Phường Dương Nội, Quận Hà Đông, Hà Nội',
        'client': 'AEON MALL Việt Nam',
        'year': '2024-2025',
        'role': 'Nhà thầu thi công',
        'scale': 'Trung tâm thương mại',
        'scope': 'Thi công cải tạo hệ thống PCCC các gian hàng',
        'description': 'Dự án thi công cải tạo hệ thống PCCC các gian hàng tại Trung tâm thương mại AEON MALL Hà Đông, đảm bảo an toàn PCCC cho toàn bộ quá trình vận hành và kinh doanh của các đối tác thuê mặt bằng.',
        'highlights': [
            {
                'title': 'Tiêu chuẩn khắt khe',
                'icon': 'fa-star',
                'content': 'Đáp ứng các tiêu chuẩn PCCC khắt khe của tập đoàn AEON và quy định hiện hành của Việt Nam, đảm bảo an toàn tuyệt đối cho khách hàng và gian hàng.'
            },
            {
                'title': 'Thi công không gián đoạn',
                'icon': 'fa-clock',
                'content': 'Quá trình thi công được tổ chức chuyên nghiệp, thi công ban đêm để không ảnh hưởng đến hoạt động kinh doanh ban ngày của trung tâm thương mại.'
            },
        ],
        'work_items': [
            {
                'title': 'Khảo sát và Lập phương án',
                'icon': 'fa-file-contract',
                'tasks': [
                    'Khảo sát hiện trạng hệ thống PCCC của gian hàng và hệ thống trục chính của TTTM.',
                    'Lập phương án thi công cải tạo đảm bảo kết nối đồng bộ và an toàn.',
                ]
            },
            {
                'title': 'Thi công cải tạo PCCC',
                'icon': 'fa-wrench',
                'tasks': [
                    'Dịch chuyển, bổ sung đầu phun Sprinkler, báo cháy tự động theo thiết kế gian hàng.',
                    'Cải tạo hệ thống hút khói, cấp gió tươi đồng bộ với hệ thống chung của TTTM.',
                ]
            },
            {
                'title': 'Nghiệm thu đưa vào sử dụng',
                'icon': 'fa-clipboard-check',
                'tasks': [
                    'Nghiệm thu với Ban quản lý TTTM AEON MALL.',
                    'Bàn giao hệ thống cho chủ gian hàng đưa vào hoạt động kinh doanh.',
                ]
            },
        ],
        'images': [
            {'src': 'images/aeon_hadong_1.png', 'alt': 'TTTM AEON MALL HÀ ĐÔNG'},
            {'src': 'images/aeon_hadong_2.jpg', 'alt': 'Thi công cải tạo hệ thống PCCC các gian hàng' },
            {'src': 'images/aeon_hadong_3.jpg', 'alt': 'Thi công cải tạo hệ thống PCCC các gian hàng'},
            {'src': 'images/aeon_hadong_4.jpg', 'alt': 'Thi công cải tạo hệ thống PCCC các gian hàng'},
        ],
    },
    'nha-o-xa-hoi-ct1-co-linh': {
        'slug': 'nha-o-xa-hoi-ct1-co-linh',
        'name': 'Nhà ở xã hội tại ô đất CT thuộc ô quy hoạch CT1 Cổ Linh',
        'category': 'Chung Cư',
        'category_icon': 'fa-building',
        'category_color': '#0F3B6C',
        'short_desc': 'Thiết kế bản vẽ thi công hệ thống PCCC & tổng thể cho dự án NOXH quy mô 16 tầng nổi, 02 tầng hầm.',
        'location': 'Phường Long Biên, TP. Hà Nội',
        'client': 'Công ty Cổ phần Cổ Linh',
        'year': '2025',
        'role': 'Đơn vị tư vấn thiết kế',
        'scale': '02 tầng hầm, 16 tầng nổi và 01 tầng tum (Mật độ XD: 39.1%, Chiều cao PCCC: 55.65m)',
        'scope': 'Thiết kế bản vẽ thi công kiến trúc, kết cấu và hệ thống PCCC.',
        'description': 'Dự án xây dựng Nhà ở xã hội tại ô đất CT thuộc ô quy hoạch CT1, thuộc Dự án xây dựng hạ tầng kỹ thuật khu đất để đấu giá quyền sử dụng đất tại phường Long Biên, quận Long Biên, Hà Nội. Tòa chung cư nổi bật với mật độ xây dựng lý tưởng 39.1%, bố trí 02 tầng hầm rộng rãi cùng hệ thống PCCC đạt chuẩn chiều cao 55.65m hiện đại.',
        'highlights': [
            {
                'title': 'Mật độ xây dựng lý tưởng',
                'icon': 'fa-chart-pie',
                'content': 'Mật độ xây dựng chỉ chiếm khoảng 39,1%, tối ưu hơn 60% diện tích đất cho cây xanh, giao thông nội khu và các tiện ích công cộng.'
            },
            {
                'title': 'Không gian đỗ xe tối ưu',
                'icon': 'fa-square-parking',
                'content': 'Việc trang bị đến 02 tầng hầm cho khối nhà cao 16 tầng giúp giải quyết tốt nhu cầu đỗ xe cho toàn bộ cư dân sinh sống.'
            },
            {
                'title': 'Tiêu chuẩn PCCC hiện đại',
                'icon': 'fa-shield-halved',
                'content': 'Chiều cao an toàn PCCC là 55.650 m được thiết kế tuân thủ nghiêm ngặt các tiêu chuẩn an toàn PCCC mới nhất cho chung cư.'
            }
        ],
        'work_items': [
            {
                'title': 'Tư vấn Thiết kế Bản vẽ Thi công',
                'icon': 'fa-pen-ruler',
                'tasks': [
                    'Khảo sát chỉ tiêu quy hoạch, lập bản vẽ thiết kế kỹ thuật thi công kiến trúc và kết cấu chi tiết.',
                    'Tối ưu hóa công năng mặt bằng, giao thông nội khu và vị trí thoát hiểm.'
                ]
            },
            {
                'title': 'Thiết kế và Pháp lý hệ thống PCCC',
                'icon': 'fa-fire-extinguisher',
                'tasks': [
                    'Thiết kế chi tiết hệ thống báo cháy, chữa cháy tự động, thông gió hút khói tầng hầm & tạo áp cầu thang.',
                    'Hoàn thiện hồ sơ thiết kế cơ sở và bản vẽ thi công trình duyệt thẩm duyệt PCCC theo đúng chiều cao 55.65m.'
                ]
            }
        ],
        'images': [
            {'src': 'images/project_co_linh_1.jpg', 'alt': 'Phối cảnh dự án Nhà ở xã hội CT1 Cổ Linh'},
            {'src': 'images/project_co_linh_2.jpg', 'alt': 'Chi tiết quy mô xây dựng dự án Cổ Linh'},
            {'src': 'images/project_co_linh_3.jpg', 'alt': 'Mặt bằng tổng thể quy hoạch dự án Cổ Linh'}
        ]
    }
}

def home(request):
    return render(request, 'pages/home.html')

def about(request):
    return render(request, 'pages/about.html')

def services(request):
    return render(request, 'pages/services.html')

def projects(request):
    return render(request, 'pages/projects.html')

def project_detail(request, project_slug):
    project = PROJECTS.get(project_slug)
    if not project:
        raise Http404("Dự án không tồn tại")
    return render(request, 'pages/project_detail.html', {'project': project})

def news(request):
    return render(request, 'pages/news.html')

def contact(request):
    return render(request, 'pages/contact.html')

def profile(request):
    featured_slugs = [
        'khach-san-muong-thanh-xala',
        'khu-do-thi-yen-binh',
        'nhom_viet_dung',
        'chung_cu_hesco',
        'oxh_01',
        'aeon_mall_hadong',
        'hanam_palace',
        'nha-o-xa-hoi-ct1-co-linh',
    ]
    featured_projects = []
    for slug in featured_slugs:
        proj = PROJECTS.get(slug)
        if proj:
            featured_projects.append({
                'slug': proj['slug'],
                'name': proj['name'],
                'category': proj['category'],
                'location': proj['location'],
                'year': proj['year'],
                'scale': proj['scale'],
                'image': proj['images'][0]['src'] if proj.get('images') else 'images/hero1.jpg',
            })

    partners = [
        {'name': 'AEON', 'logo': 'images/logos/aeon.com.vn.png'},
        {'name': 'Highlands', 'logo': 'images/logos/highlandscoffee.com.vn.png'},
        {'name': 'Uniqlo', 'logo': 'images/logos/uniqlo.com.png'},
        {'name': 'ACE', 'logo': 'images/logos/acehardware.com.png'},
        {'name': 'Mường Thanh', 'logo': 'images/logos/muongthanh.png'},
        {'name': 'Yên Bình', 'logo': 'images/logos/yenbinh.com.vn.png'},
        {'name': 'Hesco', 'logo': 'images/logos/hesco.com.vn.png'},
        {'name': 'XMC', 'logo': 'images/logos/xmc.png'},
        {'name': 'Paris Gâteaux', 'logo': 'images/logos/parisgateaux.vn.png'},
        {'name': 'Pizza 4P\'s', 'logo': 'images/logos/pizza4ps.com.png'},
        {'name': 'New School', 'logo': 'images/logos/newschool.png'},
        {'name': 'Dewey', 'logo': 'images/logos/thedeweyschools.edu.vn.png'},
    ]

    context = {
        'company': {
            'name': 'Công ty TNHH Việt Dream',
            'short_name': 'VIỆT DREAM',
            'tagline': 'Kiến tạo giấc mơ',
            'hq': 'Khu Đô Thị Dương Nội, Hà Đông, Hà Nội',
            'branch': 'Số 02, LK47, Cổng Đồng, Dương Nội, Hà Nội',
            'hotline_main': '0917 032 888',
            'hotline_sub': '0936 810 103',
            'email': 'vietdreamfire@gmail.com',
            'website': 'vietdream.vn',
        },
        'stats': [
            {'value': '10+', 'label': 'Năm kinh nghiệm'},
            {'value': '60+', 'label': 'Dòng sản phẩm'},
            {'value': '500', 'label': 'Kỹ sư giàu kinh nghiệm'},
            {'value': '200+', 'label': 'Dự án toàn quốc'},
        ],
        'featured_projects': featured_projects,
        'total_projects': len(PROJECTS),
        'partners': partners,
    }
    return render(request, 'pages/profile.html', context)
