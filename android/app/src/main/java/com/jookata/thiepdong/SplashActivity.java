package com.jookata.thiepdong;

import android.app.AlertDialog;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Bundle;
import androidx.activity.EdgeToEdge;
import androidx.activity.SystemBarStyle;
import android.graphics.Color;
import android.os.Handler;
import android.os.Looper;
import android.view.LayoutInflater;
import android.view.View;

import androidx.appcompat.app.AppCompatActivity;

import com.google.android.gms.ads.AdError;
import com.google.android.gms.ads.AdRequest;
import com.google.android.gms.ads.FullScreenContentCallback;
import com.google.android.gms.ads.LoadAdError;
import com.google.android.gms.ads.MobileAds;
import com.google.android.gms.ads.appopen.AppOpenAd;
import com.google.android.ump.ConsentInformation;
import com.google.android.ump.ConsentRequestParameters;
import com.google.android.ump.UserMessagingPlatform;

/**
 * Màn khởi động: (1) lần đầu hiện điều khoản + quyền riêng tư, (2) hỏi đồng ý quảng cáo theo quy định EU (UMP),
 * (3) tải và hiện quảng cáo mở app (App Open), rồi vào màn chọn thiệp. Có hạn chờ để không bao giờ kẹt ở splash.
 */
public class SplashActivity extends AppCompatActivity {

    private static final String PREFS = "winkcard";
    private static final String KEY_TERMS = "terms_ok";
    private static final long MIN_SHOW_MS = 1200;      // splash tối thiểu cho dễ nhìn logo
    private static final long AD_TIMEOUT_MS = 6000;    // quá hạn chưa có quảng cáo thì bỏ qua
    private static final long HARD_TIMEOUT_MS = 12000; // hạn cứng cho cả quy trình

    private final Handler handler = new Handler(Looper.getMainLooper());
    private long startedAt;
    private boolean moved;
    private boolean adShowing;
    private ConsentInformation consent;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this, SystemBarStyle.dark(Color.TRANSPARENT), SystemBarStyle.dark(Color.TRANSPARENT));
        setContentView(R.layout.activity_splash);
        SystemBars.pad(findViewById(R.id.root));
        startedAt = System.currentTimeMillis();
        handler.postDelayed(this::goMain, HARD_TIMEOUT_MS);

        SharedPreferences sp = getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        if (sp.getBoolean(KEY_TERMS, false)) {
            startConsent();
        } else {
            showTerms(sp);
        }
    }

    private void showTerms(SharedPreferences sp) {
        handler.removeCallbacksAndMessages(null); // dừng đồng hồ hạn cứng trong lúc người dùng đọc
        View v = LayoutInflater.from(this).inflate(R.layout.dialog_terms, null);
        v.findViewById(R.id.linkTerms).setOnClickListener(x -> open(Config.TERMS_URL));
        v.findViewById(R.id.linkPrivacy).setOnClickListener(x -> open(Config.PRIVACY_URL));
        new AlertDialog.Builder(this)
                .setTitle(R.string.terms_title)
                .setView(v)
                .setCancelable(false)
                .setPositiveButton(R.string.terms_accept, (d, w) -> {
                    sp.edit().putBoolean(KEY_TERMS, true).apply();
                    handler.postDelayed(this::goMain, HARD_TIMEOUT_MS);
                    startConsent();
                })
                .setNegativeButton(R.string.terms_exit, (d, w) -> finishAffinity())
                .show();
    }

    private void open(String url) {
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
        } catch (Exception ignored) { }
    }

    /** Hỏi đồng ý quảng cáo theo quy định EU (chỉ hiện form ở vùng bắt buộc), xong thì tải quảng cáo mở app. */
    private void startConsent() {
        consent = UserMessagingPlatform.getConsentInformation(this);
        ConsentRequestParameters params = new ConsentRequestParameters.Builder().build();
        consent.requestConsentInfoUpdate(this, params,
                () -> UserMessagingPlatform.loadAndShowConsentFormIfRequired(this, formError -> afterConsent()),
                requestError -> afterConsent());
    }

    private void afterConsent() {
        if (moved || isFinishing()) return;
        if (consent != null && consent.canRequestAds()) {
            MobileAds.initialize(this, status -> { });
            loadAppOpen();
        } else {
            goMainSoon();
        }
    }

    private void loadAppOpen() {
        final Runnable timeout = this::goMain;
        handler.postDelayed(timeout, AD_TIMEOUT_MS);
        AppOpenAd.load(this, getString(R.string.admob_appopen_id), new AdRequest.Builder().build(),
                new AppOpenAd.AppOpenAdLoadCallback() {
                    @Override
                    public void onAdLoaded(AppOpenAd ad) {
                        handler.removeCallbacks(timeout);
                        if (moved || isFinishing()) return;
                        ad.setFullScreenContentCallback(new FullScreenContentCallback() {
                            @Override
                            public void onAdDismissedFullScreenContent() {
                                adShowing = false;
                                goMain();
                            }

                            @Override
                            public void onAdFailedToShowFullScreenContent(AdError e) {
                                adShowing = false;
                                goMain();
                            }
                        });
                        adShowing = true;
                        handler.removeCallbacksAndMessages(null);
                        ad.show(SplashActivity.this);
                    }

                    @Override
                    public void onAdFailedToLoad(LoadAdError e) {
                        handler.removeCallbacks(timeout);
                        goMainSoon();
                    }
                });
    }

    /** Vào app sau khi splash đã hiện đủ thời gian tối thiểu. */
    private void goMainSoon() {
        long left = MIN_SHOW_MS - (System.currentTimeMillis() - startedAt);
        handler.postDelayed(this::goMain, Math.max(0, left));
    }

    private void goMain() {
        if (moved || isFinishing()) return;
        if (adShowing) return; // đang chiếu quảng cáo: đợi người dùng đóng
        moved = true;
        handler.removeCallbacksAndMessages(null);
        startActivity(new Intent(this, MainActivity.class));
        finish();
    }

    @Override
    protected void onDestroy() {
        handler.removeCallbacksAndMessages(null);
        super.onDestroy();
    }
}
