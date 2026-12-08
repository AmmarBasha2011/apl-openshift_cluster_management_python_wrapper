# مكتبة openshift_cluster_management_python_wrapper للغة APL

مكتبة ocm_python_wrapper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ocm_python_wrapper`.

## التثبيت

```
عمار مكتبة تحميل openshift_cluster_management_python_wrapper
```

أو من داخل مشروعك:

```apl
استورد ocm_python_wrapper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ocm_python_wrapper`، فلازم تكون متسطبة:

```
pip install openshift-cluster-management-python-wrapper
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 38، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وكم_بيثون_غلاف_فيرسيونس_فيرسيونس` | `ocm_python_wrapper.versions.Versions` | دالة |
| `وكم_بيثون_غلاف_فيرسيونس_فيرسيونس_جلب` | `ocm_python_wrapper.versions.Versions.get` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير` | `ocm_python_wrapper.cluster.Cluster` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند` | `ocm_python_wrapper.cluster.ClusterAddOn` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_إنشاء_رهودس_بريو_إعداد` | `ocm_python_wrapper.cluster.ClusterAddOn.create_rhods_brew_config` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ادون_معلومات` | `ocm_python_wrapper.cluster.ClusterAddOn.addon_info` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ادون_ينستالاتيون_ينستانك` | `ocm_python_wrapper.cluster.ClusterAddOn.addon_installation_instance` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ادون_ينستالاتيون_ينستانك_سامبلير` | `ocm_python_wrapper.cluster.ClusterAddOn.addon_installation_instance_sampler` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_انتظار_فور_ينستال_حالة` | `ocm_python_wrapper.cluster.ClusterAddOn.wait_for_install_state` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_تشيك_بارام_كونديتيونس` | `ocm_python_wrapper.cluster.ClusterAddOn.check_param_conditions` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_جلب_ادون_باراميتيرس_قاموس` | `ocm_python_wrapper.cluster.ClusterAddOn.get_addon_parameters_dict` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_حدّث_بارام_قيمة_نوع` | `ocm_python_wrapper.cluster.ClusterAddOn.update_param_value_type` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_حدّث_رهوم_كلوستير_ستوراج_إعداد` | `ocm_python_wrapper.cluster.ClusterAddOn.update_rhoam_cluster_storage_config` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_حدّث_ميسينج_بارامس_فروم_ديفاولتس` | `ocm_python_wrapper.cluster.ClusterAddOn.update_missing_params_from_defaults` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_فاليدات_اند_حدّث_ادون_باراميتيرس` | `ocm_python_wrapper.cluster.ClusterAddOn.validate_and_update_addon_parameters` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ونينستال_ادون` | `ocm_python_wrapper.cluster.ClusterAddOn.uninstall_addon` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_أضف_عند_ينستال_ادون` | `ocm_python_wrapper.cluster.ClusterAddOn.install_addon` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_احذف` | `ocm_python_wrapper.cluster.Cluster.delete` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_احذف_وبجراد_بوليسي` | `ocm_python_wrapper.cluster.Cluster.delete_upgrade_policy` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_كلوستير_ديليتيون` | `ocm_python_wrapper.cluster.Cluster.wait_for_cluster_deletion` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_كلوستير_ريدي` | `ocm_python_wrapper.cluster.Cluster.wait_for_cluster_ready` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_وبداتيد_وبجراد_بوليسي` | `ocm_python_wrapper.cluster.Cluster.wait_for_updated_upgrade_policy` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_وسد_كلوستير_ريدي_جوب` | `ocm_python_wrapper.cluster.Cluster.wait_for_osd_cluster_ready_job` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_فور_وكم_كلوستير_فيرسيون` | `ocm_python_wrapper.cluster.Cluster.wait_for_ocm_cluster_version` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_انتظار_يكسيستس` | `ocm_python_wrapper.cluster.Cluster.wait_exists` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_بروفيسيون_وسد` | `ocm_python_wrapper.cluster.Cluster.provision_osd` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_جلب_وبجراد_بوليسي_يد` | `ocm_python_wrapper.cluster.Cluster.get_upgrade_policy_id` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_حدّث_وبجراد_بوليسيس` | `ocm_python_wrapper.cluster.Cluster.update_upgrade_policies` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستير_وسد_قاموس` | `ocm_python_wrapper.cluster.Cluster.osd_dict` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستيرس` | `ocm_python_wrapper.cluster.Clusters` | دالة |
| `وكم_بيثون_غلاف_كلوستير_كلوستيرس_جلب` | `ocm_python_wrapper.cluster.Clusters.get` | دالة |
| `وكم_بيثون_غلاف_وكم_كلينت_OCM_بيثون_كلينت` | `ocm_python_wrapper.ocm_client.OCMPythonClient` | دالة |
| `وكم_بيثون_غلاف_وكم_كلينت_OCM_بيثون_كلينت_استدعاء_ابي` | `ocm_python_wrapper.ocm_client.OCMPythonClient.call_api` | دالة |
| `وكم_بيثون_غلاف_وكم_كلينت_OCM_بيثون_كلينت_جلب_أساس_ابي_وري` | `ocm_python_wrapper.ocm_client.OCMPythonClient.get_base_api_uri` | دالة |
| `وكم_بيثون_غلاف_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `ocm_python_wrapper.exceptions.AuthenticationError` | دالة |
| `وكم_بيثون_غلاف_يكسيبتيونس_كلوستير_ينستال_خطأ` | `ocm_python_wrapper.exceptions.ClusterInstallError` | دالة |
| `وكم_بيثون_غلاف_يكسيبتيونس_ميسينج_ريساورك_خطأ` | `ocm_python_wrapper.exceptions.MissingResourceError` | دالة |
| `وكم_بيثون_غلاف_يكسيبتيونس_يندبوينت_اكسيس_خطأ` | `ocm_python_wrapper.exceptions.EndpointAccessError` | دالة |
| `وكم_بيثون_غلاف_كلوستير_AWS_OSD_STR` | `ocm_python_wrapper.cluster.AWS_OSD_STR` | ثابت |
| `وكم_بيثون_غلاف_كلوستير_GCP_OSD_STR` | `ocm_python_wrapper.cluster.GCP_OSD_STR` | ثابت |
| `وكم_بيثون_غلاف_كلوستير_SLEEP_1SEC` | `ocm_python_wrapper.cluster.SLEEP_1SEC` | ثابت |
| `وكم_بيثون_غلاف_كلوستير_مهلة_10MIN` | `ocm_python_wrapper.cluster.TIMEOUT_10MIN` | ثابت |
| `وكم_بيثون_غلاف_كلوستير_مهلة_30MIN` | `ocm_python_wrapper.cluster.TIMEOUT_30MIN` | ثابت |
| `وكم_بيثون_غلاف_كلوستير_مهلة_45MIN` | `ocm_python_wrapper.cluster.TIMEOUT_45MIN` | ثابت |
| `وكم_بيثون_غلاف_كلوستير_مهلة_5MIN` | `ocm_python_wrapper.cluster.TIMEOUT_5MIN` | ثابت |
| `وكم_بيثون_غلاف_كلوستير_مهلة_60MIN` | `ocm_python_wrapper.cluster.TIMEOUT_60MIN` | ثابت |
