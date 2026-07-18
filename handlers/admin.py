from aiogram import Router, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from config import OWNER_ID

from keyboards.admin import (
    admin_keyboard,
    bot_manage_keyboard,
    back_admin_keyboard
)

from states.admin_states import AdminStates

from database.models import (
    create_bot_settings,
    get_bot_settings,
    add_user,
    update_bot_name,
    update_bot_description,
    update_bot_photo,
    get_users_count
)


router = Router()



# ==========================
# البداية
# ==========================

@router.message(CommandStart())
async def start(message: Message):

    await add_user(
        message.from_user.id,
        message.from_user.username,
        message.from_user.first_name
    )


    # ==========================
    # المستخدم العادي
    # ==========================

    if message.from_user.id != OWNER_ID:

        from database.wallet import get_finance_settings
        from keyboards.finance import charge_keyboard


        finance = await get_finance_settings()


        if finance and finance[0] == 1:

            await message.answer(
                "👋 أهلاً بك\n\n"
                "⭐ يمكنك شحن حسابك بالنجوم وتحويلها إلى نقاط.",
                reply_markup=charge_keyboard()
            )

        else:

            await message.answer(
                "👋 أهلاً بك"
            )


        return



    # ==========================
    # لوحة المالك
    # ==========================

    settings = await get_bot_settings(
        message.from_user.id
    )


    if settings is None:

        await create_bot_settings(
            message.from_user.id
        )



    users = await get_users_count()


    text = f"""
• لوحة التحكم 🤖

━━━ إحصائيات اليوم ━━━

👥 الإجمالي: {users}
🆕 مستخدمون جدد: 0 📈
💬 الرسائل: 0 📈
🔄 الجلسات: 0
⚡ متوسط الاستجابة: 0ms

🕐 آخر نشاط: لا يوجد

🚫 إشعار الحظر: لا يوجد


استمتع ببوت خاص بدون إعلانات مزعجة!
"""


    await message.answer(
        text,
        reply_markup=admin_keyboard()
    )




# ==========================
# أزرار الإدارة
# ==========================

@router.callback_query()
async def admin_buttons(
    callback: CallbackQuery,
    state: FSMContext
):

    if callback.from_user.id != OWNER_ID:

        await callback.answer(
            "❌ غير مسموح",
            show_alert=True
        )
        return


    data = callback.data


    # السماح لملف المالية باستقبال الزر
    if data == "money":
        await callback.answer()
        return


    if data == "manage_bot":

        await callback.message.edit_text(
            "🤖 إدارة البوت",
            reply_markup=bot_manage_keyboard()
        )


    elif data == "bot_info":

        settings = await get_bot_settings(
            callback.from_user.id
        )

        if settings:

            text = f"""
ℹ️ معلومات البوت

🤖 الاسم:
{settings[2] or "غير محدد"}

📝 الوصف:
{settings[3] or "غير محدد"}

🖼 الصورة:
{"موجودة ✅" if settings[4] else "لا توجد"}

📅 تاريخ الإنشاء:
{settings[5] if len(settings) > 5 else "غير معروف"}
"""

        else:

            text = "❌ لا توجد معلومات محفوظة"


        await callback.message.edit_text(
            text,
            reply_markup=back_admin_keyboard()
        )


    elif data == "edit_name":

        await callback.message.edit_text(
            "✏️ أرسل اسم البوت الجديد"
        )

        await state.set_state(
            AdminStates.waiting_bot_name
        )


    elif data == "edit_description":

        await callback.message.edit_text(
            "📝 أرسل وصف البوت الجديد"
        )

        await state.set_state(
            AdminStates.waiting_bot_description
        )


    elif data == "edit_photo":

        await callback.message.edit_text(
            "🖼 أرسل صورة البوت"
        )

        await state.set_state(
            AdminStates.waiting_bot_photo
        )


    elif data == "back_admin":

        await callback.message.edit_text(
            "⚙️ لوحة التحكم",
            reply_markup=admin_keyboard()
        )


    await callback.answer()




# ==========================
# تغيير الاسم
# ==========================

@router.message(AdminStates.waiting_bot_name)
async def save_name(
    message: Message,
    state: FSMContext,
    bot: Bot
):

    try:

        await bot.set_my_name(
            name=message.text
        )


        await update_bot_name(
            message.from_user.id,
            message.text
        )


        await message.answer(
            "✅ تم تغيير اسم البوت بنجاح",
            reply_markup=admin_keyboard()
        )


    except Exception as e:

        await message.answer(
            f"❌ فشل تغيير الاسم:\n{e}"
        )


    await state.clear()




# ==========================
# تغيير الوصف
# ==========================

@router.message(AdminStates.waiting_bot_description)
async def save_description(
    message: Message,
    state: FSMContext,
    bot: Bot
):

    try:

        await bot.set_my_description(
            description=message.text
        )


        await update_bot_description(
            message.from_user.id,
            message.text
        )


        await message.answer(
            "✅ تم تغيير وصف البوت بنجاح",
            reply_markup=admin_keyboard()
        )


    except Exception as e:

        await message.answer(
            f"❌ فشل تغيير الوصف:\n{e}"
        )


    await state.clear()




# ==========================
# حفظ الصورة
# ==========================

@router.message(AdminStates.waiting_bot_photo)
async def save_photo(
    message: Message,
    state: FSMContext
):

    if not message.photo:

        await message.answer(
            "❌ أرسل صورة فقط"
        )
        return



    photo_id = message.photo[-1].file_id



    await update_bot_photo(
        message.from_user.id,
        photo_id
    )


    await state.clear()



    await message.answer(
        "✅ تم حفظ الصورة",
        reply_markup=admin_keyboard()
    )