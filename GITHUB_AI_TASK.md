# GitHub AI uchun topshiriq — BotForge Free va AI-siz

Loyihadan barcha AI funksiyalarini butunlay olib tashlang va qolgan funksiyalarni
saqlang. AI API, API kalit, AI provider/model sozlamalari yoki AI bot shabloni
qayta qo'shilmasin.

1. `core.py`, `child.py`, `extras.py`, `botforge_bot.py` ichida AI chat va AI admin
   yordamchisi bilan bog'liq qolgan import, handler, callback, sozlama, narx va
   shablon izlarini tekshirib olib tashlang.
2. SMM, Kino, Anime, Stars/Premium, Do'kon, Mock test va Video funksiyalarini saqlang.
3. `render.yaml` da `plan: free` bo'lsin; Persistent Disk yoki pullik servis talab
   qilinmasin.
4. `GET /` health endpoint va Render `PORT` ishlashini tekshiring.
5. `DB_PATH` default SQLite faylga yo'nalsin. Render Free fayl tizimi vaqtinchalik
   ekanini README da aniq yozing; ma'lumotlar yo'qolishi mumkinligini yashirmang.
6. Tokenlar faqat Environment orqali o'qilsin, GitHubga maxfiy qiymat qo'shmang.
7. `python -m compileall -q .` va mavjud testlarni ishga tushiring; barcha xatolarni
   tuzating, qolgan biznes funksiyalarni buzib qo'ymang.
8. Yakunda o'chirilgan AI qismlari va bajarilgan tekshiruvlar bo'yicha changelog yozing.
