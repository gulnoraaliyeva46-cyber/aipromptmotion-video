# AIPromptMotion — Motion video zavodi

Bu papka har kungi avtomatik vazifa (scheduled task) uchun. Begzodjon (faqat o'zbekcha biladi) buyurgan:
har kuni @aipromptmotion'da KAMIDA 5 ta post bo'lsin; har bir promptdan foydalanib yangi motion video yasalsin;
undan savol so'ralmasin, inputlar so'ralmasin — yetishmagan narsani o'zing standart (default) bilan to'ldir.

## Doimiy qoidalar (har videoda)
- Format: vertikal 1080x1920, 30fps, H.264 yuv420p + AAC, 12–30 s (prompt aytgan uzunlik, lekin 40 s dan oshmasin).
- Brend: `brand/logo.png` — qora fon (#0B0B0C), krem doira + krem play uchburchak (#F2EFEA), 3 ta oltin tezlik chizig'i (#C9B38A). Har video oxiri shu logo (vektor qilib chiz, animatsiya bilan) + "AIPromptMotion" (AIPrompt krem, Motion oltin) + @aipromptmotion.
- Uslub: qora asosiy, yorqin rang kam (qora / krem / oltin / kulrang). Claude uslubi (to'q sariq/bej, Claude logotipi) YO'Q. Begona brend logotiplarini chizma.
- Kuchli hook 0–2 s, pauza yo'q; yengil yumor; o'rtada "Like bosing va obuna bo'ling", oxirida "Saqlab qo'ying yoki do'stingizga yuboring" (ekranda, yangi alifboda).
- Ekran yozuvlari va captionlar YANGI O'ZBEK ALIFBOSIDA: sh→ş, ch→ç, g'→ġ, o'→ö. Heshteglar eski yozuvda.
- Ovoz: bu muhit internetdan musiqa yuklay olmaydi — beat/SFX ni numpy bilan sintez qil (namuna: `motion-src/m01_showreel/audio.py`), yoki ElevenLabs connector (music/SFX) ishlasa, undan foydalan.
- Texnika: bitta HTML canvas, `render(t)` sof funksiya, Playwright bilan kadr → ffmpeg (namuna: `motion-src/m01_showreel/`). Har sahna alohida mp4, concat `-c copy`, keyin ovoz. To'liq renderdan oldin 6–8 kalit kadrni ko'rib tekshir.
- Har bir videoning manba kodi `motion-src/<id>/` ga, tayyor video `reels/<id>.mp4` ga (20–25 MB dan kichik; crf 21).

## SOTUV QOIDASI (2026-12-09 tahlildan keyin — majburiy)
- Har video SOTADI: muammo → natija (oldin/keyin) → "buni 1 kunda özingiz qilasiz" → CTA. Faqat "chiroyli" bo'lmasin.
- Ovoz: o'zbekcha diktor ovozi bilan tushuntirish (ElevenLabs connector — creative_generate_speech, o'zbek tilini qo'llaydigan model/ovoz; ishlamasa ekran matni + beat). Ovoz 0-soniyadan boshlanadi.
- Hook 0–1.5 s ichida aniq raqam/natija ("30 ta video 1 buyruqda"). Eng yaxshi ishlagan mavzular: "5 ta montaj uslubi", "bir vaqtda ko'p video", "telefon videosi → kino".
- CTA bitta: izohga «KURS» deb yozing. Narxni videoda aytma (Direct'da aytiladi).

## Joylash (posting)
- Video GitHub Pages orqali: `https://gulnoraaliyeva46-cyber.github.io/aipromptmotion-video/reels/<id>.mp4` (push'dan keyin 1–2 daqiqa).
- Joylash = bir martalik scheduled task (create_trigger, run_once_at), prompti mavjud postlar bilan bir xil:
  Windsor `execute_action`, connector "instagram", account "17841446022027625", action "create_video_post",
  params {video_url, share_to_feed: true, caption}. Xato bo'lsa qayta urinma.
- Bo'sh vaqtlar (Toshkent): 08:40, 10:40, 12:50, 16:20, 19:10, 21:40, 22:30. Kuniga jami ≥5 post bo'lsin — avval list_triggers bilan o'sha kunni sana.

## MUHIM (10-dek): scheduled run ichida create_trigger foydalanuvchi ruxsatisiz ishlamaydi. Post-tasklar tayyor matni `prompts/pending_posts.md` da — Begzodjon jonli suhbatda tasdiqlaganda yaratiladi. 10-dek: 5 post bor; 11-dek: 3 ta (m04/m05 ruxsat kutmoqda); 12-dek: 3 ta (m06/m07 ruxsat kutmoqda); 13-dek: 4 ta (m08 ruxsat kutmoqda). 11-dek 01:13 va 13:13 ishga tushishlarda ham create_trigger rad etildi. 14-dek: m09/m10 ruxsat kutmoqda (14-dekda boshqa post yo'q). 12-dek 01:13 ishga tushishda ham create_trigger rad etildi; 12-dek: 3 ta post bor (m06/m07 ruxsat kutmoqda), 13-dek: 4 ta (m08), 15-dek: m11/m12 ruxsat kutmoqda. 12-dek 13:13 ishga tushishda ham create_trigger rad etildi; 16-dek: m13 ruxsat kutmoqda. 13-dek 01:13 ishga tushishda ham create_trigger rad etildi (m08 13-dek 16:20 uchun); 13-dek: 4 ta post bor, 14-dek: 0 ta (m09/m10/m14 ruxsat kutmoqda). 13-dek 13:13 ishga tushishda ham create_trigger rad etildi (m08 13-dek 16:20 uchun); 14-dek: 0 ta post (m16 10:40, m14 12:50, m09 16:20, m15 19:10, m10 21:40 ruxsat kutmoqda). 14-dek 01:13 ishga tushishda ham create_trigger rad etildi (m16 14-dek 10:40 uçun); 14-dek va 15-dek: 0 ta post. Navbatda 14 ta tayyor video turibdi — yangi video yasashdan ko'ra ruxsat muhimroq.

## Navbat (QUEUE) — har kuni keyingi 2–3 tasini qil, holatini shu yerda yangila
| id | prompt (library/) | holat |
|---|---|---|
| m01_showreel | 01_showreel.md | TAYYOR 2026-12-08, joylash 9-dek 16:20 |
| m02_ui_morph | 02_ui_morph.md | TAYYOR 2026-12-09, joylash 10-dek 16:20 |
| m03_keynote_launch | 03_keynote_launch.md | TAYYOR 2026-12-09, joylash 10-dek 21:40 |
| m04_product_sting | 05_product_sting.md | TAYYOR 2026-12-10, joylash 11-dek 16:20 (post-task ruxsat kutmoqda — pending_posts.md) |
| m05_cocktail | 07_cocktail_recipe.md | TAYYOR 2026-12-10, joylash 11-dek 21:40 (post-task ruxsat kutmoqda — pending_posts.md) |
| m06_showreel_v2 | 01_showreel.md | TAYYOR 2026-12-11, joylash 12-dek 16:20 (post-task ruxsat kutmoqda — pending_posts.md) |
| m07_claude_code_ad | 06_fast_ad.md | TAYYOR 2026-12-11, joylash 12-dek 21:40 (post-task ruxsat kutmoqda — pending_posts.md) |
| m08_minimal_promo | 09_minimal_promo.md | TAYYOR 2026-12-11, joylash 13-dek 16:20 (post-task ruxsat kutmoqda — pending_posts.md; kliplar: extract.sh) |
| m09_landing_flyover | 04_landing_flyover.md | TAYYOR 2026-12-11, joylash 14-dek 16:20 (post-task ruxsat kutmoqda — pending_posts.md; CSS-3D landing, 20 s) |
| m10_distilbook | 08_distilbook_40s.md | TAYYOR 2026-12-11, joylash 14-dek 21:40 (post-task ruxsat kutmoqda — pending_posts.md; 36 s, faktlar: toolradar.com/tools/distilbook) |
| m11_showreel_v3 | 01_showreel.md | TAYYOR 2026-12-12, joylash 15-dek 16:20 (post-task ruxsat kutmoqda — pending_posts.md; telefon → kino, 6 qadam, 23 s) |
| m12_fast_ad_styles | 06_fast_ad.md | TAYYOR 2026-12-12, joylash 15-dek 21:40 (post-task ruxsat kutmoqda — pending_posts.md; light mode, 5 ta montaj uslubi, 16 s) |
| m13_ui_morph_v2 | 02_ui_morph.md | TAYYOR 2026-12-12, joylash 16-dek 16:20 (post-task ruxsat kutmoqda — pending_posts.md; light mode, sotuv hikoyasi: 1 tugma → 30 video → Direct, 21 s) |
| m14_keynote_v2 | 03_keynote_launch.md | TAYYOR 2026-12-13, joylash 14-dek 12:50 (post-task ruxsat kutmoqda — pending_posts.md; light keynote: söz→nuqta→iris→9 uslub→oltin soat→telefon→buyruq/render/joylandi, 22 s) |
| m15_landing_v2 | 04_landing_flyover.md | TAYYOR 2026-12-13, joylash 14-dek 19:10 (post-task ruxsat kutmoqda — pending_posts.md; yorug' studiya poli, 'Somsa Ota' mijoz sayti ustidan 3D uçiş → overhead → hero karta, 19.5 s) |
| m16_product_sting_v2 | 05_product_sting.md | TAYYOR 2026-12-13, joylash 14-dek 10:40 (post-task ruxsat kutmoqda — pending_posts.md; dark keynote: «Kurs içida nima bor?» → ikonka orbita → prompt → 12 dars → Montaj/Ovoz → logo, 16 s) |
| m17_cocktail_v2 | 07_cocktail_recipe.md | TAYYOR 2026-12-14, joylash 15-dek 12:50 (post-task ruxsat kutmoqda — pending_posts.md; «30 ta Reels kokteyli»: böş stakan → 4 ingredient ml bilan → muz «0 ta montajçi» → aralaştirish → 30 ta reels, 22.5 s) |
| m18_distilbook_v2 | 08_distilbook_40s.md | KUTILMOQDA |
| m19_minimal_promo_v2 | 09_minimal_promo.md | KUTILMOQDA |
Navbat tugasa: har promptni yangi g'oya/mavzu bilan qayta ishlat (AI yangiliklari, tekin AI vositalari, kurs sotuvi).
Begzodjon yangi prompt tashlasa — `library/` ga qo'sh va navbatga yoz.

## Skill eslatma
Begzodjon tavsiya qilgan skillar (internet ochiq bo'lsa o'rnat): `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`, `npx skills add MengTo/Skills --skill html-demo`.
