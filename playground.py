# playground.py
from app.database import SessionLocal
from app.models import Manga, Category, Chapter, MangaCategory

# 1. Create a database session (Mở kết nối tới DB)
db = SessionLocal()

try:
    # --- BƯỚC 1: TẠO DATA (OBJECT) TRONG PYTHON ---
    
    # Create new Categories
    # (Tạo 2 đối tượng Thể loại trong bộ nhớ Python - chưa lưu vào DB)
    action_cat = Category(name="Action", slug="action")
    adventure_cat = Category(name="Adventure", slug="adventure")

    # Create a new Manga
    # (Tạo 1 đối tượng Truyện)
    naruto_manga = Manga(
        title="Naruto",
        description="A ninja story about dreaming to become Hokage.",
        status="completed"
    )

    # --- BƯỚC 2: THÊM VÀO SESSION (GIỎ HÀNG) ---
    
    # Add objects to the session
    # (Bỏ hàng vào giỏ, lúc này ID vẫn là None)
    db.add(action_cat)
    db.add(adventure_cat)
    db.add(naruto_manga)

    # --- BƯỚC 3: COMMIT (LƯU CHÍNH THỨC) ---
    
    # Commit the transaction to save changes to the Database
    # (Đây là lúc SQL INSERT thực sự chạy)
    db.commit()

    # --- BƯỚC 4: REFRESH (LẤY LẠI DỮ LIỆU) ---
    
    # Refresh the instances to get the generated IDs from the database
    # (Lấy lại dữ liệu từ DB để cập nhật ID vừa được sinh ra vào biến)
    db.refresh(action_cat)
    db.refresh(naruto_manga)

    print(f"Created Category: {action_cat.name} (ID: {action_cat.id})")
    print(f"Created Manga: {naruto_manga.title} (ID: {naruto_manga.id})")

    # --- BƯỚC 5: TẠO QUAN HỆ (RELATIONSHIP) ---
    
    # Cách 1: Thêm Chapter cho Manga (Quan hệ 1-N)
    # Vì manga_id là khóa ngoại, ta gán naruto_manga.id vào
    chap1 = Chapter(title="Homecoming", chapter_number=1, manga_id=naruto_manga.id)
    db.add(chap1)
    
    # Cách 2: Gắn Manga vào Category (Quan hệ N-N)
    # Ta phải dùng bảng trung gian MangaCategory
    link1 = MangaCategory(manga_id=naruto_manga.id, category_id=action_cat.id)
    db.add(link1)

    db.commit()
    print("Added relationships successfully!")

except Exception as e:
    print(f"Error: {e}")
    db.rollback() # Hoàn tác nếu có lỗi (Cực quan trọng)
finally:
    db.close() # Luôn đóng kết nối