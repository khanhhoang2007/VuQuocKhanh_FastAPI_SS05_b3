# Phần 1: Phân tích và thiết kế giải pháp
# 1. Phân tích bài toán

# Input API nhận

# API POST /registrations nhận dữ liệu JSON:

# {
#     "student_id": 1,
#     "course_id": 1
# }

# Output khi thành công

# Tạo mới một bản ghi đăng ký.
# Trả về HTTP 201 Created.

# Ví dụ:

# {
#     "message": "Registration created successfully",
#     "data": {
#         "id": 3,
#         "student_id": 3,
#         "course_id": 2
#     }
# }

# Output khi thất bại

# student_id không tồn tại:
# {
#     "detail": "Student not found"
# }
# course_id không tồn tại:
# {
#     "detail": "Course not found"
# }
# Học viên đã đăng ký khóa học:
# {
#     "detail": "Student already registered this course"
# }
# Khóa học đã đủ sĩ số:
# {
#     "detail": "Course is full"
# }
# 2. Đề xuất giải pháp

# Hướng xử lý của API:

# Kiểm tra student_id có tồn tại trong danh sách students hay không. Nếu không, trả về HTTPException(404).
# Kiểm tra course_id có tồn tại trong danh sách courses hay không. Nếu không, trả về HTTPException(404).
# Kiểm tra học viên đã đăng ký khóa học đó chưa bằng cách duyệt danh sách registrations. Nếu đã đăng ký, trả về HTTPException(400) với thông báo "Student already registered this course".
# Đếm số lượng học viên đã đăng ký khóa học và so sánh với capacity. Nếu số lượng đăng ký bằng hoặc lớn hơn capacity, trả về HTTPException(400) với thông báo "Course is full".
# Nếu tất cả điều kiện đều hợp lệ, tạo bản ghi đăng ký mới, thêm vào danh sách registrations và trả về HTTP 201 Created cùng thông tin đăng ký mới.
