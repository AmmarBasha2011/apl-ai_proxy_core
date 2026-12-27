"""مولّد تلقائياً — مكتبة ai_proxy_core لـ APL.

مكتبة ai_proxy_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_proxy_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AI_PROXY_CORE_FUNCS = {
    "مكتبة_بروفيديرس_أساس_أساس_كومبليتيونس": "ai_proxy_core.providers.base.BaseCompletions",
    "مكتبة_بروفيديرس_أساس_أساس_كومبليتيونس_إنشاء_كومبليتيون": "ai_proxy_core.providers.base.BaseCompletions.create_completion",
    "مكتبة_بروفيديرس_أساس_أساس_كومبليتيونس_قائمة_موديلس": "ai_proxy_core.providers.base.BaseCompletions.list_models",
    "مكتبة_بروفيديرس_جوجل_جوجل_كومبليتيونس": "ai_proxy_core.providers.google.GoogleCompletions",
    "مكتبة_بروفيديرس_جوجل_جوجل_كومبليتيونس_إنشاء_كومبليتيون": "ai_proxy_core.providers.google.GoogleCompletions.create_completion",
    "مكتبة_بروفيديرس_جوجل_جوجل_كومبليتيونس_قائمة_موديلس": "ai_proxy_core.providers.google.GoogleCompletions.list_models",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_افتح_AI_موديل_بروفيدير": "ai_proxy_core.providers.model_providers.OpenAIModelProvider",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_افتح_AI_موديل_بروفيدير_جلب_موديل_معلومات": "ai_proxy_core.providers.model_providers.OpenAIModelProvider.get_model_info",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_افتح_AI_موديل_بروفيدير_قائمة_موديلس": "ai_proxy_core.providers.model_providers.OpenAIModelProvider.list_models",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_افتح_AI_موديل_بروفيدير_ينسور_موديل_افيلابل": "ai_proxy_core.providers.model_providers.OpenAIModelProvider.ensure_model_available",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_جيميني_موديل_بروفيدير": "ai_proxy_core.providers.model_providers.GeminiModelProvider",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_جيميني_موديل_بروفيدير_جلب_موديل_معلومات": "ai_proxy_core.providers.model_providers.GeminiModelProvider.get_model_info",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_جيميني_موديل_بروفيدير_قائمة_موديلس": "ai_proxy_core.providers.model_providers.GeminiModelProvider.list_models",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_جيميني_موديل_بروفيدير_ينسور_موديل_افيلابل": "ai_proxy_core.providers.model_providers.GeminiModelProvider.ensure_model_available",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_ولاما_موديل_بروفيدير": "ai_proxy_core.providers.model_providers.OllamaModelProvider",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_ولاما_موديل_بروفيدير_جلب_موديل_معلومات": "ai_proxy_core.providers.model_providers.OllamaModelProvider.get_model_info",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_ولاما_موديل_بروفيدير_قائمة_موديلس": "ai_proxy_core.providers.model_providers.OllamaModelProvider.list_models",
    "مكتبة_بروفيديرس_موديل_بروفيديرس_ولاما_موديل_بروفيدير_ينسور_موديل_افيلابل": "ai_proxy_core.providers.model_providers.OllamaModelProvider.ensure_model_available",
    "مكتبة_بروفيديرس_وبيني_افتح_AI_كومبليتيونس": "ai_proxy_core.providers.openai.OpenAICompletions",
    "مكتبة_بروفيديرس_وبيني_افتح_AI_كومبليتيونس_إنشاء_كومبليتيون": "ai_proxy_core.providers.openai.OpenAICompletions.create_completion",
    "مكتبة_بروفيديرس_وبيني_افتح_AI_كومبليتيونس_قائمة_موديلس": "ai_proxy_core.providers.openai.OpenAICompletions.list_models",
    "مكتبة_بروفيديرس_وبيني_يماج_افتح_AI_يماج_بروفيدير": "ai_proxy_core.providers.openai_image.OpenAIImageProvider",
    "مكتبة_بروفيديرس_وبيني_يماج_افتح_AI_يماج_بروفيدير_إنشاء_كومبليتيون": "ai_proxy_core.providers.openai_image.OpenAIImageProvider.create_completion",
    "مكتبة_بروفيديرس_وبيني_يماج_افتح_AI_يماج_بروفيدير_جينيرات": "ai_proxy_core.providers.openai_image.OpenAIImageProvider.generate",
    "مكتبة_بروفيديرس_وبيني_يماج_افتح_AI_يماج_بروفيدير_قائمة_موديلس": "ai_proxy_core.providers.openai_image.OpenAIImageProvider.list_models",
    "مكتبة_بروفيديرس_وبيني_يماج_افتح_AI_يماج_بروفيدير_يديت": "ai_proxy_core.providers.openai_image.OpenAIImageProvider.edit",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم": "ai_proxy_core.providers.openai_image.ImageSize",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_ستيل": "ai_proxy_core.providers.openai_image.ImageStyle",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_كواليتي": "ai_proxy_core.providers.openai_image.ImageQuality",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_موديل": "ai_proxy_core.providers.openai_image.ImageModel",
    "مكتبة_بروفيديرس_ولاما_ولاما_كومبليتيونس": "ai_proxy_core.providers.ollama.OllamaCompletions",
    "مكتبة_بروفيديرس_ولاما_ولاما_كومبليتيونس_إنشاء_كومبليتيون": "ai_proxy_core.providers.ollama.OllamaCompletions.create_completion",
    "مكتبة_بروفيديرس_ولاما_ولاما_كومبليتيونس_قائمة_موديلس": "ai_proxy_core.providers.ollama.OllamaCompletions.list_models",
    "مكتبة_بروفيديرس_ولاما_ولاما_كومبليتيونس_قائمة_موديلس_اسينك": "ai_proxy_core.providers.ollama.OllamaCompletions.list_models_async",
    "مكتبة_تيليميتري_تيليميتري_ماناجير": "ai_proxy_core.telemetry.TelemetryManager",
    "مكتبة_تيليميتري_تيليميتري_ماناجير_إنشاء_كاونتير": "ai_proxy_core.telemetry.TelemetryManager.create_counter",
    "مكتبة_تيليميتري_تيليميتري_ماناجير_تراك_دوراتيون": "ai_proxy_core.telemetry.TelemetryManager.track_duration",
    "مكتبة_تيليميتري_تيليميتري_ماناجير_ريكورد_دوراتيون": "ai_proxy_core.telemetry.TelemetryManager.record_duration",
    "مكتبة_تيليميتري_جلب_تيليميتري": "ai_proxy_core.telemetry.get_telemetry",
    "مكتبة_تيليميتري_نو_وب_تيليميتري": "ai_proxy_core.telemetry.NoOpTelemetry",
    "مكتبة_تيليميتري_نو_وب_تيليميتري_أضف": "ai_proxy_core.telemetry.NoOpTelemetry.add",
    "مكتبة_تيليميتري_نو_وب_تيليميتري_إنشاء_كاونتير": "ai_proxy_core.telemetry.NoOpTelemetry.create_counter",
    "مكتبة_تيليميتري_نو_وب_تيليميتري_تراك_دوراتيون": "ai_proxy_core.telemetry.NoOpTelemetry.track_duration",
    "مكتبة_تيليميتري_نو_وب_تيليميتري_ريكورد": "ai_proxy_core.telemetry.NoOpTelemetry.record",
    "مكتبة_تيليميتري_نو_وب_تيليميتري_ريكورد_دوراتيون": "ai_proxy_core.telemetry.NoOpTelemetry.record_duration",
    "مكتبة_تيليميتري_نو_وب_كاونتير": "ai_proxy_core.telemetry.NoOpCounter",
    "مكتبة_تيليميتري_نو_وب_كاونتير_أضف": "ai_proxy_core.telemetry.NoOpCounter.add",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون": "ai_proxy_core.gemini_live.GeminiLiveSession",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_إيقاف": "ai_proxy_core.gemini_live.GeminiLiveSession.stop",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_بدء": "ai_proxy_core.gemini_live.GeminiLiveSession.start",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_جلب_كلينت": "ai_proxy_core.gemini_live.GeminiLiveSession.get_client",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_ريسيف_فروم_جيميني": "ai_proxy_core.gemini_live.GeminiLiveSession.receive_from_gemini",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_سيند_إلى_جيميني": "ai_proxy_core.gemini_live.GeminiLiveSession.send_to_gemini",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_سيند_اوديو": "ai_proxy_core.gemini_live.GeminiLiveSession.send_audio",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_سيند_فونكتيون_نتيجة": "ai_proxy_core.gemini_live.GeminiLiveSession.send_function_result",
    "مكتبة_جيميني_ليف_جيميني_ليف_سيسيون_سيند_نص": "ai_proxy_core.gemini_live.GeminiLiveSession.send_text",
    "مكتبة_كومبليتيون_كلينت_كومبليتيون_كلينت": "ai_proxy_core.completion_client.CompletionClient",
    "مكتبة_كومبليتيون_كلينت_كومبليتيون_كلينت_إنشاء_كومبليتيون": "ai_proxy_core.completion_client.CompletionClient.create_completion",
    "مكتبة_كومبليتيون_كلينت_كومبليتيون_كلينت_جد_بيست_موديل": "ai_proxy_core.completion_client.CompletionClient.find_best_model",
    "مكتبة_كومبليتيون_كلينت_كومبليتيون_كلينت_جلب_افيلابل_بروفيديرس": "ai_proxy_core.completion_client.CompletionClient.get_available_providers",
    "مكتبة_كومبليتيون_كلينت_كومبليتيون_كلينت_قائمة_موديلس": "ai_proxy_core.completion_client.CompletionClient.list_models",
    "مكتبة_موديلس_موديل_بروفيدير": "ai_proxy_core.models.ModelProvider",
    "مكتبة_موديلس_موديل_بروفيدير_جلب_موديل_معلومات": "ai_proxy_core.models.ModelProvider.get_model_info",
    "مكتبة_موديلس_موديل_بروفيدير_قائمة_موديلس": "ai_proxy_core.models.ModelProvider.list_models",
    "مكتبة_موديلس_موديل_بروفيدير_ينسور_موديل_افيلابل": "ai_proxy_core.models.ModelProvider.ensure_model_available",
    "مكتبة_موديلس_موديل_ماناجير": "ai_proxy_core.models.ModelManager",
    "مكتبة_موديلس_موديل_ماناجير_جد_بيست_موديل": "ai_proxy_core.models.ModelManager.find_best_model",
    "مكتبة_موديلس_موديل_ماناجير_جلب_بروفيديرس": "ai_proxy_core.models.ModelManager.get_providers",
    "مكتبة_موديلس_موديل_ماناجير_جلب_موديل_معلومات": "ai_proxy_core.models.ModelManager.get_model_info",
    "مكتبة_موديلس_موديل_ماناجير_ريجيستير_بروفيدير": "ai_proxy_core.models.ModelManager.register_provider",
    "مكتبة_موديلس_موديل_ماناجير_قائمة_كل_موديلس": "ai_proxy_core.models.ModelManager.list_all_models",
    "مكتبة_موديلس_موديل_ماناجير_ينسور_موديل_ريدي": "ai_proxy_core.models.ModelManager.ensure_model_ready",
    "مكتبة_موديلس_موديل_معلومات": "ai_proxy_core.models.ModelInfo",
}

AI_PROXY_CORE_CONSTS = {
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_GPT_HIGH_RES": "ai_proxy_core.providers.openai_image.ImageSize.GPT_HIGH_RES",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_GPT_بورتريت": "ai_proxy_core.providers.openai_image.ImageSize.GPT_PORTRAIT",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_GPT_سكوار": "ai_proxy_core.providers.openai_image.ImageSize.GPT_SQUARE",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_GPT_لاندسكاب": "ai_proxy_core.providers.openai_image.ImageSize.GPT_LANDSCAPE",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_LARGE": "ai_proxy_core.providers.openai_image.ImageSize.LARGE",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_SMALL": "ai_proxy_core.providers.openai_image.ImageSize.SMALL",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_بورتريت": "ai_proxy_core.providers.openai_image.ImageSize.PORTRAIT",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_سكوار": "ai_proxy_core.providers.openai_image.ImageSize.SQUARE",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_لاندسكاب": "ai_proxy_core.providers.openai_image.ImageSize.LANDSCAPE",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_حجم_ميديوم": "ai_proxy_core.providers.openai_image.ImageSize.MEDIUM",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_ستيل_VIVID": "ai_proxy_core.providers.openai_image.ImageStyle.VIVID",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_ستيل_طبيعي": "ai_proxy_core.providers.openai_image.ImageStyle.NATURAL",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_كواليتي_AUTO": "ai_proxy_core.providers.openai_image.ImageQuality.AUTO",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_كواليتي_HD": "ai_proxy_core.providers.openai_image.ImageQuality.HD",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_كواليتي_HIGH": "ai_proxy_core.providers.openai_image.ImageQuality.HIGH",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_كواليتي_LOW": "ai_proxy_core.providers.openai_image.ImageQuality.LOW",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_كواليتي_ستاندارد": "ai_proxy_core.providers.openai_image.ImageQuality.STANDARD",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_كواليتي_ميديوم": "ai_proxy_core.providers.openai_image.ImageQuality.MEDIUM",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_موديل_DALLE_2": "ai_proxy_core.providers.openai_image.ImageModel.DALLE_2",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_موديل_DALLE_3": "ai_proxy_core.providers.openai_image.ImageModel.DALLE_3",
    "مكتبة_بروفيديرس_وبيني_يماج_يماج_موديل_GPT_IMAGE_1": "ai_proxy_core.providers.openai_image.ImageModel.GPT_IMAGE_1",
    "مكتبة_تيليميتري_OTEL_افيلابل": "ai_proxy_core.telemetry.OTEL_AVAILABLE",
}

IMPORT_MODULES = ['ai_proxy_core', 'ai_proxy_core.completion_client', 'ai_proxy_core.gemini_live', 'ai_proxy_core.models', 'ai_proxy_core.providers.base', 'ai_proxy_core.providers.google', 'ai_proxy_core.providers.model_providers', 'ai_proxy_core.providers.ollama', 'ai_proxy_core.providers.openai', 'ai_proxy_core.providers.openai_image', 'ai_proxy_core.telemetry']
IMPORT_CHECK = r"(?<![\w.])(?:ai_proxy_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AI_PROXY_CORE_HELP = [
    "# ai_proxy_core - مكتبة ai_proxy_core للغة APL",
]

_AI_PROXY_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ai_proxy_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AI_PROXY_CORE_CONSTS:
        return AI_PROXY_CORE_CONSTS[word]
    if word in AI_PROXY_CORE_FUNCS:
        return AI_PROXY_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AI_PROXY_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AI_PROXY_CORE_TOKEN.sub(_ai_proxy_core_replace, text)
