from django.db import models


class Architect(models.Model):
    name = models.CharField(max_length=200,
                            verbose_name="建築家")
    biography = models.TextField(blank=True,
                                 verbose_name="略歴")
    portrait = models.ImageField(
        upload_to='architects/',
        blank=True,
        null=True,
        verbose_name="肖像"
    )

    def __str__(self):
        return self.name


class Building(models.Model):
    name = models.CharField(max_length=200,
                            verbose_name="建築名称")
    architect = models.ForeignKey(Architect,
                                  on_delete=models.SET_NULL,
                                  null=True,
                                  related_name="buildings",
                                  verbose_name="建築家")
    image = models.ImageField(upload_to='buildings/',
                              verbose_name="画像")
    description = models.TextField(blank=True,
                                   verbose_name="説明")
    created_at = models.DateTimeField(auto_now_add=True,
                                      verbose_name="投稿時間")

    def __str__(self):
        return self.name