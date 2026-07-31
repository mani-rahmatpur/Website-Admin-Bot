import asyncio

from handlers.backups import (
    router as backup_router
)

from handlers.admin_manager import (
    router as admin_router
)

from handlers.backup_restore import (
    router as backup_restore_router
)


from handlers.home_manager import (
    router as home_router
)

from aiogram import Bot
from aiogram import Dispatcher

from config.bot_config import BOT_TOKEN

from handlers.start import (
    router as start_router
)

from handlers.auth import (
    router as auth_router
)

from handlers.prices import (
    router as prices_router
)

from handlers.price_manager import (
    router as price_router
)

from handlers.navigation import (
    router as navigation_router
)

from handlers.domain import (
    router as domain_router
)


async def main():

    bot = Bot(
        token=BOT_TOKEN
    )

    dp = Dispatcher()

    dp.include_router(
        start_router
    )

    dp.include_router(
        auth_router
    )

    dp.include_router(
        backup_router
    )

    dp.include_router(
        prices_router
    )

    dp.include_router(
        domain_router
    )

    dp.include_router(
        home_router
    )

    dp.include_router(
        admin_router
    )

    dp.include_router(
        price_router
    )

    dp.include_router(
        navigation_router
    )

    dp.include_router(
        backup_restore_router
    )

    print(
        "BOT STARTED"
    )

    await dp.start_polling(
        bot
    )




if __name__ == "__main__":
    asyncio.run(
        main()
    )