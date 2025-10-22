from parser import getArticles
from state import articles, current_article_index
from keyboards import getArticle, navigation

from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command


rt = Router()



def noMd2(text: str) -> str: # Избежание ошибок при попытке пропарсить MarkdownV2-текст.
    if not text:
        return ""
    
    specials = r"_ * [ ] ( ) ~ ` > # + - = | { } . !".split()
    escaped = text

    for ch in specials:
        escaped = escaped.replace(ch, f"\\{ch}")
    return escaped

def postNoMd2(title: str, description: str) -> str:
    safe_title = noMd2(title)
    safe_description = noMd2(description)

    return f"📰 <b>{safe_title}</b>\n\n{safe_description}"


@rt.message(Command("start"))
async def startCmd(message: Message) -> None:
    global articles, current_article_index

    articles.clear()
    articles.extend(getArticles())

    current_article_index = 0
    if articles:
        article = articles[current_article_index]
        caption = postNoMd2(article['title'], article['description'])
        if article['image_url']:
            await message.answer_photo(
                photo=article['image_url'],
                caption=caption,
                parse_mode="MarkdownV2",
                reply_markup=getArticle(current_article_index, len(articles), article['link'])
            )
        else:
            await message.answer(
                caption,
                parse_mode="MarkdownV2",
                reply_markup=getArticle(current_article_index, len(articles), article['link'])
            )
        
        await message.answer(
            reply_markup=navigation(
                has_prev=True,
                has_next=current_article_index < len(articles) - 1,
            ),
        )
    else:
        await message.answer("❌ <b>Непредвиденная ошибка!</b>")


@rt.message(F.text.in_(["⬅️", "➡️"]))
async def startKeyboardNavigation(message: Message) -> None:
    global current_article_index
    if not articles:
        await message.answer("❌ <b>Ошибка.</b> Сначала отправьте /start.")
        return
    
    if message.text == "⬅️":
        if current_article_index > 0:
            current_article_index -= 1
        else:
            await message.answer("❌ Уже первая статья.")
            return
    elif message.text == "➡️":
        if current_article_index < len(articles) - 1:
            current_article_index += 1
        else:
            await message.answer("❌ Уже последняя статья.")
            return

    article = articles[current_article_index]
    caption = postNoMd2(article['title'], article['description'])

    if article['image_url']:
        await message.answer_photo(
            photo=article['image_url'],
            caption=caption,
            parse_mode="MarkdownV2",
            reply_markup=getArticle(current_article_index, len(articles), article['link'])
        )
    else:
        await message.answer(
            caption,
            parse_mode="MarkdownV2",
            reply_markup=getArticle(current_article_index, len(articles), article['link'])
        )
    await message.answer(
        reply_markup=navigation(
            has_prev=True,
            has_next=current_article_index < len(articles) - 1,
        ),
    )
