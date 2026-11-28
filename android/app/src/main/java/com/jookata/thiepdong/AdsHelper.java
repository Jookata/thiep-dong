package com.jookata.thiepdong;

import android.app.Activity;
import android.content.Context;

import com.google.android.ump.ConsentInformation;
import com.google.android.ump.UserMessagingPlatform;

/** Tiện ích quảng cáo: kiểm tra đã được phép tải quảng cáo chưa (UMP, quy định EU) và mở lại tùy chọn quyền riêng tư. */
final class AdsHelper {

    /** true khi người dùng đã xong bước đồng ý (hoặc không thuộc vùng EEA/Anh/Thụy Sĩ) nên được phép tải quảng cáo. */
    static boolean canRequestAds(Context c) {
        return UserMessagingPlatform.getConsentInformation(c).canRequestAds();
    }

    /** Vùng EEA/Anh/Thụy Sĩ: luật bắt buộc có chỗ để người dùng đổi lại lựa chọn quảng cáo. */
    static boolean privacyOptionsRequired(Context c) {
        return UserMessagingPlatform.getConsentInformation(c).getPrivacyOptionsRequirementStatus()
                == ConsentInformation.PrivacyOptionsRequirementStatus.REQUIRED;
    }

    static void showPrivacyOptions(Activity a) {
        UserMessagingPlatform.showPrivacyOptionsForm(a, formError -> { });
    }

    private AdsHelper() {}
}
