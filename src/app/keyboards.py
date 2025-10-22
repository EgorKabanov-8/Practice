from aiogram.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    ReplyKeyboardMarkup, KeyboardButton
)



def getArticle(current_index, total_articles, article_url=None):
    buttons = []
    
    row = []
    if current_index > 0:
        row.append(InlineKeyboardButton(text="⬅️", callback_data="article_prev"))
    
    if article_url:
        row.append(InlineKeyboardButton(text="Читать", url=article_url))
    else:
        row.append(InlineKeyboardButton(text="Читать", callback_data="read_more"))

    if current_index < total_articles - 1:
        row.append(InlineKeyboardButton(text="➡️", callback_data="article_next"))
    
    buttons.append(row)

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def navigation(has_next: bool) -> ReplyKeyboardMarkup:
    buttons_row = []
    
    buttons_row.append(KeyboardButton(text="⬅️"))
    
    if has_next:
        buttons_row.append(KeyboardButton(text="➡️"))

    return ReplyKeyboardMarkup(
        keyboard=[buttons_row],
        resize_keyboard=True,
        one_time_keyboard=False,
        selective=False,
        input_field_placeholder="Выберите действие"
    )