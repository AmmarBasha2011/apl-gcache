"""مولّد تلقائياً — مكتبة gcache لـ APL.

مكتبة gcache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gcache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GCACHE_FUNCS = {
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_إعداد": "gcache.config.GCacheConfig",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح": "gcache.config.GCacheKey",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد": "gcache.config.GCacheKeyConfig",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_حمّل_كونفيجس": "gcache.config.GCacheKeyConfig.load_configs",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_دومبس": "gcache.config.GCacheKeyConfig.dumps",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_فرّغ_كونفيجس": "gcache.config.GCacheKeyConfig.dump_configs",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_كونفيرت_مفاتيح": "gcache.config.GCacheKeyConfig.convert_keys",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_لودس": "gcache.config.GCacheKeyConfig.loads",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_موديل_فرّغ": "gcache.config.GCacheKeyConfig.model_dump",
    "جكاتش_إعداد_G_ذاكرة_مؤقتة_مفتاح_إعداد_ينابليد": "gcache.config.GCacheKeyConfig.enabled",
    "جكاتش_إعداد_جسون_سيرياليزير": "gcache.config.JsonSerializer",
    "جكاتش_إعداد_جسون_سيرياليزير_حمّل": "gcache.config.JsonSerializer.load",
    "جكاتش_إعداد_جسون_سيرياليزير_فرّغ": "gcache.config.JsonSerializer.dump",
    "جكاتش_إعداد_ذاكرة_مؤقتة_لير": "gcache.config.CacheLayer",
    "جكاتش_إعداد_ريديس_إعداد": "gcache.config.RedisConfig",
    "جكاتش_إعداد_ريندير_بريفيكس": "gcache.config.render_prefix",
    "جكاتش_إعداد_سيرياليزير": "gcache.config.Serializer",
    "جكاتش_إعداد_سيرياليزير_حمّل": "gcache.config.Serializer.load",
    "جكاتش_إعداد_سيرياليزير_فرّغ": "gcache.config.Serializer.dump",
    "جكاتش_إعداد_سيرياليزير_وير_يدينتيتي": "gcache.config.Serializer.wire_identity",
    "جكاتش_إعداد_هاش_كومبونينت": "gcache.config.hash_component",
    "جكاتش_إعداد_ينفيلوب": "gcache.config.Envelope",
    "جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير": "gcache.proto_serializer.ProtoSerializer",
    "جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير_حمّل": "gcache.proto_serializer.ProtoSerializer.load",
    "جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير_فرّغ": "gcache.proto_serializer.ProtoSerializer.dump",
    "جكاتش_بروتو_سيرياليزير_بروتو_سيرياليزير_وير_يدينتيتي": "gcache.proto_serializer.ProtoSerializer.wire_identity",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة": "gcache.gcache.GCache",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_ابوت": "gcache.gcache.GCache.aput",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_اجيت": "gcache.gcache.GCache.aget",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_احذف": "gcache.gcache.GCache.delete",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_اديليت": "gcache.gcache.GCache.adelete",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_افلوشال": "gcache.gcache.GCache.aflushall",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_بوت": "gcache.gcache.GCache.put",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_جلب": "gcache.gcache.GCache.get",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_فلوشال": "gcache.gcache.GCache.flushall",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_مخزّن": "gcache.gcache.GCache.cached",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_ينابل": "gcache.gcache.GCache.enable",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_ينفاليدات": "gcache.gcache.GCache.ainvalidate",
    "جكاتش_جكاتش_G_ذاكرة_مؤقتة_ينفاليدات_2": "gcache.gcache.GCache.invalidate",
    "جكاتش_كونفورمانك_فيكتورس_مسار": "gcache.conformance.vectors_path",
    "جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_الريدي_ينستانتياتيد": "gcache.exceptions.GCacheAlreadyInstantiated",
    "جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_خطأ": "gcache.exceptions.GCacheError",
    "جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_ديسابليد": "gcache.exceptions.GCacheDisabled",
    "جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_مفتاح_بريفيكس_ميسماتش": "gcache.exceptions.GCacheKeyPrefixMismatch",
    "جكاتش_يكسيبتيونس_G_ذاكرة_مؤقتة_مفتاح_كونستروكتيون_خطأ": "gcache.exceptions.GCacheKeyConstructionError",
    "جكاتش_يكسيبتيونس_تراكيد_TTL_يكسيدس_واتيرمارك": "gcache.exceptions.TrackedTTLExceedsWatermark",
    "جكاتش_يكسيبتيونس_ريديس_إعداد_كونفليكت": "gcache.exceptions.RedisConfigConflict",
    "جكاتش_يكسيبتيونس_رينترانت_تزامن_فونكتيون_ديتيكتيد": "gcache.exceptions.ReentrantSyncFunctionDetected",
    "جكاتش_يكسيبتيونس_سيرياليزير_ميسماتش_ويث_ريجيستيريد_وس_كاس": "gcache.exceptions.SerializerMismatchWithRegisteredUseCase",
    "جكاتش_يكسيبتيونس_فونك_ارج_دويس_نوت_يكسيست": "gcache.exceptions.FuncArgDoesNotExist",
    "جكاتش_يكسيبتيونس_مفتاح_ارج_دويس_نوت_يكسيست": "gcache.exceptions.KeyArgDoesNotExist",
    "جكاتش_يكسيبتيونس_ميسينج_مفتاح_إعداد": "gcache.exceptions.MissingKeyConfig",
    "جكاتش_يكسيبتيونس_ورن_بريفيكس_يحتوي_ديليميتير": "gcache.exceptions.UrnPrefixContainsDelimiter",
    "جكاتش_يكسيبتيونس_وس_كاس_اسم_هل_ريسيرفيد": "gcache.exceptions.UseCaseNameIsReserved",
    "جكاتش_يكسيبتيونس_وس_كاس_هل_الريدي_ريجيستيريد": "gcache.exceptions.UseCaseIsAlreadyRegistered",
    "جكاتش_يكسيبتيونس_ونسيرياليزابل_قيمة": "gcache.exceptions.UnserializableValue",
    "جكاتش_يكسيبتيونس_ونهاشابل_مفتاح_كومبونينت": "gcache.exceptions.UnhashableKeyComponent",
    "جكاتش_يكسيبتيونس_يمبتي_ورن_بريفيكس_نوت_سوبورتيد": "gcache.exceptions.EmptyUrnPrefixNotSupported",
    "جكاتش_يكسيبتيونس_ينفيلوب_ريكويريس_سيرياليزير": "gcache.exceptions.EnvelopeRequiresSerializer",
    "جكاتش_يكسيبتيونس_ينفيلوب_ميسماتش_ويث_ريجيستيريد_وس_كاس": "gcache.exceptions.EnvelopeMismatchWithRegisteredUseCase",
}

GCACHE_CONSTS = {
    "جكاتش_إعداد_ينفيلوب_JSON": "gcache.config.Envelope.JSON",
    "جكاتش_إعداد_ينفيلوب_PROTO": "gcache.config.Envelope.PROTO",
    "جكاتش_إعداد_ينفيلوب_بيكل": "gcache.config.Envelope.PICKLE",
    "جكاتش_بروتو_سيرياليزير_TYPE_تشيكينج": "gcache.proto_serializer.TYPE_CHECKING",
    "جكاتش_كونفورمانك_فيكتورس_فيلينام": "gcache.conformance.VECTORS_FILENAME",
}

IMPORT_MODULES = ['gcache', 'gcache.config', 'gcache.conformance', 'gcache.exceptions', 'gcache.gcache', 'gcache.proto_serializer']
IMPORT_CHECK = r"(?<![\w.])(?:gcache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GCACHE_HELP = [
    "# gcache - مكتبة gcache للغة APL",
]

_GCACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gcache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GCACHE_CONSTS:
        return GCACHE_CONSTS[word]
    if word in GCACHE_FUNCS:
        return GCACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GCACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GCACHE_TOKEN.sub(_gcache_replace, text)
