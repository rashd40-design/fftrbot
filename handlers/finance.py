from aiogram import Router, Bot
from aiogram.types import (
    Message,
    CallbackQuery,
    LabeledPrice
)

from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup


from config import OWNER_ID

from keyboards.finance import (
    finance_admin_keyboard
)

from database.wallet import (
    get_finance_settings,
    set_charge_status,
    set_star_price,
    create_wallet,
    add_points
)


router = Router()



# ==========================
# حالات الشحن
# ==========================

class ChargeState(StatesGroup):

    waiting_amount = State()



class FinanceState(StatesGroup):

    waiting_price = State()





# ==========================
# فتح لوحة المالية
# ==========================

@router.callback_query(
    lambda c: c.data == "money"
)
async def open_finance(
    callback: CallbackQuery
):

    if callback.from_user.id != OWNER_ID:
        return


    await callback.message.edit_text(
        "💰 النظام المالي",
        reply_markup=finance_admin_keyboard()
    )


    await callback.answer()




# ==========================
# تشغيل الشحن
# ==========================

@router.callback_query(
    lambda c: c.data == "enable_charge"
)
async def enable_charge(
    callback: CallbackQuery
):

    await set_charge_status(1)


    await callback.answer(
        "✅ تم تشغيل الشحن"
    )




# ==========================
# إيقاف الشحن
# ==========================

@router.callback_query(
    lambda c: c.data == "disable_charge"
)
async def disable_charge(
    callback: CallbackQuery
):

    await set_charge_status(0)


    await callback.answer(
        "🚫 تم إيقاف الشحن"
    )




# ==========================
# تحديد سعر التحويل
# ==========================

@router.callback_query(
    lambda c: c.data == "set_star_price"
)
async def ask_price(
    callback: CallbackQuery,
    state:FSMContext
):

    await callback.message.answer(
        "⭐ أرسل عدد النقاط مقابل النجمة\nمثال:\n1"
    )


    await state.set_state(
        FinanceState.waiting_price
    )


    await callback.answer()




@router.message(
    FinanceState.waiting_price
)
async def save_price(
    message:Message,
    state:FSMContext
):

    try:

        price=int(message.text)


        await set_star_price(
            price
        )


        await message.answer(
            "✅ تم حفظ سعر التحويل"
        )

    except:

        await message.answer(
            "❌ أرسل رقم فقط"
        )


    await state.clear()




# ==========================
# المستخدم يطلب شحن
# ==========================

@router.callback_query(
    lambda c:c.data=="charge_account"
)
async def charge_start(
    callback:CallbackQuery,
    state:FSMContext
):

    settings = await get_finance_settings()


    if not settings[0]:

        await callback.answer(
            "🚫 الشحن غير متوفر حاليا",
            show_alert=True
        )
        return



    await callback.message.answer(
        "⭐ أرسل عدد النجوم التي تريد شحنها:"
    )


    await state.set_state(
        ChargeState.waiting_amount
    )


    await callback.answer()




# ==========================
# إنشاء فاتورة نجوم
# ==========================

@router.message(
    ChargeState.waiting_amount
)
async def create_invoice(
    message:Message,
    state:FSMContext,
    bot:Bot
):

    try:

        stars=int(message.text)


    except:

        await message.answer(
            "❌ أرسل رقم فقط"
        )
        return



    prices=[
        LabeledPrice(
            label="⭐ شحن حسابك بنجوم",
            amount=stars
        )
    ]


    await bot.send_invoice(
        chat_id=message.chat.id,
        title="⭐ شحن حسابك بنجوم",
        description=f"شحن {stars} نجمة",
        payload=f"charge_{message.from_user.id}_{stars}",
        currency="XTR",
        prices=prices
    )


    await state.clear()




# ==========================
# نجاح الدفع
# ==========================

@router.pre_checkout_query()
async def checkout(
    query
):

    await query.answer(
        ok=True
    )



@router.message(
    lambda m:m.successful_payment is not None
)
async def payment_done(
    message:Message
):

    payment = message.successful_payment


    stars = payment.total_amount


    await create_wallet(
        message.from_user.id
    )


    await add_points(
        message.from_user.id,
        stars,
        stars
    )


    await message.answer(
        f"""
✅ تم شحن حسابك بنجاح

⭐ النجوم: {stars}
💰 النقاط: {stars}
"""
    )