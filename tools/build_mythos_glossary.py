"""Mythical creatures glossary satellite — cultures with dense entries."""

from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAP_PATH = ROOT / "network" / "site_map.json"
OUT = ROOT / "network" / "dist" / "mythos"
DOCS = ROOT / "docs" / "mythos"
TODAY = date.today().isoformat()
MODE = os.environ.get("NETWORK_URL_MODE", "local")

# culture_id, culture_title_ru, entries: (slug, name, one, body_html_parts)
CULTURES: list[tuple[str, str, str, list[tuple[str, str, str, str]]]] = [
    (
        "slavic",
        "Славянские",
        "Домовые, русалки, упыри и лесные хозяева — существа, которые живут рядом с бытом.",
        [
            ("domovoy", "Домовой", "Дух дома: помогает или вредит по тому, как с ним живут.",
             "<p>Домовой — не монстр уровня, а правило пространства. Если дом в порядке, он союзником шепчет. Если хаос — прячет вещи и пугает.</p><p>В игре это NPC-система дома: репутация с локацией, а не с фракцией на карте мира.</p>"),
            ("leshij", "Леший", "Хозяин леса, путает тропы и меняет рост деревьев.",
             "<p>Леший проверяет уважение к лесу. Классический приём — сбить компас игрока: тропы петляют, метки врут.</p><p>Механика: локальная дезориентация + читаемый ритуал «задобрить».</p>"),
            ("rusalka", "Русалка", "Водяная душа: манит к берегу и топит беспечных.",
             "<p>Красота как ловушка. Сигнал опасности может быть песней или блеском воды.</p><p>Хороший дизайн: соблазн награды у кромки воды против явной цены.</p>"),
            ("baba-yaga", "Баба-яга", "Избушка на курьих ножках, испытания и сделки.",
             "<p>Не просто «злая ведьма»: это квестодатель с жестокими правилами дома.</p><p>Механика врат и сделок: войти — принять контракт пространства.</p>"),
            ("upyr", "Упырь", "Нежить, жаждущая крови и нарушающая покой могил.",
             "<p>Ближе к народному ужасу, чем к аристократическому вампиру.</p><p>Ночь как режим карты: днём слаб, ночью ломает патрули.</p>"),
            ("kikimora", "Кикимора", "Домашний вредитель, путает пряжу и сон.",
             "<p>Саботаж быта: инвентарь «ломается», крафт даёт брак, пока не найдёшь причину.</p>"),
            ("vodianoy", "Водяной", "Хозяин омута, топит и требует дани.",
             "<p>Контроль акватории: рыбалка, переправа и купание — зоны с договором.</p>"),
            ("zmei-gorynych", "Змей Горыныч", "Многоголовый дракон, огонь и переговоры голов.",
             "<p>Несколько угроз в одном теле: рубить одну голову — мало, нужна система.</p>"),
            ("alikorn", "Алконост", "Птица с женским лицом, песней несёт весть.",
             "<p>Аудио-нарратив: песня открывает знание или ломает волю слушателя.</p>"),
            ("sirin", "Сирин", "Птица-дева: сладкоголосье опасно для живых.",
             "<p>Пара к Алконосту. Две песни — два исхода: знание или гибель.</p>"),
            ("gamayun", "Гамаюн", "Птица пророчеств, говорит правду загадками.",
             "<p>Квестовый оракул: ответ полон, но дорог и двусмыслен.</p>"),
            ("kostey", "Кощей", "Бессмертие спрятано во вложенных сосудах.",
             "<p>Классика «уязвимость снаружи босса»: цепочка контейнеров как данж.</p>"),
        ],
    ),
    (
        "japanese",
        "Японские",
        "Ёкаи, ками и мстительные духи — мир, где вещь тоже может быть кем-то.",
        [
            ("kitsune", "Кицунэ", "Лиса-перевёртыш, иллюзии и долгие игры.",
             "<p>Обман формы: доверие к внешности опасно. Чем старше лиса, тем больше хвостов и лжи.</p>"),
            ("tengu", "Тэнгу", "Горный воин-птица, гордыня и retraining героя.",
             "<p>Учитель через унижение: спаринг, который ломает плохие привычки игрока.</p>"),
            ("oni", "Они", "Рогатый демон силы и ярости.",
             "<p>Читаемый телеграф ярости. Слабость — не HP, а триггер гнева.</p>"),
            ("yurei", "Юрэй", "Мстительный призрак незавершённого дела.",
             "<p>Квест-призрак: пока условие не закрыто, зона проклята.</p>"),
            ("kappa", "Каппа", "Водяной проказник с чашей силы на макушке.",
             "<p>Уязвимость-ритуал: вежливость опрокидывает воду силы.</p>"),
            ("tanuki", "Тануки", "Енот-оборотень, иллюзии ради шутки и выгоды.",
             "<p>Социальный блеф и экономика обмана на рынке.</p>"),
            ("rokurokubi", "Рокурокуби", "Шея удлиняется ночью.",
             "<p>Форма меняется по суточному циклу — дневной NPC / ночной ужас.</p>"),
            ("tsukumogami", "Цукумогами", "Ожившие старые вещи.",
             "<p>Инвентарь с биографией: предмет получает агентность после века службы.</p>"),
            ("nurikabe", "Нурикабэ", "Невидимая стена, что встаёт на пути.",
             "<p>Механика «стены из ниоткуда»: путь надо обойти, а не проломить в лоб.</p>"),
            ("yuki-onna", "Юки-онна", "Снежная женщина, холод и притяжение.",
             "<p>Красота + урон стихией. Соблазн тепла в метели.</p>"),
            ("jorogumo", "Дзёрогумо", "Паук в облике женщины, сеть как арена.",
             "<p>Логово-паутина: пространство само держит игрока.</p>"),
            ("shinigami", "Синигами", "Проводник смерти, не всегда злодей.",
             "<p>Система конца: смерть как персонаж правил, а не экран game over.</p>"),
        ],
    ),
    (
        "greek",
        "Греческие",
        "Олимп, чудовища героев и наказания, которые учат мере.",
        [
            ("minotaur", "Минотавр", "Зверь лабиринта, человек и бык.",
             "<p>Босс = геометрия: лабиринт — его оружие, не декорация.</p>"),
            ("medusa", "Медуза", "Взгляд обращает в камень.",
             "<p>Line of sight как смертельный ресурс. Зеркала и отражения — контрплей.</p>"),
            ("hydra", "Гидра", "Рубленые головы плодят новых.",
             "<p>Анти-«бей сильнее»: нужен контроль размножения угрозы.</p>"),
            ("cyclops", "Циклоп", "Одноглазый великан, грубая сила и слепота.",
             "<p>Слабое место очевидно и опасно. Стелс против силы.</p>"),
            ("cerberus", "Цербер", "Трёхглавый страж врат.",
             "<p>Несколько независимых вниманий на одном теле.</p>"),
            ("siren", "Сирена", "Песня сводит с курса корабли.",
             "<p>Аудио-дебафф маршрута. Заткнуть уши = принять другое ограничение.</p>"),
            ("chimera", "Химера", "Составное тело, несколько типов атак.",
             "<p>Фазы в одном силуэте: огонь, укус, яд читаются разными телеграфами.</p>"),
            ("harpy", "Гарпия", "Крылатая хищница, крадёт и терзает.",
             "<p>Вертикальная угроза: сносит ресурсы с открытых палуб.</p>"),
            ("pegasus", "Пегас", "Крылатый конь, дар и испытание.",
             "<p>Транспорт как награда за подвиг, а не магазинный маунт.</p>"),
            ("sphinx", "Сфинкс", "Загадка или смерть.",
             "<p>Бой словом: провал загадки включает бой / успех открывает врата.</p>"),
            ("prometheus", "Прометей", "Дар огня и вечная цена.",
             "<p>Нарративный перманент: знание цивилизации ценой личного штрафа.</p>"),
            ("nemesis", "Немезида", "Возмездие за превышение меры.",
             "<p>Система анти-хаба: чем больше hubris, тем жёстче ответ мира.</p>"),
        ],
    ),
    (
        "norse",
        "Скандинавские",
        "Ётуны, валькирии и твари края мира — конец уже встроен в миф.",
        [
            ("fenrir", "Фенрир", "Волк, которому суждено рвать цепи и богов.",
             "<p>Отложенная катастрофа: чем дольше держишь, тем страшнее финал.</p>"),
            ("jormungandr", "Ёрмунганд", "Змей, опоясывающий мир.",
             "<p>Граница карты — живое существо. Край света кусает сам себя.</p>"),
            ("hel", "Хель", "Хозяйка мёртвых, половина живого/мёртвого.",
             "<p>Двойной визуальный язык тела. Правление зоной не-жизни.</p>"),
            ("valkyrie", "Валькирия", "Выбирает павших для залов войны.",
             "<p>Мета-награда за достойную смерть: перманент со смыслом.</p>"),
            ("troll", "Тролль", "Сила камня, слабость света.",
             "<p>Суточный контрплей: дотянуть до рассвета.</p>"),
            ("draugr", "Драугр", "Могильный мертвец, охраняет курган.",
             "<p>Босс гробницы с памятью жадности живых.</p>"),
            ("kraken", "Кракен", "Глубинная тварь против флота.",
             "<p>Арена = палуба. Щупальца ломают геометрию корабля.</p>"),
            ("nidhogg", "Ниджхёгг", "Грызёт корни мирового древа.",
             "<p>Враг мета-прогресса: грызёт «корни» сезона/древа талантов.</p>"),
            ("ratatoskr", "Рататоск", "Белка-вестник по стволу мира.",
             "<p>Система слухов: сообщения искажаются по пути.</p>"),
            ("sleipnir", "Слейпнир", "Восьминогий конь между мирами.",
             "<p>Транспорт через слои карты / планы реальности.</p>"),
            ("surtr", "Сурт", "Огненный великан конца времён.",
             "<p>Финал сезона как предсказанный пожар карты.</p>"),
            ("hugin-munin", "Хугин и Мунин", "Вороны мысли и памяти.",
             "<p>Два скаута с разными типами данных для игрока-правителя.</p>"),
        ],
    ),
    (
        "egyptian",
        "Египетские",
        "Боги с головами зверей, суд сердца и стражи гробниц.",
        [
            ("anubis", "Анубис", "Страж перехода и веса сердца.",
             "<p>Суд как механика конца: инвентарь дел важнее инвентаря мечей.</p>"),
            ("bastet", "Баст", "Кошачья защита дома и радости.",
             "<p>Бафф уюта/домашней зоны против чумы и хаоса.</p>"),
            ("sobek", "Собек", "Крокодил силы и воды.",
             "<p>Амфибия-угроза: берег не безопасен.</p>"),
            ("ra", "Ра", "Солнечный путь по небу и подземному миру.",
             "<p>Суточный цикл как данж: день — одно правило, ночь — другое.</p>"),
            ("set", "Сет", "Хаос пустыни и буря.",
             "<p>Анти-порядок: ломает формации и союзы.</p>"),
            ("horus", "Гор", "Око, власть и месть за отца.",
             "<p>Утрата/возврат зрения как сюжетный квест силы.</p>"),
            ("ammit", "Аммит", "Пожиратель недостойных сердец.",
             "<p>Fail-state суда: не game over экран, а съеденный прогресс морали.</p>"),
            ("sphinx-eg", "Сфинкс египетский", "Страж с телом льва и загадкой власти.",
             "<p>Врата знания у пирамид и царских дорог.</p>"),
            ("apep", "Апоп", "Змей тьмы против солнечной ладьи.",
             "<p>Ночной рейд: отбить путь света.</p>"),
            ("thoth", "Тот", "Письмо, луна и учёт магии.",
             "<p>Система знаний: заклинания как записанные долги.</p>"),
            ("sekhmet", "Сехмет", "Львиный гнев чумы и войны.",
             "<p>Эскалация ярости, которую трудно остановить без ритуала.</p>"),
            ("osiris", "Осирис", "Смерть и возрождение царя.",
             "<p>Цикл перманента/возрождения с потерей цельности.</p>"),
        ],
    ),
    (
        "chinese",
        "Китайские",
        "Драконы сил стихий, лисы-духи и стражи сторон света.",
        [
            ("long", "Лун", "Дракон дождя и императорской силы.",
             "<p>Не европейский хоардер: контроль погоды и рек как ресурс фракции.</p>"),
            ("huli-jing", "Хули-цзин", "Лиса-дух, очарование и опасные сделки.",
             "<p>Сосед кицунэ: социальные дебаффы через красоту.</p>"),
            ("qilin", "Цилинь", "Доброе знамение, появляется к справедливым временам.",
             "<p>Редкий спавн при высоком «порядке» мира.</p>"),
            ("nian", "Нянь", "Тварь, которую гонят шумом и красным.",
             "<p>Сезонная угроза: ритуал шума/цвета как защита деревни.</p>"),
            ("jiangshi", "Цзянши", "Прыгающий мертвец, боится символов.",
             "<p>Контроль движения: прыжки-атаки, слабость к бумажным талисманам.</p>"),
            ("xuanwu", "Сюаньу", "Черепаха-змея севера.",
             "<p>Страж стороны света: бафф защиты региона.</p>"),
            ("zhuque", "Чжуцюэ", "Красная птица юга.",
             "<p>Огненный страж карты, сезонный цикл.</p>"),
            ("baihu", "Байху", "Белый тигр запада.",
             "<p>Металл и война как региональный модификатор.</p>"),
            ("qinglong", "Цинлун", "Лазурный дракон востока.",
             "<p>Рост и дерево: бонус к восстановлению зоны.</p>"),
            ("mogui", "Могой", "Демон-искуситель желаний.",
             "<p>Сделка: сила сейчас, порча кармы/метки позже.</p>"),
            ("sun-wukong", "Сунь Укун", "Царь обезьян, посох и 72 превращения.",
             "<p>Смена форм + оружие-размер. Хаос против небесной бюрократии.</p>"),
            ("ne-zha", "Назха", "Юный бог лотоса, колёса огня.",
             "<p>Детский герой с взрослой ставкой бунта.</p>"),
        ],
    ),
    (
        "celtic",
        "Кельтские",
        "Фейри, барды и существа холмов, где время течёт иначе.",
        [
            ("banshee", "Банши", "Вопль предупреждает о смерти рода.",
             "<p>Аудио-предсказание fail-state союзника.</p>"),
            ("pooka", "Пука", "Оборотень-трюкач на дорогах.",
             "<p>Рандомный компаньон: то конь, то козёл, то беда.</p>"),
            ("dullahan", "Дуллахан", "Всадник без головы, несёт её под мышкой.",
             "<p>Имя жертвы на языке — маркер приговора.</p>"),
            ("selkie", "Селки", "Тюленья кожа, жизнь между морем и берегом.",
             "<p>Снятие шкуры = плен формы. Инвентарный квест свободы.</p>"),
            ("kelpie", "Келпи", "Водяной конь, утаскивает в омут.",
             "<p>Маунт-ловушка у воды.</p>"),
            ("morrigan", "Морриган", "Богиня битвы и воронья весть.",
             "<p>Смена облика ворона + бафф/дебафф поля боя.</p>"),
            ("green-man", "Зелёный человек", "Лицо листвы, цикл роста.",
             "<p>Сезонный страж леса, не босс-лут.</p>"),
            ("tir-na-nog", "Житель Тир на Ног", "Гость страны вечной молодости.",
             "<p>Искажение времени: час там — годы снаружи.</p>"),
            ("bean-tighe", "Бан-ти", "Домашняя фея очага.",
             "<p>Сосед домового: уют как система баффов.</p>"),
            ("fir-bolg", "Фир Болг", "Древний народ холмов и камня.",
             "<p>Фракция «предшественников» с другой технологией магии.</p>"),
            ("cu-sidhe", "Ку Ших", "Эльфийский пёс, лай считает ночи до смерти.",
             "<p>Таймер судьбы через звук.</p>"),
            ("leprechaun", "Лепрекон", "Клад и сделки на грани обмана.",
             "<p>Экономика трюка: поймал — торгуйся, упустил — смех.</p>"),
        ],
    ),
    (
        "mesoamerican",
        "Мезоамериканские",
        "Пернатые змеи, ягуары ночи и долги крови перед космосом.",
        [
            ("quetzalcoatl", "Кетцалькоатль", "Пернатый змей знания и ветра.",
             "<p>Дар цивилизации ценой ритуала порядка.</p>"),
            ("tezdcatlipoca", "Тескатлипока", "Дымное зеркало, судьба и ночь.",
             "<p>Скрытая информация через зеркала и обман.</p>"),
            ("ahuizotl", "Ауисотль", "Водяная тварь с рукой на хвосте.",
             "<p>Хватает с берега. Геометрия угрозы неочевидна.</p>"),
            ("alux", "Алуш", "Маленький страж полей майя.",
             "<p>Домовой полей: урожай бафф/штраф.</p>"),
            ("camazotz", "Камасотц", "Летучая мышь тьмы и жертвы.",
             "<p>Пещерный босс, свет как ресурс.</p>"),
            ("xolotl", "Шолотль", "Пёс-проводник мёртвых.",
             "<p>Эскорт души через подземный слой карты.</p>"),
            ("jaguar-spirit", "Дух ягуара", "Ночной охотник-воин.",
             "<p>Стелс-форма элиты: ночь открывает другой класс.</p>"),
            ("cipactli", "Сипактли", "Первоземная тварь-крокодил.",
             "<p>Мир построен на теле чудовища: данж = анатомия космоса.</p>"),
            ("itzpapalotl", "Ицпапалотль", "Обсидиановая бабочка, воительница.",
             "<p>Красота + режущий край. Арена из обсидиана.</p>"),
            ("huehuecoyotl", "Уэуэкойотль", "Старый койот, трюки и музыка.",
             "<p>Хаос вечеринки: ломает серьёзные планы игроков.</p>"),
            ("chaneque", "Чанеке", "Лесные духи, крадут детей и путают тропы.",
             "<p>Потеря компаса + кража ресурса.</p>"),
            ("nahual", "Нагваль", "Оборотень-тональ, зверь-судьба человека.",
             "<p>Связь игрока с тотемным животным как класс.</p>"),
        ],
    ),
]


CSS = """
:root{--ink:#1a1714;--muted:#6a5e52;--paper:#f3efe6;--card:#fffaf2;--line:#d7cfc2;--accent:#7a3e1d;--spot:#2f5d50;--serif:Georgia,"Iowan Old Style",serif;--sans:"Segoe UI",sans-serif}
*{box-sizing:border-box}body{margin:0;color:var(--ink);font:16px/1.55 var(--sans);background:radial-gradient(1000px 480px at 8% -8%,#e8dcc8,transparent 50%),linear-gradient(180deg,#ebe4d6,var(--paper));min-height:100vh}
.top,.wrap,.foot{width:min(980px,calc(100% - 2rem));margin-inline:auto}
.top{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;align-items:baseline;padding:1.2rem 0 .6rem}
.brand{font-family:var(--serif);font-size:1.5rem;font-weight:700;color:var(--ink);text-decoration:none}
.net-nav{font-size:.86rem;color:var(--muted);line-height:1.6}.net-nav a{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent}
.net-nav a:hover,.net-nav a.is-current{border-bottom-color:var(--accent);color:var(--accent)}
.hero{padding:1.2rem 0 1.4rem}.hero h1{font-family:var(--serif);font-size:clamp(2rem,4vw,2.8rem);margin:0 0 .6rem;letter-spacing:-.03em}
.hero p{margin:0;color:var(--muted);max-width:42rem}
.chips{display:flex;flex-wrap:wrap;gap:.45rem;margin:1rem 0 1.4rem}
.chip{display:inline-flex;padding:.35rem .7rem;border:1px solid var(--line);border-radius:999px;background:var(--card);text-decoration:none;color:var(--ink);font-size:.88rem}
.chip.is-on{background:var(--accent);color:#fff;border-color:var(--accent)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:.85rem;margin:0 0 2rem}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:1rem 1.05rem;text-decoration:none;color:inherit}
.card h3{font-family:var(--serif);margin:.15rem 0 .4rem;font-size:1.15rem}
.card p{margin:0;color:var(--muted);font-size:.93rem}
.kicker{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;color:var(--spot);font-weight:700}
.article{max-width:40rem}.article h1{font-family:var(--serif);font-size:clamp(1.8rem,3vw,2.4rem)}
.lede{color:var(--muted);font-size:1.08rem}
.rail{display:grid;grid-template-columns:auto 1fr auto;gap:.4rem;align-items:center;margin:1rem 0 1.5rem}
.rail-track{display:flex;gap:.8rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:.2rem .1rem .6rem;scrollbar-width:thin}
.rail-card{flex:0 0 min(240px,75vw);scroll-snap-align:start;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:.85rem 1rem;text-decoration:none;color:inherit}
.lab{margin:1rem 0 1.6rem;padding:1rem;border:1px solid var(--line);border-radius:12px;background:rgba(255,250,242,.7)}
.foot{padding:1.5rem 0 2.2rem;color:var(--muted);font-size:.9rem}.foot a{color:var(--ink)}
"""

JS = r"""
(function(){
  document.querySelectorAll('[data-slider]').forEach(root=>{
    const track=root.querySelector('[data-track]');
    const prev=root.querySelector('[data-prev]');
    const next=root.querySelector('[data-next]');
    if(!track) return;
    const step=()=>Math.min(track.clientWidth*0.85,320);
    if(prev) prev.onclick=()=>track.scrollBy({left:-step(),behavior:'smooth'});
    if(next) next.onclick=()=>track.scrollBy({left:step(),behavior:'smooth'});
  });
})();
"""


def load_map() -> dict:
    return json.loads(MAP_PATH.read_text(encoding="utf-8"))


def url_for(map_data: dict, site_id: str) -> str:
    node = {s["id"]: s for s in map_data["sites"]}.get(site_id)
    if site_id == "library":
        node = map_data["hub"]
    if site_id == "mythos":
        # may be injected
        for s in map_data["sites"]:
            if s["id"] == "mythos":
                node = s
                break
    key = {"local": "local_url", "pages": "pages_url", "prod": "prod_url"}.get(MODE, "local_url")
    return (node or {}).get(key) or "#"


def ensure_mythos_in_map(map_data: dict) -> dict:
    if any(s["id"] == "mythos" for s in map_data["sites"]):
        return map_data
    map_data["sites"].append(
        {
            "id": "mythos",
            "name_en": "Mythos Bestiary",
            "name_ru": "Глоссарий мифов",
            "kind": "glossary",
            "tagline_en": "Creatures by culture — Slavic, Japanese, Greek and more.",
            "tagline_ru": "Существа по культурам: славянские, японские, греческие и другие.",
            "path": "/network/mythos/",
            "local_url": "http://127.0.0.1:8000/network/mythos/",
            "prod_url": "https://mechanics-mythos.onrender.com/",
            "pages_url": "https://joo231.github.io/mechanics-library/mythos/",
        }
    )
    MAP_PATH.write_text(json.dumps(map_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return map_data


def network_nav(map_data: dict, current: str) -> str:
    items = [("library", map_data["hub"]["name_ru"])] + [(s["id"], s["name_ru"]) for s in map_data["sites"]]
    links = []
    for sid, label in items:
        cls = ' class="is-current"' if sid == current else ""
        href = url_for(map_data, sid)
        links.append(f'<a href="{href}"{cls}>{label}</a>')
    return '<nav class="net-nav">' + " · ".join(links) + "</nav>"


def shell(map_data: dict, title: str, desc: str, body: str, canonical: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="stylesheet" href="site.css">
<script defer src="site.js"></script>
</head>
<body>
<header class="top">
  <a class="brand" href="index.html">Глоссарий мифов</a>
  {network_nav(map_data, "mythos")}
</header>
<main class="wrap">
{body}
</main>
<footer class="foot">
  <p>Часть сети <a href="{url_for(map_data, "library")}">Библиотеки механик</a>. Обновлено {TODAY}.</p>
</footer>
</body>
</html>
"""


def main() -> None:
    map_data = ensure_mythos_in_map(load_map())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "site.css").write_text(CSS, encoding="utf-8")
    (OUT / "site.js").write_text(JS, encoding="utf-8")

    total = sum(len(c[3]) for c in CULTURES)
    chips = "".join(
        f'<a class="chip" href="{cid}.html">{title}</a>' for cid, title, _, _ in CULTURES
    )
    rail_cards = []
    for cid, title, tagline, entries in CULTURES:
        rail_cards.append(
            f'<a class="rail-card" href="{cid}.html"><div class="kicker">{len(entries)} статей</div><h3>{title}</h3><p>{tagline}</p></a>'
        )
    # featured creatures
    feat = []
    for cid, _, _, entries in CULTURES:
        for slug, name, one, _ in entries[:2]:
            feat.append(
                f'<a class="card" href="{cid}/{slug}.html"><div class="kicker">{cid}</div><h3>{name}</h3><p>{one}</p></a>'
            )

    index_body = f"""
<section class="hero">
  <h1>Глоссарий мифических существ</h1>
  <p>Плотное наполнение по культурам: кто это, чем опасен/важен и как звучит как игровая механика. {total} статей.</p>
</section>
<div class="chips">{chips}</div>
<section class="lab" data-slider>
  <h2>Культуры</h2>
  <div class="rail">
    <button type="button" data-prev>←</button>
    <div class="rail-track" data-track>{''.join(rail_cards)}</div>
    <button type="button" data-next>→</button>
  </div>
</section>
<h2>Из глоссария</h2>
<div class="grid">{''.join(feat)}</div>
"""
    base = url_for(map_data, "mythos")
    (OUT / "index.html").write_text(
        shell(map_data, "Глоссарий мифов", "Мифические существа по культурам", index_body, base),
        encoding="utf-8",
    )

    urls = [base]
    for cid, title, tagline, entries in CULTURES:
        culture_dir = OUT / cid
        culture_dir.mkdir(parents=True, exist_ok=True)
        # copy css/js refs use ../
        cards = "".join(
            f'<a class="card" href="{slug}.html"><div class="kicker">{title}</div><h3>{name}</h3><p>{one}</p></a>'
            for slug, name, one, _ in entries
        )
        cbody = f"""
<p class="kicker"><a href="../index.html">← Глоссарий</a></p>
<section class="hero"><h1>{title}</h1><p>{tagline}</p></section>
<div class="grid">{cards}</div>
"""
        # culture pages need own shell with relative assets — write simpler relative paths
        c_html = f"""<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Глоссарий мифов</title>
<meta name="description" content="{tagline}">
<link rel="stylesheet" href="../site.css"><script defer src="../site.js"></script></head>
<body>
<header class="top"><a class="brand" href="../index.html">Глоссарий мифов</a>{network_nav(map_data, "mythos")}</header>
<main class="wrap">{cbody}</main>
<footer class="foot"><p><a href="{url_for(map_data, "library")}">Библиотека механик</a></p></footer>
</body></html>
"""
        (OUT / f"{cid}.html").write_text(c_html, encoding="utf-8")
        urls.append(f"{base}{cid}.html")

        for slug, name, one, body in entries:
            art = f"""<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} — {title}</title>
<meta name="description" content="{one}">
<link rel="stylesheet" href="../site.css"></head>
<body>
<header class="top"><a class="brand" href="../index.html">Глоссарий мифов</a></header>
<main class="wrap">
<article class="article">
  <p class="kicker"><a href="../{cid}.html">← {title}</a></p>
  <h1>{name}</h1>
  <p class="lede">{one}</p>
  {body}
  <p>См. также другие статьи раздела <a href="../{cid}.html">{title}</a>.</p>
</article>
</main>
</body></html>
"""
            (culture_dir / f"{slug}.html").write_text(art, encoding="utf-8")
            urls.append(f"{base}{cid}/{slug}.html")

    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(f"<url><loc>{u}</loc></url>" for u in urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    (OUT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n", encoding="utf-8"
    )

    # Mirror to docs
    if DOCS.exists():
        import shutil

        shutil.rmtree(DOCS)
    import shutil

    shutil.copytree(OUT, DOCS)

    # Patch hub index
    hub = ROOT / "docs" / "index.html"
    if hub.exists():
        text = hub.read_text(encoding="utf-8")
        if 'href="mythos/"' not in text:
            text = text.replace(
                '<a class="card" href="workshop/">',
                '<a class="card" href="mythos/"><strong>Глоссарий мифов</strong><span>Существа по культурам: славянские, японские, греческие…</span></a>\n    <a class="card" href="workshop/">',
                1,
            )
            hub.write_text(text, encoding="utf-8")

    print(f"mythos: {total} creatures, {len(CULTURES)} cultures -> {OUT} & {DOCS}")


if __name__ == "__main__":
    main()
