from django.shortcuts import render, redirect
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.contrib import messages
from accounts.models import MemberProfile
from django.utils import timezone
from .models import Book, ResearchPaper, Pyq, BorrowRecord, Request, Feedback, Fine


def home(request):
    new_books = Book.objects.order_by('-created_at')[:5]
    new_rps = ResearchPaper.objects.order_by('-created_at')[:5]
    new_pyqs = Pyq.objects.order_by('-created_at')[:5]
    return render(request, 'catalog/home.html', {
        'new_books': new_books,
        'new_rps': new_rps,
        'new_pyqs': new_pyqs,
    })


def catalog_list(request):
    q = request.GET.get('q', '').strip()
    author = request.GET.get('author', '').strip()
    publisher = request.GET.get('publisher', '').strip()
    genre = request.GET.get('genre', '').strip()
    item_type = request.GET.get('type', '').strip()  # Book/ResearchPaper/Pyq

    # Research paper specific filters
    rp_domain = request.GET.get('rp_domain', '').strip()
    rp_conference = request.GET.get('rp_conference', '').strip()
    rp_authors = request.GET.get('rp_authors', '').strip()

    # PYQ specific filters
    pyq_exam = request.GET.get('pyq_exam', '').strip()
    pyq_year = request.GET.get('pyq_year', '').strip()
    pyq_subject = request.GET.get('pyq_subject', '').strip()
    pyq_institute = request.GET.get('pyq_institute', '').strip()

    books = Book.objects.all()
    rps = ResearchPaper.objects.all()
    pyqs = Pyq.objects.all()

    if q:
        books = books.filter(Q(title__icontains=q) | Q(author__icontains=q))
        rps = rps.filter(Q(title__icontains=q) | Q(authors__icontains=q))
        pyqs = pyqs.filter(Q(title__icontains=q) | Q(subject__icontains=q))
    if author:
        books = books.filter(author__icontains=author)
        rps = rps.filter(authors__icontains=author)
    if publisher:
        books = books.filter(publisher__icontains=publisher)
    if genre:
        books = books.filter(genre__iexact=genre)
    if item_type:
        if item_type == 'Book':
            rps = rps.none()
            pyqs = pyqs.none()
        elif item_type == 'ResearchPaper':
            books = books.none()
            pyqs = pyqs.none()
        elif item_type == 'Pyq':
            books = books.none()
            rps = rps.none()

    # Apply research paper specific filters
    if rp_domain:
        rps = rps.filter(domain__icontains=rp_domain)
    if rp_conference:
        rps = rps.filter(publishing_conference__icontains=rp_conference)
    if rp_authors:
        rps = rps.filter(authors__icontains=rp_authors)

    # Apply PYQ specific filters
    if pyq_exam:
        pyqs = pyqs.filter(exam__icontains=pyq_exam)
    if pyq_subject:
        pyqs = pyqs.filter(subject__icontains=pyq_subject)
    if pyq_institute:
        pyqs = pyqs.filter(institute_name__icontains=pyq_institute)
    if pyq_year:
        try:
            pyq_year_int = int(pyq_year)
            pyqs = pyqs.filter(year=pyq_year_int)
        except ValueError:
            pass

    # annotate each book with available copies to avoid template arithmetic
    for b in books:
        b.available = b.total_copies - b.copies_borrowed

    return render(request, 'catalog/list.html', {
        'books': books,
        'rps': rps,
        'pyqs': pyqs,
    })


@login_required
def member_dashboard(request):
    profile = get_object_or_404(MemberProfile, user=request.user)
    borrows = BorrowRecord.objects.filter(member=profile, return_date__isnull=True).select_related('book')
    notifications = profile.notifications.filter(is_read=False).order_by('-created_at')
    fines = profile.fines.filter(is_paid=False)
    return render(request, 'catalog/member_dashboard.html', {
        'borrows': borrows,
        'notifications': notifications,
        'fines': fines,
    })


@login_required
def borrow_book(request, book_id):
    profile = get_object_or_404(MemberProfile, user=request.user)
    book = get_object_or_404(Book, book_id=book_id)
    if book.copies_borrowed >= book.total_copies:
        messages.error(request, 'No copies available')
        return redirect('catalog_list')
    BorrowRecord.objects.create(member=profile, book=book)
    book.copies_borrowed += 1
    book.save(update_fields=['copies_borrowed'])
    messages.success(request, 'Book borrowed')
    return redirect('member_dashboard')


@login_required
def return_book(request, record_id):
    profile = get_object_or_404(MemberProfile, user=request.user)
    record = get_object_or_404(BorrowRecord, id=record_id, member=profile, return_date__isnull=True)
    record.return_date = timezone.now().date()
    record.save(update_fields=['return_date'])
    book = record.book
    if book.copies_borrowed > 0:
        book.copies_borrowed -= 1
        book.save(update_fields=['copies_borrowed'])
    # Simple fine: Rs. 5 per day after 20 days
    delta = (record.return_date - record.borrow_date).days
    overdue_days = max(0, delta - 20)
    if overdue_days > 0:
        Fine.objects.create(member=profile, borrow_record=record, amount=overdue_days * 5, reason='Overdue return')
    messages.success(request, 'Book returned')
    return redirect('member_dashboard')


@login_required
def create_request(request):
    if request.method == 'POST':
        profile = get_object_or_404(MemberProfile, user=request.user)
        item_type = request.POST.get('item_type', 'Book')
        title = request.POST.get('title', '').strip()
        author = request.POST.get('author', '').strip()
        notes = request.POST.get('notes', '').strip()
        if not title:
            messages.error(request, 'Title required')
            return redirect('create_request')
        Request.objects.create(member=profile, item_type=item_type, title=title, author=author, notes=notes)
        messages.success(request, 'Request submitted')
        return redirect('member_dashboard')
    return render(request, 'catalog/request.html')


@login_required
def create_feedback(request):
    if request.method == 'POST':
        profile = get_object_or_404(MemberProfile, user=request.user)
        message = request.POST.get('message', '').strip()
        if not message:
            messages.error(request, 'Message required')
            return redirect('create_feedback')
        Feedback.objects.create(member=profile, message=message)
        messages.success(request, 'Feedback submitted')
        return redirect('member_dashboard')
    return render(request, 'catalog/feedback.html')

# Create your views here.
def home(request):
    new_books = Book.objects.order_by('-created_at')[:5]
    new_rps = ResearchPaper.objects.order_by('-created_at')[:5]
    new_pyqs = Pyq.objects.order_by('-created_at')[:5]
    # Add available attribute to each book
    for b in new_books:
        b.available = b.total_copies - b.copies_borrowed
    return render(request, 'catalog/home.html', {
        'new_books': new_books,
        'new_rps': new_rps,
        'new_pyqs': new_pyqs,
    })
