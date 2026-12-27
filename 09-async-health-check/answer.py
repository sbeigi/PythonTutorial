import asyncio
from collections.abc import Iterable


type Service = tuple[str, float, bool]


async def probe(delay: float, healthy: bool) -> bool:
    await asyncio.sleep(delay)
    return healthy


async def check_all(
    services: Iterable[Service], *, timeout: float, limit: int
) -> list[tuple[str, str]]:
    if limit < 1 or timeout <= 0:
        raise ValueError("Limit and timeout must be positive")
    gate = asyncio.Semaphore(limit)

    async def check(name: str, delay: float, healthy: bool) -> tuple[str, str]:
        async with gate:
            try:
                result = await asyncio.wait_for(probe(delay, healthy), timeout=timeout)
            except TimeoutError:
                return name, "timeout"
            return name, "ok" if result else "unhealthy"

    return await asyncio.gather(*(check(*service) for service in services))


async def main() -> None:
    services = [("api", 0.01, True), ("db", 0.30, True), ("cache", 0.02, False)]
    print(await check_all(services, timeout=0.10, limit=2))

    queued = [("one", 0.15, True), ("two", 0.15, True)]
    print(await check_all(queued, timeout=0.25, limit=1))


if __name__ == "__main__":
    asyncio.run(main())
