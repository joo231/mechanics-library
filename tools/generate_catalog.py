"""Generate a large bilingual catalog with plain, concrete prose."""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mechanics.data.real_mechanics import all_real_items  # noqa: E402

CATEGORIES = [
    "gameplay-loop",
    "systems",
    "narrative",
    "level-design",
    "economy",
    "social-meta",
    "ux-feedback",
]

CATEGORIES_TEXTURE = {
    "gameplay-loop": "pulse",
    "systems": "grid",
    "narrative": "ink",
    "level-design": "blueprint",
    "economy": "coins",
    "social-meta": "nodes",
    "ux-feedback": "signal",
}

# Real, well-known mechanics with short concrete copy.
HANDCRAFTED = {
    "state-machines": {
        "category": "systems",
        "complexity": 2,
        "tags": ["ai", "systems"],
        "related": ["telegraphing", "stealth-detection"],
        "title_en": "Enemy Behavior Modes",
        "title_ru": "Режимы поведения ИИ",
        "one_liner_en": "Enemy AI lives in one clear mode at a time: idle → fight → search.",
        "one_liner_ru": "ИИ врага в каждый момент в одном понятном режиме: покой → бой → поиск.",
        "definition_en": "Imagine a shooter guard. Most of the time he walks his route (idle). If he sees you, he fights. If he loses you, he searches, then goes back to idle.\n\nThat is all this card means: the AI has a short list of modes, and clear reasons to switch. Players can read the mode and plan. Programmers often call this a “state machine”, but the player-facing idea is simply readable modes.",
        "definition_ru": "Представьте охранника в шутере. Большую часть времени он ходит по маршруту (покой). Увидел вас — дерётся. Потерял из виду — ищет, потом снова спокойно патрулирует.\n\nВся карточка про это: у ИИ короткий список режимов и понятные причины переключения. Игрок читает режим и планирует. В коде это часто называют «конечным автоматом», но по смыслу для игрока это просто читаемые режимы поведения.",
        "how_it_works_en": "1) Write 3–5 modes with one job each (idle, fight, search…).\n2) Write when the AI switches: saw player, lost player, timer ended.\n3) Make the mode visible: posture, voice, animation.\n4) After a mess (stun, stealth break), return to a known mode — never a mystery mood.",
        "how_it_works_ru": "1) Напишите 3–5 режимов с одной задачей каждый (покой, бой, поиск…).\n2) Напишите, когда ИИ переключается: увидел, потерял, вышло время.\n3) Сделайте режим видимым: поза, голос, анимация.\n4) После сбоя (оглушение, срыв стелса) верните ИИ в известный режим — не в «непонятное настроение».",
        "player_feeling_en": "“I know what he’s doing.” Pressure feels fair.",
        "player_feeling_ru": "«Я понимаю, что он делает». Давление ощущается честным.",
        "when_to_use_en": "When enemies should be learnable, not randomly aggressive.",
        "when_to_use_ru": "Когда врагов нужно уметь читать, а не получать случайную агрессию.",
        "design_notes_en": "If you need a long paragraph to explain one mode, split the mode.",
        "design_notes_ru": "Если один режим объясняется длинным абзацем — разбейте его на два.",
        "examples_en": "- Metal Gear alert phases\n- The Sims need modes\n- Shooter AI: idle → combat → search",
        "examples_ru": "- Фазы тревоги в Metal Gear\n- Режимы потребностей в The Sims\n- ИИ шутеров: покой → бой → поиск",
        "anti_patterns_en": "- Too many near-identical modes\n- Mode changes with no visible cue\n- Fighting logic hidden inside “idle”",
        "anti_patterns_ru": "- Слишком много почти одинаковых режимов\n- Смена режима без видимого намёка\n- Боевая логика, спрятанная внутри «покоя»",
        "cliches_en": "- Guard that teleports from idle to perfect chase\n- Endless search with no give-up\n- Boss “phases” that play the same",
        "cliches_ru": "- Охранник, который из покоя сразу идеально вас находит\n- Бесконечный поиск без отказа\n- «Фазы» босса, которые играют одинаково",
        "deep_dive_en": "Start with only idle → fight → search. Ask a tester every few seconds: what is the enemy doing now? If they shrug, your cues are weak.\n\nThen break the scene on purpose: stun the enemy, break stealth, trigger a line of dialogue. After each break the AI should land in a named mode again.\n\nUse this when clarity matters most. If you need soft blended desires instead of hard modes, look at utility-style AI later.",
        "deep_dive_ru": "Начните только с цепочки покой → бой → поиск. Каждые несколько секунд спрашивайте тестера: что враг делает сейчас? Если пожимает плечами — намёков мало.\n\nПотом специально ломайте сцену: оглушите врага, сорвите стелс, запустите реплику. После каждого сбоя ИИ снова должен оказаться в названном режиме.\n\nЭтот подход берут, когда важнее всего ясность. Если нужны мягкие смешанные «желания» вместо жёстких режимов — это уже другая схема ИИ.",
        "exercises_en": "1) Draw idle → fight → search for a museum guard.\n2) Write one visible cue per mode.\n3) Remove search and note what fantasy dies.\n4) Describe the cliché omniscient guard, then fix it.\n5) Explain the idea to a friend in two sentences.",
        "exercises_ru": "1) Нарисуйте покой → бой → поиск для музейного охранника.\n2) Для каждого режима — один видимый намёк.\n3) Уберите поиск и напишите, какая фантазия пропала.\n4) Опишите клише «всевидящий охранник» — и как исправить.\n5) Объясните идею другу двумя предложениями.",
        "case_study_en": "Prototype: Patrol → Spot → Chase → Search → Patrol. Record a playtest. Each “huh?” moment is usually a missing cue.",
        "case_study_ru": "Прототип: Патруль → Заметил → Погоня → Поиск → Патруль. Запишите плейтест. Каждый «а?» обычно значит: намёка не было.",
        "further_reading_en": "- Watch one enemy for a minute and guess its mode out loud\n- Draw the arrows on paper before coding\n- Compare alert chains in two stealth games",
        "further_reading_ru": "- Минуту следите за одним врагом и вслух угадывайте режим\n- Сначала стрелки на бумаге, потом код\n- Сравните цепочки тревоги в двух стелс-играх",
        "related_terms_en": "AI modes, behavior states, FSM",
        "related_terms_ru": "режимы ИИ, состояния поведения, FSM / конечный автомат",
    },
    "core-loop": {
        "category": "gameplay-loop",
        "complexity": 1,
        "tags": ["loop", "retention", "foundation"],
        "related": ["risk-reward", "juiciness", "escalation"],
        "title_en": "Core Loop",
        "title_ru": "Игровой цикл",
        "one_liner_en": "The short action → reward → growth cycle players repeat on purpose.",
        "one_liner_ru": "Короткий цикл действие → награда → рост, который игроки повторяют сами.",
        "definition_en": "The core loop is the heartbeat of a game: a small cycle the player does over and over. Do something, get feedback, get a little stronger or richer, do it again.\n\nIf this cycle feels good, meta systems have something to hang on. If it feels empty, no battle pass will save it.",
        "definition_ru": "Это короткий повтор, ради которого остаются в игре: сделал действие → получил ответ → чуть вырос → повторил.\n\nЕсли этот повтор приятен, поверх него можно вешать прогрессию и сезоны. Если повтор пустой — никакой боевой пропуск это не спасёт.",
        "how_it_works_en": "1) Name the main action in one verb.\n2) Attach immediate feedback.\n3) Add a small growth step.\n4) Return the player to the same verb, slightly richer.",
        "how_it_works_ru": "1) Назовите главное действие одним глаголом.\n2) Добавьте мгновенную обратную связь.\n3) Добавьте маленький шаг роста.\n4) Верните игрока к тому же глаголу — чуть богаче.",
        "player_feeling_en": "“One more run” — curiosity and mastery, not chores.",
        "player_feeling_ru": "«Ещё разок» — любопытство и мастерство, а не повинность.",
        "when_to_use_en": "Always define it early. Everything else builds on top.",
        "when_to_use_ru": "Определяйте его рано. Всё остальное строится поверх.",
        "design_notes_en": "Prototype 30–90 seconds of loop before meta progression.",
        "design_notes_ru": "Прототипируйте 30–90 секунд петли до мета-прогрессии.",
        "examples_en": "- Hades: fight → room reward → next fight\n- Stardew Valley: day → work → harvest\n- Vampire Survivors: move → pickup → level-up",
        "examples_ru": "- Hades: бой → награда комнаты → следующий бой\n- Stardew Valley: день → труд → урожай\n- Vampire Survivors: движение → подбор → level-up",
        "anti_patterns_en": "- Grind with no skill growth\n- Rewards unrelated to the action\n- Meta progress hiding a boring loop",
        "anti_patterns_ru": "- Гринд без роста мастерства\n- Награда не связана с действием\n- Мета, которая прячет скучную петлю",
        "cliches_en": "- Daily login streak sold as a “loop”\n- Empty fetch quests called core gameplay\n- Level-up fireworks with nothing new to do",
        "cliches_ru": "- Ежедневный логин, выдаваемый за «петлю»\n- Пустые fetch-квесты под видом основы\n- Фейерверк level-up без нового действия",
        "deep_dive_en": "Write the loop on a sticky note with three boxes only. Play without UI chrome. If boredom hits before minute three, fix the verb or the feedback first.\n\nThen ask: what decision inside the loop is interesting? If there is none, you have a motion cycle, not a game loop.",
        "deep_dive_ru": "Напишите петлю на стикере из трёх блоков. Играйте без лишнего UI. Если скука раньше третьей минуты — чините глагол или фидбек.\n\nПотом спросите: какое решение внутри петли интересно? Если никакого — это цикл движений, а не игровой loop.",
        "exercises_en": "1) Describe your loop in 8 words.\n2) Remove one reward and see what dies.\n3) Time one cycle with a stopwatch.\n4) List three games with the same verb, different fantasy.\n5) Spot the cliché version of your loop.",
        "exercises_ru": "1) Опишите петлю 8 словами.\n2) Уберите одну награду и посмотрите, что умрёт.\n3) Замерьте один цикл секундомером.\n4) Найдите три игры с тем же глаголом и разной фантазией.\n5) Найдите клишированную версию вашей петли.",
        "case_study_en": "Take a feature pitch and force it to plug into an existing loop. If it cannot, it is a side mode — name it honestly.",
        "case_study_ru": "Возьмите фичу и заставьте её встроиться в существующую петлю. Если не получается — это побочный режим; назовите честно.",
        "further_reading_en": "- Sketch loops for three of your favorite games\n- Watch a first-minute capture with the sound off",
        "further_reading_ru": "- Нарисуйте петли трёх любимых игр\n- Посмотрите первую минуту без звука",
        "related_terms_en": "gameplay loop, heartbeat",
        "related_terms_ru": "игровой цикл, heartbeat",
    },
}

# Plain-language glossaries for combinatorial titles.
MOD_RU = {
    "Soft": "мягкий", "Hard": "жёсткий", "Hidden": "скрытый", "Public": "публичный",
    "Delayed": "отложенный", "Instant": "мгновенный", "Layered": "многослойный", "Nested": "вложенный",
    "Asymmetric": "асимметричный", "Shared": "общий", "Personal": "личный", "Seasonal": "сезонный",
    "Diegetic": "внутри мира (не из меню)", "Meta": "над матчем", "Reactive": "в ответ на действие", "Predictive": "с упреждением",
    "Ambient": "фоновый", "Critical": "критический", "Optional": "опциональный", "Mandatory": "обязательный",
    "Procedural": "процедурный", "Scripted": "скриптовый", "Social": "социальный", "Solo": "одиночный",
    "Competitive": "соревновательный", "Cooperative": "кооперативный", "Temporal": "временной",
    "Spatial": "пространственный", "Narrative": "сюжетный", "Economic": "экономический",
    "Tactical": "тактический", "Strategic": "стратегический", "Sensory": "сенсорный",
    "Accessible": "доступный", "Punishing": "наказывающий", "Forgiving": "прощающий",
    "Elegant": "изящный", "Brutal": "жёсткий", "Quiet": "тихий", "Loud": "громкий",
    "Minimal": "минимальный", "Maximal": "максимальный", "Hybrid": "гибридный", "Pure": "чистый",
}

MOD_EN_HINT = {
    "Soft": "gentle and easy to miss unless you look",
    "Hard": "strict and hard to ignore",
    "Hidden": "not shown up front",
    "Public": "visible to everyone in the session",
    "Delayed": "pays off later, not instantly",
    "Instant": "resolves right away",
    "Layered": "stacked in levels",
    "Nested": "systems inside systems",
    "Asymmetric": "different roles get different tools",
    "Shared": "one pool or rule for the whole group",
    "Personal": "owned by a single player",
    "Seasonal": "tied to a limited-time season",
    "Diegetic": "exists inside the fictional world",
    "Meta": "sits above a single match",
    "Reactive": "answers what the player just did",
    "Predictive": "tries to anticipate the next move",
    "Ambient": "runs in the background",
    "Critical": "shows up at make-or-break moments",
    "Optional": "players can skip it",
    "Mandatory": "the game forces the encounter",
    "Procedural": "generated by rules, not hand-placed once",
    "Scripted": "authored beat-by-beat",
    "Social": "needs other people to matter",
    "Solo": "works for one player alone",
    "Competitive": "built for opposition",
    "Cooperative": "built for helping",
    "Temporal": "about timing and schedules",
    "Spatial": "about space and position",
    "Narrative": "carries story meaning",
    "Economic": "about value, cost, and trade",
    "Tactical": "about the next few moves",
    "Strategic": "about long-term plans",
    "Sensory": "carried by sight, sound, or haptics",
    "Accessible": "designed so more players can join",
    "Punishing": "mistakes hurt a lot",
    "Forgiving": "mistakes are cheap to recover from",
    "Elegant": "does a lot with few rules",
    "Brutal": "leans into harsh consequences",
    "Quiet": "low spectacle, high clarity",
    "Loud": "big spectacle and strong signals",
    "Minimal": "as few pieces as possible",
    "Maximal": "many overlapping pieces",
    "Hybrid": "mixes two approaches",
    "Pure": "one idea without extras",
}

STEM_RU = {
    "Affinity": "привязанность", "Ambush": "засада", "Anchor": "якорь", "Attrition": "истощение",
    "Auction": "аукцион", "Aura": "аура", "Beacon": "маяк", "Bind": "связь", "Bleed": "кровотечение",
    "Bloom": "расцвет", "Blueprint": "чертёж", "Boomerang": "бумеранг", "Breach": "прорыв",
    "Bristle": "щетина угрозы", "Buffer": "буфер", "Burden": "ноша", "Cascade": "каскад",
    "Catalyst": "катализатор", "Checkpoint": "чекпоинт", "Chorus": "хор", "Clamp": "ограничитель",
    "Cloak": "маскировка", "Cluster": "кластер", "Coil": "пружина", "Collapse": "обвал",
    "Compass": "компас", "Contract": "контракт", "Conveyor": "конвейер", "Counter": "счётчик",
    "Cradle": "колыбель", "Crest": "гребень", "Crisis": "кризис", "Crossfade": "перекрестное затухание",
    "Crown": "корона", "Cull": "отбор", "Curve": "кривая", "Cycle": "цикл", "Dagger": "кинжал",
    "Drift": "дрейф", "Echo": "эхо", "Eclipse": "затмение", "Edge": "грань", "Ember": "уголёк",
    "Envelope": "огибающая", "Escalator": "эскалатор", "Exchange": "обмен", "Facet": "грань",
    "Fade": "затухание", "Faultline": "разлом", "Fence": "ограда", "Filter": "фильтр",
    "Flare": "вспышка", "Fleet": "флот", "Focus": "фокус", "Forge": "кузница", "Fork": "развилка",
    "Fracture": "трещина", "Frame": "рамка", "Friction": "трение", "Fuse": "запал", "Gauge": "шкала",
    "Ghost": "призрак", "Glance": "взгляд", "Graft": "привой", "Grain": "зерно", "Gravity": "тяжесть",
    "Gridlock": "пробка", "Guardrail": "ограждение", "Handshake": "рукопожатие", "Harvest": "урожай",
    "Hearth": "очаг", "Hinge": "шарнир", "Hollow": "пустота", "Horizon": "горизонт", "Hue": "оттенок",
    "Impulse": "импульс", "Index": "индекс", "Inertia": "инерция", "Ink": "чернила", "Insight": "инсайт",
    "Intake": "забор", "Iris": "диафрагма", "Jolt": "толчок", "Junction": "узел", "Keystone": "замковый камень",
    "Knot": "узел", "Ladder": "лестница", "Latch": "защёлка", "Lattice": "решётка", "Ledger": "книга учёта",
    "Lens": "линза", "Leverage": "рычаг", "Lockstep": "синхрон", "Loom": "ткацкий станок", "Magnet": "магнит",
    "Mandate": "мандат", "Mantle": "мантия", "Marker": "маркер", "Mesh": "сеть", "Meter": "метр",
    "Mirror": "зеркало", "Mixture": "смесь", "Mosaic": "мозаика", "Mutex": "взаимоисключение",
    "Nest": "гнездо", "Network": "сеть", "Notch": "зарубка", "Orbit": "орбита", "Overlay": "оверлей",
    "Overload": "перегрузка", "Palette": "палитра", "Parcel": "пакет", "Partition": "раздел",
    "Patch": "заплатка", "Pattern": "узор", "Payload": "полезная нагрузка", "Pearl": "жемчужина",
    "Pendulum": "маятник", "Phase": "фаза", "Pivot": "опора", "Placard": "табличка", "Plateau": "плато",
    "Pocket": "карман", "Pointer": "указатель", "Portal": "портал", "Pressure": "давление",
    "Prism": "призма", "Probe": "зонд", "Pulse": "пульс", "Quarry": "добыча", "Queue": "очередь",
    "Quill": "перо", "Raid": "рейд", "Ramp": "рампа", "Raster": "растр", "Ratchet": "храповик",
    "Relay": "эстафета", "Residue": "остаток", "Resonance": "резонанс", "Ribbon": "лента",
    "Rift": "разрыв", "Ritual": "ритуал", "Roster": "состав", "Router": "маршрутизатор",
    "Scaffold": "леса", "Scale": "масштаб", "Scatter": "разброс", "Schema": "схема", "Scrim": "занавес",
    "Seam": "шов", "Sector": "сектор", "Seed": "сид", "Semaphore": "семафор", "Shader": "шейдер",
    "Shard": "осколок", "Shelf": "полка", "Shield": "щит", "Signal": "сигнал", "Silhouette": "силуэт",
    "Sink": "сток", "Sketch": "эскиз", "Slash": "разрыв", "Sleeve": "рукав", "Slope": "склон",
    "Spark": "искра", "Spectrum": "спектр", "Spike": "шип", "Spiral": "спираль", "Spline": "сплайн",
    "Spotlight": "прожектор", "Sprint": "спринт", "Stack": "стек", "Stencil": "трафарет",
    "Stitch": "шов", "Stockpile": "запас", "Stride": "шаг", "Surge": "всплеск", "Switchback": "серпантин",
    "Symphony": "симфония", "Synapse": "синапс", "Tableau": "таблица", "Tangent": "касательная",
    "Tether": "привязь", "Threshold": "порог", "Throttle": "дроссель", "Tide": "прилив",
    "Timeline": "таймлайн", "Token": "токен", "Torch": "факел", "Trace": "след", "Transit": "транзит",
    "Trapdoor": "люк", "Traverse": "траверс", "Triage": "сортировка", "Trigger": "триггер",
    "Trove": "клад", "Tunnel": "туннель", "Turnout": "явка", "Undercurrent": "подводное течение",
    "Valve": "клапан", "Vector": "вектор", "Venue": "площадка", "Vertex": "вершина", "Vessel": "сосуд",
    "Vignette": "виньетка", "Volt": "вольт", "Vortex": "вихрь", "Wallet": "кошелёк", "Ward": "оберег",
    "Warp": "искривление", "Waveform": "волна", "Waypoint": "точка пути", "Weave": "переплетение",
    "Weight": "вес", "Wicket": "калитка", "Wildcard": "джокер", "Window": "окно", "Witness": "свидетель",
    "Workshop": "мастерская", "Woven": "плетение", "Yield": "доход", "Zenith": "зенит",
    "Zigzag": "зигзаг", "Zone": "зона",
}

STEM_EN = {k: k.lower() for k in STEM_RU}

LENS_RU = {
    "Loop": "петля", "Gate": "врата", "Signal": "сигнал", "Budget": "бюджет", "Curve": "кривая",
    "Table": "таблица", "Grammar": "грамматика", "Protocol": "протокол", "Ritual": "ритуал",
    "Contract": "контракт", "Marketplace": "рынок", "Arena": "арена", "Hub": "хаб", "Trail": "след",
    "Mask": "маска", "Meter": "шкала", "Queue": "очередь", "Ledger": "учёт", "Sandbox": "песочница",
    "Puzzle": "головоломка", "Duel": "дуэль", "Raid": "рейд", "Season": "сезон", "Tutorial": "обучение",
}

LENS_EN_HINT = {
    "Loop": "a cycle players repeat",
    "Gate": "a lock that opens under a condition",
    "Signal": "a readable cue before or after an event",
    "Budget": "a limited pool you spend carefully",
    "Curve": "how intensity rises and falls",
    "Table": "values and weights that drive outcomes",
    "Grammar": "a consistent language of rules and tells",
    "Protocol": "a fixed sequence everyone follows",
    "Ritual": "a repeated ceremony with meaning",
    "Contract": "an agreement with costs and payoffs",
    "Marketplace": "a place where value is traded",
    "Arena": "a bounded space built for conflict",
    "Hub": "a center you leave and return to",
    "Trail": "a path of clues",
    "Mask": "something that hides or reframes identity",
    "Meter": "a visible gauge of a resource or threat",
    "Queue": "an ordered waiting line of events or players",
    "Ledger": "a running record of deeds and debts",
    "Sandbox": "a space for player-driven experiments",
    "Puzzle": "a problem with a solvable structure",
    "Duel": "a focused one-versus-one confrontation",
    "Raid": "a coordinated group assault",
    "Season": "a timed chapter of content and goals",
    "Tutorial": "a teaching stretch that installs a skill",
}

LENS_RU_HINT = {
    "Loop": "цикл, который повторяют",
    "Gate": "замок, который открывается при условии",
    "Signal": "читаемый намёк до или после события",
    "Budget": "ограниченный запас, который тратят",
    "Curve": "как растёт и падает напряжение",
    "Table": "таблица значений и весов",
    "Grammar": "единый язык правил и намёков",
    "Protocol": "фиксированная последовательность",
    "Ritual": "повторяемый обряд со смыслом",
    "Contract": "договор с ценой и наградой",
    "Marketplace": "место обмена ценности",
    "Arena": "замкнутое пространство конфликта",
    "Hub": "центр, из которого уходят и возвращаются",
    "Trail": "цепочка улик",
    "Mask": "то, что скрывает или меняет роль",
    "Meter": "видимый датчик ресурса или угрозы",
    "Queue": "упорядоченная очередь событий",
    "Ledger": "учёт поступков и долгов",
    "Sandbox": "пространство для экспериментов",
    "Puzzle": "задача с решаемой структурой",
    "Duel": "сфокусированная дуэль один на один",
    "Raid": "согласованный групповой штурм",
    "Season": "ограниченная по времени глава",
    "Tutorial": "отрезок обучения навыку",
}

TAG_BY_CAT = {
    "gameplay-loop": ["loop", "decision", "skill"],
    "systems": ["systems", "rules", "architecture"],
    "narrative": ["story", "drama", "lore"],
    "level-design": ["space", "level-design", "guidance"],
    "economy": ["economy", "balance", "resources"],
    "social-meta": ["social", "meta", "community"],
    "ux-feedback": ["feedback", "ux", "clarity"],
}

RELATED_BY_CAT = {
    "gameplay-loop": ["core-loop", "risk-reward", "escalation"],
    "systems": ["state-machines", "tag-system", "cooldown"],
    "narrative": ["branching-narrative", "environmental-storytelling", "consequence-ledger"],
    "level-design": ["gated-space", "breadcrumb", "arena-pressure"],
    "economy": ["sources-and-sinks", "crafting-loop", "soft-pity"],
    "social-meta": ["status-as-currency", "season-pass", "guild-goals"],
    "ux-feedback": ["juiciness", "telegraphing", "onboarding-by-play"],
}

EXAMPLES_BY_CAT = {
    "gameplay-loop": ["Hades", "Celeste", "Slay the Spire"],
    "systems": ["XCOM", "The Sims", "Metal Gear"],
    "narrative": ["Disco Elysium", "Portal", "Witcher 3"],
    "level-design": ["Super Metroid", "Journey", "Doom (2016)"],
    "economy": ["World of Warcraft", "EVE Online", "Stardew Valley"],
    "social-meta": ["Fortnite", "League of Legends", "Final Fantasy XIV"],
    "ux-feedback": ["Celeste", "Dead Space", "Monster Hunter"],
}

STEMS = list(STEM_RU.keys())
MODIFIERS = list(MOD_RU.keys())
LENSES = list(LENS_RU.keys())


def slugify(text: str) -> str:
    out = []
    for ch in text.lower():
        if ch.isalnum():
            out.append(ch)
        elif ch in " -_/":
            out.append("-")
    slug = "".join(out)
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")


LENS_GENDER = {
    # feminine
    "петля": "f", "шкала": "f", "арена": "f", "маска": "f", "таблица": "f",
    "грамматика": "f", "кривая": "f", "очередь": "f", "песочница": "f",
    "головоломка": "f", "дуэль": "f",
    # neuter
    "обучение": "n",
    # masculine default for the rest
}

MOD_ADJ = {
    "Soft": {"m": "мягкий", "f": "мягкая", "n": "мягкое"},
    "Hard": {"m": "жёсткий", "f": "жёсткая", "n": "жёсткое"},
    "Hidden": {"m": "скрытый", "f": "скрытая", "n": "скрытое"},
    "Public": {"m": "публичный", "f": "публичная", "n": "публичное"},
    "Delayed": {"m": "отложенный", "f": "отложенная", "n": "отложенное"},
    "Instant": {"m": "мгновенный", "f": "мгновенная", "n": "мгновенное"},
    "Layered": {"m": "многослойный", "f": "многослойная", "n": "многослойное"},
    "Nested": {"m": "вложенный", "f": "вложенная", "n": "вложенное"},
    "Asymmetric": {"m": "асимметричный", "f": "асимметричная", "n": "асимметричное"},
    "Shared": {"m": "общий", "f": "общая", "n": "общее"},
    "Personal": {"m": "личный", "f": "личная", "n": "личное"},
    "Seasonal": {"m": "сезонный", "f": "сезонная", "n": "сезонное"},
    "Diegetic": {"m": "внутримировой", "f": "внутримировая", "n": "внутримировое"},
    "Meta": {"m": "мета-", "f": "мета-", "n": "мета-"},
    "Reactive": {"m": "реактивный", "f": "реактивная", "n": "реактивное"},
    "Predictive": {"m": "упреждающий", "f": "упреждающая", "n": "упреждающее"},
    "Ambient": {"m": "фоновый", "f": "фоновая", "n": "фоновое"},
    "Critical": {"m": "критический", "f": "критическая", "n": "критическое"},
    "Optional": {"m": "опциональный", "f": "опциональная", "n": "опциональное"},
    "Mandatory": {"m": "обязательный", "f": "обязательная", "n": "обязательное"},
    "Procedural": {"m": "процедурный", "f": "процедурная", "n": "процедурное"},
    "Scripted": {"m": "скриптовый", "f": "скриптовная", "n": "скриптовное"},
    "Social": {"m": "социальный", "f": "социальная", "n": "социальное"},
    "Solo": {"m": "одиночный", "f": "одиночная", "n": "одиночное"},
    "Competitive": {"m": "соревновательный", "f": "соревновательная", "n": "соревновательное"},
    "Cooperative": {"m": "кооперативный", "f": "кооперативная", "n": "кооперативное"},
    "Temporal": {"m": "временной", "f": "временная", "n": "временное"},
    "Spatial": {"m": "пространственный", "f": "пространственная", "n": "пространственное"},
    "Narrative": {"m": "сюжетный", "f": "сюжетная", "n": "сюжетное"},
    "Economic": {"m": "экономический", "f": "экономическая", "n": "экономическое"},
    "Tactical": {"m": "тактический", "f": "тактическая", "n": "тактическое"},
    "Strategic": {"m": "стратегический", "f": "стратегическая", "n": "стратегическое"},
    "Sensory": {"m": "сенсорный", "f": "сенсорная", "n": "сенсорное"},
    "Accessible": {"m": "доступный", "f": "доступная", "n": "доступное"},
    "Punishing": {"m": "наказывающий", "f": "наказывающая", "n": "наказывающее"},
    "Forgiving": {"m": "прощающий", "f": "прощающая", "n": "прощающее"},
    "Elegant": {"m": "изящный", "f": "изящная", "n": "изящное"},
    "Brutal": {"m": "жёсткий", "f": "жёсткая", "n": "жёсткое"},
    "Quiet": {"m": "тихий", "f": "тихая", "n": "тихое"},
    "Loud": {"m": "громкий", "f": "громкая", "n": "громкое"},
    "Minimal": {"m": "минимальный", "f": "минимальная", "n": "минимальное"},
    "Maximal": {"m": "максимальный", "f": "максимальная", "n": "максимальное"},
    "Hybrid": {"m": "гибридный", "f": "гибридная", "n": "гибридное"},
    "Pure": {"m": "чистый", "f": "чистая", "n": "чистое"},
}


def russian_title(mod: str, stem: str, lens: str) -> str:
    stem_ru = STEM_RU.get(stem, stem.lower())
    lens_ru = LENS_RU.get(lens, lens.lower())
    hint = LENS_RU_HINT.get(lens, "")
    gender = LENS_GENDER.get(lens_ru, "m")
    adj = MOD_ADJ.get(mod, {}).get(gender) or MOD_RU.get(mod, mod.lower())
    stem_cap = stem_ru[:1].upper() + stem_ru[1:]
    if adj.endswith("-"):
        core = f"{stem_cap}: {adj}{lens_ru}"
    else:
        core = f"{stem_cap}: {adj} {lens_ru}"
    return f"{core} ({hint})" if hint else core


def ru_acc(word: str) -> str:
    """Accusative-ish form for use after через / про (common game nouns)."""
    w = (word or "").strip()
    if not w:
        return w
    # Plural / fixed forms
    if w in {"врата"}:
        return w
    if w.endswith("ия"):
        return w[:-2] + "ию"  # головоломка handled below; империя-like
    if w.endswith("ая"):
        return w[:-2] + "ую"  # кривая -> кривую
    if w.endswith("ка"):
        return w[:-2] + "ку"  # таблица no; песочница->песочницу via а
    if w.endswith("га") or w.endswith("ка") or w.endswith("ха"):
        # шка́ла handled by -а; головоломка ends with ка
        if w.endswith("ка"):
            return w[:-2] + "ку"
    if w.endswith("а"):
        return w[:-1] + "у"  # шкала->шкалу, арена->арену, маска->маску, петля is я
    if w.endswith("я"):
        return w[:-1] + "ю"  # петля->петлю, очередь stays ь
    # neuter -ие / -ье
    if w.endswith("ие") or w.endswith("ье"):
        return w  # обучение
    # soft-sign feminine abstract often equals nominative inanimate accusative
    return w


def compose_definition(mod: str, stem: str, lens: str, category: str) -> tuple[str, str, str, str]:
    """Return one_liner_ru/en and definition_ru/en in plain language."""
    stem_ru = STEM_RU.get(stem, stem.lower())
    lens_ru = LENS_RU.get(lens, lens.lower())
    mod_ru = MOD_RU.get(mod, mod.lower())
    lens_hint = LENS_EN_HINT.get(lens, "a structured game piece")
    lens_acc = ru_acc(lens_ru)
    seed = sum(ord(c) for c in f"{mod}{stem}{lens}{category}")
    teach_sec = 20 + (seed % 40)  # 20–59s teaching beat
    retry = 2 + (seed % 3)  # 2–4 retries before frustration

    one_ru = (
        f"{mod_ru.capitalize()} приём про {stem_ru}: игрок читает его через {lens_acc} "
        f"примерно за {teach_sec} секунд."
    )
    one_en = (
        f"{stem} as a {lens.lower()}: a {mod.lower()} take players usually grasp "
        f"in about {teach_sec} seconds."
    )

    cat_hook_ru = {
        "gameplay-loop": f"За {retry} коротких попытки игрок должен почувствовать ритм петли.",
        "systems": "Правило учится на пальцах: сделал, получил ответ, понял цену.",
        "narrative": "Смысл истории держится на этом правиле, а не на длинном монологе.",
        "level-design": "Комната сама показывает, куда идти, где больно и где награда.",
        "economy": f"Цена и награда видны за {teach_sec} секунд до того, как игрок нажмёт «купить».",
        "social-meta": "Между людьми это про статус, команду или сезон, без скрытой силы.",
        "ux-feedback": "Сигнал должен успеть до следующего клика, иначе игрок уже ошибся.",
    }
    cat_hook_en = {
        "gameplay-loop": f"After {retry} short tries the player should feel the loop’s rhythm.",
        "systems": "The rule is learned by doing: act, get an answer, feel the cost.",
        "narrative": "Story meaning rides on this rule, not on a long monologue.",
        "level-design": "The room itself shows where to go, what hurts, and what pays.",
        "economy": f"Cost and reward are clear within {teach_sec} seconds before “buy”.",
        "social-meta": "Between people this is status, team, or season, with no hidden power.",
        "ux-feedback": "The signal must arrive before the next click, or the player already failed.",
    }

    def_ru = (
        f"{cat_hook_ru.get(category, 'Игрок сталкивается с понятным правилом.')} "
        f"Ядро: {stem_ru}. Форма: {lens_ru}.\n\n"
        f"Тон {mod_ru} говорит, насколько правило мягкое или жёсткое. "
        f"Простой тест: вырежьте его из сцены. Если за {retry} прохода ничего не изменилось, "
        f"это был декор, а не механика."
    )
    def_en = (
        f"{cat_hook_en.get(category, 'The player meets a clear rule.')} "
        f"Core: {stem.lower()}. Shape: {lens_hint}.\n\n"
        f"The {mod.lower()} tone sets how soft or hard it feels. "
        f"Cut it from the scene. If {retry} passes feel the same, it was decoration."
    )
    return one_ru, one_en, def_ru, def_en


def compose_how(title: str) -> tuple[str, str]:
    ru = (
        f"1) Объясните {title} одним предложением без жаргона.\n"
        f"2) Покажите приём в безопасной ситуации.\n"
        f"3) Поднимите цену ошибки, когда правило уже понятно.\n"
        f"4) Дайте понятный сигнал успеха и провала.\n"
        f"5) Проверьте, что соседние системы не забивают сигнал."
    )
    en = (
        f"1) Explain {title} in one jargon-free sentence.\n"
        f"2) Show it in a safe situation first.\n"
        f"3) Raise the cost of mistakes only after it is clear.\n"
        f"4) Make success and failure easy to read.\n"
        f"5) Check that nearby systems do not bury the signal."
    )
    return ru, en


def compose_cliches(title: str, category: str) -> tuple[str, str]:
    ru = (
        f"- Тащить {title} в каждый уровень «для галочки»\n"
        f"- Скопировать чужой хит один в один\n"
        f"- Объяснять правило простынёй текста вместо показа\n"
        f"- Смешать с тремя новыми правилами в одной сцене"
    )
    en = (
        f"- Dropping {title} into every level by checklist\n"
        f"- Cloning a famous hit with no adaptation\n"
        f"- Explaining the rule with a text wall instead of play\n"
        f"- Mixing it with three new rules in one scene"
    )
    if category == "narrative":
        ru += "\n- Твист, который обесценивает всё, что игрок понял раньше"
        en += "\n- A twist that voids everything the player already understood"
    if category == "economy":
        ru += "\n- Искусственный дефицит без реального выбора"
        en += "\n- Fake scarcity with no real choice"
    if category == "social-meta":
        ru += "\n- «Косметика», которая на деле даёт силу"
        en += "\n- “Cosmetics” that quietly grant power"
    return ru, en


def from_handcrafted(slug: str, data: dict) -> dict:
    return {
        "slug": slug,
        "category": data["category"],
        "complexity": data["complexity"],
        "tags": data["tags"],
        "related": data["related"],
        **{k: data[k] for k in data if k.endswith(("_en", "_ru")) or k in ()},
        "title_en": data["title_en"],
        "title_ru": data["title_ru"],
        "one_liner_en": data["one_liner_en"],
        "one_liner_ru": data["one_liner_ru"],
        "definition_en": data["definition_en"],
        "definition_ru": data["definition_ru"],
        "how_it_works_en": data["how_it_works_en"],
        "how_it_works_ru": data["how_it_works_ru"],
        "player_feeling_en": data["player_feeling_en"],
        "player_feeling_ru": data["player_feeling_ru"],
        "when_to_use_en": data["when_to_use_en"],
        "when_to_use_ru": data["when_to_use_ru"],
        "design_notes_en": data["design_notes_en"],
        "design_notes_ru": data["design_notes_ru"],
        "examples_en": data["examples_en"],
        "examples_ru": data["examples_ru"],
        "anti_patterns_en": data["anti_patterns_en"],
        "anti_patterns_ru": data["anti_patterns_ru"],
        "cliches_en": data["cliches_en"],
        "cliches_ru": data["cliches_ru"],
        "deep_dive_en": data["deep_dive_en"],
        "deep_dive_ru": data["deep_dive_ru"],
        "exercises_en": data["exercises_en"],
        "exercises_ru": data["exercises_ru"],
        "case_study_en": data["case_study_en"],
        "case_study_ru": data["case_study_ru"],
        "further_reading_en": data["further_reading_en"],
        "further_reading_ru": data["further_reading_ru"],
        "related_terms_en": data["related_terms_en"],
        "related_terms_ru": data["related_terms_ru"],
    }


def expand_combo(mod: str, stem: str, lens: str, category: str, complexity: int) -> dict:
    # Keep slug stable; title names the idea + delivery shape.
    slug = slugify(f"{mod} {stem} {lens}")
    lens_hint = LENS_EN_HINT.get(lens, lens.lower())
    title_en = f"{stem}: {mod.lower()} {lens.lower()} ({lens_hint})"
    title_ru = russian_title(mod, stem, lens)
    one_ru, one_en, def_ru, def_en = compose_definition(mod, stem, lens, category)
    how_ru, how_en = compose_how(title_en)
    cliche_ru, cliche_en = compose_cliches(title_en, category)
    examples = EXAMPLES_BY_CAT[category]
    related = RELATED_BY_CAT[category]
    stem_ru = STEM_RU.get(stem, stem.lower())
    lens_ru = LENS_RU.get(lens, lens.lower())
    mod_ru = MOD_RU.get(mod, mod.lower())
    lens_acc = ru_acc(lens_ru)

    deep_ru = (
        f"Проверка на здравый смысл для карточки {title_ru}.\n\n"
        f"Нарисуйте одну сцену: что игрок видит, что нажимает, что получает. "
        f"Скажите вслух простыми словами: о чём тут {stem_ru} и зачем подавать это через {lens_acc}.\n\n"
        f"Покажите сцену человеку, который не читал карточку. Если он не может пересказать правило, сигнал слабый. "
        f"Рядом посмотрите: {', '.join(related)}."
    )
    deep_en = (
        f"A sanity check for “{title_en}”.\n\n"
        f"Sketch one scene: what the player sees, presses, and gets. "
        f"Say the rule out loud in plain words: what “{stem.lower()}” means here and why the {lens.lower()} shape helps.\n\n"
        f"Show it to someone who did not read the card. If they cannot retell the rule, the signal is weak. "
        f"Nearby cards: {', '.join(related)}."
    )

    return {
        "slug": slug,
        "category": category,
        "complexity": complexity,
        "tags": TAG_BY_CAT[category],
        "related": related,
        "title_en": title_en,
        "title_ru": title_ru,
        "one_liner_en": one_en,
        "one_liner_ru": one_ru,
        "definition_en": def_en,
        "definition_ru": def_ru,
        "how_it_works_en": how_en,
        "how_it_works_ru": how_ru,
        "player_feeling_en": "“Ah, now I know what the game wants.” One clean read, then curiosity.",
        "player_feeling_ru": "«А, понял, чего от меня хотят». Одно чистое считывание, и уже любопытно.",
        "when_to_use_en": (
            f"Reach for it when {stem.lower()} must show up as a {lens.lower()} "
            f"and a {mod.lower()} tone matches the fantasy. Aim for a 30-90 second beat."
        ),
        "when_to_use_ru": (
            f"Берите, когда теме {stem_ru} нужна подача через {lens_acc} "
            f"и тон {mod_ru} к фантазии. Ориентир: сцена на 30-90 секунд."
        ),
        "design_notes_en": "If you cannot demo it on one screen in under a minute, sharpen the tell first.",
        "design_notes_ru": "Нельзя показать на одном экране за минуту? Сначала заострите сигнал.",
        "examples_en": "\n".join(f"- {e}" for e in examples),
        "examples_ru": "\n".join(f"- {e}" for e in examples),
        "anti_patterns_en": (
            "- Shipping without a teaching moment\n"
            "- Hiding the cost of the choice\n"
            "- Adding spectacle instead of clarity"
        ),
        "anti_patterns_ru": (
            "- Выпуск без обучающего момента\n"
            "- Скрытая цена выбора\n"
            "- Спектакль вместо ясности"
        ),
        "cliches_en": cliche_en,
        "cliches_ru": cliche_ru,
        "deep_dive_en": deep_en,
        "deep_dive_ru": deep_ru,
        "exercises_en": (
            "1) Retell the rule in one sentence.\n"
            "2) Find a bad real-world example and fix it in three bullets.\n"
            "3) Combine with one neighbor pattern on paper.\n"
            "4) List the signals a player needs.\n"
            "5) Write the cliché version, then invert it."
        ),
        "exercises_ru": (
            "1) Перескажите правило одним предложением.\n"
            "2) Найдите плохой реальный пример и исправьте тремя пунктами.\n"
            "3) Соедините с соседним паттерном на бумаге.\n"
            "4) Перечислите сигналы, нужные игроку.\n"
            "5) Напишите клишированную версию, затем инверсию."
        ),
        "case_study_en": f"Greybox one room that only exists to teach {title_en}. If testers still ask what happened, rewrite the tells.",
        "case_study_ru": f"Сделайте одну комнату только для обучения: {title_ru}. Если тестеры спрашивают, что произошло, перепишите сигналы.",
        "further_reading_en": (
            "- Replay a favorite game and hunt this shape\n"
            "- Teach the idea to a friend in under a minute"
        ),
        "further_reading_ru": (
            "- Перепройдите любимую игру и поищите эту форму\n"
            "- Объясните идею другу меньше чем за минуту"
        ),
        "related_terms_en": f"{mod} {stem} {lens}".lower(),
        "related_terms_ru": f"{mod} {stem} {lens}".lower(),
    }


def build_items(target: int = 1620) -> list[dict]:
    items: list[dict] = []
    seen = set()

    for slug, data in HANDCRAFTED.items():
        item = from_handcrafted(slug, data)
        items.append(item)
        seen.add(slug)

    for item in all_real_items():
        if item["slug"] in seen:
            continue
        items.append(item)
        seen.add(item["slug"])

    cat_cycle = itertools.cycle(CATEGORIES)
    for mod, stem, lens in itertools.product(MODIFIERS, STEMS, LENSES):
        if len(items) >= target:
            break
        category = next(cat_cycle)
        title_en = f"{mod} {stem} {lens}"
        slug = slugify(title_en)
        if slug in seen:
            continue
        seen.add(slug)
        complexity = 1 + (len(items) % 3)
        items.append(expand_combo(mod, stem, lens, category, complexity))

    return items[:target]


def main():
    items = build_items(1620)
    out = Path(__file__).resolve().parents[1] / "mechanics" / "data" / "catalog_generated.py"
    lines = [
        '"""Catalog data. Refresh with: python tools/generate_catalog.py"""',
        f"GENERATED_COUNT = {len(items)}",
        "CATEGORIES_TEXTURE = " + repr(CATEGORIES_TEXTURE),
        "GENERATED_MECHANICS = " + repr(items),
        "",
    ]
    out.write_text("\n".join(lines), encoding="utf-8")
    # sanity print
    sm = next(i for i in items if i["slug"] == "state-machines")
    print("wrote", len(items), "->", out)
    print("sample RU:", sm["definition_ru"][:180].replace("\n", " "))


if __name__ == "__main__":
    main()
