import asyncio
from collections.abc import Iterable
from typing import Literal, TypedDict

from report_input import Service


type Status = Literal["ok", "unhealthy", "timeout"]


class ServiceResult(TypedDict):
    name: str
    status: Status


class Report(TypedDict):
    counts: dict[Status, int]
    services: list[ServiceResult]


async def probe(delay: float, healthy: bool) -> bool:
    await asyncio.sleep(delay)
    return healthy


async def check_services(
    services: Iterable[Service], *, timeout: float, limit: int
) -> list[tuple[str, Status]]:
    gate = asyncio.Semaphore(limit)

    async def check(name: str, delay: float, healthy: bool) -> tuple[str, Status]:
        async with gate:
            try:
                result = await asyncio.wait_for(probe(delay, healthy), timeout=timeout)
            except TimeoutError:
                return name, "timeout"
            return name, "ok" if result else "unhealthy"

    return await asyncio.gather(*(check(*service) for service in services))


def build_report(results: Iterable[tuple[str, Status]]) -> Report:
    counts: dict[Status, int] = {"ok": 0, "unhealthy": 0, "timeout": 0}
    rows: list[ServiceResult] = []
    for name, status in results:
        counts[status] += 1
        rows.append({"name": name, "status": status})
    return {"counts": counts, "services": rows}
