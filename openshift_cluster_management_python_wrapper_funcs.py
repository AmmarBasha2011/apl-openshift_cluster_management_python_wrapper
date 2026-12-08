"""مولّد تلقائياً — مكتبة openshift_cluster_management_python_wrapper لـ APL.

مكتبة ocm_python_wrapper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ocm_python_wrapper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_FUNCS = {
    "وكم_بيثون_غلاف_فيرسيونس_فيرسيونس": "ocm_python_wrapper.versions.Versions",
    "وكم_بيثون_غلاف_فيرسيونس_فيرسيونس_جلب": "ocm_python_wrapper.versions.Versions.get",
    "وكم_بيثون_غلاف_كلوستير_كلوستير": "ocm_python_wrapper.cluster.Cluster",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند": "ocm_python_wrapper.cluster.ClusterAddOn",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_إنشاء_رهودس_بريو_إعداد": "ocm_python_wrapper.cluster.ClusterAddOn.create_rhods_brew_config",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ادون_معلومات": "ocm_python_wrapper.cluster.ClusterAddOn.addon_info",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ادون_ينستالاتيون_ينستانك": "ocm_python_wrapper.cluster.ClusterAddOn.addon_installation_instance",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ادون_ينستالاتيون_ينستانك_سامبلير": "ocm_python_wrapper.cluster.ClusterAddOn.addon_installation_instance_sampler",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_انتظار_فور_ينستال_حالة": "ocm_python_wrapper.cluster.ClusterAddOn.wait_for_install_state",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_تشيك_بارام_كونديتيونس": "ocm_python_wrapper.cluster.ClusterAddOn.check_param_conditions",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_جلب_ادون_باراميتيرس_قاموس": "ocm_python_wrapper.cluster.ClusterAddOn.get_addon_parameters_dict",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_حدّث_بارام_قيمة_نوع": "ocm_python_wrapper.cluster.ClusterAddOn.update_param_value_type",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_حدّث_رهوم_كلوستير_ستوراج_إعداد": "ocm_python_wrapper.cluster.ClusterAddOn.update_rhoam_cluster_storage_config",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_حدّث_ميسينج_بارامس_فروم_ديفاولتس": "ocm_python_wrapper.cluster.ClusterAddOn.update_missing_params_from_defaults",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_فاليدات_اند_حدّث_ادون_باراميتيرس": "ocm_python_wrapper.cluster.ClusterAddOn.validate_and_update_addon_parameters",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ونينستال_ادون": "ocm_python_wrapper.cluster.ClusterAddOn.uninstall_addon",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ينستال_ادون": "ocm_python_wrapper.cluster.ClusterAddOn.install_addon",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_احذف": "ocm_python_wrapper.cluster.Cluster.delete",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_احذف_وبجراد_بوليسي": "ocm_python_wrapper.cluster.Cluster.delete_upgrade_policy",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_كلوستير_ديليتيون": "ocm_python_wrapper.cluster.Cluster.wait_for_cluster_deletion",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_كلوستير_ريدي": "ocm_python_wrapper.cluster.Cluster.wait_for_cluster_ready",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_وبداتيد_وبجراد_بوليسي": "ocm_python_wrapper.cluster.Cluster.wait_for_updated_upgrade_policy",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_وسد_كلوستير_ريدي_جوب": "ocm_python_wrapper.cluster.Cluster.wait_for_osd_cluster_ready_job",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_وكم_كلوستير_فيرسيون": "ocm_python_wrapper.cluster.Cluster.wait_for_ocm_cluster_version",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_يكسيستس": "ocm_python_wrapper.cluster.Cluster.wait_exists",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_بروفيسيون_وسد": "ocm_python_wrapper.cluster.Cluster.provision_osd",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_جلب_وبجراد_بوليسي_يد": "ocm_python_wrapper.cluster.Cluster.get_upgrade_policy_id",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_حدّث_وبجراد_بوليسيس": "ocm_python_wrapper.cluster.Cluster.update_upgrade_policies",
    "وكم_بيثون_غلاف_كلوستير_كلوستير_وسد_قاموس": "ocm_python_wrapper.cluster.Cluster.osd_dict",
    "وكم_بيثون_غلاف_كلوستير_كلوستيرس": "ocm_python_wrapper.cluster.Clusters",
    "وكم_بيثون_غلاف_كلوستير_كلوستيرس_جلب": "ocm_python_wrapper.cluster.Clusters.get",
    "وكم_بيثون_غلاف_وكم_كلينت_OCM_بيثون_كلينت": "ocm_python_wrapper.ocm_client.OCMPythonClient",
    "وكم_بيثون_غلاف_وكم_كلينت_OCM_بيثون_كلينت_استدعاء_ابي": "ocm_python_wrapper.ocm_client.OCMPythonClient.call_api",
    "وكم_بيثون_غلاف_وكم_كلينت_OCM_بيثون_كلينت_جلب_أساس_ابي_وري": "ocm_python_wrapper.ocm_client.OCMPythonClient.get_base_api_uri",
    "وكم_بيثون_غلاف_يكسيبتيونس_اوثينتيكاتيون_خطأ": "ocm_python_wrapper.exceptions.AuthenticationError",
    "وكم_بيثون_غلاف_يكسيبتيونس_كلوستير_ينستال_خطأ": "ocm_python_wrapper.exceptions.ClusterInstallError",
    "وكم_بيثون_غلاف_يكسيبتيونس_ميسينج_ريساورك_خطأ": "ocm_python_wrapper.exceptions.MissingResourceError",
    "وكم_بيثون_غلاف_يكسيبتيونس_يندبوينت_اكسيس_خطأ": "ocm_python_wrapper.exceptions.EndpointAccessError",
}

OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_CONSTS = {
    "وكم_بيثون_غلاف_كلوستير_AWS_OSD_STR": "ocm_python_wrapper.cluster.AWS_OSD_STR",
    "وكم_بيثون_غلاف_كلوستير_GCP_OSD_STR": "ocm_python_wrapper.cluster.GCP_OSD_STR",
    "وكم_بيثون_غلاف_كلوستير_SLEEP_1SEC": "ocm_python_wrapper.cluster.SLEEP_1SEC",
    "وكم_بيثون_غلاف_كلوستير_مهلة_10MIN": "ocm_python_wrapper.cluster.TIMEOUT_10MIN",
    "وكم_بيثون_غلاف_كلوستير_مهلة_30MIN": "ocm_python_wrapper.cluster.TIMEOUT_30MIN",
    "وكم_بيثون_غلاف_كلوستير_مهلة_45MIN": "ocm_python_wrapper.cluster.TIMEOUT_45MIN",
    "وكم_بيثون_غلاف_كلوستير_مهلة_5MIN": "ocm_python_wrapper.cluster.TIMEOUT_5MIN",
    "وكم_بيثون_غلاف_كلوستير_مهلة_60MIN": "ocm_python_wrapper.cluster.TIMEOUT_60MIN",
}

IMPORT_MODULES = ['ocm_python_wrapper', 'ocm_python_wrapper.cluster', 'ocm_python_wrapper.exceptions', 'ocm_python_wrapper.ocm_client', 'ocm_python_wrapper.versions']
IMPORT_CHECK = r"(?<![\w.])(?:ocm_python_wrapper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_HELP = [
    "# openshift_cluster_management_python_wrapper - مكتبة ocm_python_wrapper للغة APL",
]

_OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openshift_cluster_management_python_wrapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_CONSTS:
        return OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_CONSTS[word]
    if word in OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_FUNCS:
        return OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSHIFT_CLUSTER_MANAGEMENT_PYTHON_WRAPPER_TOKEN.sub(_openshift_cluster_management_python_wrapper_replace, text)
