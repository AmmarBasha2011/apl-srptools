# مكتبة srptools للغة APL

مكتبة srptools للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `srptools`.

## التثبيت

```
عمار مكتبة تحميل srptools
```

أو من داخل مشروعك:

```apl
استورد srptools
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `srptools`، فلازم تكون متسطبة:

```
pip install srptools
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 44، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سربتولس_سيرفير_SRP_سيرفير_سيسيون` | `srptools.server.SRPServerSession` | دالة |
| `سربتولس_سيرفير_SRP_سيرفير_سيسيون_فيريفي_بروف` | `srptools.server.SRPServerSession.verify_proof` | دالة |
| `سربتولس_سيرفير_SRP_سيرفير_سيسيون_ينيت_سيسيون_مفتاح` | `srptools.server.SRPServerSession.init_session_key` | دالة |
| `سربتولس_كلي_أضف_بريسيت_خيار` | `srptools.cli.add_preset_option` | دالة |
| `سربتولس_كلي_اقرأ_سيكريت` | `srptools.cli.read_secret` | دالة |
| `سربتولس_كلي_كومون_خيارات` | `srptools.cli.common_options` | دالة |
| `سربتولس_كلي_مين` | `srptools.cli.main` | دالة |
| `سربتولس_كلينت_SRP_كلينت_سيسيون` | `srptools.client.SRPClientSession` | دالة |
| `سربتولس_كلينت_SRP_كلينت_سيسيون_فيريفي_بروف` | `srptools.client.SRPClientSession.verify_proof` | دالة |
| `سربتولس_كلينت_SRP_كلينت_سيسيون_ينيت_أساس` | `srptools.client.SRPClientSession.init_base` | دالة |
| `سربتولس_كلينت_SRP_كلينت_سيسيون_ينيت_سيسيون_مفتاح` | `srptools.client.SRPClientSession.init_session_key` | دالة |
| `سربتولس_كومون_SRP_سيسيون_أساس` | `srptools.common.SRPSessionBase` | دالة |
| `سربتولس_كومون_SRP_سيسيون_أساس_بروسيس` | `srptools.common.SRPSessionBase.process` | دالة |
| `سربتولس_كومون_SRP_سيسيون_أساس_فيريفي_بروف` | `srptools.common.SRPSessionBase.verify_proof` | دالة |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_أساس` | `srptools.common.SRPSessionBase.init_base` | دالة |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_سيسيون_مفتاح` | `srptools.common.SRPSessionBase.init_session_key` | دالة |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_سيسيون_مفتاح_بروف` | `srptools.common.SRPSessionBase.init_session_key_proof` | دالة |
| `سربتولس_كومون_SRP_سيسيون_أساس_ينيت_كومون_سيكريت` | `srptools.common.SRPSessionBase.init_common_secret` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست` | `srptools.context.SRPContext` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_سيرفير_بريماستير_سيكريت` | `srptools.context.SRPContext.get_server_premaster_secret` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_سيرفير_بوبليك` | `srptools.context.SRPContext.get_server_public` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كلينت_بريماستير_سيكريت` | `srptools.context.SRPContext.get_client_premaster_secret` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كلينت_بوبليك` | `srptools.context.SRPContext.get_client_public` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_باسورد_فيريفير` | `srptools.context.SRPContext.get_common_password_verifier` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_باسورد_هاش` | `srptools.context.SRPContext.get_common_password_hash` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيسيون_مفتاح` | `srptools.context.SRPContext.get_common_session_key` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيسيون_مفتاح_بروف` | `srptools.context.SRPContext.get_common_session_key_proof` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيسيون_مفتاح_بروف_هاش` | `srptools.context.SRPContext.get_common_session_key_proof_hash` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيكريت` | `srptools.context.SRPContext.get_common_secret` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جلب_وسير_بيانات_تريبليت` | `srptools.context.SRPContext.get_user_data_triplet` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_سالت` | `srptools.context.SRPContext.generate_salt` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_سيرفير_بريفات` | `srptools.context.SRPContext.generate_server_private` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_عشوائي` | `srptools.context.SRPContext.generate_random` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_كلينت_بريفات` | `srptools.context.SRPContext.generate_client_private` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_حشو` | `srptools.context.SRPContext.pad` | دالة |
| `سربتولس_كونتيكست_SRP_كونتيكست_هاش` | `srptools.context.SRPContext.hash` | دالة |
| `سربتولس_وتيلس_ب_64_فروم` | `srptools.utils.b64_from` | دالة |
| `سربتولس_وتيلس_صحيح_إلى_بايتات` | `srptools.utils.int_to_bytes` | دالة |
| `سربتولس_وتيلس_صحيح_فروم_بايتات` | `srptools.utils.int_from_bytes` | دالة |
| `سربتولس_وتيلس_صحيح_فروم_هيكس` | `srptools.utils.int_from_hex` | دالة |
| `سربتولس_وتيلس_قيمة_ينكود` | `srptools.utils.value_encode` | دالة |
| `سربتولس_وتيلس_هيكس_فروم` | `srptools.utils.hex_from` | دالة |
| `سربتولس_وتيلس_هيكس_فروم_ب_64` | `srptools.utils.hex_from_b64` | دالة |
| `سربتولس_يكسيبتيونس_SRP_استثناء` | `srptools.exceptions.SRPException` | دالة |
| `سربتولس_سيرفير_TYPE_تشيكينج` | `srptools.server.TYPE_CHECKING` | ثابت |
| `سربتولس_فيرسيون` | `srptools.VERSION` | ثابت |
| `سربتولس_كلي_PRIME_1024` | `srptools.cli.PRIME_1024` | ثابت |
| `سربتولس_كلي_PRIME_1024_GEN` | `srptools.cli.PRIME_1024_GEN` | ثابت |
| `سربتولس_كلي_PRIME_1536` | `srptools.cli.PRIME_1536` | ثابت |
| `سربتولس_كلي_PRIME_1536_GEN` | `srptools.cli.PRIME_1536_GEN` | ثابت |
| `سربتولس_كلي_PRIME_2048` | `srptools.cli.PRIME_2048` | ثابت |
| `سربتولس_كلي_PRIME_2048_GEN` | `srptools.cli.PRIME_2048_GEN` | ثابت |
| `سربتولس_كلي_PRIME_3072` | `srptools.cli.PRIME_3072` | ثابت |
| `سربتولس_كلي_PRIME_3072_GEN` | `srptools.cli.PRIME_3072_GEN` | ثابت |
| `سربتولس_كلي_PRIME_4096` | `srptools.cli.PRIME_4096` | ثابت |
| `سربتولس_كلي_PRIME_4096_GEN` | `srptools.cli.PRIME_4096_GEN` | ثابت |
| `سربتولس_كلي_PRIME_6144` | `srptools.cli.PRIME_6144` | ثابت |
| `سربتولس_كلي_PRIME_6144_GEN` | `srptools.cli.PRIME_6144_GEN` | ثابت |
| `سربتولس_كلي_فيرسيون` | `srptools.cli.VERSION` | ثابت |
| `سربتولس_كلينت_TYPE_تشيكينج` | `srptools.client.TYPE_CHECKING` | ثابت |
| `سربتولس_كومون_TYPE_تشيكينج` | `srptools.common.TYPE_CHECKING` | ثابت |
| `سربتولس_كونتيكست_PRIME_1024` | `srptools.context.PRIME_1024` | ثابت |
| `سربتولس_كونتيكست_PRIME_1024_GEN` | `srptools.context.PRIME_1024_GEN` | ثابت |
| `سربتولس_كونستانتس_PRIME_1024` | `srptools.constants.PRIME_1024` | ثابت |
| `سربتولس_كونستانتس_PRIME_1024_GEN` | `srptools.constants.PRIME_1024_GEN` | ثابت |
| `سربتولس_كونستانتس_PRIME_1536` | `srptools.constants.PRIME_1536` | ثابت |
| `سربتولس_كونستانتس_PRIME_1536_GEN` | `srptools.constants.PRIME_1536_GEN` | ثابت |
| `سربتولس_كونستانتس_PRIME_2048` | `srptools.constants.PRIME_2048` | ثابت |
| `سربتولس_كونستانتس_PRIME_2048_GEN` | `srptools.constants.PRIME_2048_GEN` | ثابت |
| `سربتولس_كونستانتس_PRIME_3072` | `srptools.constants.PRIME_3072` | ثابت |
| `سربتولس_كونستانتس_PRIME_3072_GEN` | `srptools.constants.PRIME_3072_GEN` | ثابت |
| `سربتولس_كونستانتس_PRIME_4096` | `srptools.constants.PRIME_4096` | ثابت |
| `سربتولس_كونستانتس_PRIME_4096_GEN` | `srptools.constants.PRIME_4096_GEN` | ثابت |
| `سربتولس_كونستانتس_PRIME_6144` | `srptools.constants.PRIME_6144` | ثابت |
| `سربتولس_كونستانتس_PRIME_6144_GEN` | `srptools.constants.PRIME_6144_GEN` | ثابت |
