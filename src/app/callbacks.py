from app.handlers import postNoMd2
from app.parser import get_full_article_content
from app.state import articles, current_article_index
from app.keyboards import getArticle

from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.exceptions import TelegramBadRequest


rt = Router()



@rt.callback_query(F.data.startswith("article_"))
async def peginate(callback: CallbackQuery) -> None: # Разбивка на страницы.
    global current_article_index
    action = callback.data.split("_")[1]

    if action == "next":
        current_article_index += 1
    elif action == "prev":
        current_article_index -= 1
    
    if 0 <= current_article_index < len(articles):
        article = articles[current_article_index]
        caption = postNoMd2(article['title'], article['description'])

        has_photo_message = bool(callback.message.photo)
        target_has_image = bool(article.get('image_url'))

        try:
            if has_photo_message:
                if target_has_image:
                    media = InputMediaPhoto(media=article['image_url'], caption=caption, parse_mode="MarkdownV2")
                    await callback.message.edit_media(
                        media=media,
                        reply_markup=getArticle(current_article_index, len(articles), article['link'])
                    )
                else:
                    await callback.message.edit_caption(
                        caption=caption,
                        parse_mode="MarkdownV2",
                        reply_markup=getArticle(current_article_index, len(articles), article['link'])
                    )
            else:
                if target_has_image:
                    await callback.message.answer_photo(
                        photo=article['image_url'],
                        caption=caption,
                        parse_mode="MarkdownV2",
                        reply_markup=getArticle(current_article_index, len(articles), article['link'])
                    )
                    try:
                        await callback.message.delete()
                    except TelegramBadRequest:
                        pass
                else:
                    await callback.message.edit_text(
                        text=caption,
                        parse_mode="MarkdownV2",
                        reply_markup=getArticle(current_article_index, len(articles), article['link'])
                    )
        except TelegramBadRequest as e:
            await callback.answer(f"Ошибка обновления: {e}", show_alert=True)

    await callback.answer()