from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from accounts.models import MemberProfile


class Genre(models.TextChoices):
    FICTION = 'Fiction', 'Fiction'
    NONFICTION = 'Nonfiction', 'Nonfiction'
    SCIENCE = 'Science', 'Science'
    TECHNOLOGY = 'Technology', 'Technology'
    HISTORY = 'History', 'History'
    OTHER = 'Other', 'Other'


class CatalogItem(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200, blank=True)
    publisher = models.CharField(max_length=200, blank=True)
    publishing_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True


class Book(CatalogItem):
    book_id = models.CharField(max_length=50, unique=True)
    genre = models.CharField(max_length=50, choices=Genre.choices, default=Genre.OTHER)
    total_copies = models.PositiveIntegerField(default=1)
    copies_borrowed = models.PositiveIntegerField(default=0)

    def __str__(self) -> str:
        return f"Book({self.title})"


class ResearchPaper(CatalogItem):
    # virtual items: no inventory counts
    domain = models.CharField(max_length=100)
    publishing_conference = models.CharField(max_length=200, blank=True)
    authors = models.CharField(max_length=255, blank=True)

    def __str__(self) -> str:
        return f"ResearchPaper({self.title})"


class Pyq(CatalogItem):
    subject = models.CharField(max_length=100)
    exam = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    topics_included = models.TextField(blank=True)
    institute_name = models.CharField(max_length=200, blank=True)

    def __str__(self) -> str:
        return f"PYQ({self.subject}-{self.year})"


class BorrowRecord(models.Model):
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE, related_name='borrow_records')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrow_records')
    borrow_date = models.DateField(default=timezone.now)
    return_date = models.DateField(null=True, blank=True)

    def is_overdue(self) -> bool:
        if self.return_date is not None:
            return False
        delta = timezone.now().date() - self.borrow_date
        return delta.days > 20

    def __str__(self) -> str:
        return f"BorrowRecord({self.member.user.username}, {self.book.title})"


class Fine(models.Model):
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE, related_name='fines')
    borrow_record = models.OneToOneField(BorrowRecord, on_delete=models.CASCADE, related_name='fine', null=True, blank=True)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    reason = models.CharField(max_length=255, blank=True)
    is_paid = models.BooleanField(False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Fine({self.member.user.username}, {self.amount})"


class Request(models.Model):
    REQUEST_TYPE_CHOICES = (
        ('Book', 'Book'),
        ('ResearchPaper', 'Research Paper'),
        ('Pyq', 'PYQ'),
    )
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE, related_name='requests')
    item_type = models.CharField(max_length=20, choices=REQUEST_TYPE_CHOICES)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_fulfilled = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"Request({self.item_type}: {self.title})"


class Feedback(models.Model):
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE, related_name='feedback')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Feedback({self.member.user.username})"

# Create your models here.
