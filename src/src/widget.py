from typing import Optional

from src.masks import get_mask_account, get_mask_card_number


def mask_account_card(account_card: str) -> Optional[str]:
    """Функция принимает имя и номер карты/счета в виде строки и возвращает замаскированный номер"""
    splitted_info = account_card.split()  # разделяем имя и номер
    number = ""
    for item in splitted_info:
        if item.isdigit():
            number = item  # отделенный номер карты/счета
            splitted_info.remove(item)
    info = " ".join(splitted_info)  # имя карты/счета

    if len(number) == 16:
        masked_number = get_mask_card_number(number)
        return f"{info} {masked_number}"
    elif len(number) == 20:
        masked_number = get_mask_account(number)
        return f"{info} {masked_number}"
    return None
