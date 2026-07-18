import aiosqlite


DB_NAME = "bot_data.db"


async def connect_db():
    return await aiosqlite.connect(DB_NAME)



async def init_db():

    db = await connect_db()


    # ==========================
    # إعدادات البوت
    # ==========================

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS bot_settings
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner_id INTEGER UNIQUE,
            bot_name TEXT DEFAULT '',
            bot_description TEXT DEFAULT '',
            bot_photo TEXT DEFAULT '',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


    # ==========================
    # المستخدمين
    # ==========================

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS users
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE,
            username TEXT DEFAULT '',
            first_name TEXT DEFAULT ''
        )
        """
    )


    # إضافة created_at للجدول القديم
    cursor = await db.execute(
        "PRAGMA table_info(users)"
    )

    columns = await cursor.fetchall()

    column_names = [
        column[1]
        for column in columns
    ]


    if "created_at" not in column_names:

        await db.execute(
            """
            ALTER TABLE users
            ADD COLUMN created_at TEXT
            """
        )


        await db.execute(
            """
            UPDATE users
            SET created_at = datetime('now')
            WHERE created_at IS NULL
            """
        )



    # ==========================
    # الإحصائيات
    # ==========================

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS statistics
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            response_time INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )



    # ==========================
    # الجلسات
    # ==========================

    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS sessions
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


    await db.commit()
    await db.close()


    print("✅ تم تجهيز قاعدة البيانات")