from django.contrib import admin
from .models import Book, ResearchPaper, Pyq, BorrowRecord, Fine, Request, Feedback


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('book_id', 'title', 'author', 'publisher', 'genre', 'total_copies', 'copies_borrowed')
    search_fields = ('book_id', 'title', 'author', 'publisher')
    list_filter = ('genre', 'publisher')


@admin.register(ResearchPaper)
class ResearchPaperAdmin(admin.ModelAdmin):
    list_display = ('title', 'domain', 'publishing_conference', 'publishing_date')
    search_fields = ('title', 'domain', 'publishing_conference', 'authors')


@admin.register(Pyq)
class PyqAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'exam', 'year', 'institute_name')
    search_fields = ('title', 'subject', 'exam', 'institute_name')
    list_filter = ('exam', 'year')


@admin.register(BorrowRecord)
class BorrowRecordAdmin(admin.ModelAdmin):
    list_display = ('member', 'book', 'borrow_date', 'return_date')
    list_filter = ('borrow_date', 'return_date')
    search_fields = ('member__user__username', 'book__title', 'book__book_id')


@admin.register(Fine)
class FineAdmin(admin.ModelAdmin):
    list_display = ('member', 'amount', 'is_paid', 'created_at')
    list_filter = ('is_paid', 'created_at')
    search_fields = ('member__user__username', 'reason')


@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('member', 'item_type', 'title', 'is_fulfilled', 'created_at')
    list_filter = ('item_type', 'is_fulfilled')
    search_fields = ('title', 'author', 'member__user__username')


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('member', 'created_at')
    search_fields = ('member__user__username', 'message')

# Register your models here.
