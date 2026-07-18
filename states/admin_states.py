from aiogram.fsm.state import State, StatesGroup


class AdminStates(StatesGroup):

    waiting_bot_name = State()

    waiting_bot_description = State()

    waiting_bot_photo = State()