import aiosqlite

from database.db import connect_db



# ==========================
# إنشاء جداول المالية
# ==========================

async def init_wallet_db():

    db = await connect_db()


    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS wallets
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE,
            points INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS transactions
        (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            stars INTEGER DEFAULT 0,
            points INTEGER DEFAULT 0,
            status TEXT DEFAULT 'success',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


    await db.execute(
        """
        CREATE TABLE IF NOT EXISTS finance_settings
        (
            id INTEGER PRIMARY KEY,
            charge_enabled INTEGER DEFAULT 0,
            star_price INTEGER DEFAULT 1
        )
        """
    )


    await db.execute(
        """
        INSERT OR IGNORE INTO finance_settings
        (
            id,
            charge_enabled,
            star_price
        )
        VALUES
        (
            1,
            0,
            1
        )
        """
    )


    await db.commit()
    await db.close()




# ==========================
# إنشاء محفظة مستخدم
# ==========================

async def create_wallet(user_id:int):

    db = await connect_db()

    await db.execute(
        """
        INSERT OR IGNORE INTO wallets
        (
            user_id
        )
        VALUES (?)
        """,
        (user_id,)
    )

    await db.commit()
    await db.close()




# ==========================
# جلب الرصيد
# ==========================

async def get_balance(user_id:int):

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT points
        FROM wallets
        WHERE user_id=?
        """,
        (user_id,)
    )


    result = await cursor.fetchone()

    await db.close()


    if result:
        return result[0]

    return 0




# ==========================
# إضافة نقاط
# ==========================

async def add_points(
    user_id:int,
    points:int,
    stars:int
):

    db = await connect_db()


    await db.execute(
        """
        INSERT OR IGNORE INTO wallets
        (
            user_id,
            points
        )
        VALUES (?,0)
        """,
        (user_id,)
    )


    await db.execute(
        """
        UPDATE wallets
        SET points = points + ?
        WHERE user_id=?
        """,
        (
            points,
            user_id
        )
    )


    await db.execute(
        """
        INSERT INTO transactions
        (
            user_id,
            stars,
            points
        )
        VALUES (?,?,?)
        """,
        (
            user_id,
            stars,
            points
        )
    )


    await db.commit()
    await db.close()




# ==========================
# إعدادات الشحن
# ==========================

async def get_finance_settings():

    db = await connect_db()

    cursor = await db.execute(
        """
        SELECT
        charge_enabled,
        star_price
        FROM finance_settings
        WHERE id=1
        """
    )

    result = await cursor.fetchone()

    await db.close()

    return result




async def set_charge_status(status:int):

    db = await connect_db()

    await db.execute(
        """
        UPDATE finance_settings
        SET charge_enabled=?
        WHERE id=1
        """,
        (status,)
    )

    await db.commit()
    await db.close()




async def set_star_price(price:int):

    db = await connect_db()

    await db.execute(
        """
        UPDATE finance_settings
        SET star_price=?
        WHERE id=1
        """,
        (price,)
    )


    await db.commit()
    await db.close()