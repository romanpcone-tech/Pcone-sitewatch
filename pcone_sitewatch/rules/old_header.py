"""Structural detector: Arena header is header#hdr or header[data-arena].

A blue-strip element, or a header that is not that Arena header, is the old header.
The marker string is the structural class, not a sentence in the copy.
"""

from pcone_sitewatch.canon import severity
from pcone_sitewatch.finding import Finding


def check(page, canon: dict) -> list[Finding]:
    # /av/ — отдельный мини-сайт «PCone AV» со своим брендом и своей шапкой.
    # Решение Романа 20.11.2026: дизайн AV не трогаем, значит и «старая шапка»
    # на этих страницах не дефект. Иначе 8 591 находка закрывает настоящие.
    if page.rel.startswith("av/"):
        return []
    # /black-friday*.html — лендинг акции с собственной шапкой header.bf и своим
    # верхним блоком навигации. Это отдельный одобренный дизайн, а не забытая старая
    # полоса: правило ловило его каждую ночь пятью critical, и автопочинка могла
    # заменить шапку акции общей. Лендинг живёт до 10.12.2026 — после снятия акции
    # исключение снять вместе с файлами лендинга.
    if page.rel.rsplit("/", 1)[-1] == "black-friday.html":
        return []
    hits = page.parsed().get("blue_strip") or []
    if not hits:
        return []
    return [
        Finding(
            rule_id="OLD_HEADER",
            severity=severity(canon, "old header"),
            url=page.url,
            file=page.rel,
            target="header",
            evidence=hits[0],
        )
    ]
