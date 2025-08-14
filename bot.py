import random
import asyncio
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "7681688069:AAEjznxMxXSttwt0fmZ6whkDp99PQyikiys"
BOT_OWNER_ID = 6588405542

sual_sayi = 0
users = set()
fal_rejimi = "auto"  # 'auto' və ya 'manual'

fal_cavablari = [
    "Bəli. ✅", "Xeyr. ❌", "Bəlkə. 🤔", "Zaman göstərəcək. ⏳", "Çox güman ki, bəli. 🌟",
    "Əmin deyiləm. 🔮", "Şans səndən yanadır. 🍀", "İndi bu barədə düşünmə. 🧘",
    "Ürəyinə qulaq as. ❤️", "Bu cavab sənə hələ hazır deyil. 🕊️", "Gözləmək mütləqdir. 🕰️",
    "Buna layiqsən! 🎉", "Enerjin çox müsbətdir, olacaq. ✨", "Yaxın gələcəkdə cavabı alacaqsan. 👀",
    "Çox da arzulama, gəlməyə bilər. 🌫️", "Niyə olmasın? 🙃", "Bir də soruş. 🤫",
    "Bu suala cavab göylərdən gələcək. 🌌", "İçində bir səs cavabı bilir. 🧠",
    "Hər şey sənə bağlıdır. 🔑", "Cavab: sürpriz! 🎁", "Bəli... amma bir şərtlə. 🤐",
    "Xeyr, hələ hazır deyilsən. 🧱", "Səbirli ol. 🍃", "Ətrafındakıları dinlə, cavab ordadır. 👂",
    "Yaxşı şeylər vaxt alır. ⌛", "Təhlükəlidir. İki dəfə düşün. ⚠️", "Gözlənilməz cavab gələcək. 🎭",
    "Kainat hələ qərar verməyib. 🌠", "Əgər inanırsansa, olacaq. ✝️☪️🕉️", "O, səni gözləyir. 🧿",
    "Cavab... bu gecənin sirlərində gizlidir. 🌙", "Gecələr sənə cavab verəcək. 🌌",
    "Qismətindəsə, olacaq. 📿", "İçindəki qorxunu aş, cavab açılacaq. 🗝️",
    "Əgər özünə inansan, bəli. 💪", "Xeyr, amma başqa bir şey daha yaxşı olacaq. 🌈",
    "Gələcək sənindir, sadəcə inan. 🚀", "Cavab gözlənilməz bir dostdan gələcək. 🐦",
    "Bu sualın cavabı indi verilməməlidir. 🔒", "Əslində artıq cavabını bilirsən. 🤫",
    "Bunu səndən başqa heç kim bilmir. 🤐", "Ətrafındakı insanlara bax, cavab oradadır. 👥",
    "Hələ vaxtı çatmayıb. ⏳", "Heç gözləmədiyin anda olacaq. 💥", "Unutmaq lazım olan sualdır. 🗑️",
    "Gözlədiyin şəxs sənə yaxınlaşacaq. 🚶", "Köhnə bir tanışdan xəbər çıxacaq. ✉️",
    "Sənin üçün yeni yollar açılır. 🚪", "Yeni tanışlıqlar səni gözləyir. 🤝",
    "Dostlarının fikrinə qulaq as. 🗣️", "İç dünyanı dinlə. 🧘", "Biraz daha səbr et. 🕊️",
    "Səbrin mükafatını alacaqsan. 🏅", "Daha çox sevgi yay. 💖", "Yeni imkanlar yoldadır. 🛣️",
    "Əvvəlcə qorxularını aşmalısan. 🛡️", "Bunu bacaracaqsan. 💪", "Bəlkə də düşündüyündən də tez. ⚡",
    "Daha yaxşı nəticə üçün çalış. 🏃", "Səni yaxşı dəyişikliklər gözləyir. 🌻", "Bu dəfə fərqli olacaq. 🎭",
    "Sevincli xəbər alacaqsan. 📨", "Köhnə səhvlərini bağışla. 💫",
    "Özünü sev, kainat sənə cavab verəcək. 🌌", "Bu suala indi cavab yoxdur. 🤷",
    "Yeni başlanğıclar vaxtıdır. 🌅", "Əsl cavab ürəyində gizlidir. 💓",
    "Gözləmədiyin bir yerdən cavab gələcək. 🎇"
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text(
            "🔮 Baxım falına. Yaradıcım deyir ki, neysə halın, çıxsın falın. Yoxlamaqda fayda var.\n\n"
            "Yaradıcım: @isiez4x"
        )

async def fal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global sual_sayi, users

    if context.args:
        sual = " ".join(context.args)
        cavab = random.choice(fal_cavablari)

        sual_sayi += 1
        users.add(update.effective_user.id)

        if update.message:
            await update.message.reply_text("🔮 Fala baxıram... Biraz gözlə...")

        await asyncio.sleep(2)

        if update.message:
            await update.message.reply_text(f"🧿 Sual: {sual}")

        if fal_rejimi == "auto":
            await update.message.reply_text(f"🔮 Cavab: {cavab}")
        else:
            await update.message.reply_text("🔔 Cavab yaxın zamanda göndəriləcək.")

        user = update.message.from_user if update.message else update.effective_user
        username = f"@{user.username}" if user.username else f"{user.first_name} {user.last_name or ''}".strip()
        time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        log_msg = (
            f"🕒 [{time_str}]\n"
            f"👤 İstifadəçi: {username}\n"
            f"🆔 {update.effective_user.id}\n"
            f"📝 Sual: {sual}\n\n"
            f"Cavab göndərmək üçün:\n"
            f"/cavab {update.effective_user.id} cavab mətnin burda"
        )

        await context.bot.send_message(chat_id=BOT_OWNER_ID, text=log_msg)

    else:
        if update.message:
            await update.message.reply_text("Zəhmət olmasa `/fal sualın` şəklində yaz. Məsələn: `/fal Mən zəngin olacam?`")

async def cavab(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != BOT_OWNER_ID:
        if update.message:
            await update.message.reply_text("❗ Bu əmri yalnız bot sahibi istifadə edə bilər.")
        return

    if len(context.args) < 2:
        if update.message:
            await update.message.reply_text("❗ İstifadə: /cavab chat_id cavab mətnin")
        return

    chat_id = int(context.args[0])
    cavab_metin = " ".join(context.args[1:])

    try:
        await context.bot.send_message(chat_id=chat_id, text=f"🔮 {cavab_metin}")
        if update.message:
            await update.message.reply_text("✅ Cavab göndərildi.")
    except Exception as e:
        if update.message:
            await update.message.reply_text(f"⚠️ Xəta baş verdi: {e}")

async def rejim(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global fal_rejimi
    if update.effective_user.id != BOT_OWNER_ID:
        await update.message.reply_text("❗ Bu əmri yalnız bot sahibi istifadə edə bilər.")
        return

    if context.args and context.args[0].lower() in ["auto", "manual"]:
        fal_rejimi = context.args[0].lower()
        await update.message.reply_text(f"✅ Rejim dəyişdirildi: {fal_rejimi.upper()} rejimi aktivdir.")
    else:
        await update.message.reply_text("❗ İstifadə: /rejim auto | manual")

async def statistika(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text(
            f"📊 Statistika:\n\n"
            f"🔢 Toplam sual sayı: {sual_sayi}\n"
            f"👥 İstifadəçi sayı: {len(users)}"
        )

async def diger_mesajlar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message:
        await update.message.reply_text(
            "❗ Bu bot sadəcə `/fal` komandası ilə işləyir.\n"
            "Zəhmət olmasa `/fal sualın` şəklində yaz. 🔮"
        )

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("fal", fal))
    app.add_handler(CommandHandler("cavab", cavab))
    app.add_handler(CommandHandler("rejim", rejim))
    app.add_handler(CommandHandler("statistika", statistika))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, diger_mesajlar))

    print("🔮 Fal Bot işə düşdü... Gözləyirəm... 🧿")

    app.run_polling()

if __name__ == '__main__':
    main()
