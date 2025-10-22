from app.handlers import postNoMd2
from parser import get_full_article_content
from state import articles, current_article_index
from keyboards import getArticle

from aiogram import Router, F
from aiogram.types import CallbackQuery, InputMediaPhoto
from aiogram.exceptions import TelegramBadRequest


router = Router()



@router.callback_query(F.data.startswith("article_"))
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


@router.callback_query(F.data.startswith("full_content_"))
async def showFull(callback: CallbackQuery):
    try:
        article_index = int(callback.data.split("_")[2])
        
        if 0 <= article_index < len(articles):
            article = articles[article_index]
            article_url = article['link']
            
            await callback.answer("Загружаю полный текст статьи...")
            
            full_content = get_full_article_content(article_url)
            
            message_text = f"📖 *{full_content['title']}*\n\n"
            message_text += f"👤 Автор: {full_content['author']}\n"
            message_text += f"📅 Дата: {full_content['date']}\n\n"
            message_text += f"{full_content['content']}\n\n"
            message_text += f"🔗 [Читать на Habr]({article_url})"
            
            await callback.message.answer(
                message_text,
                parse_mode="MarkdownV2",
                disable_web_page_preview=True
            )
            
        else:
            await callback.answer("Статья не найдена", show_alert=True)
            
    except Exception as e:
        await callback.answer(f"Ошибка загрузки: {e}", show_alert=True)
    
    await callback.answer()