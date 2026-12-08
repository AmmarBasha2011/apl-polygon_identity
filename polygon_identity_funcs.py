"""مولّد تلقائياً — مكتبة polygon_identity لـ APL.

مكتبة polygon_identity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية polygon_identity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POLYGON_IDENTITY_FUNCS = {
    "بوليجون_يدينتيتي_أنواع_ريكوفيري_إعداد": "polygon_identity.types.RecoveryConfig",
    "بوليجون_يدينتيتي_أنواع_يدينتيتي_إعداد": "polygon_identity.types.IdentityConfig",
    "بوليجون_يدينتيتي_أنواع_يدينتيتي_بيانات": "polygon_identity.types.IdentityData",
    "بوليجون_يدينتيتي_أنواع_يدينتيتي_مفاتيح": "polygon_identity.types.IdentityKeys",
    "بوليجون_يدينتيتي_زك_يدينتيتي_ZK_بروف": "polygon_identity.zk_identity.ZKProof",
    "بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي": "polygon_identity.zk_identity.ZKIdentity",
    "بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي_جينيرات_بروف": "polygon_identity.zk_identity.ZKIdentity.generate_proof",
    "بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي_جينيرات_كوميتمينت": "polygon_identity.zk_identity.ZKIdentity.generate_commitment",
    "بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي_فيريفي_بروف": "polygon_identity.zk_identity.ZKIdentity.verify_proof",
    "بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري": "polygon_identity.social_recovery.SocialRecovery",
    "بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_ابروف_ريكوفيري": "polygon_identity.social_recovery.SocialRecovery.approve_recovery",
    "بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_جلب_ابروفال_عدد": "polygon_identity.social_recovery.SocialRecovery.get_approval_count",
    "بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_جلب_ريكوفيري_إعداد": "polygon_identity.social_recovery.SocialRecovery.get_recovery_config",
    "بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_ريكويست_ريكوفيري": "polygon_identity.social_recovery.SocialRecovery.request_recovery",
    "بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_ضبط_ريكوفيري_إعداد": "polygon_identity.social_recovery.SocialRecovery.set_recovery_config",
    "بوليجون_يدينتيتي_وتيلس_تشيك_سوفيسينت_جاس": "polygon_identity.utils.check_sufficient_gas",
    "بوليجون_يدينتيتي_وتيلس_فاليدات_ادريس": "polygon_identity.utils.validate_address",
    "بوليجون_يدينتيتي_وتيلس_فاليدات_جوارديانس": "polygon_identity.utils.validate_guardians",
    "بوليجون_يدينتيتي_وتيلس_فورمات_يدينتيتي_بيانات": "polygon_identity.utils.format_identity_data",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي": "polygon_identity.identity.PolygonIdentity",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_إنشاء_يدينتيتي": "polygon_identity.identity.PolygonIdentity.create_identity",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جلب_بروفيدير": "polygon_identity.identity.PolygonIdentity.get_provider",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جلب_كونتراكت": "polygon_identity.identity.PolygonIdentity.get_contract",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جلب_يدينتيتي": "polygon_identity.identity.PolygonIdentity.get_identity",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جينيرات_مفتاح_زوج": "polygon_identity.identity.PolygonIdentity.generate_key_pair",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_حدّث_بوبليك_مفتاح": "polygon_identity.identity.PolygonIdentity.update_public_key",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_ريكوفير_يدينتيتي": "polygon_identity.identity.PolygonIdentity.recover_identity",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_عطّل_يدينتيتي": "polygon_identity.identity.PolygonIdentity.deactivate_identity",
    "بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_فيريفي_يدينتيتي": "polygon_identity.identity.PolygonIdentity.verify_identity",
}

POLYGON_IDENTITY_CONSTS = {
}

IMPORT_MODULES = ['polygon_identity', 'polygon_identity.identity', 'polygon_identity.social_recovery', 'polygon_identity.types', 'polygon_identity.utils', 'polygon_identity.zk_identity']
IMPORT_CHECK = r"(?<![\w.])(?:polygon_identity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POLYGON_IDENTITY_HELP = [
    "# polygon_identity - مكتبة polygon_identity للغة APL",
]

_POLYGON_IDENTITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _polygon_identity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POLYGON_IDENTITY_CONSTS:
        return POLYGON_IDENTITY_CONSTS[word]
    if word in POLYGON_IDENTITY_FUNCS:
        return POLYGON_IDENTITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POLYGON_IDENTITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POLYGON_IDENTITY_TOKEN.sub(_polygon_identity_replace, text)
