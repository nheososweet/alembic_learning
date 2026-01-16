# playground_read.py
from app.database import SessionLocal
from app.models import Manga, Category

db = SessionLocal()

# 1. SELECT * FROM mangas WHERE id = 1
# (Lấy 1 bản ghi theo ID)
manga = db.query(Manga).filter(Manga.id == 1).first()

if manga:
    print(f"Found Manga: {manga.title}")
    print(f"Description: {manga.description}")
    
    # --- ĐIỀU KỲ DIỆU CỦA ORM (RELATIONSHIP) ---
    # Bạn không cần viết SQL JOIN, SQLAlchemy tự làm ngầm
    
    # Lấy danh sách chapters
    print(f"Chapters: {len(manga.chapters)}") 
    for chap in manga.chapters:
        print(f" - Chapter {chap.chapter_number}: {chap.title}")
        
    # Lấy danh sách categories (Hơi phức tạp chút vì qua bảng trung gian)
    # Ở model Manga, mình đặt tên quan hệ là 'category_associations'
    print("Categories:")
    for association in manga.category_associations:
        # association là bảng MangaCategory, ta cần trỏ tiếp tới .category
        print(f" - {association.category.name}")

# 2. SELECT * FROM mangas WHERE title LIKE '%Naruto%'
# (Tìm kiếm gần đúng)
search_results = db.query(Manga).filter(Manga.title.contains("Naruto")).all()
print(f"Search results: {len(search_results)} found.")

db.close()