# مكتبة polygon_identity للغة APL

مكتبة polygon_identity للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `polygon_identity`.

## التثبيت

```
عمار مكتبة تحميل polygon_identity
```

أو من داخل مشروعك:

```apl
استورد polygon_identity
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `polygon_identity`، فلازم تكون متسطبة:

```
pip install polygon-identity
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوليجون_يدينتيتي_أنواع_ريكوفيري_إعداد` | `polygon_identity.types.RecoveryConfig` | دالة |
| `بوليجون_يدينتيتي_أنواع_يدينتيتي_إعداد` | `polygon_identity.types.IdentityConfig` | دالة |
| `بوليجون_يدينتيتي_أنواع_يدينتيتي_بيانات` | `polygon_identity.types.IdentityData` | دالة |
| `بوليجون_يدينتيتي_أنواع_يدينتيتي_مفاتيح` | `polygon_identity.types.IdentityKeys` | دالة |
| `بوليجون_يدينتيتي_زك_يدينتيتي_ZK_بروف` | `polygon_identity.zk_identity.ZKProof` | دالة |
| `بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي` | `polygon_identity.zk_identity.ZKIdentity` | دالة |
| `بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي_جينيرات_بروف` | `polygon_identity.zk_identity.ZKIdentity.generate_proof` | دالة |
| `بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي_جينيرات_كوميتمينت` | `polygon_identity.zk_identity.ZKIdentity.generate_commitment` | دالة |
| `بوليجون_يدينتيتي_زك_يدينتيتي_ZK_يدينتيتي_فيريفي_بروف` | `polygon_identity.zk_identity.ZKIdentity.verify_proof` | دالة |
| `بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري` | `polygon_identity.social_recovery.SocialRecovery` | دالة |
| `بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_ابروف_ريكوفيري` | `polygon_identity.social_recovery.SocialRecovery.approve_recovery` | دالة |
| `بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_جلب_ابروفال_عدد` | `polygon_identity.social_recovery.SocialRecovery.get_approval_count` | دالة |
| `بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_جلب_ريكوفيري_إعداد` | `polygon_identity.social_recovery.SocialRecovery.get_recovery_config` | دالة |
| `بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_ريكويست_ريكوفيري` | `polygon_identity.social_recovery.SocialRecovery.request_recovery` | دالة |
| `بوليجون_يدينتيتي_سوسيال_ريكوفيري_سوسيال_ريكوفيري_ضبط_ريكوفيري_إعداد` | `polygon_identity.social_recovery.SocialRecovery.set_recovery_config` | دالة |
| `بوليجون_يدينتيتي_وتيلس_تشيك_سوفيسينت_جاس` | `polygon_identity.utils.check_sufficient_gas` | دالة |
| `بوليجون_يدينتيتي_وتيلس_فاليدات_ادريس` | `polygon_identity.utils.validate_address` | دالة |
| `بوليجون_يدينتيتي_وتيلس_فاليدات_جوارديانس` | `polygon_identity.utils.validate_guardians` | دالة |
| `بوليجون_يدينتيتي_وتيلس_فورمات_يدينتيتي_بيانات` | `polygon_identity.utils.format_identity_data` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي` | `polygon_identity.identity.PolygonIdentity` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_إنشاء_يدينتيتي` | `polygon_identity.identity.PolygonIdentity.create_identity` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جلب_بروفيدير` | `polygon_identity.identity.PolygonIdentity.get_provider` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جلب_كونتراكت` | `polygon_identity.identity.PolygonIdentity.get_contract` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جلب_يدينتيتي` | `polygon_identity.identity.PolygonIdentity.get_identity` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_جينيرات_مفتاح_زوج` | `polygon_identity.identity.PolygonIdentity.generate_key_pair` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_حدّث_بوبليك_مفتاح` | `polygon_identity.identity.PolygonIdentity.update_public_key` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_ريكوفير_يدينتيتي` | `polygon_identity.identity.PolygonIdentity.recover_identity` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_عطّل_يدينتيتي` | `polygon_identity.identity.PolygonIdentity.deactivate_identity` | دالة |
| `بوليجون_يدينتيتي_يدينتيتي_بوليجون_يدينتيتي_فيريفي_يدينتيتي` | `polygon_identity.identity.PolygonIdentity.verify_identity` | دالة |
