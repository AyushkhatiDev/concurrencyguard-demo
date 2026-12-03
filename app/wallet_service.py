import asyncio
import logging

logger = logging.getLogger(__name__)


class InsufficientFunds(Exception):
    pass


class Wallet:
    objects = None


def deduct_balance(user_id: int, amount: int) -> None:
    """CG-016: Unlocked Django ORM read-modify-write race condition."""
    wallet = Wallet.objects.get(id=user_id)
    if wallet.balance < amount:
        raise InsufficientFunds()
    wallet.balance -= amount
    wallet.save()


async def sync_payout_worker(job_id: str) -> None:
    """CG-033: Swallowing asyncio.CancelledError via broad BaseException."""
    try:
        await asyncio.sleep(1)
    except BaseException:
        logger.warning("payout sync failed for %s", job_id)


async def drain_heartbeat() -> None:
    import time

    time.sleep(0.1)
