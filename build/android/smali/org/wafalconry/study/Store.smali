.class public Lorg/wafalconry/study/Store;
.super Ljava/lang/Object;

# Automatic progress backup: keeps a copy of the backup code in SharedPreferences, which Android's
# Auto Backup (allowBackup=true) saves to the user's Google backup and restores on reinstall.

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .registers 2
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, Lorg/wafalconry/study/Store;->act:Landroid/app/Activity;
    return-void
.end method

.method public put(Ljava/lang/String;)Z
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    .registers 5
    if-eqz p1, :fail
    :try_start_0
    iget-object v0, p0, Lorg/wafalconry/study/Store;->act:Landroid/app/Activity;
    const-string v1, "progress"
    const/4 v2, 0x0
    invoke-virtual {v0, v1, v2}, Landroid/app/Activity;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    invoke-interface {v0}, Landroid/content/SharedPreferences;->edit()Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    const-string v1, "code"
    invoke-interface {v0, v1, p1}, Landroid/content/SharedPreferences$Editor;->putString(Ljava/lang/String;Ljava/lang/String;)Landroid/content/SharedPreferences$Editor;
    move-result-object v0
    invoke-interface {v0}, Landroid/content/SharedPreferences$Editor;->apply()V
    const/4 v0, 0x1
    return v0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :fail
    :fail
    const/4 v0, 0x0
    return v0
.end method

.method public get()Ljava/lang/String;
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    .registers 4
    :try_start_0
    iget-object v0, p0, Lorg/wafalconry/study/Store;->act:Landroid/app/Activity;
    const-string v1, "progress"
    const/4 v2, 0x0
    invoke-virtual {v0, v1, v2}, Landroid/app/Activity;->getSharedPreferences(Ljava/lang/String;I)Landroid/content/SharedPreferences;
    move-result-object v0
    const-string v1, "code"
    const-string v2, ""
    invoke-interface {v0, v1, v2}, Landroid/content/SharedPreferences;->getString(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;
    move-result-object v0
    if-nez v0, :ok
    const-string v0, ""
    :ok
    return-object v0
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :fail
    :fail
    const-string v0, ""
    return-object v0
.end method
