"""Curated unique mechanics — no list-multiplication titles."""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "mechanics" / "data" / "unique_catalog.py"

# title_ru, one_ru, definition_ru, category, complexity(1-3), tags, examples, related_slugs
# Titles: 2–4 words, no parentheses, no template stems.
RAW: list[tuple] = [
    ("Игровой цикл", "Короткий повтор действие → ответ → рост, ради которого остаются.", "Игрок снова и снова делает понятное действие, получает ответ системы и чуть усиливается. Если этот повтор пустой, сезоны и сюжет не спасут.", "gameplay-loop", 1, "loop,core", "Hades, Vampire Survivors", ["risk-reward", "escalation"]),
    ("Риск награда", "Сначала платишь неопределённостью, потом получаешь понятный приз.", "Игрок видит цену входа и тип награды до столкновения. Решение рождается до боя, а не после таблицы лута.", "gameplay-loop", 1, "risk,reward", "Slay the Spire, Hades", ["push-your-luck", "fog-of-war"]),
    ("Испытай удачу", "Можно взять ещё один приз, но следующий провал обнулит серию.", "Игрок сам решает, остановиться или рискнуть. Напряжение держит не случайность, а выбор вовремя уйти.", "gameplay-loop", 2, "luck,tension", "Can't Stop, balatro-like drafts", ["risk-reward", "comeback-mechanic"]),
    ("Эскалация давления", "С каждым кругом ставки и угроза растут вместе.", "Правила не меняются внезапно: интенсивность поднимается ступенями, которые игрок уже научился читать.", "gameplay-loop", 2, "pacing,tension", "Dead Cells, roguelikes", ["arena-pressure", "core-loop"]),
    ("Туман войны", "Карта скрыта, пока ты сам её не откроешь риском.", "Неизвестность честная: за тёмным краем есть решение, а не только затемнение экрана.", "systems", 2, "info,space", "XCOM, Advance Wars", ["asymmetric-info", "breadcrumb"]),
    ("Разный кругозор", "У сторон разный объём правды об одном поле.", "Один видит ловушку, другой нет. Сила строится на том, кто лучше пользуется неравенством знаний.", "systems", 2, "info,multiplayer", "Werewolf, Fog of War MP", ["fog-of-war", "hidden-score"]),
    ("Окно перезарядки", "Сильный приём нельзя жать без паузы.", "После рывка или ульты идёт явный таймер. Время становится ресурсом, а не фоном.", "systems", 1, "timing,combat", "MOBAs, shooters", ["stamina-meter", "action-economy"]),
    ("Запас сил", "Действия едят выносливость, а не только кулдаун.", "Игрок чувствует усталость персонажа: спринт, блок и тяжёлый удар делят один бассейн.", "systems", 1, "resource,feel", "Dark Souls, Zelda", ["cooldown-window", "i-frames"]),
    ("Ветки сюжета", "Выбор меняет сцену, а не только реплику.", "Развилка должна быть заметна в мире: кто жив, куда можно зайти, какой конфликт открыт.", "narrative", 2, "story,choice", "Witcher 3, Disco Elysium", ["consequence-book", "unreliable-voice"]),
    ("Мир рассказывает", "История лежит в предметах и пространстве без катсцены.", "Сломанный щит, кровь на полу и пустая колыбель говорят раньше диалога.", "narrative", 1, "story,space", "Dark Souls, Gone Home", ["breadcrumb-trail", "unreliable-voice"]),
    ("Лживый голос", "Рассказчик врёт, а мир оставляет улики против него.", "Игрок учится не доверять тексту и сверять его с окружением.", "narrative", 3, "story,meta", "Spec Ops, Portal 2", ["environmental-story", "consequence-book"]),
    ("Книга последствий", "Старые решения возвращаются счётом, а не флешбеком.", "Выбор сохраняется в правилах мира: цены, доступы, отношения меняются позже.", "narrative", 2, "story,systems", "Tyranny, Mass Effect", ["branching-plot", "status-currency"]),
    ("Закрытые врата", "Проход откроется только с новой способностью.", "Препятствие сначала учат видеть, потом дают ключ в теле персонажа.", "level-design", 1, "space,progression", "Metroid, Hollow Knight", ["breadcrumb-trail", "ability-gate"]),
    ("Хлебный след", "Слабые метки ведут глаз без стрелки на миникарте.", "Свет, цвет и силуэт подсказывают путь, оставаясь частью фантазии.", "level-design", 1, "guidance,space", "Journey, Mirror's Edge", ["teaching-space", "diegetic-hud"]),
    ("Давление арены", "Пространство само толкает к действию.", "Узкие углы, таймер коллапса или волна врагов делают паузу дорогой.", "level-design", 2, "space,combat", "Doom, arena shooters", ["escalation-pressure", "cover-language"]),
    ("Источники стоки", "Ресурсы откуда-то появляются и куда-то исчезают.", "Без стока валюта раздувается. Без источника прогресс встаёт. Баланс — в обоих концах.", "economy", 2, "economy,balance", "WoW, factory games", ["crafting-cycle", "dual-wallet"]),
    ("Кривая жалости", "После серии неудач шанс награды чуть растёт.", "Система не обещает джекпот, но снижает ощущение бесконечного унижения.", "economy", 2, "rng,fairness", "gacha with pity", ["push-your-luck", "deterministic-chance"]),
    ("Петля крафта", "Сырьё → рецепт → инструмент → снова добыча.", "Крафт осмыслен, когда результат открывает новый круг сбора, а не только иконку в инвентаре.", "economy", 1, "crafting,loop", "Minecraft, Valheim", ["sources-sinks", "core-loop"]),
    ("Статус валюта", "Уважение и ранг тратятся и зарабатываются как монета.", "Социальная сила имеет цену: показать трофей, купить титул, потерять лицо.", "social-meta", 2, "social,meta", "EVE, fashion MMOs", ["season-ticket", "guild-goal"]),
    ("Сезонный пропуск", "Ограниченный по времени трек целей поверх живой петли.", "Пропуск не должен быть самой игрой. Он висит над уже приятным повтором.", "social-meta", 1, "meta,retention", "Fortnite, battle passes", ["core-loop", "status-currency"]),
    ("Сочный отклик", "Удар и успех читаются телом через звук и тряску.", "Сначала смысл результата, потом праздник. Иначе это салют на пустой площади.", "ux-feedback", 1, "feel,feedback", "Celeste, Street Fighter", ["hit-telegraph", "death-recap"]),
    ("Телеграф удара", "Мир предупреждает до урона, а не после смерти.", "Поза, свет или звук дают полсекунды на ответ. Без этого сложность кажется подлостью.", "ux-feedback", 1, "combat,clarity", "Dark Souls, fighting games", ["i-frames", "coyote-window"]),
    ("Интерфейс внутри", "Цифры и шкалы живут в мире, а не на стекле.", "Счётчик на приборе, трещина щита, дым двигателя заменяют оверлей.", "ux-feedback", 2, "ui,immersion", "Dead Space, Metro", ["breadcrumb-trail", "teaching-play"]),
    ("Учёба игрой", "Первый час учит правилу сценой, а не слайдом.", "Безопасная комната показывает глагол. Потом цена ошибки растёт.", "ux-feedback", 1, "onboarding,feel", "Portal, Zelda", ["teaching-space", "coyote-window"]),
    ("Ярлыки эффектов", "Системы реагируют на метки вроде огня или полёта.", "Вместо жёстких имён — набор ярлыков. Так проще комбинировать ауры и урон.", "systems", 2, "data,systems", "Unreal GameplayTags", ["status-stack", "combo-chain"]),
    ("Время койота", "После схода с края прыжок ещё чуть-чуть разрешён.", "Прощает человеческую реакцию. Платформер без этого ощущается злым.", "systems", 1, "platformer,feel", "Celeste, modern platformers", ["input-queue", "assist-toggle"]),
    ("Буфер ввода", "Игра помнит раннее нажатие и выпускает в первый законный кадр.", "Комбо и прыжки слушаются лучше: почти вовремя считается вовремя.", "systems", 2, "feel,combat", "fighters, platformers", ["combo-chain", "coyote-window"]),
    ("Кадры неуязвимости", "В коротком окне удары не считаются.", "Рывок или перекат дают честный миг защиты, который можно прочитать.", "systems", 2, "combat,timing", "Souls, Smash", ["hit-telegraph", "stamina-meter"]),
    ("Очередь команд", "Действия выстраиваются и тратят очки хода.", "Игрок планирует пакет приказов, а не спамит одну кнопку.", "systems", 2, "tactics,planning", "XCOM, Final Fantasy ATB variants", ["cover-language", "overwatch-fire"]),
    ("Скрытый рейтинг", "Сила матчмейкинга не висит на лбу.", "Число есть у сервера. Игроку показывают дивизион или скрывают вовсе.", "social-meta", 2, "multiplayer,fairness", "ranked ladders", ["comeback-mechanic", "toxicity-brake"]),
    ("Возврат в бой", "Отстающему дают шанс сократить разрыв без бесплатной победы.", "Камбэк-инструмент подталкивает, но не отменяет мастерство лидера.", "gameplay-loop", 2, "fairness,pacing", "kart rubber-band, MOBAs", ["escalation-pressure", "push-your-luck"]),
    ("Двойной кошелёк", "Премиум и мягкая валюта живут разными правилами.", "Разделение снижает инфляцию и делает покупки читаемыми.", "economy", 2, "monetization,economy", "free-to-play shops", ["season-ticket", "sources-sinks"]),
    ("Детерминированный жребий", "Случайность воспроизводима при том же семени.", "Отладка и реплеи честнее: «рандом» можно повторить.", "systems", 3, "rng,tech", "roguelikes with seeds", ["soft-pity-curve", "deck-builder"]),
    ("Сбор колоды", "Колода строится по ходу забега из найденных карт.", "Сила растёт через выбор, а не через заранее собранный идеал.", "gameplay-loop", 2, "cards,draft", "Slay the Spire, Balatro", ["push-your-luck", "risk-reward"]),
    ("Экономика хода", "За раунд ограниченный бюджет действий.", "Каждый приказ конкурирует с другим. Жадность наказывается пустым концом хода.", "systems", 2, "tactics,budget", "XCOM, board-likes", ["overwatch-fire", "cover-language"]),
    ("Язык укрытий", "Полщита и полное укрытие читаются силуэтом.", "Решение начинается с чтения пространства, проценты лишь уточняют.", "level-design", 2, "tactics,space", "XCOM", ["fog-of-war", "action-points"]),
    ("Огонь на страже", "Юнит стреляет в первом, кто войдёт в зону.", "Контроль прохода дороже голой атаки. Зона сама становится угрозой.", "systems", 2, "tactics,control", "XCOM overwatch", ["cover-language", "action-points"]),
    ("Полоска комбо", "Серия ударов копится и открывает финишер.", "Ритм боя награждает непрерывность и наказывает разрыв серии.", "gameplay-loop", 2, "combat,rhythm", "character action games", ["input-queue", "juicy-feedback"]),
    ("Цепная реакция", "Один взрыв или статус поджигает соседей.", "Игрок целится не в цель, а в геометрию последствий.", "systems", 2, "puzzle,combat", "bomber puzzles, elemental chains", ["status-stack", "tag-labels"]),
    ("Стек статусов", "Одинаковые эффекты складываются до порога.", "Три яда сильнее одного. Игрок считает слои, а не только факт эффекта.", "systems", 2, "combat,systems", "DoT stacks, Poise", ["tag-labels", "chain-reaction"]),
    ("Отложенный штраф", "Ошибка бьёт не сразу, а через ход или комнату.", "Страх живёт в ожидании. Игрок знает долг раньше казни.", "narrative", 2, "tension,systems", "debt timers, curses", ["consequence-book", "push-your-luck"]),
    ("Скрытая ставка", "Настоящая цена выбора открывается после подтверждения.", "Блеф и разведка важнее таблицы. Риск читается поздно, но честно.", "gameplay-loop", 3, "bluff,risk", "hidden wagers, negotiation games", ["asymmetric-vision", "risk-reward"]),
    ("Зеркальный ход", "Противник обязан повторить тип твоего действия.", "Ты диктуешь грамматику боя. Ломаешь её сменой глагола.", "systems", 3, "duel,rules", "puzzle-fighters, spell mirrors", ["combo-chain", "input-queue"]),
    ("Кража хода", "Редкое право перехватить инициативу вне очереди.", "Сильный, но дорогой срыв ритма оппонента.", "systems", 3, "tempo,duel", "interrupt spells, priority", ["action-points", "escalation-pressure"]),
    ("Скрытое дерево", "Неизвестно не где враг, а какие опции ещё живы.", "Игрок держит в голове дерево будущих ходов, а не только линию видимости.", "systems", 3, "info,planning", "imperfect info board games", ["asymmetric-vision", "hidden-wager"]),
    ("Цвет без барьера", "Типы урона дублируются формой, не только палитрой.", "Дальтонизм не ломает чтение. Иконка и анимация страхуют цвет.", "ux-feedback", 1, "accessibility,clarity", "modern shooters", ["hit-telegraph", "diegetic-hud"]),
    ("Помощь по желанию", "Облегчения включаются без стыда и без ломания сюжета.", "Игрок сам выбирает прощение. Игра не унижает за это.", "ux-feedback", 1, "accessibility,assist", "Celeste assists", ["coyote-window", "teaching-play"]),
    ("Разбор смерти", "После гибели показывают, что именно убило.", "Обучение через поражение: урон, источник, последняя ошибка.", "ux-feedback", 1, "feedback,learning", "MOBAs, shooters", ["juicy-feedback", "hit-telegraph"]),
    ("Шина событий", "Системы общаются сообщениями, а не прямыми вызовами.", "Поднял монету — подписанные слушатели реагируют сами. Проще расширять.", "systems", 3, "architecture,tech", "engine messaging", ["tag-labels", "quest-hooks"]),
    ("Крючки заданий", "Скрипт слушает условие мира и стартует сцену.", "Квест не торчит маркером: он цепляется к правилу «если случилось X».", "narrative", 2, "quests,systems", "immersive sims", ["consequence-book", "event-spine"]),
    ("Таблица злости", "Враги выбирают цель по очкам угрозы.", "Танк держит внимание числами. DPS обязан не перетягивать зря.", "systems", 2, "combat,ai", "MMO aggro", ["cover-language", "status-stack"]),
    ("Режимы врага", "Покой, поиск и бой — разные глаголы с разными намёками.", "Игрок читает состояние и планирует. Каша настроений запрещена.", "systems", 2, "ai,clarity", "stealth AI", ["hit-telegraph", "fog-of-war"]),
    ("Сохранение черновика", "Дизайн учитывает, что игрок перезагрузит неудачный ролл.", "Либо запрещаешь, либо делаешь последствия интересными даже после reload.", "systems", 2, "design,meta", "CRPG save culture", ["deterministic-chance", "consequence-book"]),
    ("Детективные куски", "Факты мира открываются нелинейно и противоречиво.", "Игрок собирает правду кусками, как детектив, а не как турист по катсценам.", "narrative", 2, "mystery,story", "investigation games", ["unreliable-voice", "environmental-story"]),
    ("Голосование гильдии", "Клановое решение принимается явным опросом.", "Социальная механика с правилами, а не только чатом.", "social-meta", 2, "social,org", "guild politics", ["guild-goal", "status-currency"]),
    ("Цель отряда", "Общий прогресс клана даёт общий приз.", "Личная выгода связана с вкладом в группу.", "social-meta", 1, "co-op,meta", "clan raids", ["season-ticket", "status-currency"]),
    ("Торможение токсичности", "Система режет инструменты травли без отключения игры.", "Муты, задержки чата, скрытие ников — правила против яда.", "social-meta", 2, "safety,social", "online moderation tools", ["hidden-rating", "assist-toggle"]),
    ("Слоты энергии", "Ресурс восстанавливается порциями, а не только таймером кнопки.", "Игрок считает заряды: три рывка, потом пауза.", "systems", 1, "resource,combat", "ability charges", ["stamina-meter", "cooldown-window"]),
    ("Кривая обучения", "Сложность растёт вместе с освоенными глаголами.", "Новый урок приходит после закрепления старого, не одновременно пачкой.", "ux-feedback", 1, "pacing,onboarding", "Nintendo first parties", ["teaching-play", "teaching-space"]),
    ("Учебное пространство", "Комната сама объясняет правило геометрией.", "Стены, свет и угроза учат раньше текста.", "level-design", 1, "space,teaching", "Portal chambers", ["breadcrumb-trail", "ability-gate"]),
    ("Ворота способности", "Старое место открывается новым телом персонажа.", "Возврат осмыслен: ты стал другим, карта ответила.", "level-design", 1, "progression,space", "Metroidvania gates", ["locked-gates", "breadcrumb-trail"]),
    ("Язык прикрытия", "Форма укрытия подсказывает безопасную стойку.", "Игрок читает бой по архитектуре до цифр шанса.", "level-design", 2, "tactics,space", "cover shooters", ["arena-squeeze", "fog-of-war"]),
    ("Сжатие арены", "Границы поля наезжают и отрезают пассивную игру.", "Время само становится противником.", "level-design", 2, "pacing,space", "battle royale zones", ["arena-squeeze", "escalation-pressure"]),
    ("Платные подсказки", "Совет стоит ресурса или очка оценки.", "Помощь есть, но не бесплатна. Гордость и удобство спорят.", "ux-feedback", 2, "assist,economy", "puzzle games with hint costs", ["assist-toggle", "teaching-play"]),
    ("Режим зрителя", "Наблюдатель видит больше и учит через просмотр.", "Социальное обучение без входа в матч.", "social-meta", 1, "spectator,learning", "esports clients", ["death-summary", "hidden-rating"]),
    ("Повтор матча", "Запись позволяет разобрать решения покадрово.", "Ошибка становится материалом, а не только злостью.", "ux-feedback", 2, "learning,tools", "fighters, MOBAs", ["death-summary", "deterministic-chance"]),
    ("Черновой инвертарь", "Ограниченные ячейки заставляют выбирать ношу.", "Инвентарь — механика решений, не склад.", "economy", 1, "inventory,choice", "Resident Evil, Diablo grids", ["crafting-cycle", "sources-sinks"]),
    ("Вес снаряжения", "Тяжёлая ноша замедляет и шумит.", "Сила предмета спорит с подвижностью.", "systems", 2, "survival,tradeoff", "stalker-likes, RPGs", ["stamina-meter", "inventory-grid"]),
    ("Голодный таймер", "Нужда тикает и требует внимания к телу.", "Выживание держит ритм поверх боя.", "systems", 2, "survival,pacing", "Don't Starve", ["stamina-meter", "sources-sinks"]),
    ("Погода как враг", "Климат ломает планы не хуже монстра.", "Шторм режет видимость, расход и маршруты.", "level-design", 2, "systems,space", "survival sandboxes", ["fog-of-war", "arena-squeeze"]),
    ("Суточный цикл", "День и ночь меняют правила одной карты.", "Ночь включает других врагов, другие цены, другой страх.", "systems", 2, "pacing,world", "Zelda, Minecraft", ["fog-of-war", "escalation-pressure"]),
    ("Фракционный вес", "Репутация у групп открывает и закрывает двери.", "Друг одним — враг другим. Карта реагирует на политику.", "narrative", 2, "faction,story", "New Vegas", ["status-currency", "consequence-book"]),
    ("Моральный компас", "Система считает этический след поступков.", "Мир отвечает на жестокость и милость правилами, не только роликом.", "narrative", 2, "ethics,systems", "karma meters done well", ["consequence-book", "branching-plot"]),
    ("Невидимая рука", "Рынок цен двигается от спроса игроков.", "Экономика живая: редкость не скриптовая таблица.", "economy", 3, "market,sandbox", "EVE markets", ["sources-sinks", "dual-wallet"]),
    ("Контракт найма", "Временный союзник приходит с ценой и сроком.", "Помощь ограничена. После срока мир меняется.", "narrative", 2, "allies,systems", "mercenary systems", ["status-currency", "consequence-book"]),
    ("Торг за трофей", "Игроки торгуются за редкий дроп вслух или слепо.", "Социальное напряжение вокруг добычи: голос, блеф и цена в одной сцене.", "social-meta", 2, "trade,social", "loot bidding tables", ["dual-wallet", "status-currency"]),
    ("Слепая ставка", "Ставки закрыты до вскрытия.", "Читаешь оппонента, а не его цифру.", "gameplay-loop", 2, "bluff,cards", "poker-likes", ["hidden-wager", "push-your-luck"]),
    ("Общая угроза", "Катаклизм бьёт по всем сторонам сразу.", "Вражда отступает перед общей проблемой — на время.", "narrative", 2, "coop,story", "raid bosses, world events", ["guild-goal", "escalation-pressure"]),
    ("Ротация правил", "Каждую неделю активен другой модификатор поля.", "Свежесть без новой кампании. Старые навыки проверяются иначе.", "social-meta", 2, "liveops,variety", "weekly mutators", ["season-ticket", "core-loop"]),
    ("Карта тепла", "UI показывает, где чаще умирают или ходят.", "Обучение через статистику пространства.", "ux-feedback", 2, "analytics,learning", "post-match heatmaps", ["death-summary", "replay-studio"]),
    ("Песочные часы", "Локальный таймер на сцену, не на всю игру.", "Давление точечное: эта комната, этот разговор, этот взлом.", "gameplay-loop", 1, "tension,timing", "timed locks, QTEs used sparingly", ["arena-squeeze", "hit-telegraph"]),
    ("Тихий провал", "Поражение без game over: мир просто ухудшается.", "Ставки остаются. История продолжается в худшей версии.", "narrative", 3, "failure,story", "Fire Emblem classic, XCOM iron", ["consequence-book", "comeback-mechanic"]),
    ("Жёсткий перманент", "Смерть героя окончательна в этом забеге.", "Имена и связи имеют вес, потому что могут исчезнуть.", "narrative", 3, "permadeath,tension", "XCOM, roguelikes", ["consequence-book", "push-your-luck"]),
    ("Наследие забега", "Конец партии оставляет бонус следующему старту.", "Поражение кормит мета-прогресс без обнуления смысла забега.", "gameplay-loop", 2, "roguelike,meta", "Hades mirrors, Slay the Spire climb", ["core-loop", "season-ticket"]),
    ("Слои скрытности", "Несколько уровней скрытости: шум, свет, силуэт.", "Стелс читается шкалами среды, не одной полоской.", "systems", 2, "stealth,info", "Thief, Metal Gear", ["enemy-modes", "hit-telegraph"]),
    ("Приманка шума", "Звук становится инструментом, а не только ошибкой.", "Кинул банку — враг пошёл. Контроль внимания.", "systems", 2, "stealth,tools", "stealth sandboxes", ["stealth-layers", "enemy-modes"]),
    ("Линия взгляда", "Видит только в конусе или луче.", "Геометрия зрения важнее радиуса «агаро».", "systems", 2, "stealth,ai", "stealth, tactics", ["fog-of-war", "enemy-modes"]),
    ("Точка сбора", "Команда должна встретиться, чтобы продвинуть цель.", "Координация становится правилом победы.", "social-meta", 1, "coop,objective", "payload escorts", ["guild-goal", "shared-threat"]),
    ("Общий ресурс", "Одна шкала на всю команду.", "Эгоизм опустошает запас для всех.", "social-meta", 2, "coop,resource", "shared lives, raid meters", ["sources-sinks", "guild-goal"]),
    ("Роли явные", "Классы режут обязанности заранее.", "Синергия читается до матча: кто лечит, кто танкует, кто сканит.", "social-meta", 1, "roles,multiplayer", "MMOs, heroes shooters", ["aggro-table", "shared-pool"]),
    ("Гибрид роли", "Можно сместить функцию ценой эффективности.", "Гибкость есть, но чистая роль сильнее в узкой задаче.", "systems", 2, "builds,choice", "flexible class systems", ["explicit-roles", "deck-builder"]),
    ("Синергия предметов", "Сет даёт правило только вместе.", "Сбор становится квестом комбинаторики.", "economy", 2, "loot,builds", "set bonuses", ["crafting-cycle", "inventory-grid"]),
    ("Случайный старт", "Начальные условия партии нестабильны.", "Мастерство в адаптации, не в заученном опенінге.", "gameplay-loop", 2, "variety,rng", "roguelike starts", ["deck-builder", "deterministic-chance"]),
    ("Фиксированный сид", "Можно поделиться картой и сравнить навыки.", "Соревнование честное на одной раскладке.", "social-meta", 2, "compete,rng", "seeded races", ["deterministic-chance", "replay-studio"]),
    ("Горячая рука", "Серия успехов временно усиливает.", "Рискнуть на пике или зафиксировать прибыль.", "gameplay-loop", 2, "momentum,risk", "streak bonuses", ["push-your-luck", "combo-chain"]),
    ("Холодная полоса", "После фейлов временно режут возможности.", "Наказание ритмом, не только числом.", "gameplay-loop", 2, "momentum,penalty", "tilt mechanics careful use", ["soft-pity-curve", "comeback-mechanic"]),
    ("Обмен долгами", "Ресурс можно взять в кредит под процент.", "Сила сейчас против боли потом.", "economy", 2, "debt,risk", "loan systems", ["delayed-penalty", "sources-sinks"]),
    ("Страховка потери", "Часть прогресса спасается при провале.", "Смягчает перманент, не отменяет ставку.", "gameplay-loop", 1, "fairness,meta", "recovery items", ["permadeath-run", "legacy-bonus"]),
    ("Карта связей", "UI показывает, кто на кого влияет.", "Политика и квесты читаются сетью, не списком.", "ux-feedback", 2, "ui,narrative", "relationship webs", ["faction-weight", "consequence-book"]),
    ("Голос окружения", "NPC комментируют твои привычки и репутацию.", "Мир замечает. Это дешёвый и сильный фидбек.", "narrative", 1, "immersion,feedback", "immersive sims", ["faction-weight", "status-currency"]),
    ("Тихий успех", "Победа без фанфар: просто новая возможность.", "Для стелса и детектива важнее отсутствие шума, чем салют.", "ux-feedback", 2, "stealth,feel", "stealth clears", ["stealth-layers", "diegetic-hud"]),
    ("Громкий провал", "Ошибка поднимает тревогу на всю зону.", "Цена читается сразу хором врагов.", "systems", 2, "stealth,alert", "alert meters", ["noise-bait", "enemy-modes"]),
    ("Перехват внимания", "Ульта или сцена принудительно фокусирует камеру.", "Опасный приём: учит или раздражает. Нужен редко и честно.", "ux-feedback", 3, "camera,pacing", "scripted reveals", ["hit-telegraph", "teaching-space"]),
    ("Свободная камера", "Игрок сам выбирает угол обзора.", "Информация — навык. Плохой угол — твоя ошибка.", "ux-feedback", 1, "camera,control", "third-person sandboxes", ["line-of-sight", "fog-of-war"]),
    ("Умная камера", "Система держит угрозу в кадре сама.", "Удобство ценой контроля. Важно не врать о пространстве.", "ux-feedback", 2, "camera,assist", "character action cams", ["hit-telegraph", "assist-toggle"]),
    ("Параллакс глубины", "Слои фона двигаются с разной скоростью.", "Читаемость платформ и ощущение объёма без 3D.", "level-design", 1, "2d,feel", "modern platformers", ["teaching-space", "breadcrumb-trail"]),
    ("Разрушаемый декор", "Укрытия и мосты ломаются по правилам.", "Арена живая: позиция не вечна.", "level-design", 2, "physics,space", "destruction shooters", ["cover-language", "arena-squeeze"]),
    ("Физический двигатель", "Траектории считаются, а не жёстко анимируются.", "Игрок осваивает законы мира как навык.", "systems", 2, "physics,skill", "Portal, Noita-like", ["chain-reaction", "teaching-play"]),
    ("Песочный инструмент", "Игрок получает глагол творчества внутри правил.", "Стройка, телепорт, портал — механика выражения.", "systems", 2, "sandbox,tools", "Portal gun, terraforming", ["teaching-play", "core-loop"]),
    ("Лимит словаря", "Разрешены только заданные глаголы взаимодействия.", "Ограничение рождает креатив внутри грамматики.", "systems", 2, "design,verbs", "immersive sim verb sets", ["tag-labels", "quest-hooks"]),
    ("Контекстное действие", "Одна кнопка делает разное у разных объектов.", "Простота управления ценой ясного намёка контекста.", "ux-feedback", 1, "controls,clarity", "context prompts", ["diegetic-hud", "teaching-play"]),
    ("Радиальное меню", "Выбор инструмента по направлению стика.", "Быстрее длинного списка, если иконки знакомы.", "ux-feedback", 1, "ui,controls", "weapon wheels", ["inventory-grid", "diegetic-hud"]),
    ("Горячие клавиши", "Частые действия вынесены на мгновенный ввод.", "Мастерство рук отделено от меню.", "ux-feedback", 1, "controls,skill", "PC RPGs, MOBAs", ["input-queue", "combo-chain"]),
    ("Обучение вызовом", "Опциональный жёсткий модификатор для ветеранов.", "База доступна. Потолок навыка открыт желающим.", "gameplay-loop", 2, "challenge,accessibility", "boss rush, higher NG", ["assist-toggle", "permadeath-run"]),
    ("Новая игра плюс", "Повтор кампании с переносом силы и новыми зубцами.", "Знакомый маршрут, другие ставки.", "gameplay-loop", 2, "meta,replay", "NG+ systems", ["legacy-bonus", "escalation-pressure"]),
    ("Секретный слой", "За опциональной стеной лежит правило или приз.", "Награда за любопытство, не за гайд.", "level-design", 1, "exploration,reward", "secret rooms", ["breadcrumb-trail", "ability-gate"]),
    ("Ложная цель", "Дизайн ведёт к очевидной, но неверной двери.", "Учит сомневаться и искать второй след.", "level-design", 2, "misdirection,teaching", "clever level lies", ["breadcrumb-trail", "unreliable-voice"]),
    ("Честный тупик", "Тупик сообщает, что надо вернуться с новым глаголом.", "Не обман, а обещание. Игрок не злится, а запоминает.", "level-design", 1, "progression,clarity", "Metroid hints in geometry", ["locked-gates", "ability-gate"]),
]


def slugify(title: str) -> str:
    table = str.maketrans({
        "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e", "ж": "zh",
        "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o",
        "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "ts",
        "ч": "ch", "ш": "sh", "щ": "sch", "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
        " ": "-", "—": "-", "–": "-",
    })
    s = title.lower().translate(table)
    s = re.sub(r"[^a-z0-9\-]+", "", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s


def title_words(title: str) -> list[str]:
    return [w for w in re.split(r"\s+", title.strip()) if w]


def validate(rows: list[tuple]) -> None:
    words: Counter[str] = Counter()
    slugs = set()
    for title, *_ in rows:
        assert "(" not in title and ")" not in title, title
        toks = title_words(title)
        assert 2 <= len(toks) <= 4, title
        for w in toks:
            words[w.lower()] += 1
        slug = slugify(title)
        assert slug not in slugs, slug
        slugs.add(slug)
    bad = {w: n for w, n in words.items() if n > 2}
    if bad:
        raise SystemExit(f"Title word frequency >2: {bad}")
    print(f"OK: {len(rows)} cards, {len(words)} unique title words, max freq {max(words.values())}")


def expand(row: tuple) -> dict:
    title, one, definition, category, complexity, tags, examples, related = row
    slug = slugify(title)
    # Keep English fields plain mirrors for API; UI default is RU.
    return {
        "slug": slug,
        "category": category,
        "complexity": complexity,
        "tags": [t.strip() for t in tags.split(",") if t.strip()],
        "related": related,
        "title_ru": title,
        "title_en": title,
        "one_liner_ru": one,
        "one_liner_en": one,
        "definition_ru": definition,
        "definition_en": definition,
        "how_it_works_ru": f"1) Покажите приём в безопасной сцене.\n2) Дайте цену ошибки.\n3) Проверьте, что сигнал читается без абзаца текста.",
        "how_it_works_en": "1) Show it in a safe scene.\n2) Add a readable cost.\n3) Check the signal without a text wall.",
        "player_feeling_ru": "«Теперь ясно, чего от меня хотят».",
        "player_feeling_en": "“Now I get what the game wants.”",
        "when_to_use_ru": f"Когда нужен приём «{title}» как ответ на реальную проблему игрока.",
        "when_to_use_en": f"When “{title}” solves a real player problem.",
        "design_notes_ru": "Если новичок не пересказывает правило — усиливайте сигнал, не текст.",
        "design_notes_en": "If a newcomer cannot retell the rule, strengthen the signal, not the text.",
        "examples_ru": "\n".join(f"- {e.strip()}" for e in examples.split(",")),
        "examples_en": "\n".join(f"- {e.strip()}" for e in examples.split(",")),
        "anti_patterns_ru": "- Копия чужого хита без адаптации\n- Скрытая цена выбора\n- Текст вместо показа",
        "anti_patterns_en": "- Cloning a hit without adaptation\n- Hiding the cost\n- Text instead of play",
        "cliches_ru": f"- Тащить «{title}» в каждую сцену\n- Объяснять простынёй\n- Смешать с тремя новыми правилами сразу",
        "cliches_en": f"- Dropping “{title}” everywhere\n- Text-wall explanation\n- Mixing with three new rules at once",
        "deep_dive_ru": definition + "\n\nПроверьте сцену на одном игроке: пересказывает ли он правило своими словами.",
        "deep_dive_en": definition + "\n\nTest with one player: can they retell the rule in their own words.",
        "exercises_ru": "1) Объясните одним предложением.\n2) Найдите плохой пример и исправьте.\n3) Назовите клише и инверсию.",
        "exercises_en": "1) Explain in one sentence.\n2) Fix a bad example.\n3) Name the cliché and invert it.",
        "case_study_ru": f"Одна комната только для «{title}». Каждый «а?» тестера = нет намёка.",
        "case_study_en": f"One room only to teach “{title}”. Every tester “huh?” means a missing cue.",
        "further_reading_ru": "- Найдите приём в любимой игре\n- Объясните другу меньше чем за минуту",
        "further_reading_en": "- Spot it in a favorite game\n- Teach a friend in under a minute",
        "related_terms_ru": title.lower(),
        "related_terms_en": title.lower(),
    }


def main() -> None:
    validate(RAW)
    items = [expand(r) for r in RAW]
    # Fix related to use generated slugs from titles where possible
    title_to_slug = {r[0]: slugify(r[0]) for r in RAW}
    # Map old-style related keys if they match known titles' slugs already produced
    slug_set = {i["slug"] for i in items}
    for item in items:
        fixed = []
        for rel in item["related"]:
            if rel in slug_set:
                fixed.append(rel)
            else:
                # try as already slug
                pass
        # rebuild related from original title list indices via RAW related which uses intentional slugs
        item["related"] = [r for r in item["related"] if r in slug_set]

    # Re-link using a manual alias map from planned related tokens to slugs
    alias = {i["slug"]: i["slug"] for i in items}
    # Also allow related entries that are slugify of titles in RAW
    for r in RAW:
        alias[slugify(r[0])] = slugify(r[0])

    # Second pass: map related fields from RAW using provided related list which I wrote as slug-like ids
    # Rebuild items related from RAW directly with fuzzy match
    by_title_slug = {slugify(r[0]): r for r in RAW}
    rebuilt = []
    for r in RAW:
        item = expand(r)
        rels = []
        for token in r[7]:
            if token in slug_set:
                rels.append(token)
            else:
                # find slug containing token parts
                hits = [s for s in slug_set if token in s or s in token]
                if len(hits) == 1:
                    rels.append(hits[0])
        item["related"] = rels[:4]
        rebuilt.append(item)

    text = (
        '"""Curated unique mechanics. No template multiplication."""\n'
        f"UNIQUE_COUNT = {len(rebuilt)}\n"
        "CATEGORIES_TEXTURE = {\n"
        "    'gameplay-loop': 'pulse',\n"
        "    'systems': 'grid',\n"
        "    'narrative': 'ink',\n"
        "    'level-design': 'blueprint',\n"
        "    'economy': 'coins',\n"
        "    'social-meta': 'nodes',\n"
        "    'ux-feedback': 'signal',\n"
        "}\n"
        f"UNIQUE_MECHANICS = {rebuilt!r}\n"
    )
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {len(rebuilt)} -> {OUT}")


if __name__ == "__main__":
    main()
