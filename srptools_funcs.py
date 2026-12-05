"""مولّد تلقائياً — مكتبة srptools لـ APL.

مكتبة srptools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية srptools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SRPTOOLS_FUNCS = {
    "سربتولس_سيرفير_SRP_سيرفير_سيسيون": "srptools.server.SRPServerSession",
    "سربتولس_سيرفير_SRP_سيرفير_سيسيون_فيريفي_بروف": "srptools.server.SRPServerSession.verify_proof",
    "سربتولس_سيرفير_SRP_سيرفير_سيسيون_ينيت_سيسيون_مفتاح": "srptools.server.SRPServerSession.init_session_key",
    "سربتولس_كلي_أضف_بريسيت_خيار": "srptools.cli.add_preset_option",
    "سربتولس_كلي_اقرأ_سيكريت": "srptools.cli.read_secret",
    "سربتولس_كلي_كومون_خيارات": "srptools.cli.common_options",
    "سربتولس_كلي_مين": "srptools.cli.main",
    "سربتولس_كلينت_SRP_كلينت_سيسيون": "srptools.client.SRPClientSession",
    "سربتولس_كلينت_SRP_كلينت_سيسيون_فيريفي_بروف": "srptools.client.SRPClientSession.verify_proof",
    "سربتولس_كلينت_SRP_كلينت_سيسيون_ينيت_أساس": "srptools.client.SRPClientSession.init_base",
    "سربتولس_كلينت_SRP_كلينت_سيسيون_ينيت_سيسيون_مفتاح": "srptools.client.SRPClientSession.init_session_key",
    "سربتولس_كومون_SRP_سيسيون_أساس": "srptools.common.SRPSessionBase",
    "سربتولس_كومون_SRP_سيسيون_أساس_بروسيس": "srptools.common.SRPSessionBase.process",
    "سربتولس_كومون_SRP_سيسيون_أساس_فيريفي_بروف": "srptools.common.SRPSessionBase.verify_proof",
    "سربتولس_كومون_SRP_سيسيون_أساس_ينيت_أساس": "srptools.common.SRPSessionBase.init_base",
    "سربتولس_كومون_SRP_سيسيون_أساس_ينيت_سيسيون_مفتاح": "srptools.common.SRPSessionBase.init_session_key",
    "سربتولس_كومون_SRP_سيسيون_أساس_ينيت_سيسيون_مفتاح_بروف": "srptools.common.SRPSessionBase.init_session_key_proof",
    "سربتولس_كومون_SRP_سيسيون_أساس_ينيت_كومون_سيكريت": "srptools.common.SRPSessionBase.init_common_secret",
    "سربتولس_كونتيكست_SRP_كونتيكست": "srptools.context.SRPContext",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_سيرفير_بريماستير_سيكريت": "srptools.context.SRPContext.get_server_premaster_secret",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_سيرفير_بوبليك": "srptools.context.SRPContext.get_server_public",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كلينت_بريماستير_سيكريت": "srptools.context.SRPContext.get_client_premaster_secret",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كلينت_بوبليك": "srptools.context.SRPContext.get_client_public",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_باسورد_فيريفير": "srptools.context.SRPContext.get_common_password_verifier",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_باسورد_هاش": "srptools.context.SRPContext.get_common_password_hash",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيسيون_مفتاح": "srptools.context.SRPContext.get_common_session_key",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيسيون_مفتاح_بروف": "srptools.context.SRPContext.get_common_session_key_proof",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيسيون_مفتاح_بروف_هاش": "srptools.context.SRPContext.get_common_session_key_proof_hash",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_كومون_سيكريت": "srptools.context.SRPContext.get_common_secret",
    "سربتولس_كونتيكست_SRP_كونتيكست_جلب_وسير_بيانات_تريبليت": "srptools.context.SRPContext.get_user_data_triplet",
    "سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_سالت": "srptools.context.SRPContext.generate_salt",
    "سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_سيرفير_بريفات": "srptools.context.SRPContext.generate_server_private",
    "سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_عشوائي": "srptools.context.SRPContext.generate_random",
    "سربتولس_كونتيكست_SRP_كونتيكست_جينيرات_كلينت_بريفات": "srptools.context.SRPContext.generate_client_private",
    "سربتولس_كونتيكست_SRP_كونتيكست_حشو": "srptools.context.SRPContext.pad",
    "سربتولس_كونتيكست_SRP_كونتيكست_هاش": "srptools.context.SRPContext.hash",
    "سربتولس_وتيلس_ب_64_فروم": "srptools.utils.b64_from",
    "سربتولس_وتيلس_صحيح_إلى_بايتات": "srptools.utils.int_to_bytes",
    "سربتولس_وتيلس_صحيح_فروم_بايتات": "srptools.utils.int_from_bytes",
    "سربتولس_وتيلس_صحيح_فروم_هيكس": "srptools.utils.int_from_hex",
    "سربتولس_وتيلس_قيمة_ينكود": "srptools.utils.value_encode",
    "سربتولس_وتيلس_هيكس_فروم": "srptools.utils.hex_from",
    "سربتولس_وتيلس_هيكس_فروم_ب_64": "srptools.utils.hex_from_b64",
    "سربتولس_يكسيبتيونس_SRP_استثناء": "srptools.exceptions.SRPException",
}

SRPTOOLS_CONSTS = {
    "سربتولس_سيرفير_TYPE_تشيكينج": "srptools.server.TYPE_CHECKING",
    "سربتولس_فيرسيون": "srptools.VERSION",
    "سربتولس_كلي_PRIME_1024": "srptools.cli.PRIME_1024",
    "سربتولس_كلي_PRIME_1024_GEN": "srptools.cli.PRIME_1024_GEN",
    "سربتولس_كلي_PRIME_1536": "srptools.cli.PRIME_1536",
    "سربتولس_كلي_PRIME_1536_GEN": "srptools.cli.PRIME_1536_GEN",
    "سربتولس_كلي_PRIME_2048": "srptools.cli.PRIME_2048",
    "سربتولس_كلي_PRIME_2048_GEN": "srptools.cli.PRIME_2048_GEN",
    "سربتولس_كلي_PRIME_3072": "srptools.cli.PRIME_3072",
    "سربتولس_كلي_PRIME_3072_GEN": "srptools.cli.PRIME_3072_GEN",
    "سربتولس_كلي_PRIME_4096": "srptools.cli.PRIME_4096",
    "سربتولس_كلي_PRIME_4096_GEN": "srptools.cli.PRIME_4096_GEN",
    "سربتولس_كلي_PRIME_6144": "srptools.cli.PRIME_6144",
    "سربتولس_كلي_PRIME_6144_GEN": "srptools.cli.PRIME_6144_GEN",
    "سربتولس_كلي_فيرسيون": "srptools.cli.VERSION",
    "سربتولس_كلينت_TYPE_تشيكينج": "srptools.client.TYPE_CHECKING",
    "سربتولس_كومون_TYPE_تشيكينج": "srptools.common.TYPE_CHECKING",
    "سربتولس_كونتيكست_PRIME_1024": "srptools.context.PRIME_1024",
    "سربتولس_كونتيكست_PRIME_1024_GEN": "srptools.context.PRIME_1024_GEN",
    "سربتولس_كونستانتس_PRIME_1024": "srptools.constants.PRIME_1024",
    "سربتولس_كونستانتس_PRIME_1024_GEN": "srptools.constants.PRIME_1024_GEN",
    "سربتولس_كونستانتس_PRIME_1536": "srptools.constants.PRIME_1536",
    "سربتولس_كونستانتس_PRIME_1536_GEN": "srptools.constants.PRIME_1536_GEN",
    "سربتولس_كونستانتس_PRIME_2048": "srptools.constants.PRIME_2048",
    "سربتولس_كونستانتس_PRIME_2048_GEN": "srptools.constants.PRIME_2048_GEN",
    "سربتولس_كونستانتس_PRIME_3072": "srptools.constants.PRIME_3072",
    "سربتولس_كونستانتس_PRIME_3072_GEN": "srptools.constants.PRIME_3072_GEN",
    "سربتولس_كونستانتس_PRIME_4096": "srptools.constants.PRIME_4096",
    "سربتولس_كونستانتس_PRIME_4096_GEN": "srptools.constants.PRIME_4096_GEN",
    "سربتولس_كونستانتس_PRIME_6144": "srptools.constants.PRIME_6144",
    "سربتولس_كونستانتس_PRIME_6144_GEN": "srptools.constants.PRIME_6144_GEN",
}

IMPORT_MODULES = ['srptools', 'srptools.cli', 'srptools.client', 'srptools.common', 'srptools.constants', 'srptools.context', 'srptools.exceptions', 'srptools.server', 'srptools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:srptools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SRPTOOLS_HELP = [
    "# srptools - مكتبة srptools للغة APL",
]

_SRPTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _srptools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SRPTOOLS_CONSTS:
        return SRPTOOLS_CONSTS[word]
    if word in SRPTOOLS_FUNCS:
        return SRPTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SRPTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SRPTOOLS_TOKEN.sub(_srptools_replace, text)
