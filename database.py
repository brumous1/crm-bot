import aiosqlite

DB_PATH = "crm.db"


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                username TEXT,
                owner_name TEXT NOT NULL,
                phone TEXT NOT NULL,
                pet_type TEXT NOT NULL,
                problem TEXT NOT NULL,
                status TEXT DEFAULT 'new',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def save_application(user_id, username, owner_name, phone, pet_type, problem):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            """INSERT INTO applications (user_id, username, owner_name, phone, pet_type, problem)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (user_id, username, owner_name, phone, pet_type, problem)
        )
        await db.commit()
        return cursor.lastrowid


async def get_all_applications():
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute(
            """SELECT id, owner_name, phone, pet_type, problem, status, created_at
               FROM applications ORDER BY created_at DESC"""
        ) as cursor:
            rows = await cursor.fetchall()
            return [
                {
                    "id": row[0],
                    "owner": row[1],
                    "phone": row[2],
                    "pet_type": row[3],
                    "problem": row[4],
                    "status": row[5],
                    "date": row[6]
                }
                for row in rows
            ]


async def update_status(app_id, status):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE applications SET status = ? WHERE id = ?", (status, app_id)
        )
        await db.commit()
