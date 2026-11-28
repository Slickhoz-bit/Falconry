.class public Lorg/wafalconry/study/Bridge;
.super Ljava/lang/Object;

.field private final act:Landroid/app/Activity;

.method public constructor <init>(Landroid/app/Activity;)V
    .registers 2
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, Lorg/wafalconry/study/Bridge;->act:Landroid/app/Activity;
    return-void
.end method

# Opens the phone's Clock app with a repeating daily alarm prefilled (user confirms it there).
.method public setAlarm(IILjava/lang/String;)Z
    .annotation runtime Landroid/webkit/JavascriptInterface;
    .end annotation
    .registers 9
    if-ltz p1, :catch_0
    const/16 v0, 0x17
    if-gt p1, v0, :catch_0
    if-ltz p2, :catch_0
    const/16 v0, 0x3b
    if-gt p2, v0, :catch_0
    const-string p3, "Falconry study time"
    :try_start_0
    new-instance v0, Landroid/content/Intent;
    const-string v1, "android.intent.action.SET_ALARM"
    invoke-direct {v0, v1}, Landroid/content/Intent;-><init>(Ljava/lang/String;)V
    const-string v1, "android.intent.extra.alarm.HOUR"
    invoke-virtual {v0, v1, p1}, Landroid/content/Intent;->putExtra(Ljava/lang/String;I)Landroid/content/Intent;
    const-string v1, "android.intent.extra.alarm.MINUTES"
    invoke-virtual {v0, v1, p2}, Landroid/content/Intent;->putExtra(Ljava/lang/String;I)Landroid/content/Intent;
    const-string v1, "android.intent.extra.alarm.MESSAGE"
    invoke-virtual {v0, v1, p3}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Ljava/lang/String;)Landroid/content/Intent;
    new-instance v2, Ljava/util/ArrayList;
    invoke-direct {v2}, Ljava/util/ArrayList;-><init>()V
    const/4 v3, 0x1
    :loop_0
    const/16 v4, 0x8
    if-ge v3, v4, :done_0
    invoke-static {v3}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;
    move-result-object v4
    invoke-virtual {v2, v4}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z
    add-int/lit8 v3, v3, 0x1
    goto :loop_0
    :done_0
    const-string v1, "android.intent.extra.alarm.DAYS"
    invoke-virtual {v0, v1, v2}, Landroid/content/Intent;->putIntegerArrayListExtra(Ljava/lang/String;Ljava/util/ArrayList;)Landroid/content/Intent;
    const-string v1, "android.intent.extra.alarm.SKIP_UI"
    const/4 v3, 0x0
    invoke-virtual {v0, v1, v3}, Landroid/content/Intent;->putExtra(Ljava/lang/String;Z)Landroid/content/Intent;
    const/high16 v1, 0x10000000
    invoke-virtual {v0, v1}, Landroid/content/Intent;->addFlags(I)Landroid/content/Intent;
    iget-object v1, p0, Lorg/wafalconry/study/Bridge;->act:Landroid/app/Activity;
    invoke-virtual {v1, v0}, Landroid/app/Activity;->startActivity(Landroid/content/Intent;)V
    :try_end_0
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0
    const/4 v0, 0x1
    return v0
    :catch_0
    const/4 v0, 0x0
    return v0
.end method
