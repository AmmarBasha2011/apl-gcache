Last updated: 2026-12-06

# مكتبة gcache للغة APL

مكتبة gcache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gcache`.

## التثبيت

```
عمار مكتبة تحميل gcache
```

أو من داخل مشروعك:

```apl
استورد gcache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gcache`، فلازم تكون متسطبة:

```
pip install gcache
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 60، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_إعداد` | `gcache.config.GCacheConfig` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح` | `gcache.config.GCacheKey` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد` | `gcache.config.GCacheKeyConfig` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_حمّل_كونفيجس` | `gcache.config.GCacheKeyConfig.load_configs` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_دومبس` | `gcache.config.GCacheKeyConfig.dumps` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_فرّغ_كونفيجس` | `gcache.config.GCacheKeyConfig.dump_configs` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_كونفيرت_مفاتيح` | `gcache.config.GCacheKeyConfig.convert_keys` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_لودس` | `gcache.config.GCacheKeyConfig.loads` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_موديل_فرّغ` | `gcache.config.GCacheKeyConfig.model_dump` | دالة |
| `جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_ينابليد` | `gcache.config.GCacheKeyConfig.enabled` | دالة |
| `جكاتش_إعداد_جسون_سيرياليزير` | `gcache.config.JsonSerializer` | دالة |
| `جكاتش_إعداد_جسون_سيرياليزير_حمّل` | `gcache.config.JsonSerializer.load` | دالة |
| `جكاتش_إعداد_جسون_سيرياليزير_فرّغ` | `gcache.config.JsonSerializer.dump` | دالة |
| `جكاتش_إعداد_ذاكرة_مؤقتة_لير` | `gcache.config.CacheLayer` | دالة |
| `جكاتش_إعداد_ريديس_إعداد` | `gcache.config.RedisConfig` | دالة |
| `جكاتش_إعداد_ريندير_بريفيكس` | `gcache.config.render_prefix` | دالة |
| `جكاتش_إعداد_سيرياليزير` | `gcache.config.Serializer` | دالة |
| `جكاتش_إعداد_سيرياليزير_حمّل` | `gcache.config.Serializer.load` | دالة |
| `جكاتش_إعداد_سيرياليزير_فرّغ` | `gcache.config.Serializer.dump` | دالة |
| `جكاتش_إعداد_سيرياليزير_وير_يدينتيتي` | `gcache.config.Serializer.wire_identity` | دالة |
| `جكاتش_إعداد_هاش_كومبونينت` | `gcache.config.hash_component` | دالة |
| `جكاتش_إعداد_ينفيلوب` | `gcache.config.Envelope` | دالة |
| `جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير` | `gcache.proto_serializer.ProtoSerializer` | دالة |
| `جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير_حمّل` | `gcache.proto_serializer.ProtoSerializer.load` | دالة |
| `جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير_فرّغ` | `gcache.proto_serializer.ProtoSerializer.dump` | دالة |
| `جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير_وير_يدينتيتي` | `gcache.proto_serializer.ProtoSerializer.wire_identity` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة` | `gcache.gcache.GCache` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_ابوت` | `gcache.gcache.GCache.aput` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_اجيت` | `gcache.gcache.GCache.aget` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_احذف` | `gcache.gcache.GCache.delete` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_اديليت` | `gcache.gcache.GCache.adelete` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_افلوشال` | `gcache.gcache.GCache.aflushall` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_بوت` | `gcache.gcache.GCache.put` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_جلب` | `gcache.gcache.GCache.get` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_فلوشال` | `gcache.gcache.GCache.flushall` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_مخزّن` | `gcache.gcache.GCache.cached` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_ينابل` | `gcache.gcache.GCache.enable` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_ينفاليدات` | `gcache.gcache.GCache.ainvalidate` | دالة |
| `جكاتش_جكاتش_G_ذاكرة_مؤقتة_ينفاليدات_2` | `gcache.gcache.GCache.invalidate` | دالة |
| `جكاتش_كونفورمانك_فيكتورس_مسار` | `gcache.conformance.vectors_path` | دالة |
| `جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_الريدي_ينستانتياتيد` | `gcache.exceptions.GCacheAlreadyInstantiated` | دالة |
| `جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_خطأ` | `gcache.exceptions.GCacheError` | دالة |
| `جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_ديسابليد` | `gcache.exceptions.GCacheDisabled` | دالة |
| `جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_مفتاح_بريفيكس_ميسماتش` | `gcache.exceptions.GCacheKeyPrefixMismatch` | دالة |
| `جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_مفتاح_كونستروكتيون_خطأ` | `gcache.exceptions.GCacheKeyConstructionError` | دالة |
| `جكاتش_يكسيبتيونس_تراكيد_TTL_يكسيدس_واتيرمارك` | `gcache.exceptions.TrackedTTLExceedsWatermark` | دالة |
| `جكاتش_يكسيبتيونس_ريديس_إعداد_كونفليكت` | `gcache.exceptions.RedisConfigConflict` | دالة |
| `جكاتش_يكسيبتيونس_رينترانت_تزامن_فونكتيون_ديتيكتيد` | `gcache.exceptions.ReentrantSyncFunctionDetected` | دالة |
| `جكاتش_يكسيبتيونس_سيرياليزير_ميسماتش_ويث_ريجيستيريد_وس_كاس` | `gcache.exceptions.SerializerMismatchWithRegisteredUseCase` | دالة |
| `جكاتش_يكسيبتيونس_فونك_ارج_دويس_نوت_يكسيست` | `gcache.exceptions.FuncArgDoesNotExist` | دالة |
| `جكاتش_يكسيبتيونس_مفتاح_ارج_دويس_نوت_يكسيست` | `gcache.exceptions.KeyArgDoesNotExist` | دالة |
| `جكاتش_يكسيبتيونس_ميسينج_مفتاح_إعداد` | `gcache.exceptions.MissingKeyConfig` | دالة |
| `جكاتش_يكسيبتيونس_ورن_بريفيكس_يحتوي_ديليميتير` | `gcache.exceptions.UrnPrefixContainsDelimiter` | دالة |
| `جكاتش_يكسيبتيونس_وس_كاس_اسم_هل_ريسيرفيد` | `gcache.exceptions.UseCaseNameIsReserved` | دالة |
| `جكاتش_يكسيبتيونس_وس_كاس_هل_الريدي_ريجيستيريد` | `gcache.exceptions.UseCaseIsAlreadyRegistered` | دالة |
| `جكاتش_يكسيبتيونس_ونسيرياليزابل_قيمة` | `gcache.exceptions.UnserializableValue` | دالة |
| `جكاتش_يكسيبتيونس_ونهاشابل_مفتاح_كومبونينت` | `gcache.exceptions.UnhashableKeyComponent` | دالة |
| `جكاتش_يكسيبتيونس_يمبتي_ورن_بريفيكس_نوت_سوبورتيد` | `gcache.exceptions.EmptyUrnPrefixNotSupported` | دالة |
| `جكاتش_يكسيبتيونس_ينفيلوب_ريكويريس_سيرياليزير` | `gcache.exceptions.EnvelopeRequiresSerializer` | دالة |
| `جكاتش_يكسيبتيونس_ينفيلوب_ميسماتش_ويث_ريجيستيريد_وس_كاس` | `gcache.exceptions.EnvelopeMismatchWithRegisteredUseCase` | دالة |
| `جكاتش_إعداد_ينفيلوب_JSON` | `gcache.config.Envelope.JSON` | ثابت |
| `جكاتش_إعداد_ينفيلوب_PROTO` | `gcache.config.Envelope.PROTO` | ثابت |
| `جكاتش_إعداد_ينفيلوب_بيكل` | `gcache.config.Envelope.PICKLE` | ثابت |
| `جكاتش_بروتو_سيرياليزير_TYPE_تشيكينج` | `gcache.proto_serializer.TYPE_CHECKING` | ثابت |
| `جكاتش_كونفورمانك_فيكتورس_فيلينام` | `gcache.conformance.VECTORS_FILENAME` | ثابت |
