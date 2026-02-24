from app.exchanges.bybit import get_rub_per_usdt
from app.exchanges.bitkub import get_thb_per_usdt

USDT_TRANSFER_FEE = 1.0      # всегда 1 USDT
THB_WITHDRAW_FEE = 20.0      # всегда 20 THB

def calc_usdt_from_rub(rub_amount: float, rub_per_usdt: float) -> float:
    return rub_amount / rub_per_usdt


def calc_thb_from_usdt(usdt_amount: float, thb_per_usdt: float) -> float:
    return usdt_amount * thb_per_usdt

def calc_rub_to_thb(rub_amount: float) -> float:
    rub_per_usdt = get_rub_per_usdt()
    thb_per_usdt = get_thb_per_usdt()

    usdt = rub_amount / rub_per_usdt
    usdt -= USDT_TRANSFER_FEE
    if usdt <= 0:
        return 0.0

    thb = usdt * thb_per_usdt
    thb -= THB_WITHDRAW_FEE

    return max(thb, 0.0)
