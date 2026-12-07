import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters, ConversationHandler

# Logging ayarları
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# Adımları tanımlıyoruz
ADIM_ANDROID, ADIM_DATA, ADIM_KLASOR, ADIM_ISLEM = range(4)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Selam! Config yapmayı öğrenmeye hazır mısın? "
        "Başlamak için 'başla' yaz."
    )
    return ADIM_ANDROID

async def basla(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "1. Adım: Dosya yöneticini aç ve 'Android' klasörünü bul. "
        "İçine girdiğinde 'girdim' yaz."
    )
    return ADIM_ANDROID

async def kontrol_android(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if 'girdim' in update.message.text.lower():
        await update.message.reply_text(
            "Harika! Şimdi 'data' klasörünü bul ve gir. "
            "Girince tekrar 'girdim' yaz."
        )
        return ADIM_DATA
    else:
        await update.message.reply_text("Lütfen devam etmek için 'girdim' yaz.")
        return ADIM_ANDROID

async def kontrol_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if 'girdim' in update.message.text.lower():
        await update.message.reply_text(
            "Sırada oyunun klasörü var. Aşağı kaydırarak 'com.tencent.ig' "
            "klasörünü bul. Bulunca 'buldum' yaz."
        )
        return ADIM_KLASOR
    else:
        await update.message.reply_text("Lütfen 'data' klasörüne girdiğini belirtmek için 'girdim' yaz.")
        return ADIM_DATA

async def kontrol_klasor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if 'buldum' in update.message.text.lower():
        await update.message.reply_text(
            "Süpersin! Şimdi sırasıyla 'files' klasörüne gir. "
            "MT Manager'da ilgili dosyaya basılı tutup kopyala veya "
            "ayrıştır. İşlemi yapınca 'yaptım' yaz."
        )
        return ADIM_ISLEM
    else:
        await update.message.reply_text("Lütfen klasörü bulunca 'buldum' yaz.")
        return ADIM_KLASOR

async def bitir(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if 'yaptım' in update.message.text.lower():
        await update.message.reply_text(
            "Tebrikler! Config başarıyla uygulandı. "
            "Yeni bir işlem için /start komutunu kullanabilirsin."
        )
        return ConversationHandler.END
    else:
        await update.message.reply_text("İşlemi tamamlayınca 'yaptım' yazarak bitirebilirsin.")
        return ADIM_ISLEM

async def iptal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("İşlem iptal edildi. Baştan başlamak için /start yazabilirsin.")
    return ConversationHandler.END

if __name__ == '__main__':
    TOKEN = '8809654394:AAHOZ6567Hh0JRtfSA0qr-EgXRHDClmZz1A' # Kendi bot token'ını yapıştır
    
    application = ApplicationBuilder().token(TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', start), MessageHandler(filters.Text(['başla']), basla)],
        states={
            ADIM_ANDROID: [MessageHandler(filters.TEXT & ~filters.COMMAND, kontrol_android)],
            ADIM_DATA: [MessageHandler(filters.TEXT & ~filters.COMMAND, kontrol_data)],
            ADIM_KLASOR: [MessageHandler(filters.TEXT & ~filters.COMMAND, kontrol_klasor)],
            ADIM_ISLEM: [MessageHandler(filters.TEXT & ~filters.COMMAND, bitir)],
        },
        fallbacks=[CommandHandler('iptal', iptal)],
    )

    application.add_handler(conv_handler)
    application.run_polling()
