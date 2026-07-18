from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton



# ==========================
# لوحة المالية للإدارة
# ==========================

def finance_admin_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="⭐ تشغيل الشحن",
                    callback_data="enable_charge"
                ),

                InlineKeyboardButton(
                    text="🚫 إيقاف الشحن",
                    callback_data="disable_charge"
                )
            ],


            [
                InlineKeyboardButton(
                    text="⚙️ إعداد سعر التحويل",
                    callback_data="set_star_price"
                )
            ],


            [
                InlineKeyboardButton(
                    text="👥 أرصدة المستخدمين",
                    callback_data="wallet_users"
                )
            ],


            [
                InlineKeyboardButton(
                    text="📊 سجل العمليات",
                    callback_data="transactions"
                )
            ],


            [
                InlineKeyboardButton(
                    text="⬅️ رجوع",
                    callback_data="back_admin"
                )
            ]

        ]
    )




# ==========================
# زر شحن المستخدم
# ==========================

def charge_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="⭐ شحن حسابك بالنجوم",
                    callback_data="charge_account"
                )
            ]

        ]
    )