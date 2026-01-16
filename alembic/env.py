from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# --- PHẦN THÊM MỚI BẮT ĐẦU TỪ ĐÂY ---
import os
import sys
from dotenv import load_dotenv

# 1. SỬA ĐƯỜNG DẪN:
# Thêm thư mục gốc của dự án vào sys.path để Python tìm thấy folder 'app'
# os.path.dirname(...) giúp lùi ra ngoài thư mục 'alembic/' để về thư mục gốc
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# 2. LOAD BIẾN MÔI TRƯỜNG:
# Đọc file .env để lấy DATABASE_URL
load_dotenv()

# 3. IMPORT MODELS:
# Import biến Base từ database.py và TẤT CẢ các models
# Nếu không import models, Alembic sẽ không biết bảng đó tồn tại
from app.core.database import Base
from app.models import * # Import sao (*) để đảm bảo load hết các class

# --- KẾT THÚC PHẦN THÊM MỚI ---

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# 4. GHI ĐÈ URL DATABASE:
# Lấy URL từ .env nhét vào config của Alembic
# Thay thế cho cái url mặc định trong file alembic.ini
db_url = os.getenv("DATABASE_URL")
if db_url:
    config.set_main_option("sqlalchemy.url", db_url)

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata

# 5. GÁN METADATA (QUAN TRỌNG NHẤT CHO AUTOGENERATE):
# Base.metadata chứa toàn bộ thông tin về các bảng bạn đã định nghĩa trong Code.
# Alembic sẽ dùng cái này so sánh với Database thật.
target_metadata = Base.metadata

# ... (Giữ nguyên phần còn lại của file từ đoạn `def run_migrations_offline()...`)

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
