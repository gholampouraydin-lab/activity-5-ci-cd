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

## ساختار پروژه

```text
activity-5-ci-cd/
├── .github/workflows/ci-cd.yml
├── tests/test_calculator.py
├── calculator.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```
