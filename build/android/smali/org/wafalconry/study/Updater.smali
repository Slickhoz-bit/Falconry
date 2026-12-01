.class public Lorg/wafalconry/study/Updater;
.super Ljava/lang/Object;

# In-app updates: downloads the new APK with the system DownloadManager (only from the app's own
# GitHub Pages site) into Downloads. The user installs it from the download notification or Downloads list.

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .registers 2
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, Lorg/wafalconry/study/Updater;->act:Landroid/app/Activity;
    return-void
.end method

.method private dm()Landroid/app/DownloadManager;
    .registers 3
    iget-object v0, p0, Lorg/wafalconry/study/Updater;->act:Landroid/app/Activity;
    const-string v1, "download"
    invoke-virtual {v0, v1}, Landroid/app/Activity;->getSystemService(Ljava/lang/String;)Ljava/lang/Object;
    move-result-object v0
    check-cast v0, Landroid/app/DownloadManager;
    return-object v0
.end method

# Starts the download; returns the download id as a string, or "" if refused or failed.
.method public startUpdate(Ljava/lang/String;)Ljava/lang/String;
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    .registers 6
    if-eqz p1, :fail
    :try_start_0
    const-string v0, "https://slickhoz-bit.github.io/Falconry/"
    invoke-virtual {p1, v0}, Ljava/lang/String;->startsWith(Ljava/lang/String;)Z
    move-result v0
    if-eqz v0, :fail
    const-string v0, ".apk"
    invoke-virtual {p1, v0}, Ljava/lang/String;->endsWith(Ljava/lang/String;)Z
    move-result v0
    if-eqz v0, :fail
    invoke-direct {p0}, Lorg/wafalconry/study/Updater;->dm()Landroid/app/DownloadManager;
    move-result-object v0
    new-instance v1, Landroid/app/DownloadManager$Request;
    invoke-static {p1}, Landroid/net/Uri;->parse(Ljava/lang/String;)Landroid/net/Uri;
    move-result-object v2
    invoke-direct {v1, v2}, Landroid/app/DownloadManager$Request;-><init>(Landroid/net/Uri;)V
    const-string v2, "application/vnd.android.package-archive"
    invoke-virtual {v1, v2}, Landroid/app/DownloadManager$Request;->setMimeType(Ljava/lang/String;)Landroid/app/DownloadManager$Request;
    const-string v2, "Falconry Permit Exam update"
    invoke-virtual {v1, v2}, Landroid/app/DownloadManager$Request;->setTitle(Ljava/lang/CharSequence;)Landroid/app/DownloadManager$Request;
    const/4 v2, 0x1
    invoke-virtual {v1, v2}, Landroid/app/DownloadManager$Request;->setNotificationVisibility(I)Landroid/app/DownloadManager$Request;
    const-string v2, "Download"
    const-string v3, "Falconry-Permit-Exam-update.apk"
    invoke-virtual {v1, v2, v3}, Landroid/app/DownloadManager$Request;->setDestinationInExternalPublicDir(Ljava/lang/String;Ljava/lang/String;)Landroid/app/DownloadManager$Request;
    invoke-virtual {v0, v1}, Landroid/app/DownloadManager;->enqueue(Landroid/app/DownloadManager$Request;)J
    move-result-wide v2
    invoke-static {v2, v3}, Ljava/lang/String;->valueOf(J)Ljava/lang/String;
    move-result-object v0
    return-object v0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :fail
    :fail
    const-string v0, ""
    return-object v0
.end method

# "status,bytesSoFar,totalBytes" (status 1 pending, 2 running, 4 paused, 8 done, 16 failed), or "" if unknown.
.method public status(Ljava/lang/String;)Ljava/lang/String;
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    .registers 8
    :try_start_0
    invoke-static {p1}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J
    move-result-wide v0
    invoke-direct {p0}, Lorg/wafalconry/study/Updater;->dm()Landroid/app/DownloadManager;
    move-result-object v2
    new-instance v3, Landroid/app/DownloadManager$Query;
    invoke-direct {v3}, Landroid/app/DownloadManager$Query;-><init>()V
    const/4 v4, 0x1
    new-array v4, v4, [J
    const/4 v5, 0x0
    aput-wide v0, v4, v5
    invoke-virtual {v3, v4}, Landroid/app/DownloadManager$Query;->setFilterById([J)Landroid/app/DownloadManager$Query;
    invoke-virtual {v2, v3}, Landroid/app/DownloadManager;->query(Landroid/app/DownloadManager$Query;)Landroid/database/Cursor;
    move-result-object v2
    if-eqz v2, :fail
    invoke-interface {v2}, Landroid/database/Cursor;->moveToFirst()Z
    move-result v3
    if-nez v3, :have
    invoke-interface {v2}, Landroid/database/Cursor;->close()V
    goto :fail
    :have
    new-instance v3, Ljava/lang/StringBuilder;
    invoke-direct {v3}, Ljava/lang/StringBuilder;-><init>()V
    const-string v4, "status"
    invoke-interface {v2, v4}, Landroid/database/Cursor;->getColumnIndex(Ljava/lang/String;)I
    move-result v4
    invoke-interface {v2, v4}, Landroid/database/Cursor;->getInt(I)I
    move-result v4
    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    const-string v4, ","
    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    const-string v4, "bytes_so_far"
    invoke-interface {v2, v4}, Landroid/database/Cursor;->getColumnIndex(Ljava/lang/String;)I
    move-result v4
    invoke-interface {v2, v4}, Landroid/database/Cursor;->getLong(I)J
    move-result-wide v4
    invoke-virtual {v3, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;
    const-string v4, ","
    invoke-virtual {v3, v4}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    const-string v4, "total_size"
    invoke-interface {v2, v4}, Landroid/database/Cursor;->getColumnIndex(Ljava/lang/String;)I
    move-result v4
    invoke-interface {v2, v4}, Landroid/database/Cursor;->getLong(I)J
    move-result-wide v4
    invoke-virtual {v3, v4, v5}, Ljava/lang/StringBuilder;->append(J)Ljava/lang/StringBuilder;
    invoke-interface {v2}, Landroid/database/Cursor;->close()V
    invoke-virtual {v3}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    return-object v0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :fail
    :fail
    const-string v0, ""
    return-object v0
.end method

# Opens the system Downloads list so the user can tap the update; Android's own Downloads/Files app does the install.
# (The app itself has no install permission: Play Protect blocks sideloaded apps that can install apps.)
.method public install(Ljava/lang/String;)Z
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    .registers 4
    :try_start_0
    new-instance v0, Landroid/content/Intent;
    const-string v1, "android.intent.action.VIEW_DOWNLOADS"
    invoke-direct {v0, v1}, Landroid/content/Intent;-><init>(Ljava/lang/String;)V
    const/high16 v1, 0x10000000
    invoke-virtual {v0, v1}, Landroid/content/Intent;->addFlags(I)Landroid/content/Intent;
    iget-object v1, p0, Lorg/wafalconry/study/Updater;->act:Landroid/app/Activity;
    invoke-virtual {v1, v0}, Landroid/app/Activity;->startActivity(Landroid/content/Intent;)V
    const/4 v0, 0x1
    return v0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :fail
    :fail
    const/4 v0, 0x0
    return v0
.end method

# Deletes a finished or abandoned update download.
.method public remove(Ljava/lang/String;)V
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    .registers 7
    :try_start_0
    invoke-static {p1}, Ljava/lang/Long;->parseLong(Ljava/lang/String;)J
    move-result-wide v0
    invoke-direct {p0}, Lorg/wafalconry/study/Updater;->dm()Landroid/app/DownloadManager;
    move-result-object v2
    const/4 v3, 0x1
    new-array v3, v3, [J
    const/4 v4, 0x0
    aput-wide v0, v3, v4
    invoke-virtual {v2, v3}, Landroid/app/DownloadManager;->remove([J)I
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :done
    :done
    return-void
.end method
