# Activity 5 — Test Cases, CI/CD Pipeline & Docker

این مخزن یک ماشین‌حساب نمونه با Python برای نمایش تست خودکار، CI/CD و Docker است.

## ۱) پنج Test Case

| شماره | ورودی | انتظار | هدف |
|---|---|---|---|
| TC-01 | add(2, 3) | 5 | جمع دو عدد مثبت |
| TC-02 | subtract(10, 4) | 6 | تفریق دو عدد |
| TC-03 | multiply(7, 0) | 0 | ضرب در صفر |
| TC-04 | divide(12, 3) | 4 | تقسیم معمولی |
| TC-05 | divide(5, 0) | ValueError | جلوگیری از تقسیم بر صفر |

## ۲) اجرای تست‌ها

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## ۳) نمودار مفهومی Pipeline

```mermaid
flowchart TD
    A[Push / Pull Request] --> B[Checkout Code]
    B --> C[Setup Python 3.12]
    C --> D[Install Dependencies]
    D --> E[Run Pytest]
    E -->|All tests pass| F[Build Docker Image]
    E -->|Any test fails| X[Pipeline Failed - Stop]
    F --> G[CI Job Successful]
```

## ۴) مرحله شکست تست (Test Failure)

شکست تست در مرحله **Run automated tests** و هنگام اجرای دستور `python -m pytest -v` رخ می‌دهد. اگر حتی یک assertion ناموفق باشد یا خطای پیش‌بینی‌نشده رخ دهد، Pytest کد خروج غیرصفر می‌دهد؛ در نتیجه GitHub Actions همان‌جا Job را ناموفق می‌کند و مرحله ساخت Docker image اجرا نمی‌شود. برای مشاهده این حالت می‌توان موقتاً یک انتظار نادرست در تست گذاشت، تغییر را Push کرد و گزارش قرمز آن مرحله را در زبانه Actions دید؛ سپس تست را اصلاح کرد.

## ۵) ارتباط Pipeline با Docker

GitHub Actions خط لوله را روی Runner اجرا می‌کند: کد را دریافت می‌کند، Python و وابستگی‌ها را نصب می‌کند و تست‌ها را اجرا می‌کند. فقط در صورت موفقیت تست‌ها، دستور `docker build` اجرا شده و Image برنامه ساخته می‌شود. Docker محیط اجرای برنامه و وابستگی‌های آن را قابل‌تکرار و قابل‌انتقال می‌کند؛ CI/CD خودکارسازی بررسی و ساخت را بر عهده دارد. در این تمرین Image ساخته می‌شود اما به Registry یا سرور Deploy نمی‌شود.

## ۶) اجرای Docker

```bash
docker build -t activity-5-ci-cd:latest .
docker run --rm activity-5-ci-cd:latest
```

خروجی مورد انتظار: `2 + 3 = 5`

---

# Activity 6 — Security Review

فعالیت ۶ به همین مخزن اضافه شده است. این بخش شامل سه سطح دسترسی، Endpointهای حساس، پنج ریسک امنیتی و راهکارهای کاهش آن‌ها است.

## ۷) نقش‌ها و سطح دسترسی (RBAC)

| Role | سطح دسترسی |
|---|---|
| Member | مشاهده پروفایل خودش |
| Manager | مشاهده پروفایل و مشاهده/ایجاد گزارش‌ها |
| Admin | تمام موارد بالا، مدیریت کاربران و مشاهده گزارش‌های ممیزی |

## ۸) Endpointهای حساس

| Endpoint | Member | Manager | Admin |
|---|---:|---:|---:|
| GET /profile | مجاز | مجاز | مجاز |
| GET /reports | غیرمجاز | مجاز | مجاز |
| POST /reports | غیرمجاز | مجاز | مجاز |
| GET /users | غیرمجاز | غیرمجاز | مجاز |
| DELETE /users/{id} | غیرمجاز | غیرمجاز | مجاز |
| GET /audit-logs | غیرمجاز | غیرمجاز | مجاز |

قوانین اجرایی این جدول در فایل `security/rbac.py` قرار دارد و تست‌های آن در `tests/test_rbac.py` هستند. نقش ناشناخته، مسیر ناشناخته و متد غیرمجاز به‌صورت پیش‌فرض رد می‌شوند.

## ۹) پنج ریسک امنیتی و راهکارها

1. **Broken Access Control / ارتقای سطح دسترسی:** بررسی مجوز سمت سرور برای تمام درخواست‌ها، اصل Deny by Default و تست دسترسی هر نقش.
2. **IDOR:** بررسی مالکیت هر رکورد در سرور؛ شناسه ارسالی کاربر نباید به‌تنهایی مجوز دسترسی باشد.
3. **SQL Injection:** استفاده از Query پارامتری یا ORM امن، اعتبارسنجی ورودی و محدودکردن سطح دسترسی حساب دیتابیس.
4. **سرقت رمز یا نشست:** هش رمز با Argon2id یا bcrypt، استفاده از HTTPS، نگهداری Secret خارج از کد و توکن کوتاه‌عمر و قابل ابطال.
5. **Brute Force و سوءاستفاده از حساب:** محدودسازی تعداد درخواست، تأخیر تدریجی، پایش تلاش‌های ناموفق و MFA برای نقش‌های حساس.

## ۱۰) نتیجه Security Review

در این نمونه اصل Least Privilege رعایت شده است: Member کمترین دسترسی را دارد، Manager فقط با گزارش‌ها کار می‌کند و عملیات مدیریتی کاربران و مشاهده Audit Log فقط برای Admin است. تست‌های خودکار، مجاز یا غیرمجاز بودن دسترسی‌ها را بررسی می‌کنند.

**محدودیت:** این پروژه یک نمونه آموزشی از سیاست مجوزدهی است و احراز هویت واقعی یا کنترل مالکیت رکوردها را پیاده‌سازی نمی‌کند. پیش از استفاده در محیط واقعی باید Authentication، کنترل مالکیت، اعتبارسنجی ورودی، ثبت امن رویدادها، Rate Limit و بررسی آسیب‌پذیری وابستگی‌ها اضافه شوند.

جزئیات کامل در فایل [SECURITY_REVIEW.md](SECURITY_REVIEW.md) آمده است. برای اجرای همه تست‌ها:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## ساختار پروژه

```text
activity-5-ci-cd/
├── .github/workflows/ci-cd.yml
├── security/rbac.py
├── tests/test_calculator.py
├── tests/test_rbac.py
├── SECURITY_REVIEW.md
├── calculator.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```
