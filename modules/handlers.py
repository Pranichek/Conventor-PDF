from .settings import dp, bot
from aiogram import F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ContentType, FSInputFile
import PIL, os
from PIL import Image
import img2pdf



@dp.message(CommandStart())
async def process_start_command(message: Message):
    await message.reply("Hi! Send your photos to make pdf file!)")

dir_photos = os.path.abspath(os.path.join(__file__, "..", "..", "photos"))

@dp.message(F.content_type.is_(ContentType.PHOTO))
async def photo(message: Message):
    all_docs = os.listdir(dir_photos)

    final_dir = os.path.join(dir_photos,f"photo{len(all_docs) + 1}.jpg")
    await bot.download(message.photo[-1], destination=final_dir)

    await message.answer("You have sent a file. When you will ready to create file, type /pdf")

@dp.message(Command("pdf"))
async def create_pdf(message:Message):
    # img = PIL.Image.open(final_dir).convert("RGB")
    dir_save = os.path.abspath(os.path.join(__file__, "..", "..", "final_pdf"))
    # img.save(f"{os.path.join(dir_save, "lol.pdf")}", save_all=True)
    all_docs = os.listdir(dir_photos)
    imgs = []
    for img in all_docs:
        imgs.append(os.path.join(dir_photos, img))
        
    my_page_size = [img2pdf.in_to_pt(8.3), img2pdf.in_to_pt(11.7)]
    my_layout = img2pdf.get_layout_fun(pagesize=my_page_size)
    my_pdf = img2pdf.convert(imgs, layout_fun = my_layout)
    pdf_path = os.path.join(dir_save, "homework.pdf")

    with open(pdf_path, "wb") as f:
        f.write(my_pdf)
    
    # dir_doc = os.path.abspath(os.path.join(__file__, "..", "..", "final_pdf", "lol.pdf"))
    await bot.send_document(chat_id=message.chat.id, document=FSInputFile(pdf_path))

    for img in all_docs:
        os.remove(os.path.join(dir_photos, img))
    

