from django.db import models

class TNSTCForm(models.Model):
    name = models.CharField(max_length=100)
    overall_rank = models.PositiveIntegerField()
    communal_rank = models.PositiveIntegerField()
    typing = models.CharField(max_length=3, choices=[('Yes', 'Yes'), ('No', 'No')], default='No')
    typing_option = models.CharField(max_length=12, choices=[('Both higher', 'Both higher'), ('Both lower', 'Both lower')], blank=True)
    pstm = models.CharField(max_length=3, choices=[('Yes', 'Yes'), ('No', 'No')], default='No')
    already_in_job = models.CharField(max_length=3, choices=[('Yes', 'Yes'), ('No', 'No')], default='No')
    job_group = models.CharField(max_length=12, choices=[('2024-Group 4', '2024-Group 4'), ('Group 4', 'Group 4'), ('Group 2A', 'Group 2A')], blank=True)
    coa = models.CharField(max_length=3, choices=[('Yes', 'Yes'), ('No', 'No')], default='No')

    def __str__(self):
        return self.name
