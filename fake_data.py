import random
from faker import Faker
from app.database import SessionLocal
# LƯU Ý: Đã bỏ import Gender, ScoreType vì models.py không có
from app.models import School, ClassRoom, User, Student, Teacher, Subject, Score 

# Khởi tạo Faker tiếng Việt
fake = Faker('vi_VN')
db = SessionLocal()

def create_fake_data():
    try:
        print("🚀 ĐANG TẠO DỮ LIỆU MẪU (UUID VERSION)...")

        # --- 1. TẠO MÔN HỌC (5 Môn) ---
        subjects_data = [
            ("Toán Học", 2), ("Vật Lý", 1), ("Hóa Học", 1), 
            ("Ngữ Văn", 2), ("Tiếng Anh", 1)
        ]
        subjects = []
        for name, coef in subjects_data:
            sub = db.query(Subject).filter_by(name=name).first()
            if not sub:
                sub = Subject(name=name) # Model Subject mới không có coefficient, hoặc nếu bạn chưa xóa cột cũ thì kệ nó
                # Nếu model Subject của bạn có cột coefficient thì thêm: coefficient=coef vào
                db.add(sub)
                subjects.append(sub)
            else:
                subjects.append(sub)
        
        db.commit()
        print(f"✅ Đã tạo/kiểm tra {len(subjects)} môn học.")

        # --- 2. TẠO GIÁO VIÊN (10 Người) ---
        teachers = []
        degrees = ["Cử Nhân", "Thạc Sĩ", "Tiến Sĩ"]
        specialties = ["Sư Phạm Toán", "Sư Phạm Văn", "Sư Phạm Anh", "Quản Lý Giáo Dục"]

        for _ in range(10):
            # Tạo User trước
            gender = random.choice([0, 1]) # 0: Nữ, 1: Nam
            first_name = fake.first_name_male() if gender == 1 else fake.first_name_female()
            last_name = fake.last_name()
            full_name = f"{last_name} {fake.last_name()} {first_name}"
            
            user = User(
                email=fake.unique.email(),
                password_hash="123456",
                full_name=full_name,
                gender=gender,
                role="teacher",
                address=fake.address(),
                phone=fake.phone_number()
            )
            
            # Tạo Teacher Profile
            teacher = Teacher(
                user_info=user,
                degree=random.choice(degrees),
                specialty=random.choice(specialties)
            )
            db.add(teacher)
            teachers.append(teacher)
        
        db.commit()
        print(f"✅ Đã tạo {len(teachers)} giáo viên.")

        # --- 3. TẠO TRƯỜNG & LỚP ---
        schools_data = ["THPT Chuyên Amsterdam", "THPT Chu Văn An"]
        classes_list = []

        for school_name in schools_data:
            school = School(name=school_name, address=fake.address())
            db.add(school)
            db.commit()
            db.refresh(school)

            # Mỗi trường tạo 5 lớp
            class_names = ["10A1", "10A2", "11B1", "11B2", "12C1"]
            for cls_name in class_names:
                homeroom_teacher = random.choice(teachers)
                
                new_class = ClassRoom(
                    name=cls_name,
                    school_id=school.id,
                    homeroom_teacher_id=homeroom_teacher.user_id # Link UUID User
                    # academic_year="2024-2025" # Nếu model ClassRoom chưa có cột này thì bỏ qua
                )
                db.add(new_class)
                classes_list.append(new_class)
        
        db.commit()
        print(f"✅ Đã tạo 2 trường và {len(classes_list)} lớp học.")

        # --- 4. TẠO HỌC SINH & ĐIỂM ---
        total_students = 0
        
        for classroom in classes_list:
            # Mỗi lớp 20 học sinh
            for i in range(20):
                # Tạo User học sinh
                gender = random.choice([0, 1])
                first_name = fake.first_name_male() if gender == 1 else fake.first_name_female()
                full_name = f"{fake.last_name()} {fake.last_name()} {first_name}"
                
                student_user = User(
                    email=fake.unique.email(),
                    password_hash="123456",
                    full_name=full_name,
                    gender=gender,
                    role="student",
                    address=fake.city()
                )

                # Tạo Student Profile
                student_code = f"{classroom.name}_{i+1:02d}_{random.randint(1000,9999)}"
                
                student = Student(
                    user_info=student_user,
                    student_code=student_code,
                    my_class=classroom
                )
                db.add(student)
                
                # --- TẠO ĐIỂM ---
                for subject in subjects:
                    # Điểm 15 phút (Dùng chuỗi trực tiếp thay vì Enum)
                    for _ in range(2):
                        db.add(Score(
                            value=round(random.uniform(4.0, 10.0), 1),
                            type="15_phut", # Sửa ở đây
                            student=student,
                            subject=subject
                        ))
                    
                    # Điểm 1 tiết
                    db.add(Score(
                        value=round(random.uniform(3.0, 10.0), 1),
                        type="1_tiet", # Sửa ở đây
                        student=student,
                        subject=subject
                    ))
                    
                    # Điểm cuối kỳ
                    db.add(Score(
                        value=round(random.uniform(5.0, 10.0), 1),
                        type="cuoi_ky", # Sửa ở đây
                        student=student,
                        subject=subject
                    ))
                
                total_students += 1
            
            db.commit()
            print(f"   -> Đã xong lớp {classroom.name}...")

        print(f"🎉 HOÀN TẤT! Tổng cộng: {total_students} học sinh.")

    except Exception as e:
        print(f"❌ LỖI: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_fake_data()