import aiosqlite
import asyncio
from datetime import datetime, timedelta

DB_PATH = "users.db"

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            trial_end DATE,
            is_premium INTEGER DEFAULT 0,
            premium_until DATE,
            coins INTEGER DEFAULT 1000,
            high_score INTEGER DEFAULT 0
        )''')
        await db.commit()

async def get_user(user_id):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)) as cursor:
            row = await cursor.fetchone()
            if row:
                return dict(zip([c[0] for c in cursor.description], row))
            # جديد
            trial_end = datetime.now() + timedelta(days=15)
            await db.execute("INSERT INTO users (user_id, trial_end) VALUES (?, ?)",
                           (user_id, trial_end))
            await db.commit()
            return {"user_id": user_id, "trial_end": trial_end, "coins": 1000, "is_premium": 0}

async def is_premium(user_id):
    user = await get_user(user_id)
    trial_active = user["trial_end"] and datetime.fromisoformat(user["trial_end"]) > datetime.now()
    premium_active = user["premium_until"] and datetime.fromisoformat(user["premium_until"]) > datetime.now()
    return trial_active or premium_active