# creating the custom user model for Voter
from django.contrib.auth.models import AbstractUser, PermissionsMixin, UserManager
from django.db import models



class VoterManager(UserManager):
    def create_user(self, nin, full_name, password=None, **extra_fields):
        if not nin:
            raise ValueError('Voters must have NIN')
        
        voter = self.model(nin=nin, full_name=full_name, **extra_fields)
        voter.set_password(password)
        voter.save(using=self._db)

        return voter
    
    def create_superuser(self, nin, full_name, password=None):
        voter = self.create_user(nin, full_name, password)
        voter.is_admin = True
        voter.is_staff = True
        voter.is_superuser = True
        voter.save(using=self._db)

        return voter
    
class Voter(AbstractUser):
    nin = models.CharField(max_length=11, unique=True)
    full_name = models.CharField(max_length = 250, null=False)
    password = models.CharField(max_length=30, null=False, unique=True)
    date_registered = models.DateField(auto_now_add = True)

    # permission fields
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'nin'
    REQUIRED_FIELDS = ['full_name', 'password']

    objects = VoterManager()

    def __str__(self):
        return f"{self.full_name} - {self.nin}"
    
class Election(models.Model):
    title = models.CharField(max_length=250, null=False)
    description = models.TextField(null=True, blank=True)
    start_date = models.DateField(null=False)
    end_date = models.DateField(null=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    def is_active(self):
        from django.utils import timezone
        today = timezone.now().date()
        return self.start_date <= today <= self.end_date


class Candidate(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name='candidates')
    full_name = models.CharField(max_length=100, null=False)
    party = models.CharField(max_length=100, null=False)

    def __str__(self):
        return f"{self.full_name} - {self.election.title}"
    
class Vote(models.Model):
    voter = models.ForeignKey(Voter, on_delete=models.CASCADE, related_name='votes')
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='votes')
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name='votes')
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('voter', 'election')

    def __str__(self):
        return f"Vote by {self.voter.full_name} for {self.candidate.full_name} in {self.election.title}"