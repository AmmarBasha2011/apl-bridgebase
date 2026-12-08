"""مولّد تلقائياً — مكتبة bridgebase لـ APL.

مكتبة bridgebase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bridgebase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BRIDGEBASE_FUNCS = {
    "بريدجيباس_تيجيربيتل_سيسيون_تيجير_بيتل_سيسيون": "bridgebase.tigerbeetle.session.TigerBeetleSession",
    "بريدجيباس_ريديس_ريديس": "bridgebase.redis.redis",
    "بريدجيباس_ريديس_سيسيون_ريديس_سيسيون": "bridgebase.redis.session.RedisSession",
    "بريدجيباس_كور_أساس_أساس_سيسيون": "bridgebase.core.base.BaseSession",
    "بريدجيباس_كور_أساس_أساس_سيسيون_أغلق": "bridgebase.core.base.BaseSession.close",
    "بريدجيباس_كور_أساس_أساس_سيسيون_كونيكت": "bridgebase.core.base.BaseSession.connect",
    "بريدجيباس_كور_بروكسي_بروكسي_ماناجير": "bridgebase.core.proxy.ProxyManager",
    "بريدجيباس_كور_بروكسي_بروكسي_ماناجير_إيقاف": "bridgebase.core.proxy.ProxyManager.stop",
    "بريدجيباس_كور_بروكسي_بروكسي_ماناجير_بدء": "bridgebase.core.proxy.ProxyManager.start",
    "بريدجيباس_كور_جاتيوي_جاتيوي_ريسولفير": "bridgebase.core.gateway.GatewayResolver",
    "بريدجيباس_كور_جاتيوي_جاتيوي_ريسولفير_ريسولف": "bridgebase.core.gateway.GatewayResolver.resolve",
    "بريدجيباس_كور_جاتيوي_جاتيوي_ريسولفير_ينفاليدات": "bridgebase.core.gateway.GatewayResolver.invalidate",
    "بريدجيباس_كور_جاتيوي_جاتيوي_كونيكتيون": "bridgebase.core.gateway.GatewayConnection",
    "بريدجيباس_كور_جاتيوي_جاتيوي_كونيكتيون_أغلق": "bridgebase.core.gateway.GatewayConnection.close",
    "بريدجيباس_كور_جاتيوي_جاتيوي_كونيكتيون_كونيكت": "bridgebase.core.gateway.GatewayConnection.connect",
    "بريدجيباس_كور_جاتيوي_جاتيوي_يندبوينت": "bridgebase.core.gateway.GatewayEndpoint",
    "بريدجيباس_كور_كريدينتيالس_داتاباس_كريدينتيالس": "bridgebase.core.credentials.DatabaseCredentials",
    "بريدجيباس_كور_كريدينتيالس_كريدينتيال_كلينت": "bridgebase.core.credentials.CredentialClient",
    "بريدجيباس_كور_كريدينتيالس_كريدينتيال_كلينت_ريليس": "bridgebase.core.credentials.CredentialClient.release",
    "بريدجيباس_كور_كريدينتيالس_كريدينتيال_كلينت_فيتش": "bridgebase.core.credentials.CredentialClient.fetch",
    "بريدجيباس_كور_يكسيبتيونس_اوث_خطأ": "bridgebase.core.exceptions.AuthError",
    "بريدجيباس_كور_يكسيبتيونس_بروكسي_خطأ": "bridgebase.core.exceptions.ProxyError",
    "بريدجيباس_كور_يكسيبتيونس_بريدج_أساس_خطأ": "bridgebase.core.exceptions.BridgeBaseError",
    "بريدجيباس_كور_يكسيبتيونس_جاتيوي_خطأ": "bridgebase.core.exceptions.GatewayError",
    "بريدجيباس_كور_يكسيبتيونس_جاتيوي_ريسولوتيون_خطأ": "bridgebase.core.exceptions.GatewayResolutionError",
    "بريدجيباس_كور_يكسيبتيونس_كريدينتيال_خطأ": "bridgebase.core.exceptions.CredentialError",
    "بريدجيباس_كور_يكسيبتيونس_كونيكتيون_خطأ": "bridgebase.core.exceptions.ConnectionError",
}

BRIDGEBASE_CONSTS = {
}

IMPORT_MODULES = ['bridgebase', 'bridgebase.core.base', 'bridgebase.core.credentials', 'bridgebase.core.exceptions', 'bridgebase.core.gateway', 'bridgebase.core.proxy', 'bridgebase.redis', 'bridgebase.redis.session', 'bridgebase.tigerbeetle.session']
IMPORT_CHECK = r"(?<![\w.])(?:bridgebase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BRIDGEBASE_HELP = [
    "# bridgebase - مكتبة bridgebase للغة APL",
]

_BRIDGEBASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bridgebase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BRIDGEBASE_CONSTS:
        return BRIDGEBASE_CONSTS[word]
    if word in BRIDGEBASE_FUNCS:
        return BRIDGEBASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BRIDGEBASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BRIDGEBASE_TOKEN.sub(_bridgebase_replace, text)
