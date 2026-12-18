"""Nonvoyxona va qandolat: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'bakery',
 'title': 'Nonvoyxona va qandolat',
 'category': 'Qandolat va pishiriqlar',
 'color': '#c2185b',
 'hero': 'Tortingizni shu yerda yig‘ing, qolganini biz pishiramiz',
 'description': 'Bayram tortlari, bento tortlar, kruassan va eklerlar. Tortlar kamida 2 kun oldin buyurtma qilinadi.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 08:00–21:00',
 'fonts': 'family=Yeseva+One&family=Mulish:wght@400;600;800',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Vitrina',
            'cta': 'Tort buyurtma qilish',
            'item': 'Buyurtma',
            'contact': 'Tort yoki shirinlik buyurtmasi',
            'contact_text': 'Sana, hajm va ta’mni yozing. Qandolatchi dizaynni siz bilan kelishib, narxni aytadi.',
            'catalog_text': 'Pishiriqlar har kuni ertalab tayyor. Tort narxi og‘irlik va bezakka qarab aniqlanadi.',
            'details': 'Buyurtma tafsilotlari',
            'submit': 'Buyurtmani yuborish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Do‘konga kiring yoki oldindan buyurtma bering',
            'visit_text': 'Kruassan va eklerlar ertalab 8 da, tortlar buyurtma bo‘yicha.',
            'search': 'Tort, ekler, kruassan...',
            'note': 'Tort dizayni uchun namunaviy rasm bo‘lsa, Telegram orqali yuboring.'},
 'items': [('Bento tort', 'Ikki-uch kishilik kichkina tort, ustiga qisqa yozuv bilan.', '180 000 so‘m', 'Tortlar', '500 g'),
           ('Bir qavatli bayram torti', 'Ta’m va bezak tanlovi bilan, 8–10 kishilik.', '350 000 so‘mdan', 'Tortlar', '1,5 kg'),
           ('Ikki qavatli tort', 'Yubiley va to‘ylar uchun, 20–25 kishilik.', '750 000 so‘mdan', 'Tortlar', '3 kg'),
           ('Sariyog‘li kruassan', 'Har kuni ertalab pishiriladi.', '14 000 so‘m', 'Pishiriqlar', '1 dona'),
           ('Ekler', 'Vanilli qaymoq va shokolad glazur.', '12 000 so‘m', 'Pishiriqlar', '1 dona'),
           ('Medovik', 'Asal qatlamli klassik tort bo‘lagi.', '28 000 so‘m', 'Pishiriqlar', '1 bo‘lak'),
           ('Shirinlik qutisi', '12 xil mini pishiriq, sovg‘a qutisida.', '150 000 so‘m', 'Bayram to‘plamlari', '12 dona')],
 'faq': [('Tortni qancha oldin buyurtma qilish kerak?', 'Bir qavatli tort uchun kamida 2 kun, ko‘p qavatli tortlar uchun 5 kun oldin.'),
         ('Tort yetkazib beriladimi?', 'Ha, shahar ichida maxsus qutida yetkaziladi. Narxi manzilga qarab aytiladi.'),
         ('Qand yoki unsiz tort qilasizmi?', 'Qandsiz va unsiz variantlarni oldindan kelishamiz. Buyurtmada buni izohga yozing.'),
         ('Oldindan to‘lov kerakmi?', 'Ko‘p qavatli tortlar uchun oldindan qisman to‘lov olinadi, qolgani topshirishda.')]}
