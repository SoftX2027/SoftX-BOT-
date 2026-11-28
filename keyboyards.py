from aiogram.types import (ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton)

Rip = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Rik', style='success')]
])

#Назад из функции Отзывы, Соц Сети, Описание
Opit = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

Nect = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='desc', style='success'),InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

Nect2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

Nect3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

#Меню
main = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='📝Описание', callback_data='description'), InlineKeyboardButton(text='⚙️Категория 1️⃣', callback_data='Vcat')],
    [InlineKeyboardButton(text='📲Обновление:🔓', callback_data='update', style='primary'), InlineKeyboardButton(text='⚙️Категория 2️⃣', callback_data='Vcit')],
    [InlineKeyboardButton(text='⚡Отзывы', callback_data='Review'), InlineKeyboardButton(text='🌐Мои Соц Сети', callback_data='Networks')], 
    [InlineKeyboardButton(text='🧾Прайс заказа бота', callback_data='Prise', style='primary')]
])

Net = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Telegram', url='https://t.me/AiSoftX_TG', style='primary'), InlineKeyboardButton(text='X-Twitter', url='https://x.com/SoftX_2975', style='primary')],
    [InlineKeyboardButton(text='VK', url='https://vk.ru/softx_2026', style='primary'), InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

#Дополнение к разделу Обновления + кнопка назад
Dop = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='➕Дополнение', callback_data='Dop_Update'), InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

Nekt = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='update', style='danger')]
])

#Категории
Categore = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='📼Видеокарты', callback_data='Vid'), InlineKeyboardButton(text='📼Оперативная Память', callback_data='RAM')],
    [InlineKeyboardButton(text='📚Сравнение', callback_data='1')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

Category = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🖥️Процессоры', callback_data='proc'), InlineKeyboardButton(text='💻Ноутбуки', callback_data='laptops')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Rik', style='danger')]
])

Categorys = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⚙️ AMD',callback_data='AMD'), InlineKeyboardButton(text='⚙️ Intel', callback_data='Intel')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Vcat', style='danger')]
])

#Каталог ноутбуков
CatalogL = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💻Lenovo', callback_data='Lenovo'), InlineKeyboardButton(text='💻HP', callback_data='HP')],
    [InlineKeyboardButton(text='💻Acer', callback_data='Acer'), InlineKeyboardButton(text='💻MSI', callback_data='MS')],
    [InlineKeyboardButton(text='💻Gigabyte ', callback_data='Gigabyte'), InlineKeyboardButton(text='💻Huawei', callback_data='Huawei')],
    [InlineKeyboardButton(text='💻Dell', callback_data='Dell'), InlineKeyboardButton(text='💻MacBook', callback_data='MacBook')],
    [InlineKeyboardButton(text='💻Asus', callback_data='Asus'), InlineKeyboardButton(text='💻Samsung', callback_data='Samsung')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Vcat', style='danger')]
])

#Прайсы цен ноутбуков.
price1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸50.000', callback_data='maney50'), InlineKeyboardButton(text='💸80.000', callback_data='maney80')],
    [InlineKeyboardButton(text='💸100.000', callback_data='maney100'), InlineKeyboardButton(text='💸150.000', callback_data='maney150')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapt1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='laf1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapt2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='laf2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapt3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='laf3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapt4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='laf4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸80.000', callback_data='manei80'), InlineKeyboardButton(text='💸100.000', callback_data='manei100')],
    [InlineKeyboardButton(text='💸150.000', callback_data='manei150'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapr1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Lari1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapr2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Lari2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapr3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Lari3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸50.000', callback_data='manep50'), InlineKeyboardButton(text='💸80.000', callback_data='manep80')],
    [InlineKeyboardButton(text='💸100.000', callback_data='manep100'), InlineKeyboardButton(text='💸150.000', callback_data='manep150')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapy1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lay1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapy2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lay2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapy3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lay3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapy4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lay4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸80.000', callback_data='maner80'), InlineKeyboardButton(text='💸100.000', callback_data='maner100')],
    [InlineKeyboardButton(text='💸150.000', callback_data='maner150'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapi2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lai2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapi3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lai3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapi4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lai4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price5 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸100.000', callback_data='maneq100'), InlineKeyboardButton(text='💸150.000', callback_data='maneq150')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapo4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lao4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapo5 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lao5', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price6 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸50.000', callback_data='manew50'), InlineKeyboardButton(text='💸80.000', callback_data='manew80')],
    [InlineKeyboardButton(text='💸100.000', callback_data='manew100'), InlineKeyboardButton(text='💸150.000', callback_data='manew150')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapg1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lag1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapg2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lag2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapg3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lag3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Lapg4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='lag4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price7 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸50.000', callback_data='maneo50'), InlineKeyboardButton(text='💸80.000', callback_data='maneo80')],
    [InlineKeyboardButton(text='💸100.000', callback_data='maneo100'), InlineKeyboardButton(text='💸150.000', callback_data='maneo150')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Del1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Dale1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Del2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Dale2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Del3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Dale3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Del4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Dale4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price8 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸50.000', callback_data='maneb50'), InlineKeyboardButton(text='💸100.000', callback_data='maneb100')],
    [InlineKeyboardButton(text='💸150.000', callback_data='maneb150'), InlineKeyboardButton(text='💸200.000', callback_data='maneb200')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Mac1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Mace1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Mac2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Mace2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Mac3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Mace3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Mac4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Mace4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


price9 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸50.000', callback_data='maneg50'), InlineKeyboardButton(text='💸80.000', callback_data='maneg80')],
    [InlineKeyboardButton(text='💸100.000', callback_data='maneg100'), InlineKeyboardButton(text='💸150.000', callback_data='maneg150')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Asu1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='AS1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Asu2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='AS2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Asu3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='AS3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Asu4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='AS4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])



price10 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💸100.000', callback_data='maned100'), InlineKeyboardButton(text='💸150.000', callback_data='maned150')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Sam1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='SM1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])

Sam2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='SM2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='laptops', style='danger')]
])


#Католог процессоров Intel
CatalogP = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Intel до 14', callback_data='characteristics_2'), InlineKeyboardButton(text='💠Intel Core Ultra', callback_data='characteristics_3')],
    [InlineKeyboardButton(text='💠Приставка KF F H', callback_data='Prefix'), InlineKeyboardButton(text='💠Intel до 9', callback_data='characteristics_4')],
    [InlineKeyboardButton(text='💠Intel Xeon', callback_data='Xeo'), InlineKeyboardButton(text='⬅️Назад', callback_data='proc', style='danger')]
])

#Прайс Intel до 9 поколения + конпки далее и назад
Int = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠 i3', callback_data='i3'), InlineKeyboardButton(text='💠 i5', callback_data='i5')],
    [InlineKeyboardButton(text='💠 i7', callback_data='i7'), InlineKeyboardButton(text='💠 i9', callback_data='i9')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Intel', style='danger')]
])

Kip1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_4', style='danger')]
])

Kip1_2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup1_2', style='success')]
])

Kip2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_4', style='danger')]
])

Kip2_2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup2_2', style='success')]
])

Kip3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_4', style='danger')]
])

Kip3_3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup3_3', style='success')]
])

Kip4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_4', style='danger')]
])

Kip4_4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Tup4_4', style='success')]
])


#Xeon кнопки назад + прайс процессоров
Xep = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠 XeonE', callback_data='xeon_e'), InlineKeyboardButton(text='💠 Xeon 6', callback_data='X6')],
    [InlineKeyboardButton(text='💠 Xeon E3 1200 v1', callback_data='E3v1'), InlineKeyboardButton(text='💠 Xeon E3 1200 v2', callback_data='E3v2')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Intel', style='danger')]
])

Xeon_X6 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠6503P-B', callback_data='P03B'), InlineKeyboardButton(text='💠6513P-B', callback_data='P13B')],
    [InlineKeyboardButton(text='💠6516P-B', callback_data='P16B'), InlineKeyboardButton(text='💠6523P-B', callback_data='P23B')],
    [InlineKeyboardButton(text='💠6543P-B', callback_data='P43B'), InlineKeyboardButton(text='💠6546P-B', callback_data='P46B')],
    [InlineKeyboardButton(text='💠6553P-B', callback_data='P53B'), InlineKeyboardButton(text='💠6556P-B', callback_data='P56B')],
    [InlineKeyboardButton(text='💠6563P-B', callback_data='P63B'), InlineKeyboardButton(text='💠6706P-B', callback_data='P06B')],
    [InlineKeyboardButton(text='💠6716P-B', callback_data='P716B'), InlineKeyboardButton(text='💠6726P-B', callback_data='P26B')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Xeo', style='danger')]
])

Xi1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi5 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi6 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi7 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi9 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi10 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi11 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])

Xi12 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='X6', style='danger')]
])


Xeon_E3v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Xeon E3 1220L', callback_data='E320L'), InlineKeyboardButton(text='💠Xeon E3 1220', callback_data='E320')],
    [InlineKeyboardButton(text='💠Xeon E3 1225', callback_data='E325'), InlineKeyboardButton(text='💠Xeon E3 1230', callback_data='E330')],
    [InlineKeyboardButton(text='💠Xeon E3 1235', callback_data='E335'), InlineKeyboardButton(text='💠Xeon E3 1240', callback_data='E340')],
    [InlineKeyboardButton(text='💠Xeon E3 1245', callback_data='E345'), InlineKeyboardButton(text='💠Xeon E3 1260L', callback_data='E360L')],
    [InlineKeyboardButton(text='💠Xeon E3 1270', callback_data='E370'), InlineKeyboardButton(text='💠Xeon E3 1275', callback_data='E375')],
    [InlineKeyboardButton(text='💠Xeon E3 1280', callback_data='E380'), InlineKeyboardButton(text='💠Xeon E3 1290', callback_data='E390')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Xeo', style='danger')]
])

E1v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E2v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E3v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E4v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E5v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E6v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E7v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E8v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E9v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E10v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E11v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

E12v1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v1', style='danger')]
])

Xeon_E3v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Xeon E3 1220L v2', callback_data='E320Lv2'), InlineKeyboardButton(text='💠Xeon E3 1220 v2', callback_data='E320v2')],
    [InlineKeyboardButton(text='💠Xeon E3 1225 v2', callback_data='E325v2'), InlineKeyboardButton(text='💠Xeon E3 1230 v2', callback_data='E330v2')],
    [InlineKeyboardButton(text='💠Xeon E3 1240 v2', callback_data='E340v2'), InlineKeyboardButton(text='💠Xeon E3 1245 v2', callback_data='E345v2')],
    [InlineKeyboardButton(text='💠Xeon E3 1265L v2', callback_data='E365Lv2'), InlineKeyboardButton(text='💠Xeon E3 1270 v2', callback_data='E370v2')],
    [InlineKeyboardButton(text='💠Xeon E3-1275 v2', callback_data='E375v2'), InlineKeyboardButton(text='💠Xeon E3 1280 v2', callback_data='E380v2')],
    [InlineKeyboardButton(text='💠Xeon E3-1290 v2', callback_data='E390v2'), InlineKeyboardButton(text='⬅️Назад', callback_data='Xeo', style='danger')]
])

E1v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E2v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E3v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E4v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E5v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E6v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E7v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E8v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E9v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E10v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])

E11v2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='E3v2', style='danger')]
])


XenE = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠 Intel Xeon E-2336', callback_data='E36'), InlineKeyboardButton(text='💠 Intel Xeon E-2324G', callback_data='E24G')],
    [InlineKeyboardButton(text='💠 Intel Xeon E-2356G', callback_data='E56G'), InlineKeyboardButton(text='💠 Intel Xeon E-2334', callback_data='E34')],
    [InlineKeyboardButton(text='💠 Intel Xeon E-2314', callback_data='E14'), InlineKeyboardButton(text='💠 Intel Xeon E-2374G', callback_data='E74')],
    [InlineKeyboardButton(text='💠 Intel Xeon E-2378', callback_data='E78'), InlineKeyboardButton(text='💠 Intel Xeon E-2378G', callback_data='E78G')],
    [InlineKeyboardButton(text='💠 Intel Xeon E-2388G', callback_data='E88G'), InlineKeyboardButton(text='💠 Intel Xeon E-2386G', callback_data='E86G')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Xeo', style='danger')]
])

X1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X5 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X6 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X7 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X8 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X9 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])

X10 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='XeonE', style='danger')]
])


#Каталог процессоров + конпки Далее и Назад
ULIntl = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠 Core Ultra 5 \n 125H', callback_data='Core1'), InlineKeyboardButton(text='💠 Core Ultra 5 \n 245K', callback_data='Core2')], 
    [InlineKeyboardButton(text='💠 Core Ultra 7 \n 265K', callback_data='Core3'), InlineKeyboardButton(text='💠 Core Ultra 7 \n 155H', callback_data='Core4')],
    [InlineKeyboardButton(text='💠 Core Ultra 9 \n 185H', callback_data='Core5'), InlineKeyboardButton(text='⬅️Назад', callback_data='Intel', style='danger')]
])

Inte1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='cof1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_3', style='danger')]
])

Inte2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='cof2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_3', style='danger')]
])

Inte3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='cof3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_3', style='danger')]
])

Inte4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='cof4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_3', style='danger')]
])

Inte5 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='cof5', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_3', style='danger')]
])

#AMD
Zenq= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Ryzen 3/4', callback_data='Ctg_Ryz1'),InlineKeyboardButton(text='💠Ryzen 5/7/9', callback_data='Ctg_Ryz2')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='proc', style='danger')]
])

Ryzen1= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Ryzen 3', callback_data='Ryz3'), InlineKeyboardButton(text='💠Ryzen 5', callback_data='Ryz5')],
    [InlineKeyboardButton(text='💠Ryzen 7', callback_data='Ryz7'), InlineKeyboardButton(text='💠Ryzen 9', callback_data='Ryz9')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])

#R3
RY1= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='RAK1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])
#R5
RY2= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='RAK2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])
#R7
RY3= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='RAK3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])
#R9
RY4= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='RAK4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])


Ryzen2= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Ryzen 5', callback_data='Rez5'), InlineKeyboardButton(text='💠Ryzen 7', callback_data='Rez7')],
    [InlineKeyboardButton(text='💠Ryzen 9', callback_data='Rez9'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])

#R5
RE1= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Re1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])

RE1_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Ru1_1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Rez5', style='danger')]
])

#R7
RE2= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Re2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])

RE2_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Ru2_1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Rez7', style='danger')]
])

#R9
RE3= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Re3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='AMD', style='danger')]
])

RE3_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Ru3_1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Rez9', style='danger')]
])


#Intel 10 и 14 поколение 
Chars= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠i3 10 и 14', callback_data='i3_th10')], [InlineKeyboardButton(text='💠i5 10 и 14', callback_data='i5_th10')],
    [InlineKeyboardButton(text='💠i7 10 и 14', callback_data='i7_th10')], [InlineKeyboardButton(text='💠i9 11 и 14', callback_data='i9_th10')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Intel', style='danger')]
])
#i3 с 10 поколения!!!
Drek1= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Drek1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_2', style='danger')]
])
#i5 с 10 поколения!!!
Drek2= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Drek2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_2', style='danger')]
])
#i7 с 10 поколения!!!
Drek3= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Drek3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_2', style='danger')]
])
#i9 с 11 поколения!!!
Drek4= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Drek4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='characteristics_2', style='danger')]
])

#Приcтавка Intel
Prefs= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠KF', callback_data='KF_Processor'), InlineKeyboardButton(text='💠F', callback_data='F_Processor')],
    [InlineKeyboardButton(text='💠H', callback_data='H_Processor'), InlineKeyboardButton(text='⬅️Назад', callback_data='Intel', style='danger')]
])

Pr1= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Prex1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Prefix', style='danger')]
])

Pr2= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Prex2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Prefix', style='danger')]
])

Pr3= InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Prex3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Prefix', style='danger')]
])




#Каталог видеокарт
Fors = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠GTX', callback_data='GTX'), InlineKeyboardButton(text='💠RTX', callback_data='RTX')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Vcit', style='danger')]
])

RT = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Vid', style='danger')]
])

CardsT = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Rtx2060+Super', callback_data='R2060')],
    [InlineKeyboardButton(text='💠Rtx3060+Ti', callback_data='R3060')],
    [InlineKeyboardButton(text='💠Rtx4060+Ti', callback_data='R4060')],
    [InlineKeyboardButton(text='💠Rtx5060+Ti', callback_data='R5060')],
    [InlineKeyboardButton(text='✅Далее', callback_data='RTX2',style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Vid', style='danger')]
])

Cr1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R2060S', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])

Cr1_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])

Cr2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R3060T', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])

Cr2_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])

Cr3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R4060T', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])

Cr3_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])

Cr4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R5060T', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])

Cr4_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX', style='danger')]
])



CardsI = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Rtx2070+Super', callback_data='R_2070'), InlineKeyboardButton(text='💠Rtx3070+Ti', callback_data='R_3070')],
    [InlineKeyboardButton(text='💠Rtx4070+Ti', callback_data='R_4070'), InlineKeyboardButton(text='💠Rtx5070+Ti', callback_data='R_5070')],
    [InlineKeyboardButton(text='✅Далее', callback_data='RTX3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Vid', style='danger')]
])

Crt1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R_2070S', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])

Crt1_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])

Crt2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R_3070T', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])

Crt2_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])

Crt3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R_4070T', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])

Crt3_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])

Crt4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='R_5070T', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])

Crt4_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX2', style='danger')]
])



CardsR = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Rtx3080+Ti', callback_data='Rt3080'), InlineKeyboardButton(text='💠Rtx4080+Ti', callback_data='Rt4080')],
    [InlineKeyboardButton(text='💠Rtx5080+Ti', callback_data='Rt5080')],
    [InlineKeyboardButton(text='✅Далее', callback_data='RTX4', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='Vid', style='danger')]
])

Crtx1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Rt3080Ti', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX3', style='danger')]
])

Crtx1_1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX3', style='danger')]
])

Crtx2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Rt4080s', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX3', style='danger')]
])

Crtx2_2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX3', style='danger')]
])

Crtx3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='Rt5080Ti', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='RTX3', style='danger')]
])

Crtx3_3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX3', style='danger')]
])



CardsRT = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠Rtx3090', callback_data='RT3090'), InlineKeyboardButton(text='💠Rtx4090', callback_data='RT4090')],
    [InlineKeyboardButton(text='💠Rtx5090', callback_data='RT5090'), InlineKeyboardButton(text='⬅️Назад', callback_data='Vid', style='danger')]
])

Crtz1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX4', style='danger')]
])

Crtz2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX4', style='danger')]
])

Crtz3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='RTX4', style='danger')]
])



Cards = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💠GTX1050+Ti', callback_data='Gt1050'), InlineKeyboardButton(text='💠GTX1060', callback_data='Gt1060')],
    [InlineKeyboardButton(text='💠GTX1070+Ti', callback_data='Gt1070'), InlineKeyboardButton(text='💠GTX1080+Ti', callback_data='Gt1080')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Vid', style='danger')]
])

GT1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='G1', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='GTX', style='danger')]
])

GT2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='G2', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='GTX', style='danger')]
])

GT3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Далее', callback_data='G3', style='success'), InlineKeyboardButton(text='⬅️Назад', callback_data='GTX', style='danger')]
])

Vcup = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Vcit', style='danger')]
])

#Оперативная память
Oper = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='📼Samsung', callback_data='Samsung'), InlineKeyboardButton(text='📼Kingston', callback_data='Kingston')],
    [InlineKeyboardButton(text='📼ADATA', callback_data='ADATA'), InlineKeyboardButton(text='📼QOPP', callback_data='QOPP')],
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Vcit', style='danger')]
])


Zena1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🔋16GB', callback_data='GB16'), InlineKeyboardButton(text='🔋32GB', callback_data='GB32')],
    [InlineKeyboardButton(text='🔋64GB', callback_data='GB64'), InlineKeyboardButton(text='⬅️Назад', callback_data='RAM', style='danger')]
])

Zena2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🔋16GB', callback_data='GB16_s'), InlineKeyboardButton(text='🔋32GB', callback_data='GB32_s')],
    [InlineKeyboardButton(text='🔋64GB', callback_data='GB64_s'), InlineKeyboardButton(text='⬅️Назад', callback_data='RAM', style='danger')]
])

Zena3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🔋16GB', callback_data='GB16_w'), InlineKeyboardButton(text='🔋32GB', callback_data='GB32_w')],
    [InlineKeyboardButton(text='🔋64GB', callback_data='GB64_w'), InlineKeyboardButton(text='⬅️Назад', callback_data='RAM', style='danger')]
])

Zena4 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🔋16GB', callback_data='GB16_d'), InlineKeyboardButton(text='🔋32GB', callback_data='GB32_d')],
    [InlineKeyboardButton(text='🔋64GB', callback_data='GB64_d'), InlineKeyboardButton(text='⬅️Назад', callback_data='RAM', style='danger')]
])


Ope1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Samsung', style='danger')]
])

Ope2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Samsung', style='danger')]
])

Ope3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Samsung', style='danger')]
])


Opg1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Kingston', style='danger')]
])

Opg2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Kingston', style='danger')]
])

Opg3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='Kingston', style='danger')]
])


Opf1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='ADATA', style='danger')]
])

Opf2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='ADATA', style='danger')]
])

Opf3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='ADATA', style='danger')]
])


Opr1 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='QOPP', style='danger')]
])

Opr2 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='QOPP', style='danger')]
])

Opr3 = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⬅️Назад', callback_data='QOPP', style='danger')]
])


Srav = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Видеокарты', callback_data='1'), InlineKeyboardButton(text='Оперативная память', callback_data='2')]
])

