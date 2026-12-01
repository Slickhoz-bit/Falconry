.class public Lorg/wafalconry/study/MainActivity;
.super Landroid/app/Activity;

.field private wv:Landroid/webkit/WebView;

.method public constructor <init>()V
    .registers 1
    invoke-direct {p0}, Landroid/app/Activity;-><init>()V
    return-void
.end method

.method protected onCreate(Landroid/os/Bundle;)V
    .registers 8
    invoke-super {p0, p1}, Landroid/app/Activity;->onCreate(Landroid/os/Bundle;)V
    new-instance v0, Landroid/webkit/WebView;
    invoke-direct {v0, p0}, Landroid/webkit/WebView;-><init>(Landroid/content/Context;)V
    const v1, 0x0
    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->setBackgroundColor(I)V
    invoke-virtual {v0}, Landroid/webkit/WebView;->getSettings()Landroid/webkit/WebSettings;
    move-result-object v1
    const/4 v2, 0x1
    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setJavaScriptEnabled(Z)V
    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setDomStorageEnabled(Z)V
    const/4 v3, 0x0
    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setAllowFileAccess(Z)V
    invoke-virtual {v1, v2}, Landroid/webkit/WebSettings;->setDatabaseEnabled(Z)V
    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setAllowContentAccess(Z)V
    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setAllowFileAccessFromFileURLs(Z)V
    invoke-virtual {v1, v3}, Landroid/webkit/WebSettings;->setAllowUniversalAccessFromFileURLs(Z)V
    # follow the phone's text size, unless WebView already does
    invoke-virtual {v1}, Landroid/webkit/WebSettings;->getTextZoom()I
    move-result v4
    const/16 v5, 0x64
    if-ne v4, v5, :zoom_done
    invoke-virtual {p0}, Landroid/app/Activity;->getResources()Landroid/content/res/Resources;
    move-result-object v4
    invoke-virtual {v4}, Landroid/content/res/Resources;->getConfiguration()Landroid/content/res/Configuration;
    move-result-object v4
    iget v4, v4, Landroid/content/res/Configuration;->fontScale:F
    const/high16 v5, 0x42c80000
    mul-float/2addr v4, v5
    float-to-int v4, v4
    invoke-virtual {v1, v4}, Landroid/webkit/WebSettings;->setTextZoom(I)V
    :zoom_done
    # links: keep the bundled page inside the app, send https/mailto to other apps, block everything else
    new-instance v4, Lorg/wafalconry/study/LinkClient;
    invoke-direct {v4}, Lorg/wafalconry/study/LinkClient;-><init>()V
    invoke-virtual {v0, v4}, Landroid/webkit/WebView;->setWebViewClient(Landroid/webkit/WebViewClient;)V
    new-instance v1, Lorg/wafalconry/study/Bridge;
    invoke-direct {v1, p0}, Lorg/wafalconry/study/Bridge;-><init>(Landroid/app/Activity;)V
    const-string v2, "AndroidApp"
    invoke-virtual {v0, v1, v2}, Landroid/webkit/WebView;->addJavascriptInterface(Ljava/lang/Object;Ljava/lang/String;)V
    # in-app updater as its own interface, so any failure only disables in-app updates
    :try_upd_start
    new-instance v1, Lorg/wafalconry/study/Updater;
    invoke-direct {v1, p0}, Lorg/wafalconry/study/Updater;-><init>(Landroid/app/Activity;)V
    const-string v2, "AndroidUpdater"
    invoke-virtual {v0, v1, v2}, Landroid/webkit/WebView;->addJavascriptInterface(Ljava/lang/Object;Ljava/lang/String;)V
    :try_upd_end
    .catch Ljava/lang/Throwable; {:try_upd_start .. :try_upd_end} :upd_done
    :upd_done
    :try_st_start
    new-instance v1, Lorg/wafalconry/study/Store;
    invoke-direct {v1, p0}, Lorg/wafalconry/study/Store;-><init>(Landroid/app/Activity;)V
    const-string v2, "AndroidStore"
    invoke-virtual {v0, v1, v2}, Landroid/webkit/WebView;->addJavascriptInterface(Ljava/lang/Object;Ljava/lang/String;)V
    :try_st_end
    .catch Ljava/lang/Throwable; {:try_st_start .. :try_st_end} :st_done
    :st_done
    const-string v1, "file:///android_asset/index.html"
    invoke-virtual {v0, v1}, Landroid/webkit/WebView;->loadUrl(Ljava/lang/String;)V
    iput-object v0, p0, Lorg/wafalconry/study/MainActivity;->wv:Landroid/webkit/WebView;
    invoke-virtual {p0, v0}, Lorg/wafalconry/study/MainActivity;->setContentView(Landroid/view/View;)V
    return-void
.end method

# Android Back: go back inside the app (tabs, explanation sheet, photo viewer) before leaving it
.method public onBackPressed()V
    .registers 3
    iget-object v0, p0, Lorg/wafalconry/study/MainActivity;->wv:Landroid/webkit/WebView;
    if-eqz v0, :exit
    invoke-virtual {v0}, Landroid/webkit/WebView;->canGoBack()Z
    move-result v1
    if-eqz v1, :exit
    invoke-virtual {v0}, Landroid/webkit/WebView;->goBack()V
    return-void
    :exit
    invoke-super {p0}, Landroid/app/Activity;->onBackPressed()V
    return-void
.end method
