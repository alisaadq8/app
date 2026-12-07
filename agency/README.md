# الوكالة: نظام إنتاج إعلانات متكامل بـClaude Code و Higgsfield

وكالة إعلانات افتراضية تدير عدة عملاء: تفهم البراند، تكتب البريف، تطلع الأفكار، تخطط التصوير والإضاءة واللون والصوت، تنتج في Higgsfield بأقل كريدت، تفحص الجودة، تسلّم، وتتعلم من الأرقام.

**اقرأ أول:** [`docs/blueprint.md`](docs/blueprint.md): الفريق، خط الإنتاج، المشاكل الحالية وحلولها، وش تحتاج، البزنس، والطريق للتطبيق.

## التشغيل (مرة وحدة)
1. حط مجلد `agency` بريبو **خاص** (private) على GitHub، أو انقله لمكان على جهازك.
2. ثبّت Python 3 و ffmpeg (بالماك: `brew install ffmpeg`).
3. افتح Claude Code **داخل مجلد `agency`** نفسه (مو المجلد اللي فوقه)، عشان تشتغل الإعدادات والوكلاء والأوامر.
4. اكتب `/mcp` وتأكد إن Higgsfield متصل.
5. شغّل: `python3 scripts/agency.py check` ولازم يطلع «✓ agency setup is valid».

## الأوامر
| الأمر | وش يسوي | يصرف؟ |
|---|---|---|
| `/client <اسم> <رابط>` | عميل جديد: بحث + دليل البراند + أسئلة الناقص بس | لا |
| `/brief <العميل> <الطلب>` | إعلان جديد + البريف (G1) | لا |
| `/ideas` | الأفكار بطريقة المختبر ويختار الأقوى (G2) | لا |
| `/treatment` | القصة، اللقطات، اللوك، الصوت، وعرض السعر (G3) | لا |
| `/frames` | الكادرات الثابتة للقطات الصعبة (G4) | ✅ بعد موافقتك |
| `/shoot` | المسودات 480p ثم النهائي للناجح بس (G5, G6) | ✅ بعد موافقتك |
| `/post` | المونتاج واللون والصوت (G7) | ✅ بعد موافقتك |
| `/qc` | فحص مستقل: جودة، استمرارية، براند، قانون | لا |
| `/deliver` | المقاسات والنسخ والكابشن وخطة الاختبار (G8) | ✅ للنسخ فقط |
| `/learn <العميل> <الإعلان>` | الأرقام ← دروس للعميل وللوكالة | لا |
| `/revise <العميل> <الإعلان> <الملاحظة>` | تعديلات العميل بنسخ مرقمة | حسب التعديل |
| `/board` | لوحة كل الإعلانات وين وصلت وكم صرفت | لا |
| `/full <العميل> <الطلب>` | الخط كامل ويوقف عند كل بوابة | حسب كل مرحلة |

## الحماية (مبنية بالنظام، مو بس تعليمات)
- **هوك الكريدت:** أي أداة تصرف كريدت في Higgsfield أو ElevenLabs أو Comfy توقف وتسألك، وتوريك الإعدادات والإعلان والمصروف من الميزانية. أدوات القراءة والأسعار تمشي بدون سؤال.
- **وضع تجاوز الأذونات مقفول** بهالمشروع، عشان ما ينتجاوز السؤال بالغلط.
- **سجل لكل عملية مدفوعة** في `ledger/generations.jsonl`: متى، أي عميل، أي إعلان، أي إعدادات، أرقام المهام.
- **النشر وربط الحسابات** يحتاج «إيه» صريحة كل مرة.
- **بيانات العملاء** (`clients/` و `ledger/`) ما تنرفع لـGit أبداً.

## المجلدات
```
agency/
├── CLAUDE.md                 دليل تشغيل المنتج التنفيذي (البوابات، القواعد، التوزيع)
├── .claude/
│   ├── agents/      ١٣ قسم: researcher, strategist, creative-director, copywriter, director,
│   │                cinematographer, prompt-engineer, editor, colorist, sound-designer,
│   │                qc-reviewer, brand-guardian, analyst
│   ├── skills/      ١٤ خبرة: higgsfield-playbook, brand-research, ad-strategy, idea-lab,
│   │                arabic-copy, cinematography, lighting, color, editing, sound,
│   │                references, gulf-culture, ad-compliance, qc
│   ├── commands/    أوامر خط الإنتاج
│   └── settings.json الهوكات (الكريدت، السجل، اللوحة أول الجلسة)
├── scripts/
│   ├── agency.py    العملاء، الإعلانات، البوابات، الموافقات، المصروف، اللوحة، الفحص
│   ├── media_qc.py  فحص الفيديو: المقاس، الصوت، شيت اللقطات، المناطق الآمنة، الكادرات
│   └── hooks/       حارس الكريدت والسجل
├── templates/       قوالب دليل البراند والشخصيات وملفات الإعلان
├── library/         ثروة الوكالة: لوكات، مراجع، دروس، برومبتات ناجحة
├── docs/blueprint.md المخطط الكامل بالعربي
├── clients/         (خاص) مجلد لكل عميل وإعلاناته
└── ledger/          (خاص) سجل الصرف
```

## الإعلان الواحد من جوّا
```
clients/<العميل>/ads/<الإعلان>/
  ad.json        الحالة: البوابات، الموافقات، الميزانية، المصروف
  brief.md · ideas.md · treatment.md · shotlist.md · refs.md · prompts.md
  post.md · qc.md · delivery.md · results.md · feedback.md
  renders/frames · renders/drafts · renders/finals · delivery/ · qc/
```

## أوامر السكربت المباشرة
```bash
python3 scripts/agency.py new-client air-roastery --name "Air Roastery"
python3 scripts/agency.py new-ad air-roastery 2026-12-mabkhara --budget 600 --seconds 20 --ratio 9:16
python3 scripts/agency.py use air-roastery 2026-12-mabkhara
python3 scripts/agency.py approve G1 --by ali        # ثم --by client لما يوافق العميل
python3 scripts/agency.py spend 120 --note "4 key frames"
python3 scripts/agency.py status
python3 scripts/media_qc.py all clients/air-roastery/ads/2026-12-mabkhara/delivery/ad_v01.mp4 --spec clients/air-roastery/ads/2026-12-mabkhara/ad.json
```

## ملاحظات
- المعلومات عن موديلات Higgsfield متحققة منها ديسمبر ٢٠٢٦، والنظام يتأكد منها كل مرة بـ`models_explore` لأنها تتغير.
- مناطق الأمان بالفيديو العمودي تقريبية (واجهات التطبيقات تتغير)؛ الإعدادات في `scripts/media_qc.py`.
- السكلات `ai-short-film-higgsfield` و `higgsfield-seedance-library` (عندك بحسابك) يستخدمها النظام إذا كانت متاحة.
- على ويندوز ممكن تحتاج تغيّر `python3` إلى `python` في `.claude/settings.json`.
