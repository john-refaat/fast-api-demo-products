from auth import load_users
from dependencies import get_db, get_product_repository, get_products_service, get_user_repository


async def init_db():
    print("Initializing database...")
    async for db in get_db():
        try:
            repo = await get_product_repository(db)
            product_service = await get_products_service(repo)
            product_service.load_data()

            user_repo = await get_user_repository(db)
            load_users(user_repo)
        finally:
            db.close()