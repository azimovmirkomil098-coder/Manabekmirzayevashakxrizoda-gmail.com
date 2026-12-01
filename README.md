# BotForge — Render Free uchun

BotForge Telegram bot-konstruktor. AI funksiyalari va AI API integratsiyasi ushbu
versiyadan olib tashlangan.

## Render Free deploy

1. Ushbu papka tarkibini GitHub repository ildiziga joylang.
2. Render → New → Blueprint orqali repositoryni ulang.
3. `render.yaml` ni tanlang. Unda `plan: free` sozlangan.
4. Environment qiymatlarini kiriting:
   - `BOT_TOKEN` — asosiy Telegram bot tokeni
   - `ADMIN_IDS` — admin Telegram ID(lar)i, vergul bilan ajratiladi
5. Deploy tugagach, Render loglarida bot ishga tushganini tekshiring.

## Bepul tarif cheklovlari — juda muhim

Render Free web service 15 daqiqa davomida kiruvchi HTTP trafik bo'lmasa uxlaydi.
Keyingi HTTP so'rov uni taxminan bir daqiqada uyg'otadi. Telegram bot esa polling
orqali ishlaydi; uxlab qolgan vaqtda yangi xabarlarni darhol qabul qilmasligi mumkin.

Render Free fayl tizimi vaqtinchalik: restart, redeploy yoki uyquga ketishda lokal
SQLite bazasi yo'qolishi mumkin. Shu sababli botlar, foydalanuvchilar, balanslar,
buyurtmalar va sozlamalar yo'qolib qolishi ehtimoli bor. Free tarifda Persistent Disk
mavjud emas. Bu versiya bepul deploy uchun moslangan, lekin doimiy ishlash yoki
ma'lumotlar saqlanishi kafolatlanmaydi.

**Zaxira nusxa:** botdagi avtomatik backup funksiyasi mavjud bo'lsa ham, u faqat
bot ishlayotgan paytda ishlaydi. Muhim ma'lumotlarni muntazam adminlarga yuborilgan
backup fayllaridan alohida saqlang.

## Lokal ishga tushirish

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# .env qiymatlarini to'ldiring
python botforge_bot.py
```

## Video

Video yaratish `imageio-ffmpeg` orqali FFmpeg binary ishlatadi.
Docker image ichida tizim FFmpeg va DejaVu shriftlari ham o'rnatiladi.

## Xavfsizlik

- Telegram tokenni GitHub repositoryga joylamang.
- `.env` va SQLite bazalar `.gitignore` bilan chiqarib tashlanadi.
- Backup fayllarida mijoz bot tokenlari bo'lishi mumkin; maxfiy saqlang.
