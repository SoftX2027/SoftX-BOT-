from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

import app.keyboyards as kb

router = Router()

#Старт!!!
@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.reply(text='SoftX | СофтХ ⚙️ \n ✅Добро Пожаловать‼️ \n 📚Ты обратился к верному помощнику который поможет тебе с выбором пк железа или ноутбука👋', reply_markup=kb.Rip)
    await message.delete()

@router.callback_query(F.data =='Rik')
async def Rik(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Теперь выбор идеального ноутбука или процессора стал проще благодаря нашему универсальному боту-эксперту❗', reply_markup=kb.main)
    await callback.message.delete()

#Описание!!!
@router.callback_query(F.data == 'description')
async def description(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🤖Универсальный бот показывает характеристики любых процессоров и ноутбуков, сравнивает цены среди магазинов и подсказывает, где купить аналогичную технику значительно дешевле‼️', reply_markup=kb.Nect)
    await callback.message.delete()

@router.callback_query(F.data =='desc')
async def desc(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🗒️Основные возможности SoftX \n 1. Процессоры (CPU) \n SoftX предоставляет подробную информацию о процессорах Intel и AMD: \n - Название и поколение процессора. \n - Количество ядер и потоков. \n - Тактовая частота и частота Boost. \n - Объём кэш-памяти. \n - Техпроцесс и энергопотребление (TDP). \n - Сокет и поддерживаемая память. \n  \n 2. Видеокарты (GPU) \n Бот позволяет узнать характеристики видеокарт NVIDIA: \n - Объём видеопамяти (VRAM). \n - Тип и разрядность памяти. \n - Частота графического процессора. \n - Количество вычислительных блоков. \n - Энергопотребление. \n - Поддерживаемые технологии и интерфейсы. \n \n 3. Ноутбуки \n SoftX помогает ознакомиться с характеристиками ноутбуков различных производителей: \n - Модель и производитель. \n - Процессор и видеокарта. \n - Объём оперативной памяти. \n - Диагональ и разрешение экрана. \n - Тип накопителя и его объём. \n - Ёмкость аккумулятора и особенности устройства. \n  \n 4. Оперативная память (RAM) \n Бот предоставляет сведения о модулях оперативной памяти: \n - Тип памяти DDR4 и DDR5. \n - Объём модулей. \n - Рабочая частота. \n - Пропускная способность. \n - Тайминги (CL). \n - Форм-фактор DIMM и SO-DIMM. \n \n Дополнительные возможности \n Помимо получения характеристик, SoftX может стать удобным помощником при выборе компьютерного оборудования. \n - Быстрый поиск — получение информации по названию модели. \n - Сравнение характеристик — возможность оценить различия между устройствами. \n - Удобная навигация — разделение оборудования по категориям. \n - Актуальная информация — возможность знакомиться с характеристиками современных комплектующих. \n - Доступность — получение технической информации в одном месте без необходимости самостоятельно искать её на разных сайтах. \n  \n Для кого предназначен SoftX? \n Бот будет полезен: \n - Геймерам, подбирающим комплектующие для игр. \n - Пользователям, собирающим собственный компьютер. \n - Покупателям, выбирающим ноутбук. \n - Компьютерным энтузиастам. \n - Начинающим пользователям, изучающим характеристики техники.', reply_markup=kb.Nect2)
    await callback.message.delete()

#Обновления!!!
@router.callback_query(F.data == 'update')
async def update(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Версия 1.19.0‼️ \n ⚠️Изменения: \n 1.Добавили новую функцию сравнения для видеокарт и оперативной памяти (⚠️Пока в разработке‼️). \n 2.Открыли и закончили полностью линейку RTX. \n 3.Полностью переработали и убрали главное меню из раздела «Обновления». Теперь в разделе «Обновления» будет новая дополнительная функция, а в разделе «Описание» — только кнопка «Назад».', reply_markup=kb.Dop)
    await callback.message.delete()

@router.callback_query(F.data == 'Dop_Update')
async def Dop_Update(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='➕Дополнение: \n 1.Выйдет доработка которой очень не хватало это полное разъяснение, что конкретно умеет и может данный бот. \n 2.Увы реализовать пропадание кнопки не получилось так что добавляю просто обычный раздел "Прайс заказа бота".', reply_markup=kb.Nekt)
    await callback.message.delete()

@router.callback_query(F.data == 'Review')
async def Review(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='📋Пишите свои отзывы о боте❗ \n https://t.me/+2atHxTvHUtE3ZjFi' , reply_markup=kb.Opit)
    await callback.message.delete()

@router.callback_query(F.data == 'Networks')
async def Networks(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🌐Здесь представленны мои Соц Сети❗', reply_markup=kb.Net)
    await callback.message.delete()

@router.callback_query(F.data == 'Prise')
async def Prise(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='👋 Привет! \n \n Если вы впервые заглянули в мой профиль — немного расскажу о себе. Я занимаюсь разработкой текстовых ботов и создаю решения под индивидуальные задачи. В дальнейшем планирую также заняться разработкой собственных сайтов. \n На данный момент я предлагаю услуги по созданию и настройке ботов. Ниже вы можете ознакомиться с актуальным прайсом и дополнительными услугами. \n \n 💰 Стоимость разработки \n \n 🟢 Бот низкой сложности — 3500 ₽ \n Подходит для простых задач и небольшого количества функций. \n \n  Оплата: \n - 1750 ₽ — первый платёж перед началом работы; \n - 1750 ₽ — второй платёж после завершения разработки. \n  \n 🟡 Бот средней сложности — 5000 ₽ \n Подходит для проектов со средним количеством функций и более детальным оформлением. \n \n Оплата: \n - 2500 ₽ — первый платёж; \n - 2500 ₽ — второй платёж после завершения работы. \n \n 🔴 Бот высокой сложности — 6400 ₽ \n Подходит для масштабных проектов с большим количеством функций и полноценным оформлением. \n \n Оплата: \n - 3200 ₽ — первый платёж; \n - 3200 ₽ — второй платёж после завершения работы. \n \n ➕ Дополнительные услуги \n При заказе дополнительных услуг их стоимость прибавляется к базовой цене разработки. \n \n Пример: \n Бот средней сложности — 5000 ₽ + сервер на неделю — 200 ₽ = 5200 ₽. \n \n В таком случае оплата делится на две равные части: \n - 2600 ₽ — первый платёж; \n - 2600 ₽ — после завершения работы. \n \n 🖥️ Сервер \n - На 1 день — 50 ₽ \n - На 1 неделю — 200 ₽ \n - На 1 месяц — 1200 ₽ \n \n 🛠️ Поддержка \n - На 1 неделю — 300 ₽ \n - На 1 месяц — 1300 ₽ \n - На 3 месяца — 3900 ₽ \n \n 📋 Что входит в разработку? \n 🟢 Низкая сложность \n Простой бот с минимальным набором функционала. В нём размещается только основная необходимая информация без большого количества дополнительных возможностей. \n 🟡 Средняя сложность \n Бот с расширенным функционалом и более подробным оформлением. Добавляется больше возможностей, а внешний вид прорабатывается настолько, насколько позволяет выбранный формат проекта. \n 🔴 Высокая сложность \n Полноценный бот с большим количеством функций, расширенными возможностями и детально проработанным оформлением. При необходимости могут использоваться дополнительные функции и сервисы. \n \n ⚠️ Важные ограничения \n Заказы, связанные с криминальной деятельностью или другими незаконными целями, не принимаются. \n Также я не разрабатываю ботов, предназначенных для распространения: \n - террористических материалов; \n - экстремистских материалов; \n - незаконного сексуального контента; \n - материалов с наготой, если их распространение нарушает применимое законодательство. \n \n Подобные заказы будут отклонены без возможности выполнения.', reply_markup=kb.Nect3)
    await callback.message.delete()


#Категория 1
@router.callback_query(F.data == 'Vcat')
async def Vcat(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Выберите категорию‼️', reply_markup=kb.Category)
    await callback.message.delete()

#Категория 2
@router.callback_query(F.data == 'Vcit')
async def Vcit(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Выберите категорию‼️',reply_markup=kb.Categore)
    await callback.message.delete()

#Сравнение
@router.callback_query(F.data == 'no')
async def no(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='', reply_markup=kb.Srav)
    await callback.message.delete()

@router.callback_query(F.data == '')
async def no(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='')
    await callback.message.delete()


#Видеокарты
@router.callback_query(F.data == 'Vid')
async def Vid(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='⚙️Здесь представленны видеокарты серии Nvidia GeForce GTX-RTX❗', reply_markup=kb.Fors)
    await callback.message.delete()


@router.callback_query(F.data == 'GTX')
async def GTX(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='📼Здесь представленны видеокарты линеки GTX❗', reply_markup=kb.Cards)
    await callback.message.delete()

@router.callback_query(F.data == 'Gt1060')
async def Gt1060(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅GeForce GTX 1060 \n Количество потоковых процессоров 1280 \n Частота ядра 1506 МГц \n Частота в режиме Boost 1709 МГц \n Количество транзисторов 4,400 млн \n Технологический процесс 16 нм \n Энергопотребление (TDP) 120 Вт \n Скорость текстурирования 136.7 \n Производительность с плавающей точкой 4.375 TFLOPS \n ROPs 48 \n TMUs 80 \n L1 Cache 480 Кб \n L2 Cache 1536 Кб \n ⚠️Форм-фактор и совместимость‼️ \n Интерфейс PCIe 3.0 x16 \n Длина 250 мм \n Толщина 2 слота \n Дополнительные разъемы питания 1x 6-pin \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cards)
    await callback.message.delete()

@router.callback_query(F.data == 'Gt1050')
async def Gt1050(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅GeForce GTX 1050 \n Количество потоковых процессоров 640 \n Частота ядра 1290 МГц \n Частота в режиме Boost 1392 МГц \n Количество транзисторов 3,300 млн \n Технологический процесс 14 нм \n Энергопотребление (TDP) 75 Вт \n Максимальная температура 97 °C \n Скорость текстурирования 58.20 \n Производительность с плавающей точкой 1.862 TFLOPS \n ROPs 32 \n TMUs 40 \n L1 Cache 240 Кб \n L2 Cache 1024 Кб \n ⚠️Форм-фактор и совместимость‼️ \n Шина PCIe 3.0 \n Интерфейс PCIe 3.0 x16 \n Длина 145 мм \n Высота 11.1 см \n Толщина 2 слота \n Рекомендованный блок питания 300 Ватт \n Дополнительные разъемы питания нет \n Поддержка SLI - \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.GT1)
    await callback.message.delete()

@router.callback_query(F.data == 'G1')
async def G1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅GeForce GTX 1050 Ti \n Количество потоковых процессоров 768 \n Частота ядра 1291 МГц \n Частота в режиме Boost 1392 МГц \n Количество транзисторов 3,300 млн \n Технологический процесс 14 нм \n Энергопотребление (TDP) 75 Вт \n Максимальная температура 97 °C \n Скорость текстурирования 66.82 \n Производительность с плавающей точкой	2.138 TFLOPS \n ROPs 32 \n TMUs	48 \n L1 Cache 288 Кб \n L2 Cache 1024 Кб \n ⚠️Форм-фактор и совместимость‼️ \n Интерфейс PCIe 3.0 x16 \n Длина 145 мм \n Толщина 2 слота \n Дополнительные разъемы питания	нет \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cards)
    await callback.message.delete()

@router.callback_query(F.data == 'Gt1070')
async def Gt1070(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅GeForce GTX 1070 \n Количество потоковых процессоров 1920 \n Частота ядра 1506 МГц \n Частота в режиме Boost 1683 МГц \n Количество транзисторов 7,200 млн \n Технологический процесс 16 нм \n Энергопотребление (TDP) 150 Вт \n Максимальная температура 94 °C \n Скорость текстурирования 202.0 \n Производительность с плавающей точкой 6.463 TFLOPS \n ROPs	64 \n TMUs 120 \n L1 Cache 720 Кб \n L2 Cache 2 Мб \n ⚠️Форм-фактор и совместимость‼️ \n Шина PCIe 3.0 \n Интерфейс PCIe 3.0 x16 \n Длина 267 мм \n Высота 11.1 см \n Толщина 2 слота \n Рекомендованный блок питания 500 Ватт \n Дополнительные разъемы питания 1x 8-pin \n Поддержка SLI + \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.GT2)
    await callback.message.delete()

@router.callback_query(F.data == 'G2')
async def G2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅GeForce GTX 1070 Ti \n Количество потоковых процессоров 2432 \n Частота ядра 1607 МГц \n Частота в режиме Boost 1683 МГц \n Количество транзисторов 7,200 млн \n Технологический процесс 16 нм \n Энергопотребление (TDP) 180 Вт \n Скорость текстурирования 255.8 \n Производительность с плавающей точкой 8.186 TFLOPS \n ROPs 64 \n TMUs 152 \n L1 Cache 912 Кб \n L2 Cache 2 Мб \n ⚠️Форм-фактор и совместимость‼️ \n Интерфейс PCIe 3.0 x16 \n Длина 267 мм \n Толщина 2 слота \n Дополнительные разъемы питания 1x 8-pin \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cards)
    await callback.message.delete()

@router.callback_query(F.data == 'Gt1080')
async def Gt1080(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅GeForce GTX 1080 \n Количество потоковых процессоров 2560 \n Частота ядра 1506 МГц \n Частота в режиме Boost 1728 МГц \n Количество транзисторов 7,200 млн \n Технологический процесс 16 нм \n Энергопотребление (TDP) 180 Вт \n Максимальная температура 94 °C \n Скорость текстурирования 234.0 \n Производительность с плавающей точкой 7.488 TFLOPS \n ROPs 64 \n TMUs 120 \n L1 Cache 720 Кб \n L2 Cache 2 Мб \n ⚠️Форм-фактор и совместимость‼️ \n Шина PCIe 3.0 \n Интерфейс PCIe 3.0 x16 \n Длина 267 мм \n Высота 11.1 см \n Толщина 2 слота \n Рекомендованный блок питания 500 Ватт \n Дополнительные разъемы питания 1x 8-pin \n Поддержка SLI + \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.GT3)
    await callback.message.delete()

@router.callback_query(F.data == 'G3')
async def G3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅GeForce GTX 1080 Ti \n Количество потоковых процессоров 3584 \n Частота ядра 1481 МГц \n Частота в режиме Boost 1683 МГц \n Количество транзисторов 7,200 млн \n Технологический процесс 16 нм \n Энергопотребление (TDP) 180 Вт \n Скорость текстурирования 255.8 \n Производительность с плавающей точкой 8.186 TFLOPS \n ROPs 64 \n TMUs 152 \n L1 Cache 912 Кб \n L2 Cache 2 Мб \n ⚠️Форм-фактор и совместимость‼️ \n Интерфейс PCIe 3.0 x16 \n Длина 267 мм \n Толщина 2 слота \n Дополнительные разъемы питания 1x 8-pin \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Vcup)
    await callback.message.delete()


@router.callback_query(F.data == 'RTX')
async def RTX(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='📼Здесь будут представленны видокарты серии RTX 2060+Ti, 3060+Ti, 4060+Ti, 5060+Ti ‼️', reply_markup=kb.CardsT)
    await callback.message.delete()

@router.callback_query(F.data == 'R2060')
async def R2060(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Параметр: RTX 2060 6 GB \n Архитектура: Turing \n Видеопамять: 6 ГБ GDDR6 \n Шина памяти: 192 бит \n Пропускная способность: 336 ГБ/с \n CUDA-ядра: 1920 \n Базовая частота: 1365 МГц \n Boost-частота: 1680 МГц \n Энергопотребление: 160 Вт \n Интерфейс: PCIe 3.0 x16 \n Трассировка лучей: Да \n DLSS: Да \n Рекомендуемый блок питания: 500 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr1)
    await callback.message.delete()

    @router.callback_query(F.data == 'R2060S')
    async def R2060S(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='Параметр: RTX 2060 Super 8 GB \n Архитектура: Turing \n Видеопамять: 8 ГБ GDDR6 \n CUDA-ядра: 2176 \n Базовая частота: 1470 МГц \n Boost-частота: 1650 МГц \n Шина памяти: 256 бит \n Пропускная способность: 448 ГБ/с \n Энергопотребление: 175 Вт \n Интерфейс: PCIe 3.0 x16 \n Трассировка лучей: Есть \n DLSS: Есть \n Рекомендуемый блок питания: 550 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr1_1)
        await callback.message.delete()


@router.callback_query(F.data == 'R3060')
async def R3060(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 3060 \n Графический процессор: GA106 \n Техпроцесс: 8 нм \n Базовая частота: 1320 МГц \n Частота Boost: 1777 МГц \n Видеопамять: 12 ГБ GDDR6 \n Скорость памяти: 15 Гбит/с \n Интерфейс: PCIe 4.0 \n Энергопотребление: 170 Вт \n Рекомендуемый БП: 550 Вт \n Подключение питания: Обычно 1 × 8-pin \n Максимальное разрешение: 7680 × 4320 \n Технологии: Ray Tracing, DLSS, Reflex \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr2)
    await callback.message.delete()

    @router.callback_query(F.data == 'R3060T')
    async def R3060T(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 3060 Ti \n Графический процессор: GA104 \n Техпроцесс: 8 нм \n Базовая частота: 1410 МГц \n Частота Boost: 1665 МГц \n Видеопамять: 8 ГБ GDDR6 \n Шина памяти: 256 бит \n Пропускная способность: 448 ГБ/с \n Интерфейс: PCIe 4.0 \n Энергопотребление: 200 Вт \n Рекомендуемый блок питания: 600 Вт \n Трассировка лучей: Да \n DLSS: Да \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr2_1)
        await callback.message.delete()


@router.callback_query(F.data == 'R4060')
async def  R4060(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 4060 \n Графический процессор: AD107 \n Техпроцесс: 5 нм (TSMC 4N) \n Базовая частота: 1830 МГц \n Частота Boost: 2460 МГц \n Видеопамять: 8 ГБ GDDR6 \n Скорость памяти: 17 Гбит/с \n Кэш L2: 24 МБ \n Интерфейс: PCIe 4.0 x8 \n Энергопотребление: 115 Вт \n Рекомендуемый блок питания: 550 Вт \n Разъём питания: Обычно 1 × 8-pin \n Трассировка лучей: Да \n DLSS: DLSS 3 с генерацией кадров \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr3)
    await callback.message.delete()

    @router.callback_query(F.data == 'R4060T')
    async def R4060T(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 4060 Ti \n Графический процессор: AD106 \n Архитектура: Ada Lovelace \n Техпроцесс: TSMC 4N \n Базовая частота: 2310 МГц \n Частота Boost: 2535–2540 МГц \n Видеопамять: 8 или 16 ГБ GDDR6 \n Скорость памяти: 18 Гбит/с \n Шина памяти: 128 бит \n Кэш L2: 32 МБ \n Интерфейс: PCIe 4.0 x8 \n Энергопотребление: 160 Вт (8 ГБ), 165 Вт (16 ГБ) \n Рекомендуемый БП: 550 Вт \n Разъём питания: Обычно 1 × 8-pin \n Трассировка лучей: Да, RT-ядер 3-го поколения \n DLSS: DLSS 3 с генерацией кадров \n NVIDIA Reflex: Да \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr3_1)
        await callback.message.delete()


@router.callback_query(F.data == 'R5060')
async def R5060(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 5060 \n Архитектура: NVIDIA Blackwell \n Графический процессор: GB206 \n CUDA-ядер: 3840 \n Базовая частота: 2280 МГц \n Boost-частота: 2500 МГц \n Видеопамять: 8 ГБ GDDR7 \n Скорость памяти: 28 Гбит/с \n Шина памяти: 128 бит \n Пропускная способность: 448 ГБ/с \n Интерфейс: PCIe 5.0 x8 \n Энергопотребление: 145 Вт \n Рекомендуемый: БП 550 Вт \n Трассировка лучей: RT-ядер 4-го поколения \n DLSS: DLSS 4, Multi Frame Generation \n Кодирование видео: NVENC 9-го поколения \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr4)
    await callback.message.delete()

    @router.callback_query(F.data == 'R5060T')
    async def R5060T(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 5060 Ti \n Графический процессор: GB206 \n Архитектура: Blackwell \n Базовая частота: 2407 МГц \n Boost-частота: 2572 МГц \n Видеопамять: 8 или 16 ГБ GDDR7 \n Скорость памяти: 28 Гбит/с \n Шина памяти: 128 бит \n Кэш L2: 32 МБ \n Интерфейс: PCIe 5.0 x8 \n Энергопотребление: 180 Вт \n Рекомендуемый БП: Обычно 600 Вт \n Разъём питания: Обычно 1 × 8-pin \n Трассировка лучей: RT-ядра 4-го поколения \n Технологии: DLSS 4, Multi Frame Generation, Reflex 2 \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Cr4_1)
        await callback.message.delete()



@router.callback_query(F.data == 'RTX2')
async def RTX2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='📼Здесь будут представленны видокарты серии RTX 2070+Ti, 3070+Ti, 4070+Ti, 5070+Ti ‼️', reply_markup=kb.CardsI)
    await callback.message.delete()

@router.callback_query(F.data == 'R_2070')
async def R_2070(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 2070 \n Архитектура: Turing \n Графический процессор: TU106 \n CUDA-ядра: 2304 \n Видеопамять: 8 ГБ GDDR6 \n Шина памяти: 256 бит \n Пропускная способность: 448 ГБ/с \n Частота памяти: 14 Гбит/с \n Базовая частота GPU: 1410 МГц \n Boost-частота: 1620 МГц \n RT-ядра: 1-го поколения \n Tensor-ядра: 1-го поколения \n Интерфейс: PCI Express 3.0 x16 \n Энергопотребление (TDP): 175 Вт \n Рекомендуемый БП: От 550 Вт \n Разъёмы: Обычно HDMI 2.0b, DisplayPort 1.4; зависит от модели \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crt1)
    await callback.message.delete()

    @router.callback_query(F.data == 'R_2070S')
    async def R_2070S(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 2070 SUPER \n Архитектура: Turing \n Графический процессор: TU104 \n CUDA-ядра: 2560 \n Видеопамять: 8 ГБ GDDR6 \n Шина памяти: 256 бит \n Пропускная способность: 448 ГБ/с \n Частота памяти: 14 Гбит/с \n Базовая частота GPU: 1605 МГц \n Boost-частота: 1770 МГц \n RT-ядра: 40, 1-го поколения \n Tensor-ядра: 320, 1-го поколения \n Интерфейс: PCIe 3.0 x16 \n Энергопотребление: 215 Вт \n Рекомендуемый блок питания: От 650 Вт \n Питание: 6-pin + 8-pin у Founders Edition \n Максимальная цифровая разрешающая способность: 7680 × 4320 \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crt1_1)
        await callback.message.delete()


@router.callback_query(F.data == 'R_3070')
async def R_3070(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 3070 \n Архитектура: Ampere \n Графический процессор: GA104 \n CUDA-ядра: 5888 \n Видеопамять: 8 ГБ GDDR6 \n Шина памяти: 256 бит \n Пропускная способность: 448 ГБ/с \n Частота памяти: 14 Гбит/с \n Базовая частота: GPU 1500 МГц \n Boost-частота: 1725 МГц \n RT-ядра: 46, 2-го поколения \n Tensor-ядра: 184, 3-го поколения \n Интерфейс: PCIe 4.0 x16 \n Энергопотребление: 220 Вт \n Рекомендуемый блок питания: 650 Вт \n Питание Founders Edition: 1 × 12-pin \n Максимальное цифровое разрешение: 7680 × 4320 \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crt2)
    await callback.message.delete()

    @router.callback_query(F.data == 'R_3070T')
    async def R_3070T(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 3070 Ti \n Архитектура: Ampere \n Графический процессор: GA104 \n CUDA-ядра: 6144 \n Видеопамять: 8 ГБ GDDR6X \n Шина памяти: 256 бит \n Пропускная способность: 608 ГБ/с \n Скорость памяти: 19 Гбит/с \n Базовая частота: GPU 1575 МГц \n Boost-частота: 1770 МГц \n RT-ядра: 48, 2-го поколения \n Tensor-ядра: 192, 3-го поколения \n Интерфейс: PCIe 4.0 x16 \n Энергопотребление: 290 Вт \n Рекомендуемый блок питания: 750 Вт \n Питание Founders Edition: 1 × 12-pin \n Максимальное цифровое разрешение: 7680 × 4320', reply_markup=kb.Crt2_1)
        await callback.message.delete()


@router.callback_query(F.data == 'R_4070')
async def R_4070(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 4070 \n Архитектура: Ada Lovelace \n Графический процессор: AD104 \n CUDA-ядра: 5888 \n Видеопамять: 12 ГБ GDDR6X \n Шина памяти: 192 бит \n Пропускная способность: 504 ГБ/с \n Частота памяти: 21 Гбит/с \n Базовая частота: GPU 1920 МГц \n Boost-частота: 2475 МГц \n RT-ядра: 46, 3-го поколения \n Tensor-ядра: 184, 4-го поколения \n Интерфейс: PCIe 4.0 x16 (электрически x8) \n Энергопотребление: (TGP) 200 Вт \n Рекомендуемый блок питания: 650 Вт \n Питание Founders Edition: 1 × 16-pin (12VHPWR) \n Максимальное цифровое разрешение: 7680 × 4320 \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crt3)
    await callback.message.delete()

    @router.callback_query(F.data == 'R_4070T')
    async def R_4070T(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 4070 Ti \n Архитектура: Ada Lovelace \n Графический процессор: AD104 \n CUDA-ядра: 7680 \n Видеопамять: 12 ГБ GDDR6X \n Шина памяти: 192 бит \n Пропускная способность: 504 ГБ/с \n Скорость памяти: 21 Гбит/с \n Базовая частота: GPU 2310 МГц \n Boost-частота: 2610 МГц \n RT-ядра: 60, 3-го поколения \n Tensor-ядра: 240, 4-го поколения \n Интерфейс: PCIe 4.0 x16 (электрически x8) \n Энергопотребление: (TGP) 285 Вт \n Рекомендуемый блок питания: 700 Вт \n Питание Founders Edition: 1 × 16-pin (12VHPWR) \n Максимальное цифровое разрешение: 7680 × 4320 \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crt3_1)
        await callback.message.delete()


@router.callback_query(F.data == 'R_5070')
async def R_5070(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 5070 \n Архитектура: Blackwell \n Графический процессор: GB205 \n CUDA-ядра: 6144 \n Видеопамять: 12 ГБ GDDR7 \n Шина памяти: 192 бит \n Пропускная способность: 672 ГБ/с \n Скорость памяти: 28 Гбит/с \n Базовая частота: GPU 2325 МГц \n Boost-частота: 2512 МГц \n RT-ядра: 48, 4-го поколения \n Tensor-ядра: 5-го поколения \n Интерфейс: PCIe 5.0 x16 \n Энергопотребление: 250 Вт \n Рекомендуемый блок питания: 650 Вт \n Разъём питания: Обычно 16-pin, зависит от модели \n Видеовыходы: DisplayPort 2.1b, HDMI 2.1b \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crt4)
    await callback.message.delete()

    @router.callback_query(F.data == 'R_5070T')
    async def R_5070T(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 5070 Ti \n Графический процессор: GB203 \n CUDA-ядра: 8960 \n RT-ядра: 70, 4-го поколения \n Tensor-ядра: 280, 5-го поколения \n Базовая частота: 2300 МГц \n Boost-частота: 2450 МГц \n Пропускная способность памяти: 896 ГБ/с \n Интерфейс: PCIe 5.0 x16 \n Энергопотребление: 300 Вт \n Рекомендуемый: БП 750 Вт \n Питание: 16-pin \n Видеовыходы: 3 × DisplayPort 2.1b, 1 × HDMI 2.1b \n Технологии: DLSS 4, Multi Frame Generation, Ray Tracing \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crt4_1)
        await callback.message.delete()



@router.callback_query(F.data == 'RTX3')
async def RTX3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='📼Здесь будут представленны видокарты серии RTX 3080+Ti, 4080+Ti, 5080+Ti ‼️', reply_markup=kb.CardsR)
    await callback.message.delete()

@router.callback_query(F.data == 'Rt3080')
async def Rt3080(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 3080 12 GB \n Архитектура: NVIDIA Ampere \n Графический процессор: GA102 \n Техпроцесс: 8 нм \n CUDA-ядра: 8 960 \n RT-ядра: 70, 2-го поколения \n Tensor-ядра: 280, 3-го поколения \n Базовая частота: 1 260 МГц \n Boost-частота: 1 710 МГц \n Видеопамять: 12 ГБ GDDR6X \n Частота памяти: 19 Гбит/с \n Шина памяти: 384 бит \n Пропускная способность: 912 ГБ/с \n TDP: 350 Вт \n Интерфейс: PCIe 4.0 x16 \n Максимальное разрешение: 7680 × 4320 \n DirectX: 12 Ultimate \n OpenGL: 4.6 \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtx1)
    await callback.message.delete()

    @router.callback_query(F.data == 'Rt3080Ti')
    async def Rt3080Ti(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='GeForce RTX 3080 Ti \n Архитектура: NVIDIA Ampere \n Графический процессор: GA102 \n SCUDA-ядра: 10 240 \n Частота ядра (базовая): 1 365 МГц \n Частота Boost: 1 665 МГц \n Видеопамять: 12 ГБ GDDR6X \n Шина памяти: 384 бит \n Пропускная способность: 912 ГБ/с \n RT-ядра: 80, 2-го поколения \n Tensor-ядра: 320, 3-го поколения \n Интерфейс: PCIe 4.0 x16 \n Энергопотребление: 350 Вт \n Рекомендуемый БП: 750 Вт и выше \n Максимальное разрешение: 7680 × 4320 \n Выходы: HDMI 2.1, DisplayPort 1.4a \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtx1_1)
        await callback.message.delete()

@router.callback_query(F.data == 'Rt4080')
async def Rt4080(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 4080 \n Архитектура: Ada Lovelace \n Графический чип: AD103 \n Техпроцесс: TSMC 4N \n CUDA-ядра: 9 728 \n RT-ядра: 76, 3-го поколения \n Tensor-ядра: 304, 4-го поколения \n Базовая частота: 2 205 МГц \n Boost-частота: 2 505 МГц \n Видеопамять: 16 ГБ GDDR6X \n Частота памяти: 22,4 Гбит/с \n Шина памяти: 256 бит \n Пропускная способность: 716,8 ГБ/с \n Энергопотребление: 320 Вт \n Интерфейс: PCIe 4.0 x16 \n Максимальное разрешение: 7680 × 4320 \n DirectX: 12 Ultimate \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtx2)
    await callback.message.delete()

    @router.callback_query(F.data == 'Rt4080s')
    async def Rt4080s(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='RTX 4080 SUPER \n Архитектура: Ada Lovelace \n Графический процессор: AD103 \n CUDA-ядра: 10 240 \n Базовая частота: 2 295 МГц \n Boost-частота: 2 550 МГц \n Видеопамять: 16 ГБ GDDR6X \n Шина памяти: 256 бит \n Пропускная способность: 736 ГБ/с \n RT-ядра: 80, 3-го поколения \n Tensor-ядра: 320, 4-го поколения \n Интерфейс: PCIe 4.0 x16 \n Энергопотребление: 320 Вт \n Рекомендуемый БП: 750 Вт \n Разъём питания: 16-pin (12VHPWR) \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtx2_2)
        await callback.message.delete()

@router.callback_query(F.data == 'Rt5080')
async def Rt5080(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 5080 \n Архитектура: NVIDIA Blackwell \n Графический чип: GB203 \n Техпроцесс: TSMC 4N \n CUDA-ядра: 10 752 \n RT-ядра: 4-го поколения \n Tensor-ядра: 5-го поколения \n Базовая частота: 2 295 МГц \n Boost-частота: 2 620 МГц \n Видеопамять: 16 ГБ GDDR7 \n Скорость памяти: 30 Гбит/с \n Шина памяти: 256 бит \n Пропускная способность: 960 ГБ/с \n Энергопотребление: 360 Вт \n Интерфейс: PCIe 5.0 x16 \n Максимальное разрешение: 8K \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtx3)
    await callback.message.delete()

    @router.callback_query(F.data == 'Rt5080Ti')
    async def Rt5080Ti(callback: CallbackQuery):
        await callback.answer()
        await callback.message.reply(text='⚠️К сожалению нет данной версии видеокарты❗', reply_markup=kb.Crtx3_3)
        await callback.message.delete()


@router.callback_query(F.data == 'RTX4')
async def RTX4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='📼Здесь будут представленны видокарты серии RTX 3090, 4090, 5090 ‼️', reply_markup=kb.CardsRT)
    await callback.message.delete()

@router.callback_query(F.data == 'RT3090')
async def RT3090(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 3090 \n Архитектура: NVIDIA Ampere \n Техпроцесс: 8 нм \n CUDA-ядра: 10 496 \n Базовая частота: 1 400 МГц \n Boost-частота: 1 700 МГц \n Видеопамять: 24 ГБ GDDR6X \n Шина памяти: 384 бит \n Пропускная способность: 936 ГБ/с \n RT-ядра: 82, 2-го поколения \n Tensor-ядра: 328, 3-го поколения \n Интерфейс: PCIe 4.0 x16 \n Энергопотребление: 350 Вт \n Рекомендуемый БП: 750 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtz1)
    await callback.message.delete()


@router.callback_query(F.data == 'RT4090')
async def RT4090(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 4090 \n Архитектура: Ada Lovelace \n Техпроцесс: TSMC 4N (5 нм) \n CUDA-ядра: 16 384 \n Базовая частота: 2 235 МГц \n Boost-частота: 2 520 МГц \n Видеопамять: 24 ГБ GDDR6X \n Шина памяти: 384 бит \n Пропускная способность: 1 008 ГБ/с \n RT-ядра: 128, 3-го поколения \n Tensor-ядра: 512, 4-го поколения \n Интерфейс: PCIe 4.0 x16 \n Энергопотребление: 450 Вт \n Рекомендуемый БП: 850 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtz2)
    await callback.message.delete()


@router.callback_query(F.data =='RT5090')
async def RT5090(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='GeForce RTX 5090 \n Архитектура: NVIDIA Blackwell \n Техпроцесс: TSMC 4N \n CUDA-ядра: 21 760 \n Базовая частота: 2 010 МГц \n Boost-частота: 2 407 МГц \n Видеопамять: 32 ГБ GDDR7 \n Шина памяти: 512 бит \n Пропускная способность: 1 792 ГБ/с \n RT-ядра: 170, 4-го поколения \n Tensor-ядра: 680, 5-го поколения \n Интерфейс: PCIe 5.0 x16 \n Энергопотребление: 575 Вт \n Рекомендуемый БП: 1 000 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Crtz3)
    await callback.message.delete()



#Оперативная память
@router.callback_query(F.data == 'RAM')
async def RAM(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Здесь представленны 4 компании которые производят оперативную память для ПК.', reply_markup=kb.Oper)
    await callback.message.delete()


@router.callback_query(F.data == 'Samsung')
async def Samsung(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Samsung высококачественные модули памяти для компьютеров, ноутбуков и мобильных устройств. Они обеспечивают быструю работу системы, стабильность и эффективную многозадачность.', reply_markup=kb.Zena1)
    await callback.message.delete()

@router.callback_query(F.data == 'GB16')
async def GB16(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Samsung ОЗУ 16 ГБ — характеристики \n Объём: 16 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–5600 МГц \n Напряжение: 1,2–1,35 В \n Количество модулей: 1×16 ГБ или 2×8 ГБ \n Производитель: Samsung \n Назначение: ПК, игры, офисные программы и многозадачность \n Охлаждение: стандартное \n Совместимость: зависит от материнской платы и типа DDR4/DDR5 \n Ёмкость: 16 ГБ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Ope1)
    await callback.message.delete()

@router.callback_query(F.data == 'GB32')
async def GB32(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Samsung ОЗУ 32 ГБ — характеристики \n Объём: 32 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Назначение: ПК \n Частота: 3200–5600+ МГц (зависит от версии) \n Напряжение: 1,2–1,35 В \n Количество модулей: 1×32 ГБ или 2×16 ГБ \n Производитель: Samsung \n Назначение: игры, работа, монтаж, многозадачность \n Охлаждение: стандартное, без радиатора \n Совместимость: зависит от материнской платы и поколения DDR4/DDR5 \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Ope2)
    await callback.message.delete()

@router.callback_query(F.data == 'GB64')
async def GB64(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Samsung ОЗУ 64 ГБ — характеристики \n Объём: 64 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–5600+ МГц \n Количество модулей: 2×32 ГБ или 4×16 ГБ \n Напряжение: 1,2–1,35 В \n Производитель: Samsung \n Назначение: игровой и рабочий ПК \n Охлаждение: стандартное \n Совместимость: зависит от материнской платы \n Объём одного комплекта: 64 ГБ \n Подходит для: игр, монтажа видео, 3D-моделирования и профессиональных программ. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Ope3)
    await callback.message.delete()


@router.callback_query(F.data == 'Kingston')
async def Kingston(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Kingston надёжная и производительная память для компьютеров и ноутбуков, обеспечивающая быструю работу системы, стабильность и комфортную многозадачность.', reply_markup=kb.Zena2)
    await callback.message.delete()

@router.callback_query(F.data == 'GB16_s')
async def GB16_s(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Kingston ОЗУ 16 ГБ — характеристики \n Объём: 16 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–5600 МГц \n Количество модулей: 1×16 ГБ или 2×8 ГБ \n Напряжение: 1,2–1,35 В \n Производитель: Kingston \n Назначение: ПК, игры, работа и многозадачность \n Охлаждение: стандартное или радиатор, в зависимости от серии \n Совместимость: зависит от материнской платы \n Подходит для: игр, офисных программ, монтажа и повседневных задач. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opg1)
    await callback.message.delete()

@router.callback_query(F.data == 'GB32_s')
async def GB32_s(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Kingston ОЗУ 32 ГБ — характеристики \n Объём: 32 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–6000+ МГц \n Комплектация: 1×32 ГБ или 2×16 ГБ \n Напряжение: 1,2–1,4 В \n Производитель: Kingston \n Охлаждение: радиатор, зависит от серии \n Назначение: игровой и рабочий ПК \n Совместимость: зависит от материнской платы \n Подходит для: игр, стриминга, монтажа видео, 3D и многозадачности. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opg2)
    await callback.message.delete()

@router.callback_query(F.data == 'GB64_s')
async def GB64_s(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Kingston ОЗУ 64 ГБ — характеристики \n Объём: 64 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–6400+ МГц \n Комплектация: 2×32 ГБ или 4×16 ГБ \n Напряжение: 1,2–1,4 В \n Производитель: Kingston \n Охлаждение: радиатор \n Назначение: игровой и производительный ПК \n Совместимость: зависит от материнской платы \n Подходит для: игр, стриминга, монтажа видео, 3D-моделирования и профессиональных программ. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opg3)
    await callback.message.delete()


@router.callback_query(F.data == 'ADATA')
async def ADATA(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='ADATA производительная и надёжная память для компьютеров и ноутбуков, обеспечивающая высокую скорость работы, стабильность системы и эффективную многозадачность.', reply_markup=kb.Zena3)
    await callback.message.delete()

@router.callback_query(F.data == 'GB16_w')
async def GB16_w(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='ADATA ОЗУ 16 ГБ — характеристики \n Объём: 16 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–6000+ МГц \n Комплектация: 1×16 ГБ или 2×8 ГБ \n Напряжение: 1,2–1,4 В \n Производитель: ADATA \n Охлаждение: радиатор, зависит от серии \n Назначение: игровой и рабочий ПК \n Совместимость: зависит от материнской платы \n Подходит для: игр, работы, учёбы, монтажа и многозадачности. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opf1)
    await callback.message.delete()

@router.callback_query(F.data == 'GB32_w')
async def GB32_w(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='ADATA ОЗУ 32 ГБ — характеристики \n Объём: 32 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–6400+ МГц \n Комплектация: 1×32 ГБ или 2×16 ГБ \n Напряжение: 1,2–1,4 В \n Производитель: ADATA \n Охлаждение: радиатор, зависит от серии \n Назначение: игровой и рабочий ПК \n Совместимость: зависит от материнской платы \n Подходит для: игр, стриминга, монтажа видео, 3D и многозадачности. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opf2)
    await callback.message.delete()

@router.callback_query(F.data == 'GB64_w')
async def GB64_w(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='ADATA ОЗУ 64 ГБ — характеристики \n Объём: 64 ГБ \n Тип: DDR4 / DDR5 \n Форм-фактор: DIMM \n Частота: 3200–6400+ МГц \n Комплектация: 2×32 ГБ или 4×16 ГБ \n Напряжение: 1,2–1,4 В \n Производитель: ADATA \n Охлаждение: радиатор, зависит от серии \n Назначение: игровой и рабочий ПК \n Совместимость: зависит от материнской платы \n Подходит для: игр, стриминга, монтажа видео, 3D-моделирования и многозадачности. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opf3)
    await callback.message.delete()


@router.callback_query(F.data == 'QOPP')
async def QOPP(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='QOPP доступное решение для компьютеров и ноутбуков, обеспечивающее стабильную работу системы, быструю обработку данных и комфортную многозадачность.', reply_markup=kb.Zena4)
    await callback.message.delete()

@router.callback_query(F.data == 'GB16_d')
async def GB16_d(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='QOPP ОЗУ 16 ГБ — характеристики \n Объём: 16 ГБ \n Тип: DDR4 \n Форм-фактор: DIMM \n Частота: 3200 МГц \n Комплектация: 1×16 ГБ \n Напряжение: 1,2 В \n Производитель: QOPP \n Охлаждение: стандартное \n Назначение: домашний и игровой ПК \n Совместимость: зависит от материнской платы \n Подходит для: работы, учёбы, игр и повседневных задач. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opr1)
    await callback.message.delete()

@router.callback_query(F.data == 'GB32_d')
async def GB32_d(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='QOPP ОЗУ 32 ГБ — характеристики \n Объём: 32 ГБ \n Тип: DDR4 \n Форм-фактор: DIMM \n Частота: 3200 МГц \n Комплектация: 2×16 ГБ или 1×32 ГБ \n Напряжение: 1,2 В \n Производитель: QOPP \n Охлаждение: стандартное \n Назначение: игровой и рабочий ПК \n Совместимость: материнские платы с поддержкой DDR4 \n Подходит для: игр, работы, монтажа, стриминга и многозадачности. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opr2)
    await callback.message.delete()

@router.callback_query(F.data == 'GB64_d')
async def GB64_d(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='QOPP ОЗУ 64 ГБ — характеристики \n Объём: 64 ГБ \n Тип: DDR4 \n Форм-фактор: DIMM \n Частота: 3200 МГц \n Комплектация: 2×32 ГБ или 4×16 ГБ \n Напряжение: 1,2 В \n Производитель: QOPP \n Охлаждение: стандартное \n Назначение: игровой и рабочий ПК \n Совместимость: материнские платы с поддержкой DDR4 \n Подходит для: игр, стриминга, монтажа видео, 3D-моделирования и профессиональных программ. \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Opr3)
    await callback.message.delete()


#Виды процессоров
@router.callback_query(F.data == 'proc')
async def proc(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🖥️Виды процессоров❗', reply_markup=kb.Categorys)
    await callback.message.delete()

#Процессоры Intel
@router.callback_query(F.data == 'Intel')
async def Intel(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессоры Intel ‼️', reply_markup=kb.CatalogP)
    await callback.message.delete()

#Intel Core Ultra
@router.callback_query(F.data =='characteristics_3')
async def characteristics_3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Intel Core Ultra — это название серии процессоров, знаменующее собой самое большое изменение в брендинге Intel за последние 15 лет (со времен появления Core i3/i5/i7)❗', reply_markup=kb.ULIntl)
    await callback.message.delete()

@router.callback_query(F.data == 'Core1')
async def Core1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🧾Intel Core Ultra 5 125H — это мобильный процессор из первого поколения Core Ultra (серия Meteor Lake, 2023–2024 гг.). Он ориентирован на тонкие и лёгкие ноутбуки, ультрабуки и мини-ПК, с акцентом на баланс производительности, энергоэффективность и аппаратное ускорение ИИ \n ✅Плюсы: \n Отличная автономность \n Хорошая встроенная графика (игры 1080p medium + XeSS) \n Сильный акцент на ИИ-задачи \n Хорошая многозадачность для офиса и лёгкого монтажа \n Современные интерфейсы \n ❌Минусы: \n Средняя производительность в тяжёлом многопотоке \n Может греться и троттлить при длительной нагрузке \n Слабее Ryzen 7 в многозадачных задачах‼️', reply_markup=kb.Inte1)
    await callback.message.delete()

@router.callback_query(F.data == 'cof1')
async def cof1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core Ultra 5 125 \n Ядер 14 \n Производительных ядер 4 \n Эффективных ядер 8 \n Ядер с низким энергопотреблением	2 \n Потоков 18 \n Базовая частота	3.6 ГГц \n Максимальная частота	4.5 ГГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	2 Мб (на ядро) \n Кэш 3-го уровня	18 Мб (всего) \n Технологический процесс 7 нм \n Максимальная температура ядра	110 °C \n Поддержка 64 бит	+ \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA2049 \n Энергопотребление (TDP) 28 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.ULIntl)
    await callback.message.delete()

@router.callback_query(F.data == 'Core2')
async def Core2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🧾 Intel Core Ultra 5 245K — это процессор Intel Arrow Lake-S (Series 2, 2024 год) для настольных ПК на сокете LGA 1851. Он позиционируется как mid-range решение для продуктивности и игр (аналог предыдущего Core i5-14600K/15600K) \n ✅Плюсы: \n Хорошая энергоэффективность и низкие температуры \n Приличная многопоточная производительность \n Улучшенная встроенная графика + NPU для ИИ \n Современная платформа (LGA 1851) \n ❌Минусы: \n В играх часто слабее Core i5-14600K \n Нет Hyper-Threading → иногда хуже однопоток \n Дорогая новая платформа (плата + DDR5) \n Высокая цена за свою производительность‼️', reply_markup=kb.Inte2)
    await callback.message.delete()

@router.callback_query(F.data == 'cof2')
async def cof2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core Ultra 5 245K \n Ядер 14 \n Производительных ядер 6 \n Эффективных ядер 8 \n Потоков	14 \n Базовая частота 4.2 ГГц \n Максимальная частота 5.2 ГГц \n Скорость шины	159 МГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	3 Мб (на ядро) \n Кэш 3-го уровня 24 Мб (всего) \n Технологический процесс 3 нм \n Размер кристалла	243 мм2 \n Количество транзисторов	17,800 млн \n Поддержка 64 бит	+ \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 \n Сокет FCLGA1851 \n Энергопотребление (TDP)	125 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.ULIntl)
    await callback.message.delete()

@router.callback_query(F.data == 'Core3')
async def Core3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🧾Intel Core Ultra 7 265K — это настольный процессор Intel Arrow Lake-S (Series 2), выпущенный в октябре 2024 года. Он ориентирован на высокопроизводительные ПК, продуктивность, создание контента и умеренный гейминг. \n ✅Плюсы: \n Отличная производительность в многозадачности и создании контента \n Хорошая энергоэффективность и температуры (лучше 14-го поколения) \n Мощная встроенная графика \n Разгоняется, современные интерфейсы (PCIe 5.0) \n ❌Минусы: \n Слабоват в играх по сравнению с AMD Ryzen 7/9 (особенно X3D) \n Дорогая новая платформа (Z890 + DDR5) \n Нет Hyper-Threading ‼️', reply_markup=kb.Inte3)
    await callback.message.delete()

@router.callback_query(F.data == 'cof3')
async def cof3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core Ultra 7 265K \n Ядер 20 \n Производительных ядер 8 \n Эффективных ядер	12 \n Потоков 20 \n Базовая частота	3.9 ГГц \n Максимальная частота	5.5 ГГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	3 Мб (на ядро) \n Кэш 3-го уровня 30 Мб (всего) \n Технологический процесс	3 нм \n Размер кристалла 243 мм2 \n Количество транзисторов	17,800 млн \n Поддержка 64 бит	+ \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 \n Сокет FCLGA1851 \n Энергопотребление (TDP)	125 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.ULIntl)
    await callback.message.delete()

@router.callback_query(F.data == 'Core4')
async def Core4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🧾Intel Core Ultra 7 155H — это высокопроизводительный мобильный процессор Intel из серии Meteor Lake (1-е поколение Core Ultra, релиз декабрь 2023). Он предназначен для тонких и лёгких ноутбуков премиум-класса (Evo), ориентированных на продуктивность, креатив, AI-задачи и умеренный гейминг. \n ✅Плюсы: \n Отличная встроенная графика (игры 1080p medium + XeSS) \n Хорошая автономность в лёгких задачах \n Сильный AI-ускоритель \n Отличная многозадачность и работа с видео/фото \n ❌Минусы: \n Греется и шумит под максимальной нагрузкой \n В чистой CPU-производительности часто уступает Ryzen 7 8840HS/8845HS \n Цена ноутбуков выше аналогов‼️', reply_markup=kb.Inte4)
    await callback.message.delete()

@router.callback_query(F.data == 'cof4')
async def cof4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core Ultra 7 155H \n Ядер 16 \n Производительных ядер 6 \n Эффективных ядер 8 \n Ядер с низким энергопотреблением 2 \n Потоков 22 \n Базовая частота	3.8 ГГц \n Максимальная частота	4.8 ГГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	2 Мб (на ядро) \n Кэш 3-го уровня 24 Мб (всего) \n Технологический процесс 7 нм \n Максимальная температура ядра 110 °C \n Поддержка 64 бит	+ \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA2049 \n Энергопотребление (TDP) 28 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.ULIntl)
    await callback.message.delete()

@router.callback_query(F.data == 'Core5')
async def Core5(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🧾Intel Core Ultra 9 185H — это флагманский мобильный процессор Intel из первого поколения серии Core Ultra (кодовое имя Meteor Lake, запущен в Q4 2023). Он предназначен для высокопроизводительных ноутбуков (H-серия, 45 Вт) \n ✅Плюсы: \n Отличная встроенная графика Arc (лучшая среди Intel, тянет игры без дискретной видеокарты). \n Хорошая энергоэффективность и автономность. \n Сильная многопоточная производительность для 45 Вт. \n Современные интерфейсы + NPU для ИИ. \n ❌Минусы: \n Греется и троттлит в тонких корпусах. \n В тяжёлых многопоточных задачах уступает топовым AMD Ryzen 9 (HX). \n Дорогие ноутбуки.‼️', reply_markup=kb.Inte3)
    await callback.message.delete()

@router.callback_query(F.data == 'cof5')
async def cof5(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core Ultra 9 185H \n Ядер 16 \n Производительных ядер 6 \n Эффективных ядер	8 \n Ядер с низким энергопотреблением 2 \n Потоков 22 \n Базовая частота 3.9 ГГц \n Максимальная частота 5.1 ГГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	2 Мб (на ядро) \n Кэш 3-го уровня 24 Мб (всего) \n Технологический процесс 7 нм \n Максимальная температура ядра 110 °C \n Поддержка 64 бит	+ \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA2049 \n Энергопотребление (TDP) 45 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.ULIntl)
    await callback.message.delete()


#Процессоры Intel до 9 поколения
@router.callback_query(F.data == 'characteristics_4')
async def characteristics_4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Здесь будут представленны процессоры до 9 поколения❗', reply_markup=kb.Int)
    await callback.message.delete()

@router.callback_query(F.data == 'i3')
async def i3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i3-7100 \n Ядер 2 \n Потоков 4 \n Базовая частота 3.90 ГГц \n  Максимальная частота 3.9 ГГц \n Тип шины	DMI 3.0	\n Скорость шины 8 GT/s \n Множитель 39 \n Кэш 1-го уровня	64K (на ядро) \n Кэш 2-го уровня 256K (на ядро) \n Кэш 3-го уровня 3 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 65 °C \n Поддержка 64 бит	+ \n Совместимость с Windows 11	- \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP) 51 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip1)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup1')
async def Tup1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i3-8100 \n Ядер 4 \n Потоков 4 \n Базовая частота	3.6 ГГц \n Максимальная частота	3.6 ГГц \n Тип шины	DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Множитель 36 \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 256K (на ядро) \n Кэш 3-го уровня 6 Мб (всего) \n Технологический процесс 14 нм \n Размер кристалла	126 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase)	72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP)	65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip1_2)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup1_2')
async def Tup1_2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i3-9100 \n Ядер 4 \n Потоков 4	\n Базовая частота 3.60 ГГц \n Максимальная частота	4.2 ГГц \n Тип шины	DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Множитель 36 \n Кэш 1-го уровня	64K (на ядро) \n Кэш 2-го уровня 256K (на ядро) \n Кэш 3-го уровня 6 Мб (всего) \n Технологический процесс	14 нм \n Размер кристалла	126 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase)	72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n  Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет	FCLGA1151 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Int)
    await callback.message.delete()

@router.callback_query(F.data == 'i5')
async def i5(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i5-7400 \n Ядер 4 \n Потоков 4 \n Базовая частота 3.00 ГГц \n Максимальная частота	3.5 ГГц \n Тип шины	DMI 3.0 \n Скорость шины 8 GT/s \n Множитель 30 \n Кэш 1-го уровня	64K (на ядро) \n Кэш 2-го уровня 256K (на ядро) \n Кэш 3-го уровня 6 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит	+ \n Совместимость с Windows 11	- \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip2)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup2')
async def Tup2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i5-8400 \n Ядер 6 \n Потоков 6 \n Базовая частота 2.80 ГГц \n Максимальная частота	4 ГГц \n Тип шины DMI 3.0 \n Скорость шины	4 × 8 GT/s \n Множитель	28 \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 256K (на ядро) \n Кэш 3-го уровня 9 Мб (всего) \n Технологический процесс 14 нм \n Размер кристалла 149 мм2 \n Максимальная температура ядра	100 °C \n Максимальная температура корпуса (TCase)	72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP)	65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip2_2)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup2_2')
async def Tup2_2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i5-9400 \n Ядер 6 \n Потоков 6 \n Базовая частота 2.90 ГГц \n Максимальная частота	4.1 ГГц \n Тип шины	DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Множитель 29 \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 256K (на ядро) \n Кэш 3-го уровня 9 Мб (всего) \n Технологический процесс 14 нм \n Размер кристалла 149 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет	FCLGA1151 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Int)
    await callback.message.delete()

@router.callback_query(F.data == 'i7')
async def i7(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i7-7700 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.60 ГГц \n Максимальная частота	4.2 ГГц \n Тип шины	DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Множитель 36 \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 256K (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase)	72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP)	65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip3)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup3')
async def Tup3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i7-8700 \n Ядер 6 \n Потоков 12 Базовая частота 3.20 ГГц \n Максимальная частота 4.6 ГГц \n Тип шины DMI 3.0 \n Скорость шины	4 × 8 GT/s \n Множитель	32 \n Кэш 1-го уровня 384 Кб \n Кэш 2-го уровня	1.5 Мб \n Кэш 3-го уровня 12288 Кб \n Технологический процесс 14 нм \n Размер кристалла	149 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase)	72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP)	65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip3_3)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup3_3')
async def Tup3_3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i7-9700 \n Ядер 8 \n  Потоков 8 \n Базовая частота	3.00 ГГц \n Максимальная частота 4.7 ГГц \n Тип шины DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Множитель 36 \n Кэш 1-го уровня	512 Кб \n Кэш 2-го уровня 2 Мб \n Кэш 3-го уровня 12 Мб (всего) \n Технологический процесс 14 нм \n Размер кристалла 178 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит	+ \n Совместимость с Windows 11	+ \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Int)
    await callback.message.delete()
  
@router.callback_query(F.data == 'i9')
async def no(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i9-7900X \n Ядер 10 \n Потоков 20 \n Базовая частота 3.30 ГГц \n Максимальная частота 4.5 ГГц \n Тип шины DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Множитель 33 \n Кэш 1-го уровня 640 Кб \n Кэш 2-го уровня	10 Мб \n Кэш 3-го уровня 13.75 Мб \n Технологический процесс 14 нм \n Максимальная температура ядра	95 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит	+ \n Совместимость с Windows 11	+ \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 (Uniprocessor) \n Сокет Socket R4 \n Энергопотребление (TDP) 140 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip4)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup4')
async def Tup4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i9-8950HK \n Ядер 6 \n Потоков 12 \n Базовая частота 2.90 ГГц \n Максимальная частота	4.8 ГГц \n Тип шины	DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Множитель 29 \n Кэш 1-го уровня 384 Кб \n Кэш 2-го уровня 1.5 Мб \n Кэш 3-го уровня 12 Мб (всего) \n Технологический процесс	14 нм \n Размер кристалла 149 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет FCBGA1440 \n Энергопотребление (TDP) 45 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Kip4_4)
    await callback.message.delete()

@router.callback_query(F.data == 'Tup4_4')
async def Tup4_4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Core i9-9900 \n Ядер 8 \n Потоков 16 \n Базовая частота 3.10 ГГц \n Максимальная частота 5 ГГц \n Тип шины DMI 3.0 \n Скорость шины 4 × 8 GT/s \n Кэш 1-го уровня 512 Кб \n Кэш 2-го уровня	2 Мб \n Кэш 3-го уровня	16 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 (Uniprocessor) \n Сокет FCLGA1151 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Int)
    await callback.message.delete()


#Процкссоры Xeon
@router.callback_query(F.data == 'Xeo')
async def Xeo(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='🖥️Здесь будут представленны процессоры Intel поколение Xeon❗', reply_markup=kb.Xep)
    await callback.message.delete()

@router.callback_query(F.data == 'X6')
async def X6(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Здесь будут представленны процессоры Xeon X6❗', reply_markup=kb.Xeon_X6)
    await callback.message.delete()

@router.callback_query(F.data == 'P03B')
async def P03B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6503P-B \n Ядер 12 \n Производительных ядер 12 \n Потоков 24 \n Базовая частота 2 ГГц \n Максимальная частота 3.5 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 48 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла	598 мм2 \n Максимальная температура корпуса (TCase)	85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 2 \n Сокет	FCBGA4368 \n Энергопотребление (TDP) 110 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi1)
    await callback.message.delete()

@router.callback_query(F.data == 'P13B')
async def P13B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6513P-B \n Ядер 20 \n Производительных ядер 20 \n Потоков 40 \n Базовая частота 2 ГГц \n Максимальная частота	3.3 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 80 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 130 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi2)
    await callback.message.delete()

@router.callback_query(F.data == 'P16B')
async def P16B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6516P-B \n Ядер 20 \n Производительных ядер 20 \n Потоков 40 \n Базовая частота 2.3 ГГц \n Максимальная частота 3.5 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 80 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 2 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 145 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi3)
    await callback.message.delete()

@router.callback_query(F.data == 'P23B')
async def P23B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6523P-B \n Ядер 24 \n Производительных ядер 24 \n Потоков 48 \n Базовая частота 2.5 ГГц \n Максимальная частота 3.9 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 96 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит	+ \n Свободный множитель - \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 175 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi4)
    await callback.message.delete()

@router.callback_query(F.data == 'P43B')
async def P43B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6543P-B \n Ядер 32 \n Производительных ядер 32 \n Потоков 64 \n Базовая частота 2 ГГц \n Максимальная частота 3.3 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 128 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 160 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi5)
    await callback.message.delete()

@router.callback_query(F.data == 'P46B')
async def P46B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6546P-B \n Ядер 32 \n Производительных ядер 32 \n Потоков 64 \n Базовая частота 2.3 ГГц \n Максимальная частота 3.5 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 128 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 2 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 195 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi6)
    await callback.message.delete()

@router.callback_query(F.data == 'P53B')
async def P53B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6553P-B \n Ядер 36 \n Производительных ядер 36 \n Потоков 72 \n Базовая частота 2.6 ГГц \n Максимальная частота 4 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня	144 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 235 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi7)
    await callback.message.delete()

@router.callback_query(F.data == 'P56B')
async def P56B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6556P-B \n Ядер 36 \n Производительных ядер 36 \n Потоков 72 \n Базовая частота 2.3 ГГц \n Максимальная частота 3.5 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 144 Мб (всего) \n Технологический процесс	Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 2 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 215 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi8)
    await callback.message.delete()

@router.callback_query(F.data == 'P63B')
async def P63B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6563P-B \n Ядер 38 \n Производительных ядер 38 \n Потоков 76 \n Базовая частота 2.4 ГГц \n Максимальная частота 4 ГГц \n Кэш 1-го уровня 112 Кб (на ядро) \n Кэш 2-го уровня 2 Мб (на ядро) \n Кэш 3-го уровня 152 Мб (всего) \n Технологический процесс Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n Свободный множитель - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 235 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi9)
    await callback.message.delete()

@router.callback_query(F.data == 'P06B')
async def P06B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6706P-B \n Ядер 40 \n Производительных ядер 40 \n Потоков 80 \n Базовая частота 2.5 ГГц \n Максимальная частота 3.5 ГГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	2 Мб (на ядро) \n Кэш 3-го уровня 160 Мб (всего) \n Технологический процесс	Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase)	85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n  Макс. число процессоров в конфигурации 2 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 235 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi10)
    await callback.message.delete()

@router.callback_query(F.data == 'P716B')
async def P716B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6716P-B \n Ядер 40 \n Производительных ядер 40 \n Потоков 80 \n Базовая частота 2.5 ГГц \n Максимальная частота 3.5 ГГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	2 Мб (на ядро) \n Кэш 3-го уровня 160 Мб (всего) \n Технологический процесс	Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase)	85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 2 \n Сокет FCBGA4368 \n Энергопотребление (TDP) 235 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi11)
    await callback.message.delete()

@router.callback_query(F.data == 'P26B')
async def P26B(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon 6726P-B \n Ядер 42 \n Производительных ядер 42 \n Потоков 84 \n Базовая частота 2.3 ГГц \n Максимальная частота 3.5 ГГц \n Кэш 1-го уровня	112 Кб (на ядро) \n Кэш 2-го уровня	2 Мб (на ядро) \n Кэш 3-го уровня 168 Мб (всего) \n Технологический процесс	Intel 3 нм \n Размер кристалла 598 мм2 \n Максимальная температура корпуса (TCase) 85 °C \n Поддержка 64 бит + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 2 \n Сокет FCBGA4368 \n Энергопотребление (TDP)	235 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Xi12)
    await callback.message.delete()

#E3 1200 v1
@router.callback_query(F.data == 'E3v1')
async def E3v1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Здесь будут представленны процессоры Xeon E3v1❗', reply_markup=kb.Xeon_E3v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E320L')
async def E320L(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3 1220L \n Ядер 2 \n Потоков 4 \n Базовая частота 2.30 ГГц \n Максимальная частота 3.5 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 17 Вт  \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E1v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E320')
async def E320(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1220 \n Ядер 4 \n Потоков 4 \n Базовая частота 3.10 ГГц \n Максимальная частота 3.4 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 69 °C \n Количество транзисторов	1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 80 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E2v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E325')
async def E325(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1225 \n Ядер 4 \n Потоков 4 \n Базовая частота 3.10 ГГц \n Максимальная частота	3.4 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 6 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 73 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E3v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E330')
async def E330(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1230 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.20 ГГц \n Максимальная частота 3.6 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 69 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 80 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E4v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E335')
async def E335(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1235 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.20 ГГц \n Максимальная частота	3.6 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 73 °C \n Количество транзисторов	1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет	LGA1155 \n Энергопотребление (TDP) 95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E5v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E340')
async def E340(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1240 \n Ядер 4 \n Потоков 8 \n Базовая частота	3.30 ГГц \n Максимальная частота 3.7 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс	32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра	69 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP)	80 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E6v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E345')
async def E345(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1245 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.30 ГГц \n Максимальная частота	3.7 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 73 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E7v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E360L')
async def E360L(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1260L \n Ядер 4 \n Потоков 8 \n Базовая частота 2.40 ГГц \n Максимальная частота 3.3 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 59 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 45 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E8v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E370')
async def E370(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1270 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.40 ГГц \n Максимальная частота	3.8 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 69 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 80 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E9v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E375')
async def E375(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1275 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.40 ГГц \n Максимальная частота 3.8 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 73 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E10v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E380')
async def E380(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1280 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.50 ГГц \n Максимальная частота	3.9 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 74 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E11v1)
    await callback.message.delete()

@router.callback_query(F.data == 'E390')
async def E390(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1290 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.60 ГГц \n Максимальная частота 4 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня	256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 32 нм \n Размер кристалла 216 мм2 \n Максимальная температура ядра 57 °C \n Количество транзисторов 1,160 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет LGA1155 \n Энергопотребление (TDP) 95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E12v1)
    await callback.message.delete()

#E3 1200 v2
@router.callback_query(F.data == 'E3v2')
async def E3v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Здесь будут представленны процессоры Xeon E3v2❗', reply_markup=kb.Xeon_E3v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E320Lv2')
async def E320Lv2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1220L v2 \n Ядер 2 \n Потоков 4	\n Базовая частота 2.30 ГГц \n Максимальная частота 3.5 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 17 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E1v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E320v2')
async def E320v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1220 v2 \n Ядер 4 \n Потоков 4 \n Базовая частота 3.10 ГГц \n Максимальная частота 3.5 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 69 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E2v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E325v2')
async def E325v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1225 v2 \n Ядер 4 \n Потоков 4 \n Базовая частота 3.20 ГГц \n Максимальная частота 3.6 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 77 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E3v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E330v2')
async def E330v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1230 v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.30 ГГц \n Максимальная частота 3.7 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Максимальная температура ядра 66 °C \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 69 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E4v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E340v2')
async def E340v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1240 v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.40 ГГц \n Максимальная частота 3.8 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 69 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E5v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E345v2')
async def E345v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1245 v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.40 ГГц \n Максимальная частота 3.8 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 77 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E6v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E365Lv2')
async def E365Lv2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1265L v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 2.50 ГГц \n Максимальная частота 3.5 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 45 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E7v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E370v2')
async def E370v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1270 v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.50 ГГц \n Максимальная частота 3.9 ГГц \n Скорость шины	5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 69 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E8v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E375v2')
async def E375v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1275 v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.50 ГГц \n Максимальная частота 3.9 ГГц \n Скорость шины	5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 77 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E9v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E380v2')
async def E380v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1280 v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.60 ГГц \n Максимальная частота 4 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 69 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E10v2)
    await callback.message.delete()

@router.callback_query(F.data == 'E390v2')
async def E390v2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E3-1290 v2 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.70 ГГц \n Максимальная частота	4.1 ГГц \n Скорость шины 5 GT/s \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 256 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 22 нм \n Размер кристалла 160 мм2 \n Количество транзисторов 1,400 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 - \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1155 \n Энергопотребление (TDP) 87 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.E11v2)
    await callback.message.delete()


@router.callback_query(F.data == 'xeon_e')
async def xeon_e(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Здесть будут представленны процессоры XeonE❗', reply_markup=kb.XenE)
    await callback.message.delete()

@router.callback_query(F.data == 'E36')
async def E36(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2336 \n Ядер 6 \n Потоков 12 \n Базовая частота 2.90 ГГц \n Максимальная частота	4.8 ГГц \n Скорость шины 8 GT/s \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня	512K (на ядро) \n Кэш 3-го уровня 12 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X1)
    await callback.message.delete()

@router.callback_query(F.data == 'E24G')
async def E24G(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2324G \n Ядер 4 \n Потоков 4 \n Базовая частота 3.10 ГГц \n Максимальная частота	4.6 ГГц \n Скорость шины 8 GT/s \n Кэш 1-го уровня 80 Кб (на ядро) \n Кэш 2-го уровня 512 Кб (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 14 нм \n Размер кристалла	276 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase)	72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X2)
    await callback.message.delete()

@router.callback_query(F.data == 'E56G')
async def E56G(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2356G \n Ядер 6 \n Потоков 12 \n Базовая частота 3.20 ГГц \n Максимальная частота 5 ГГц \n Скорость шины	8 GT/s \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 12 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 80 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X3)
    await callback.message.delete()

@router.callback_query(F.data == 'E34')
async def E34(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2334 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.40 ГГц \n Максимальная частота 4.8 ГГц \n Скорость шины 8 GT/s \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X4)
    await callback.message.delete()

@router.callback_query(F.data == 'E14')
async def E14(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2314 \n Ядер 4 \n Потоков 4 \n Базовая частота 2.80 ГГц \n Максимальная частота 4.5 ГГц \n Скорость шины	8 GT/s \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X5)
    await callback.message.delete()

@router.callback_query(F.data == 'E74')
async def E74(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2374G \n Ядер 4 \n Потоков 8 \n Базовая частота 3.70 ГГц \n Максимальная частота	5 ГГц \n корость шины 8 GT/s \n Кэш 1-го уровня	64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 8 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель	+ \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP)	80 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X6)
    await callback.message.delete()

@router.callback_query(F.data == 'E78')
async def E78(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2378 \n Ядер 8 \n Потоков 16 \n Базовая частота 2.60 ГГц \n Максимальная частота	4.8 ГГц \n Скорость шины 8 GT/s \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня	512K (на ядро) \n Кэш 3-го уровня 16 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель	+ \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X7)
    await callback.message.delete()

@router.callback_query(F.data == 'E78G')
async def E78G(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2378G \n Ядер 8 \n Потоков 16 \n Базовая частота 2.80 ГГц \n Максимальная частота 5.1 ГГц \n Скорость шины 8 GT/s \n Кэш 1-го уровня	64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 16 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 80 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X8)
    await callback.message.delete()

@router.callback_query(F.data == 'E88G')
async def E88G(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2388G \n Ядер 8 \n Потоков 16 \n Базовая частота 3.20 ГГц \n Максимальная частота 5.1 ГГц \n Скорость шины 8 GT/s \n Кэш 1-го уровня	64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 16 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 \n Сокет FCLGA1200 \n Энергопотребление (TDP)	95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X9)
    await callback.message.delete()

@router.callback_query(F.data == 'E86G')
async def E86G(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Xeon E-2386G \n Ядер 6 \n Потоков 12 \n Базовая частота 3.50 ГГц \n Максимальная частота 5.1 ГГц \n Скорость шины 8 GT/s \n Кэш 1-го уровня	64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 12 Мб (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 95 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.X10)
    await callback.message.delete()


#ПРОЦЕССОРЫ 10-ОГО И 14 ПОКОЛЕНИЯ!!!
@router.callback_query(F.data =='characteristics_2')
async def characteristics_2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Здесь представлены процессоры 10 и 14 поколения❗',reply_markup=kb.Chars)
    await callback.message.delete()


#Процессоры 10-ого и 14 поколения!!!
@router.callback_query(F.data =='i3_th10')
async def i3_th10(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i3-10100 \n ✅Характеристики: \n Ядер 4 \n Потоков 8 \n Базовая частота 3.60 ГГц \n Максимальная частота 4.3 ГГц \n Скорость шины 8 GT/s \n Кэш 1 уровня 64K (на ядро) \n Кэш 2 уровня 256K (на ядро) \n Кэш 3 уровня 6 Мегабайт (всего) \n Технологический процесс 14 нм \n Размер кристалла 126 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Drek1)
    await callback.message.reply()

@router.callback_query(F.data == 'Drek1')
async def Drek1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i3-14100 \n ✅Характеристики: \n Ядер 4 \n Производительных ядер 4 \n Потоков 8 \n Базовая частота 3.5 ГГц \n Максимальная частота 4.7 ГГц \n Кэш 1 уровня 80 Килобайт (на ядро) \n Кэш 2 уровня 1.25 Мегабайт (на ядро) \n Кэш 3 уровня 12 Мегабайт (всего) \n Технологический процесс Intel 7 нм \n Размер кристалла 163 мм2 \n Максимальная температура ядра 100 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA 1700 \n Энергопотребление (TDP) 60 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Chars)
    await callback.message.delete()


#Процессор i5 10-ого и 14 поколения!!!
@router.callback_query(F.data =='i5_th10')
async def i5_th10(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i5-10400 \n ✅Характеристики: \n Ядер 6 \n Потоков 12 \n Базовая частота 2.90 ГГц \n Максимальная частота 4.3 ГГц \n Скорость шины 8 GT/s \n Кэш 1 уровня 64K (на ядро) \n Кэш 2 уровня 256K (на ядро) \n Кэш 3 уровня 12 Мегабайт (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP)65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Drek2)
    await callback.message.delete()

@router.callback_query(F.data =='Drek2')
async def Drek2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i5-14400 \n ✅Характеристики: \n Ядер 10 \n Производительных ядер 6 \n Эффективных ядер 4 \n Потоков 16 \n Базовая частота 2.5 ГГц \n Максимальная частота 4.7 ГГц \n Кэш 1 уровня 80 Килобайт (на ядро) \n Кэш 2 уровня 1.25 Мегабайт (на ядро) \n Кэш 3 уровня 20 Мегабайт (всего) \n Технологический процесс Intel 7 нм \n Размер кристалла 215 мм2 \n Максимальная температура ядра 100 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1700 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗',reply_markup=kb.Chars)
    await callback.message.delete()


#Процессор i7 10-ого и 14 поколения!!!
@router.callback_query(F.data =='i7_th10')
async def i7_th10(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i7-10700 \n ✅Характеристики: \n Ядер 8 \n Потоков 16 \n Базовая частота 2.90 ГГц \n Максимальная частота 4.8 ГГц \n Скорость шины 8 GT/s \n Кэш 1 уровня 64K (на ядро) \n Кэш 2 уровня 256K (на ядро) \n Кэш 3 уровня 16 Мегабайт (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Drek3)
    await callback.message.delete()

@router.callback_query(F.data =='Drek3')
async def Drek3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i7-14700 \n ✅Характеристики: \n Ядер 20 \n Производительных ядер 8 \n Эффективных ядер 12 \n Потоков 28 \n Базовая частота 2.1 ГГц \n Максимальная частота 5.4 ГГц \n Кэш 1 уровня 80 Килобайт (на ядро) \n Кэш 2 уровня 2 Мегабайт (на ядро) \n Кэш 3 уровня 33 Мегабайт (всего) \n Технологический процесс Intel 7 нм \n Размер кристалла 257 мм2 \n Максимальная температура ядра 100 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1700 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗',reply_markup=kb.Chars)
    await callback.message.delete()


#Процессор i9 10-ого и 14 поколения!!!
@router.callback_query(F.data =='i9_th10')
async def i9_th10(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i9-10900 \n ✅Характеристики: \n Ядер 10 \n Потоков 20 \n Базовая частота 2.80 ГГц \n Максимальная частота 5.1 ГГц \n Скорость шины 8 GT/s \n Кэш 1 уровня 64K (на ядро) \n Кэш 2 уровня 256K (на ядро) \n Кэш 3 уровня 20 Мегабайт (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗',reply_markup=kb.Drek4)
    await callback.message.delete()

@router.callback_query(F.data =='Drek4')
async def Drek4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i9-11900 \n ✅Характеристики: \n Ядер 8 \n Потоков 16 \n Базовая частота 2.50 ГГц \n Максимальная частота 5.1 ГГц \n Скорость шины 8 GT/s \n Кэш 1 уровня 64K (на ядро) \n Кэш 2 уровня 256K (на ядро) \n Кэш 3 уровня 16 Мегабайт (всего) \n Технологический процесс 14 нм \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1200 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗',reply_markup=kb.Chars)
    await callback.message.delete()


#ПРОЦЕССОРЫ С ПРИСТАВКОЙ!!!
@router.callback_query(F.data == 'Prefix')
async def Prefix(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='⚠️ Здесь представленны процессоры KF F H ‼️',reply_markup=kb.Prefs)
    await callback.message.delete()

#Процессор с приставкой KF!!!
@router.callback_query(F.data =='KF_Processor')
async def KF_Processor(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='➡️ KF - нет видеовстройки, разблокирован множитель(можно в разгон) один из таких процессоров представлен далее❗', reply_markup=kb.Pr1)
    await callback.message.delete()

@router.callback_query(F.data =='Prex1')
async def Prex1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i5-12600KF \n ✅Характеристики: \n Ядер 10 \n Производительных ядер 6 \n ффективных ядер 4 \n Потоков 16 \n Базовая частота 3.7 ГГц \n Максимальная частота 4.9 ГГц \n Тип шины DMI 4.0 \n Скорость шины 8 = 16 GT/s \n Множитель 37 \n Кэш 1 уровня 80K (на ядро) \n Кэш 2 уровня 9.5 Мегабайт \n Кэш 3 уровня 20 Мегабайт (всего) \n Технологический процесс Intel 7 нм \n Размер кристалла 215.25 мм2 \n Максимальная температура ядра 100 °C \n Максимальная температура корпуса (TCase) 72 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1700 \n Энергопотребление (TDP) 125 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Prefs)
    await callback.message.delete()


#Процессор с приставкой F!!!
@router.callback_query(F.data =='F_Processor')
async def F_Processor(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='➡️ F- нет видеовстройки, заблокирован множитель(нельзя в разгон) один из таких процессоров представлен далее❗', reply_markup=kb.Pr2)
    await callback.message.delete()

@router.callback_query(F.data =='Prex2')
async def Prex2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i5-12400F \n ✅Характеристики: \n Ядер 6 \n Производительных ядер 6 \n Потоков 12 \n Базовая частота 2.5 ГГц \n Максимальная частота 4.4 ГГц \n Кэш 1 уровня 80K (на ядро) \n Кэш 2 уровня 1.25 Мегабайт (на ядро) \n Кэш 3 уровня 18 Мегабайт  (всего) \n Технологический процесс Intel 7 нм \n Размер кристалла 163 мм2 \n Максимальная температура ядра 100 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCLGA1700 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Prefs)
    await callback.message.delete()
    
    
#Процессор с приставкой H!!!
@router.callback_query(F.data =='H_Processor')
async def H_Processor(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='➡️ H — обозначение усиленного процессора один из таких процессоров представлен далее❗', reply_markup=kb.Pr3)
    await callback.message.delete()

@router.callback_query(F.data =='Prex3')
async def Prex3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Процессор: Core i5-12450H \n ✅Характеристики: \n Ядер 8 \n Производительных ядер 4 \n Эффективных ядер	4 \n Потоков 12	\n Базовая частота 2 ГГц \n Максимальная частота 4.4 ГГц \n Кэш 1 уровня 80K (на ядро) \n Кэш 2 уровня 1.25 Мегабайт (на ядро) \n Кэш 3 уровня 12 Мегабайт (всего) \n Технологический процесс Intel 7 нм \n Размер кристалла 217 мм2 \n Максимальная температура ядра	100 °C \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет FCBGA1744 \n Энергопотребление (TDP) 45 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Prefs)
    await callback.message.delete()


#AMD
@router.callback_query(F.data =='AMD')
async def AMD(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Здесь представленны проессоры AMD ‼️', reply_markup=kb.Zenq)
    await callback.message.delete()

@router.callback_query(F.data =='Ctg_Ryz1')
async def Ctg_Ryz1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Выберите категорию‼️', reply_markup=kb.Ryzen1)
    await callback.message.delete()

@router.callback_query(F.data =='Ryz3')
async def Ryz3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 3 3100 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.6 ГГц \n Максимальная частота 3.9 ГГц \n Кэш 1 уровня 96K (на ядро) \n Кэш 2 уровня 512K (на ядро) \n Кэш 3 уровня 16 Мегабайт (всего) \n Технологический процесс 7 нм \n Размер кристалла 74 мм2 \n Максимальная температура корпуса (TCase) 95 °C \n Количество транзисторов 3,800 млн \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM4 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RY1)
    await callback.message.delete()

@router.callback_query(F.data =='RAK1')
async def RAK1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 3 4100 \n Ядер 4 \n Потоков 8 \n Базовая частота 3.8 ГГц \n Максимальная частота 4 ГГц \n Кэш 1 уровня 64K (на ядро) \n Кэш 2 уровня 512K (на ядро) \n Кэш 3 уровня 8.00391 Мегабайт (всего) \n Технологический процесс 7 нм \n Размер кристалла 156 мм2 \n Количество транзисторов 9,800 млн \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 \n Сокет AM4 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Zenq)
    await callback.message.delete()

@router.callback_query(F.data =='Ryz5')
async def Ryz5(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 5 3600 \n Ядер 6 \n Потоков 12 \n Базовая частота 3.6 ГГц \n Максимальная частота 4.2 ГГц \n Кэш 1 уровня 96K (на ядро) \n Кэш 2 уровня 512K (на ядро) \n Кэш 3 уровня	32 Мегабайт(всего) \n Технологический процесс 7 nm, 12 нм \n Количество транзисторов 4,800 млн \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет	AM4 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RY2)
    await callback.message.delete()

@router.callback_query(F.data =='RAK2')
async def RAK2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 5 4500 \n Ядер 6 \n Потоков 12 \n Базовая частота 3.6 ГГц \n Максимальная частота 4.1 ГГц \n Кэш 1 уровня 64 Килобайт (на ядро) \n Кэш 2 уровня 512 Килобайт (на ядро) \n Кэш 3 уровня 8 Мегабайт (всего) \n Технологический процесс 7 нм \n Размер кристалла 156 мм2 \n Максимальная температура корпуса (TCase) 95 °C \n Количество транзисторов	9,800 млн \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM4 \n Энергопотребление (TDP)	65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Zenq)
    await callback.message.delete()

@router.callback_query(F.data =='Ryz7')
async def Ryz7(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 7 2700 \n Ядер 8 \n Потоков 16 \n Базовая частота 3.2 ГГц \n Максимальная частота 4.1 ГГц \n Скорость шины	4 = 8 GT/s \n Множитель	32 \n Кэш 1 уровня 96K (на ядро) \n Кэш 2 уровня 512K (на ядро) \n Кэш 3 уровня	16 Мегабайт (всего) \n Технологический процесс 12 нм \n Размер кристалла 192 мм2 \n Количество транзисторов	4,800 млн \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM4 \n Энергопотребление (TDP)	65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RY3)
    await callback.message.delete()

@router.callback_query(F.data =='RAK3')
async def RAK3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 7 3700 \n Ядер 8 \n Потоков 16 \n Базовая частота 3.6 ГГц \n Максимальная частота 4.4 ГГц \n Кэш 1 уровня 64 Килобайт (на ядро) \n Кэш 2 уровня 512 Килобайт (на ядро) \n Кэш 3 уровня	32 Мегабайт \n Технологический процесс 7 нм \n Размер кристалла	74 мм2 \n Максимальная температура корпуса (TCase) 95 °C \n Количество транзисторов	3,800 млн \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM4 \n Энергопотребление (TDP)	65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Zenq)
    await callback.message.delete()

@router.callback_query(F.data =='Ryz9')
async def Ryz9(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 9 3900 \n Ядер 12 \n Потоков 24 \n Базовая частота 3.1 ГГц \n Максимальная частота 4.3 ГГц \n Кэш 1 уровня 64 Килобайт (на ядро) \n Кэш 2 уровня 512 Килобайт (на ядро) \n Кэш 3 уровня 64 Мегабайт \n Технологический процесс 7 nm, 12 нм \n Размер кристалла 2x 74 мм2 \n Количество транзисторов 7,600 млн \n Поддержка 64 бит + \n Совместимость c Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM4 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RY4)
    await callback.message.delete()

@router.callback_query(F.data =='RAK4')
async def RAk4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 9 4900H \n Ядер 8 \n Потоков 16 \n Базовая частота 3.3 ГГц \n Максимальная частота 4.4 ГГц \n Множитель 33 \n Кэш 1 уровня 64 Килобайт (на ядро) \n Кэш 2 уровня 512 Килобайт (на ядро) \n Кэш 3 уровня 8 Мегабайт (всего) \n Технологический процесс	7 нм \n Размер кристалла 156 мм2 \n Максимальная температура ядра 105 °C \n Количество транзисторов	9,800 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет	FP6 \n Энергопотребление (TDP)	54 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Zenq)
    await callback.message.delete()


@router.callback_query(F.data == 'Ctg_Ryz2')
async def Ctg_Ryz2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Выберите категорию‼️', reply_markup=kb.Ryzen2)
    await callback.message.delete()


@router.callback_query(F.data == 'Rez5')
async def Rez5(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 5 5600 \n Ядер 6 \n Потоков 12 \n Базовая частота	3.5 ГГц \n Максимальная частота	4.4 ГГц \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня	512K (на ядро) \n Кэш 3-го уровня 32 Мб (всего) \n Технологический процесс 7 нм \n Размер кристалла	81 мм2 \n Максимальная температура корпуса (TCase) 95 °C \n Количество транзисторов 4,150 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM4 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RE1)
    await callback.message.delete()

@router.callback_query(F.data == 'Re1')
async def Re1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 5 7500F \n Ядер 6 \n Потоков 12 \n Базовая частота 3.7 ГГц \n Максимальная частота 5 ГГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня 1 Мб (на ядро) \n Кэш 3-го уровня 32 Мб (всего) \n Технологический процесс	5 нм \n Размер кристалла 71 мм2 \n Максимальная температура корпуса (TCase)	61 °C \n Количество транзисторов 6,570 млн \n Поддержка 64 бит + \n Свободный множитель	+ \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM5 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RE1_1)
    await callback.message.delete()

@router.callback_query(F.data == 'Ru1_1')
async def Ru1_1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 5 9600X \n Ядер 6 \n Потоков 12 \n Базовая частота 3.9 ГГц \n Максимальная частота 5.4 ГГц \n Кэш 1-го уровня 80 Кб (на ядро) \n Кэш 2-го уровня 1 Мб (на ядро) \n Кэш 3-го уровня 32 Мб (всего) \n Технологический процесс 4 нм \n Размер кристалла 70.6 мм2 \n Максимальная температура ядра 95 °C \n Количество транзисторов 8,315 млн \n Поддержка 64 бит + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM5 \n Энергопотребление (TDP) 65 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Ryzen2)
    await callback.message.delete()


@router.callback_query(F.data == 'Rez7')
async def Rez7(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 7 5800X \n Ядер 8 \n Потоков 16 \n Базовая частота 3.8 ГГц \n Максимальная частота 4.7 ГГц \n Множитель 38 \n Кэш 1-го уровня	512 Кб \n Кэш 2-го уровня 4 Мб \n Кэш 3-го уровня 32 Мб \n Технологический процесс 7 nm, 12 нм \n Размер кристалла 2 x 80.7 sq. mm; I/O = 125 мм2 \n Максимальная температура ядра 90 °C \n Максимальная температура корпуса (TCase) 95 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM4 \n Энергопотребление (TDP) 105 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RE2)
    await callback.message.delete()

@router.callback_query(F.data == 'Re2')
async def Re2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 7 7800X3D \n Ядер 8 \n Потоков 16 \n Базовая частота 4.2 ГГц \n Максимальная частота 5 ГГц \n Скорость шины 162 МГц \n Кэш 1-го уровня 64 Кб (на ядро) \n Кэш 2-го уровня	1 Мб (на ядро) \n Кэш 3-го уровня 96 Мб (всего) \n Технологический процесс 5 нм \n Размер кристалла 71 мм2 \n Максимальная температура ядра 89 °C \n Максимальная температура корпуса (TCase) 61 °C \n Количество транзисторов 11,270 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM5 \n Энергопотребление (TDP) 120 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RE2_1)
    await callback.message.delete()

@router.callback_query(F.data == 'Ru2_1')
async def Ru2_1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 7 9800X3D \n Ядер 8 \n Потоков 16 \n Базовая частота 4.7 ГГц \n Максимальная частота 5.2 ГГц \n Кэш 1-го уровня 80 Кб (на ядро) \n Кэш 2-го уровня 1 Мб (на ядро) \n Кэш 3-го уровня 96 Мб (всего) \n Технологический процесс 4 нм \n Размер кристалла 70.6 мм2 \n Количество транзисторов 8,315 млн \n Поддержка 64 бит + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 \n Сокет AM5 \n Энергопотребление (TDP) 120 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Ryzen2)
    await callback.message.delete()


@router.callback_query(F.data == 'Rez9')
async def Rez9(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 9 5950X \n Ядер 16 \n Потоков 32 \n Базовая частота 3.4 ГГц \n Максимальная частота 4.9 ГГц \n Множитель 34 \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 512K (на ядро) \n Кэш 3-го уровня 64 Мб \n Технологический процесс 7 nm, 12 нм \n Размер кристалла CPU cores: 2x 80.7 sq. mm., I/O: 125 мм2 \n Максимальная температура корпуса (TCase) 95 °C \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации	1 \n Сокет AM4 \n Энергопотребление (TDP) 105 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RE3)
    await callback.message.delete()

@router.callback_query(F.data == 'Re3')
async def Re3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 9 7950X3D \n Ядер 16 \n Потоков 32 \n Базовая частота 4.2 ГГц \n Максимальная частота 5.7 ГГц \n Скорость шины 64K (на ядро) \n Кэш 1-го уровня 64K (на ядро) \n Кэш 2-го уровня 1 Мб (на ядро) \n Кэш 3-го уровня 128 Мб (всего) \n Технологический процесс 5 nm, 6 нм \n Размер кристалла 2x 71 мм2 \n Максимальная температура ядра 89 °C \n Максимальная температура корпуса (TCase) 47 °C \n Количество транзисторов 13,140 млн \n Поддержка 64 бит + \n Совместимость с Windows 11 + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM5 \n Энергопотребление (TDP) 120 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.RE3_1)
    await callback.message.delete()

@router.callback_query(F.data == 'Ru3_1')
async def Ru3_1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Ryzen 9 9950X3D \n Ядер 16 \n Потоков 32 \n Базовая частота 4.3 ГГц \n Максимальная частота 5.7 ГГц \n Кэш 1-го уровня 80 Кб (на ядро) \n Кэш 2-го уровня 1 Мб (на ядро) \n Кэш 3-го уровня 128 Мб (всего) \n Технологический процесс 4 нм \n Размер кристалла 2x 70.6 мм2 \n Количество транзисторов 16,630 млн \n Поддержка 64 бит + \n Свободный множитель + \n ✅Совместимость: \n Макс. число процессоров в конфигурации 1 \n Сокет AM5 \n Энергопотребление (TDP) 170 Вт \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Ryzen2)
    await callback.message.delete()



#Ноутбуки
@router.callback_query(F.data == 'laptops')
async def laptops(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻Виды Ноутбуков❗', reply_markup=kb.CatalogL)
    await callback.message.delete()

#Lenovo
@router.callback_query(F.data =='Lenovo')
async def Lenov(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻Lenovo — один из крупнейших в мире производителей ноутбуков. Они славятся своим огромным разнообразием моделей: от бюджетных рабочих лошадок до мощных игровых монстров и элитных ультрабуков❗', reply_markup=kb.price1)
    await callback.message.delete()


@router.callback_query(F.data == 'maney50')
async def maney50(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Lenovo V15 G4 AMN Ноутбук 15.60" \n Процессор: AMD Ryzen 5 7520U \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: AMD Radeon 610M \n Без системы \n Цена зависит от магазина 47 986₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapt1)
    await callback.message.delete()

@router.callback_query(F.data == 'laf1')
async def laf1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Lenovo IPS 3 15ABR8 Ноутбук 15.6" \n Процессор: AMD Ryzen 7 5825U \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: AMD Radeon \n Windows Home \n Цена зависит от магазина 59 584₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price1)
    await callback.message.delete()


@router.callback_query(F.data == 'maney80')
async def maney80(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук Lenovo LOQ 15ARP9 серый \n Процессор: AMD Ryzen 5 7235HS (4 x 3.2 ГГц) \n Память: ОЗУ/16 ГБ, SSD/512 ГБ \n Видеокарта: GeForce RTX 3050 для ноутбуков / 6 ГБ \n ОС: без ОС \n Экран: 15.6" (1920x1080) \n Вес: 2.38 кг \n Цена зависит от магазина 81 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapt2)
    await callback.message.delete()

@router.callback_query(F.data == 'laf2')
async def laf2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук Lenovo LOQ 15IAX9E серый \n Процессор: Intel Core i5-12450HX (4 + 4 x 2.4 ГГц + 1.8 ГГц) \n Память: ОЗУ/16 ГБ, SSD/512 ГБ \n Видеокарта: GeForce RTX 3050 для ноутбуков / 6 ГБ \n ОС: Windows 11 Home \n Экран: 15.6" (1920x1080) \n Вес: 1.77 кг \n Цена зависит от магазина 74 499 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price1)
    await callback.message.delete()


@router.callback_query(F.data == 'maney100')
async def maney100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Lenovo LOQ 15IRX10 Игровой ноутбук 15.60" \n Процессор: Intel Core i5-13450HX \n Память: RAM 16 ГБ, SSD 1024 ГБ \n Видеокарта: NVIDIA GeForce RTX 5060 для ноутбуков (8 Гб) \n Без системы \n Цена зависит от магазина 107 727₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapt3)
    await callback.message.delete()

@router.callback_query(F.data == 'laf3')
async def laf3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Lenovo LOQ 17IRX10 Игровой ноутбук 17.3" \n Процессор: Intel Core i7-13700HX \n Память: RAM 16 ГБ, SSD 1024 ГБ \n Видеокарта: NVIDIA GeForce RTX 5060 для ноутбуков (8 Гб) \n Без системы \n Цена зависит от магазина 117 813₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price1)
    await callback.message.delete()


@router.callback_query(F.data == 'maney150')
async def maney150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='15.6" Ноутбук Lenovo LOQ 15IRX10 серый \n Процессор: Intel Core i7-14700HX (8 + 12 x 2.1 ГГц + 1.5 ГГц) \n Память: ОЗУ/24 ГБ, SSD/512 ГБ \n Видеокарта: GeForce RTX 5060 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 15.6" (1920x1080) \n Вес: 2.4 кг \n Цена зависит от магазина 149 499 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapt4)
    await callback.message.delete()

@router.callback_query(F.data == 'laf4')
async def laf4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук Lenovo LOQ 15IRX10 серый \n Процессор: Intel Core i7-14700HX (8 + 12 x 2.1 ГГц + 1.5 ГГц) \n Память: ОЗУ/16 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5060 для ноутбуков / 8 ГБ \n ОС: Windows 11 Home \n Экран: 15.6" (1920x1080) \n Вес: 2.4 кг \n Цена зависит от магазина 159 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price1)
    await callback.message.delete()


#HP
@router.callback_query(F.data == 'HP')
async def  HP(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻HP (Hewlett-Packard) — один из крупнейших производителей ноутбуков в мире. Они предлагают огромный выбор моделей: от бюджетных для учебы до мощных игровых и профессиональных рабочих станций‼️', reply_markup=kb.price2)
    await callback.message.delete()


@router.callback_query(F.data == 'manei80')
async def manei80(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HP OMEN 10 Игровой ноутбук 16" \n Процессор: Intel Core i7-13620H \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: NVIDIA GeForce RTX 4060 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 79 400₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapr1)
    await callback.message.delete()

@router.callback_query(F.data == 'Lari1')
async def Lari1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HP OMEN 10 Игровой ноутбук 16" \n Процессор: Intel Core i7-14650HX \n Память: RAM 16 ГБ, SSD 1024 ГБ \n Видеокарта: NVIDIA GeForce RTX 4060 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 88 250₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price2)
    await callback.message.delete()


@router.callback_query(F.data == 'manei100')
async def manei100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук HP Victus 15-FB3093DX серый \n Процессор: AMD Ryzen 7 7445HS (2 + 4 x 3.55 ГГц + 3.2 ГГц) \n Память: ОЗУ/16 ГБ, SSD/512 ГБ \n Видеокарта: GeForce RTX 4050 для ноутбуков / 6 ГБ \n sОС: Windows 11 Home \n Экран: 15.6" (1920x1080) \n Вес: 2.29 кг \n Цена зависит от магазина 100 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapr2)
    await callback.message.delete()

@router.callback_query(F.data == 'Lari2')
async def Lari2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HP Ноутбук 16" \n Процессор: Intel Core Ultra 7 155U \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: Intel Arc Graphics \n Windows Pro \n Цена зависит от магазина 110 494₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price2)
    await callback.message.delete()


@router.callback_query(F.data == 'manei150')
async def manei150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HP Omen 16 2025 Игровой ноутбук 16" \n Процессор: AMD Ryzen 9 8945HX \n Память: RAM 32 ГБ, SSD 1024 ГБ \n Видеокарта: NVIDIA GeForce RTX 5060 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 163 542₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapr3)
    await callback.message.delete()

@router.callback_query(F.data == 'Lari3')
async def Lari3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук HP Victus 15-fa2093dx серый \n Процессор: Intel Core i7-13620H (6 + 4 x 2.4 ГГц + 1.8 ГГц) \n Память: ОЗУ/16 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5060 для ноутбуков / 8 ГБ \n ОС: Windows 11 Home \n Экран: 15.6" (1920x1080) \n Вес: 2.29 кг \n Цена зависит от магазина 175 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price2)
    await callback.message.delete()


#Acer
@router.callback_query(F.data == 'Acer')
async def Acer(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻Acer — это тайваньская компания, один из крупнейших производителей компьютеров и ноутбуков в мире. Они славятся широким ассортиментом: от бюджетных моделей для учебы до мощных игровых монстров‼️ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price3)
    await callback.message.delete()


@router.callback_query(F.data == 'manep50')
async def manep50(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Acer Aspire 3 A314-42P-R7LU Ноутбук 14" \n Процессор: AMD Ryzen 7 5700U \n Память: RAM 8 ГБ, SSD 512 ГБ \n Видеокарта: AMD Radeon Graphics \n Без системы \n Цена зависит от магазина 52 203₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapy1)
    await callback.message.delete()

@router.callback_query(F.data == 'lay1')
async def lay1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Acer Acer Nitro AN515-57 Игровой ноутбук 15.6" \n Процессор: Intel Core i7-11800H \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: NVIDIA GeForce RTX 3060 (6 Гб) \n Windows Pro \n Цена зависит от магазина 60 491₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price3)
    await callback.message.delete()


@router.callback_query(F.data == 'manep80')
async def manep80(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Acer Aspire Lite NX.D5HEM.003 Ноутбук 15.6" \n Процессор: Intel Core i5-13420H \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: Intel UHD Graphics \n Windows Pro \n Цена зависит от магазина 77 253₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapy2)
    await callback.message.delete()

@router.callback_query(F.data == 'lay2')
async def lay2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Acer Predator Helios Neo Игровой ноутбук 16" \n Процессор: Intel Core i5-14500HX \n Память: RAM 16 ГБ, SSD 1024 ГБ \n Видеокарта: NVIDIA GeForce RTX 4060 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 82 170₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price3)
    await callback.message.delete()


@router.callback_query(F.data == 'manep100')
async def manep100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук Acer Nitro V 15 ANV15-52-56DS черный \n Процессор: Intel Core i5-13420H (4 + 4 x 2.1 ГГц + 1.5 ГГц) \n Память: ОЗУ/16 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5050 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 15.6" (1920x1080) \n Вес: 2.1 кг \n Цена зависит от магазина 100 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapy3)
    await callback.message.delete()

@router.callback_query(F.data == 'lay3')
async def lay3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук Acer Nitro V 16 ANV16-41-R7HN черный \n Процессор: AMD Ryzen 5 8645HS (6 x 4.3 ГГц) \n Память: ОЗУ/16 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 4060 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 16" (1920x1200) \n Вес: 2.5 кг \n Цена зависит от магазина 121 499 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price3)
    await callback.message.delete()


@router.callback_query(F.data == 'manep150')
async def manep150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук Acer Nitro V 17 AI ANV17-41-R6CD черный \n Процессор: AMD Ryzen 7 260 (8 x 3.8 ГГц) \n Память: ОЗУ/16 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5060 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 17.3" (1920x1080) \n Вес: 3.1 кг \n Цена зависит от магазина 143 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapy4)
    await callback.message.delete()

@router.callback_query(F.data == 'lay4')
async def lay4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук Acer Predator Helios Neo 16 AI PHN16-73-76VQ черный \n Процессор: Intel Core Ultra 7 255HX (8 + 12 x 2.4 ГГц + 1.8 ГГц) \n Память: ОЗУ/32 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5060 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 16" (2560x1600) \n Вес: 2.7 кг \n Цена зависит от магазина 183 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price3)
    await callback.message.delete()


#MSI
@router.callback_query(F.data == 'MSI')
async def MS(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻MSI (Micro-Star International) — это одни из самых популярных устройств на рынке, особенно среди геймеров, разработчиков и профессиональных пользователей, работающих с тяжелой графикой (3D-моделирование, видео)‼️', reply_markup=kb.price4)
    await callback.message.delete()


@router.callback_query(F.data == 'maner80')
async def maner80(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Acer Ноутбук 15" \n Процессор: AMD Ryzen 7 5825U \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: AMD Radeon Graphics \n Windows Pro \n Цена зависит от магазина 81 297₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapi2)
    await callback.message.delete()

@router.callback_query(F.data == 'lai2')
async def lai2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Acer Nitro 6 Игровой ноутбук 16" \n Процессор: Intel Core i5-14450HX \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: NVIDIA GeForce RTX 4070 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 86 149₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price4)
    await callback.message.delete()


@router.callback_query(F.data == 'maner100')
async def maner100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук MSI Cyborg 17 B2RWEKG-278XRU черный \n Процессор: Intel Core 5 210H (4 + 4 x 2.2 ГГц + 1.6 ГГц) \n Память: ОЗУ/16 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5050 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 17.3" (1920x1080) \n Вес: 2.5 кг \n Цена зависит от магазина 114 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapi3)
    await callback.message.delete()

@router.callback_query(F.data == 'lai3')
async def lai3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Acer ANV15-52-57BB Игровой ноутбук 15.60" \n Процессор: Intel Core i5-13420H \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: NVIDIA GeForce RTX 5050 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 103 621₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price4)
    await callback.message.delete()


@router.callback_query(F.data == 'maner150')
async def maner150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='MSI Crosshair A16 HX D7WGKG-029CN \n Процессор: AMD Ryzen 9 7945HX \n Видеокарта: NVIDIA GeForce RTX 5070 (115 Вт, GDDR7 8 ГБ) \n Память: RAM 16 ГБ, SSD 1024 ГБ \n  Windows Home \n Цена зависит от магазина 165 144₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapi4)
    await callback.message.delete()

@router.callback_query(F.data == 'lai4')
async def lai4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='MSI A16 AI+ C3HWGKG-030XRU Игровой ноутбук 16.00" \n Процессор: AMD Ryzen AI 7 350 \n Память: RAM 32 ГБ, SSD 1024 ГБ \n Видеокарта: NVIDIA GeForce RTX 5070 для ноутбуков (8 Гб) \n Без системы \n Цена зависит от магазина 173 634₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price4)
    await callback.message.delete()


#Gigabyte
@router.callback_query(F.data =='Gigabyte')
async def Gigabyt(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻Gigabyte — это устройства тайваньской компании, известной прежде всего своими материнскими платами и видеокартами. В сегменте ноутбуков Gigabyte делает ставку на гейминг (серия AORUS) и создание контента (серия AERO), хотя также выпускает и бюджетные/офисные модели (серия G)‼️', reply_markup=kb.price5)
    await callback.message.delete()


@router.callback_query(F.data == 'maneq100')
async def maneq100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук GIGABYTE GAMING A16 3TH черный \n Процессор: AMD Ryzen 7 260 (8 x 3.8 ГГц) \n Память: ОЗУ/16 ГБ, SSD/512 ГБ \n Видеокарта: GeForce RTX 5050 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 16" (1920x1200) \n Вес: 2.2 кг \n Цена зависит от магазина 106 499 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapo4)
    await callback.message.delete()

@router.callback_query(F.data == 'lao4')
async def lao4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук GIGABYTE GAMING A16 CTH черный \n Процессор: Intel Core i5-13420H (4 + 4 x 2.1 ГГц + 1.5 ГГц) \n Память: ОЗУ/16 ГБ, SSD/512 ГБ \n Видеокарта: GeForce RTX 5050 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 16" (1920x1200) \n Вес: 2.2 кг \n Цена зависит от магазина 102 499 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price5)
    await callback.message.delete()


@router.callback_query(F.data == 'maneq150')
async def maneq150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук GIGABYTE AERO X16 1VH серый \n Процессор: AMD Ryzen AI 7 350 (4 + 4 x 2 ГГц + 2 ГГц) \n Память: ОЗУ/32 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5060 для ноутбуков / 8 ГБ \n ОС: без ОС \n Экран: 16" (2560x1600) \n Вес: 1.9 кг \n Цена зависит от магазина 141 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapo5)
    await callback.message.delete()

@router.callback_query(F.data == 'lao5')
async def lao5(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Ноутбук GIGABYTE AERO X16 1WH белый \n Процессор: AMD Ryzen AI 7 350 (4 + 4 x 2 ГГц + 2 ГГц) \n Память: ОЗУ/16 ГБ, SSD/1000 ГБ \n Видеокарта: GeForce RTX 5070 для ноутбуков / 8 ГБ \n ОС: Windows 11 Home \n Экран: 16" (2560x1600) \n Вес: 1.9 кг \n Цена зависит от магазина 161 999 ₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price5)
    await callback.message.delete()


#Huawei
@router.callback_query(F.data =='Huawei')
async def Huawei(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻Huawei Technologies Co., Ltd. — китайская технологическая компания, основанная в 1987 году Рэн Жэнфеем. Она является одним из мировых лидеров в области телекоммуникационного оборудования, сетевых решений и потребительской электроники❗', reply_markup=kb.price6)
    await callback.message.delete()


@router.callback_query(F.data == 'manew50')
async def manew50(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI Matebook D16 Ноутбук 16" \n Процессор: Intel Core i5-12450H \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: Intel Iris Xe Graphics \n Windows Home \n Цена зависит от магазина 55 003₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapg1)
    await callback.message.delete()

@router.callback_query(F.data == 'lag1')
async def lag1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI MateBook D14 Ноутбук 14" \n Процессор: Intel Core i5-13420H \n Память: RAM 16 ГБ, SSD 1000 ГБ \n Видеокарта: Intel UHD Graphics \n Без системы \n Цена зависит от магазина 57 842₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price6)
    await callback.message.delete()


@router.callback_query(F.data == 'manew80')
async def manew80(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI MateBook 14 Green Ноутбук 14.2" \n Процессор: Intel Core Ultra 5 125H \n Память: RAM 16 ГБ 512 ГБ \n Видеокарта: Intel Arc Graphics \n Без системы \n Цена зависит от магазина 88 070₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapg2)
    await callback.message.delete()

@router.callback_query(F.data == 'lag2')
async def lag2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI Huawei MateBook D 16 Ноутбук 16" \n Процессор: Intel Core i5-13420H \n Память: RAM 16 ГБ, SSD 1024 ГБ \n Видеокарта: Intel UHD Graphics \n Windows Pro \n Цена зависит от магазина 86 872₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price6)
    await callback.message.delete()


@router.callback_query(F.data == 'manew100')
async def manew100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI WIKO Hi Matebook 14 Ноутбук 14" \n Процессор: AMD Ryzen 7 H 255 \n Память: RAM 32 ГБ, SSD 1024 ГБ \n Видеокарта: AMD Radeon 780M \n Windows Home \n Цена зависит от магазина 98 156₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapg3)
    await callback.message.delete()

@router.callback_query(F.data == 'lag3')
async def lag3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI MateBook D16 MCLG-X 53014QLA Ноутбук 16" \n Процессор: Intel Core i5-13420H \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: Intel UHD Graphics \n Windows Home \n Цена зависит от магазина 114 723₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price6)
    await callback.message.delete()


@router.callback_query(F.data == 'manew150')
async def manew150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI MateBook X Pro Ноутбук 14.2" \n Процессор: Intel Core Ultra 7 155H \n Память: RAM 16 ГБ, SSD 1000 ГБ \n Видеокарта: Intel Arc Graphics \n Без системы \n Цена зависит от магазина 161 017₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Lapg4)
    await callback.message.delete()

@router.callback_query(F.data == 'lag4')
async def lag4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='HUAWEI MateBook 14 FLMH-X 53014HYC Ноутбук 14.2" \n Процессор: Intel Core Ultra 7 155H \n Память: RAM 16 ГБ, SSD 1024 ГБ \n Видеокарта: Intel Arc Graphics \n Windows Home \n Цена зависит от магазина 182 652₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price6)
    await callback.message.delete()


@router.callback_query(F.data == 'Dell')
async def Dell(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='💻Ноутбуки Dell — это огромная экосистема, где под разные задачи созданы отдельные, четко разграниченные серии❗', reply_markup=kb.price7)
    await callback.message.delete()


@router.callback_query(F.data == 'maneo50')
async def maneo50(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell Ноутбук 14" \n Процессор: Intel Core i5-1345U \n Память: RAM 16 ГБ, SSD 1024 ГБ \n Видеокарта: Intel UHD Graphics \n Windows Pro \n Цена зависит от магазина 65 830₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Del1)
    await callback.message.delete()

@router.callback_query(F.data == 'Dale1')
async def Dale1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell Latitude 9420 Ноутбук 14" \n Процессор: Intel Core i7-1185G7 \n Память: RAM 16 ГБ, SSD 256 ГБ \n Видеокарта: Intel Iris Xe Graphics \n Windows Pro \n Цена зависит от магазина 68 943₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price7)
    await callback.message.delete()


@router.callback_query(F.data == 'maneo80')
async def maneo80(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell Ноутбук 14" \n Процессор: Intel Core i7-1265U \n Память: RAM 32 ГБ, SSD 1024 ГБ \n Видеокарта: Intel Iris Xe Graphics \n Windows Pro \n Цена зависит от магазина 82 287₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Del2)
    await callback.message.delete()

@router.callback_query(F.data == 'Dale2')
async def Dale2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell Latitude 9420 Ноутбук 14" \n Процессор: Intel Core i7-1185G7 \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: Intel Iris Xe Graphics \n Windows Pro \n Цена зависит от магазина 83 808₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price7)
    await callback.message.delete()


@router.callback_query(F.data == 'maneo100')
async def maneo100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell 5450 Ноутбук 14.00" \n Процессор: Intel Core Ultra 7 155U \n Память: RAM 16 ГБ, SSD 512 ГБ \n Видеокарта: Intel Graphics \n Linux \n Цена зависит от магазина 108 650₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Del3)
    await callback.message.delete()

@router.callback_query(F.data == 'Dale3')
async def Dale3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell Игровой ноутбук 15.6" \n Процессор: Intel Core i7-13650HX \n Память: RAM 32 ГБ, SSD 512 ГБ \n Видеокарта: NVIDIA GeForce RTX 4060 для ноутбуков (8 Гб) \n Windows Pro \n Цена зависит от магазина 92 762₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price7)
    await callback.message.delete()


@router.callback_query(F.data == 'maneo150')
async def maneo150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell G16 7630 Игровой ноутбук 16" \n Процессор: Intel Core i7-13650HX \n Память: RAM 32 ГБ, SSD 1024 ГБ \n Видеокарта: NVIDIA GeForce RTX 4060 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 142 741₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Del4)
    await callback.message.delete()

@router.callback_query(F.data == 'Dale4')
async def Dale4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Dell G16 7630 Игровой ноутбук 16" \n Процессор: Intel Core i7-13650HX \n Память: RAM 32 ГБ, SSD 2048 ГБ \n Видеокарта: NVIDIA GeForce RTX 4060 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 157 919₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price7)
    await callback.message.delete()


@router.callback_query(F.data == 'MacBook')
async def MacBook(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='MacBook — это линейка ноутбуков Apple. Они отличаются тонким корпусом, качественным экраном, высокой производительностью, длительным временем работы от батареи и работают на операционной системе macOS.', reply_markup=kb.price8)
    await callback.message.delete()


@router.callback_query(F.data == 'maneb50')
async def maneb50(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Air 13 \n (M1, 8C CPU, 8C GPU, 2020) \n 8/256Gb SSD \n (MGN93) Silver \n Цена зависит от магазина 59 490₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Mac1)
    await callback.message.delete()

@router.callback_query(F.data == 'Mace1')
async def Mace1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Air 13 \n (M2, 8C CPU, 8C GPU, 2022) \n 8/256Gb SSD \n (MLY13) Starlight \n Цена зависит от магазина 67 490₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price8)
    await callback.message.delete()


@router.callback_query(F.data == 'maneb100')
async def maneb100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Air 15 \n (M4 10C CPU, 10C GPU, 2025) \n 16/256Gb SSD \n (MW1L3) Midnight \n Цена зависит от магазина 107 890₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Mac2)
    await callback.message.delete()

@router.callback_query(F.data == 'Mace2')
async def Mace2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Air 13 \n (M5, 10C CPU, 10C GPU, 2026) \n 16/1Tb SSD \n Midnight \n Цена зависит от магазина 127 090₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price8)
    await callback.message.delete()


@router.callback_query(F.data == 'maneb150')
async def maneb150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Air 15 \n (M5, 10C CPU, 10C GPU, 2026) \n 16/1Tb SSD \n Starlight \n Цена зависит от магазина 155 590₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Mac3)
    await callback.message.delete()

@router.callback_query(F.data == 'Mace3')
async def Mace3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Air 15 \n (M5, 10C CPU, 10C GPU, 2026) \n 24/1Tb SSD \n Sky Blue \n Цена зависит от магазина 169 090₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price8)
    await callback.message.delete()


@router.callback_query(F.data == 'maneb200')
async def maneb200(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Pro 16 \n (M4 Pro 14C CPU, 20C GPU, 2024) \n 24/512Gb SSD \n (MX2T3) Silver \n Цена зависит от магазина 212 890₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Mac4)
    await callback.message.delete()

@router.callback_query(F.data == 'Mace4')
async def Mace4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='Apple MacBook Pro 16 \n (M5 Pro, 18C CPU, 20C GPU, 2026) \n 24/1Tb SSD \n Silver \n Цена зависит от магазина 284 590₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price8)
    await callback.message.delete()



@router.callback_query(F.data == 'Asus')
async def Asus(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='ASUS - тайваньская мультинациональная компания, один из ведущих мировых производителей компьютерной техники и электроники.', reply_markup=kb.price9)
    await callback.message.delete()

@router.callback_query(F.data == 'maneg50')
async def maneg50(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS VivoBook 15 \n Intel Core i5-1235U (2 + 8 x 1.3 ГГц + 0.9 ГГц) \n ОЗУ/8 ГБ, SSD/512 ГБ \n без ОС \n 15.6" (1920x1080) \n 3800 мА*ч \n 1.7 кг \n Цена зависит от магазина 56 999₽ \n ⚠️Советую взять консультацию у специалистов❗',reply_markup=kb.Asu1)
    await callback.message.delete()
    
@router.callback_query(F.data == 'AS1')
async def AS1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS ExpertBook \n Процессор: AMD Ryzen 5 150 (6 x 3.3 ГГц) \n ОЗУ/8 ГБ, SSD/512 ГБ \n Windows 11 Home \n 15.6" (1920x1080) \n 1.6 кг \n Цена зависит от магазина 64 999₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price9)
    await callback.message.delete()


@router.callback_query(F.data == 'maneg80')
async def maneg80(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS Ноутбук 15.6" \n Intel Core i7-13620H \n RAM 16 ГБ, SSD 512 ГБ \n Intel UHD Graphics \n Цена зависит от магазина 76 770₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Asu2)
    await callback.message.delete()

@router.callback_query(F.data == 'AS2')
async def AS2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS UM3406GA-QD118 Ноутбук 14.00" \n AMD Ryzen AI 5 \n RAM 16 ГБ, SSD 1024 ГБ \n AMD Radeon 840M \n Без системы \n Цена зависит от магазина 83 627₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price9)
    await callback.message.delete()


@router.callback_query(F.data == 'maneg100')
async def maneg100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS Magic Bar 7Plus Игровой ноутбук 17.3" \n AMD Ryzen 9 7845HX \n RAM 16 ГБ, SSD 1024 ГБ \n NVIDIA GeForce RTX 4060 (8 Гб) \n Windows Home \n Цена зависит от магазина 113 866₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Asu3)
    await callback.message.delete()

@router.callback_query(F.data == 'AS3')
async def AS3(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS Игровой ноутбук \n Intel Core i5-14450HX \n RAM 16 ГБ, SSD 512 ГБ \n NVIDIA GeForce RTX 5060 (8 Гб) \n Без системы \n Цена зависит от магазина 128 971₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price9)
    await callback.message.delete()


@router.callback_query(F.data == 'maneg150')
async def maneg150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS TUF Gaming A18 Игровой ноутбук 18" \n AMD Ryzen 9 8940HX \n RAM 16 ГБ, SSD 512 ГБ \n NVIDIA GeForce RTX 5070 для ноутбуков (8 Гб) \n Без системы \n Цена зависит от магазина 171 784₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Asu4)
    await callback.message.delete()

@router.callback_query(F.data == 'AS4')
async def AS4(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅ASUS TUF Gaming A16(2025) Игровой ноутбук 16" \n AMD Ryzen 9 9955HX \n RAM 32 ГБ, SSD 1024 ГБ \n NVIDIA GeForce RTX 5070 для ноутбуков (8 Гб) \n Windows Home \n Цена зависит от магазина 174 759₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price9)
    await callback.message.delete()


@router.callback_query(F.data == 'Samsung')
async def Samsung(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text=' Samsung - один из крупнейших мировых технологических и промышленных гигантов.', reply_markup=kb.price10)
    await callback.message.delete()

@router.callback_query(F.data == 'maned100')
async def maned100(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Samsung Galaxy Book 4 NP750 Ноутбук 15.6" \n Intel Core i5-1335U \n RAM 16 ГБ, SSD 512 ГБ \n Intel Iris Xe Graphics \n Windows Home \n Цена зависит от магазина 91 748₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Sam1)
    await callback.message.delete()

@router.callback_query(F.data == 'SM1')
async def SM1(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Samsung Galaxy book 4 Ноутбук 15" \n Intel Core 7 150U \n RAM 16 ГБ 512 ГБ \n Intel Graphics \n Windows Home \n Цена зависит от магазина 103 577₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price10)
    await callback.message.delete()


@router.callback_query(F.data == 'maned150')
async def maned150(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Samsung NP750 Ноутбук 15.60" \n Intel Core Ultra 7 256V \n RAM 16 ГБ, SSD 512 ГБ \n Intel Arc 140V \n Windows Home \n Цена зависит от магазина 165 027₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.Sam2)
    await callback.message.delete()

@router.callback_query(F.data == 'SM2')
async def SM2(callback: CallbackQuery):
    await callback.answer()
    await callback.message.reply(text='✅Samsung Galaxy Book 4 Pro Ноутбук 16" \n Intel Core Ultra 5 125U \n RAM 16 ГБ, SSD 512 ГБ \n Intel Arc Graphics \n Windows Home \n Цена зависит от магазина 186 738₽ \n ⚠️Советую взять консультацию у специалистов❗', reply_markup=kb.price10)
    await callback.message.delete()
