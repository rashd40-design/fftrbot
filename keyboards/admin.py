from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


# ==========================
# لوحة الإدارة الرئيسية
# ==========================

def admin_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="🤖 إدارة البوت",
                    callback_data="manage_bot"
                )
            ],

            [
                InlineKeyboardButton(
                    text="👥 المستخدمين",
                    callback_data="users"
                ),
                InlineKeyboardButton(
                    text="📊 الإحصائيات",
                    callback_data="stats"
                )
            ],

            [
                InlineKeyboardButton(
                    text="📢 الإذاعة",
                    callback_data="broadcast"
                ),
                InlineKeyboardButton(
                    text="💰 النظام المالي",
                    callback_data="money"
                )
            ],

            [
                InlineKeyboardButton(
                    text="🔐 الحماية",
                    callback_data="security"
                ),
                InlineKeyboardButton(
                    text="⚙️ الإعدادات",
                    callback_data="settings"
                )
            ]

        ]
    )


# ==========================
# إدارة البوت
# ==========================

def bot_manage_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="✏️ تعديل اسم البوت",
                    callback_data="edit_name"
                )
            ],

            [
                InlineKeyboardButton(
                    text="📝 تعديل وصف البوت",
                    callback_data="edit_description"
                )
            ],

            [
                InlineKeyboardButton(
                    text="🖼 تغيير صورة البوت",
                    callback_data="edit_photo"
                )
            ],

            [
                InlineKeyboardButton(
                    text="ℹ️ معلومات البوت",
                    callback_data="bot_info"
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
# رجوع للإدارة
# ==========================

def back_admin_keyboard():

    return InlineKeyboardMarkup(
        inline_keyboard=[

            [
                InlineKeyboardButton(
                    text="⬅️ رجوع للوحة الإدارة",
                    callback_data="back_admin"
                )
            ]

        ]
    )