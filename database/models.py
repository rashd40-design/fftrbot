from database.db import connect_db


# ==========================
# إعدادات البوت
# ==========================

async def create_bot_settings(owner_id: int):

    db = await connect_db()

    await db.execute(
        """
        INSERT OR IGNORE INTO bot_settings
        (owner_id)
        VALUES (?)
        """,
        (owner_id,)
    )

    await db.commit()
    await db.close()



async def get_bot_settings(owner_id: int):

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT
            id,
            owner_id,
            bot_name,
            bot_description,
            bot_photo,
            created_at
        FROM bot_settings
        WHERE owner_id = ?
        """,
        (owner_id,)
    )

    result = await cursor.fetchone()

    await db.close()

    return result



async def update_bot_name(owner_id: int, name: str):

    db = await connect_db()

    await db.execute(
        """
        UPDATE bot_settings
        SET bot_name = ?
        WHERE owner_id = ?
        """,
        (
            name,
            owner_id
        )
    )

    await db.commit()
    await db.close()



async def update_bot_description(owner_id: int, description: str):

    db = await connect_db()

    await db.execute(
        """
        UPDATE bot_settings
        SET bot_description = ?
        WHERE owner_id = ?
        """,
        (
            description,
            owner_id
        )
    )

    await db.commit()
    await db.close()



async def update_bot_photo(owner_id: int, photo_id: str):

    db = await connect_db()

    await db.execute(
        """
        UPDATE bot_settings
        SET bot_photo = ?
        WHERE owner_id = ?
        """,
        (
            photo_id,
            owner_id
        )
    )

    await db.commit()
    await db.close()



# ==========================
# المستخدمين
# ==========================

async def add_user(
    user_id: int,
    username: str,
    first_name: str
):

    db = await connect_db()

    await db.execute(
        """
        INSERT OR IGNORE INTO users
        (
            user_id,
            username,
            first_name
        )
        VALUES (?,?,?)
        """,
        (
            user_id,
            username or "",
            first_name or ""
        )
    )


    await db.commit()
    await db.close()



async def get_users_count():

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT COUNT(*)
        FROM users
        """
    )

    result = await cursor.fetchone()

    await db.close()

    return result[0]



async def get_new_users_today():

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT COUNT(*)
        FROM users
        WHERE DATE(created_at)=DATE('now')
        """
    )

    result = await cursor.fetchone()

    await db.close()

    return result[0]



# ==========================
# الإحصائيات
# ==========================

async def add_statistic(
    user_id: int,
    response_time: int = 0
):

    db = await connect_db()

    await db.execute(
        """
        INSERT INTO statistics
        (
            user_id,
            response_time
        )
        VALUES (?,?)
        """,
        (
            user_id,
            response_time
        )
    )

    await db.commit()
    await db.close()



async def get_today_messages():

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT COUNT(*)
        FROM statistics
        WHERE DATE(created_at)=DATE('now')
        """
    )

    result = await cursor.fetchone()

    await db.close()

    return result[0]



async def get_average_response():

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT AVG(response_time)
        FROM statistics
        """
    )

    result = await cursor.fetchone()

    await db.close()

    if result[0]:

        return round(result[0])

    return 0



async def get_last_activity():

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT created_at
        FROM statistics
        ORDER BY id DESC
        LIMIT 1
        """
    )

    result = await cursor.fetchone()

    await db.close()


    if result:
        return result[0]

    return "🚫 لا يوجد"



# ==========================
# الجلسات
# ==========================

async def add_session(user_id: int):

    db = await connect_db()

    await db.execute(
        """
        INSERT INTO sessions
        (
            user_id
        )
        VALUES (?)
        """,
        (user_id,)
    )

    await db.commit()
    await db.close()



async def get_sessions_count():

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT COUNT(*)
        FROM sessions
        """
    )

    result = await cursor.fetchone()

    await db.close()

    return result[0]