# مكتبة askput للغة APL

مكتبة askput للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `askput`.

## التثبيت

```
عمار مكتبة تحميل askput
```

أو من داخل مشروعك:

```apl
استورد askput
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `askput`، فلازم تكون متسطبة:

```
pip install askput
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 21، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسكبوت_فاليداتورس_فاليدات_باتيرن` | `askput.validators.validate_pattern` | دالة |
| `اسكبوت_فاليداتورس_فاليدات_باسورد_سترينجث` | `askput.validators.validate_password_strength` | دالة |
| `اسكبوت_فاليداتورس_فاليدات_تشويك` | `askput.validators.validate_choice` | دالة |
| `اسكبوت_فاليداتورس_فاليدات_صحيح` | `askput.validators.validate_int` | دالة |
| `اسكبوت_فاليداتورس_فاليدات_عشري` | `askput.validators.validate_float` | دالة |
| `اسكبوت_فاليداتورس_فاليدات_كونفيرم` | `askput.validators.validate_confirm` | دالة |
| `اسكبوت_فاليداتورس_فاليدات_نص` | `askput.validators.validate_str` | دالة |
| `اسكبوت_فاليداتورس_فاليدات_يميل` | `askput.validators.validate_email` | دالة |
| `اسكبوت_كور_اسك` | `askput.core.Ask` | دالة |
| `اسكبوت_كور_اسك_باتيرن` | `askput.core.Ask.pattern` | دالة |
| `اسكبوت_كور_اسك_باسورد` | `askput.core.Ask.password` | دالة |
| `اسكبوت_كور_اسك_باسورد_سترونج` | `askput.core.Ask.password_strong` | دالة |
| `اسكبوت_كور_اسك_تشويك` | `askput.core.Ask.choice` | دالة |
| `اسكبوت_كور_اسك_تيميد` | `askput.core.Ask.timed` | دالة |
| `اسكبوت_كور_اسك_صحيح` | `askput.core.Ask.int` | دالة |
| `اسكبوت_كور_اسك_عشري` | `askput.core.Ask.float` | دالة |
| `اسكبوت_كور_اسك_كونفيرم` | `askput.core.Ask.confirm` | دالة |
| `اسكبوت_كور_اسك_كونفيرم_فراس` | `askput.core.Ask.confirm_phrase` | دالة |
| `اسكبوت_كور_اسك_مولتي` | `askput.core.Ask.multi` | دالة |
| `اسكبوت_كور_اسك_نص` | `askput.core.Ask.string` | دالة |
| `اسكبوت_كور_اسك_يميل` | `askput.core.Ask.email` | دالة |
