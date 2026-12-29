Last updated: 2026-12-08

# مكتبة changes_roller للغة APL

مكتبة roller للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `roller`.

## التثبيت

```
عمار مكتبة تحميل changes_roller
```

أو من داخل مشروعك:

```apl
استورد roller
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `roller`، فلازم تكون متسطبة:

```
pip install changes-roller
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رولير_إعداد_إعداد_بارسير` | `roller.config.ConfigParser` | دالة |
| `رولير_إعداد_إعداد_بارسير_بارس` | `roller.config.ConfigParser.parse` | دالة |
| `رولير_إعداد_سيريس_إعداد` | `roller.config.SeriesConfig` | دالة |
| `رولير_ريبورتير_ريبورتير` | `roller.reporter.Reporter` | دالة |
| `رولير_ريبورتير_ريبورتير_أضف_نتيجة` | `roller.reporter.Reporter.add_result` | دالة |
| `رولير_ريبورتير_ريبورتير_برينت_ريبو_بدء` | `roller.reporter.Reporter.print_repo_start` | دالة |
| `رولير_ريبورتير_ريبورتير_برينت_ستيب` | `roller.reporter.Reporter.print_step` | دالة |
| `رولير_ريبورتير_ريبورتير_برينت_سوماري` | `roller.reporter.Reporter.print_summary` | دالة |
| `رولير_ريبورتير_ريبورتير_برينت_هيدير` | `roller.reporter.Reporter.print_header` | دالة |
| `رولير_ريبورتير_ستاتوس` | `roller.reporter.Status` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري` | `roller.repository.Repository` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_إنشاء_برانتش` | `roller.repository.Repository.create_branch` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_برانتش_يكسيستس` | `roller.repository.Repository.branch_exists` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_برانتش_يكسيستس_لوكالي` | `roller.repository.Repository.branch_exists_locally` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_تشيكاوت_برانتش` | `roller.repository.Repository.checkout_branch` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_جلب_كورينت_برانتش` | `roller.repository.Repository.get_current_branch` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_خطأ` | `roller.repository.RepositoryError` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_ستاج_كل` | `roller.repository.Repository.stage_all` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_سوبميت_ريفيو` | `roller.repository.Repository.submit_review` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_سيتوب_ريفيو` | `roller.repository.Repository.setup_review` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_شغّل_كوماند` | `roller.repository.Repository.run_command` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_كلون` | `roller.repository.Repository.clone` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_كوميت` | `roller.repository.Repository.commit` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_يملك_تشانجيس` | `roller.repository.Repository.has_changes` | دالة |
| `رولير_ريبوسيتوري_ريبوسيتوري_يملك_ونكوميتيد_تشانجيس` | `roller.repository.Repository.has_uncommitted_changes` | دالة |
| `رولير_وركسباك_وركسباك` | `roller.workspace.Workspace` | دالة |
| `رولير_وركسباك_وركسباك_إنشاء` | `roller.workspace.Workspace.create` | دالة |
| `رولير_وركسباك_وركسباك_جلب_ريبو_مسار` | `roller.workspace.Workspace.get_repo_path` | دالة |
| `رولير_وركسباك_وركسباك_كلينوب` | `roller.workspace.Workspace.cleanup` | دالة |
| `رولير_يكسيكوتور_باتش_يكسيكوتور` | `roller.executor.PatchExecutor` | دالة |
| `رولير_يكسيكوتور_باتش_يكسيكوتور_يكسيكوت` | `roller.executor.PatchExecutor.execute` | دالة |
