import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone

from accounts.models import MemberProfile
from django.contrib.auth.models import User
from catalog.models import Book, ResearchPaper, Pyq, BorrowRecord, Request, Feedback, Genre


FIRST_NAMES = ["Aarav", "Vivaan", "Aditya", "Ishaan", "Kabir", "Anaya", "Diya", "Myra", "Aadhya", "Anika"]
LAST_NAMES = ["Sharma", "Verma", "Iyer", "Kapoor", "Khan", "Patel", "Reddy", "Singh", "Das", "Gupta"]
PUBLISHERS = ["Penguin", "HarperCollins", "O'Reilly", "Springer", "Oxford", "MIT Press", "Pearson", "Wiley"]
GENRES = [g for g, _ in Genre.choices]
DOMAINS = ["AI", "ML", "Networks", "Databases", "Security", "HCI", "Systems", "Theory"]
EXAMS = ["Midterm", "Endterm", "GATE", "University"]
INSTITUTES = ["IIT Bombay", "IIT Delhi", "IISc", "NIT Trichy", "BITS Pilani", "Anna University"]


def random_name():
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"


class Command(BaseCommand):
    help = "Seed demo data: ~100 books, ~30 research papers, ~30 PYQs, members and activity"

    def handle(self, *args, **options):
        self.stdout.write("Seeding demo data...")
        # Members
        if not User.objects.filter(username='member1').exists():
            u1 = User.objects.create_user('member1', 'member1@example.com', 'member123')
            MemberProfile.objects.create(user=u1)
        if not User.objects.filter(username='member2').exists():
            u2 = User.objects.create_user('member2', 'member2@example.com', 'member123')
            MemberProfile.objects.create(user=u2)
        members = list(MemberProfile.objects.all())

        # Books
        books = []
        for i in range(1, 101):
            b, _ = Book.objects.get_or_create(
                book_id=f"B{i:04d}",
                defaults={
                    'title': f"Book Title {i}",
                    'author': random_name(),
                    'publisher': random.choice(PUBLISHERS),
                    'publishing_date': timezone.now().date() - timedelta(days=random.randint(0, 3650)),
                    'genre': random.choice(GENRES),
                    'total_copies': random.randint(1, 7),
                    'copies_borrowed': 0,
                }
            )
            books.append(b)

        # Research Papers
        rps = []
        for i in range(1, 41):
            rp, _ = ResearchPaper.objects.get_or_create(
                title=f"Research on {random.choice(DOMAINS)} {i}",
                defaults={
                    'author': '',
                    'publisher': '',
                    'publishing_date': timezone.now().date() - timedelta(days=random.randint(0, 3650)),
                    'domain': random.choice(DOMAINS),
                    'publishing_conference': random.choice(["KDD", "ICML", "NeurIPS", "SIGCOMM", "VLDB", "None"]),
                    'authors': ", ".join({random_name() for _ in range(2)}),
                }
            )
            rps.append(rp)

        # PYQs
        pyqs = []
        for i in range(1, 41):
            pyq, _ = Pyq.objects.get_or_create(
                title=f"PYQ {i}",
                defaults={
                    'author': '',
                    'publisher': '',
                    'publishing_date': timezone.now().date() - timedelta(days=random.randint(0, 3650)),
                    'subject': random.choice(["DBMS", "DSA", "OS", "CN", "AI"]),
                    'exam': random.choice(EXAMS),
                    'year': random.randint(2010, 2025),
                    'topics_included': ", ".join(random.sample(["ER", "SQL", "Transactions", "Indexing", "Normalization"], 3)),
                    'institute_name': random.choice(INSTITUTES),
                }
            )
            pyqs.append(pyq)

        # Borrows (some overdue)
        for i in range(1, 31):
            member = random.choice(members)
            book = random.choice(books)
            borrow_days_ago = random.randint(1, 40)
            borrow_date = timezone.now().date() - timedelta(days=borrow_days_ago)
            br = BorrowRecord.objects.create(member=member, book=book, borrow_date=borrow_date)
            book.copies_borrowed = min(book.total_copies, book.copies_borrowed + 1)
            book.save(update_fields=['copies_borrowed'])
            # return some of them
            if random.random() < 0.5:
                br.return_date = borrow_date + timedelta(days=random.randint(1, 25))
                br.save(update_fields=['return_date'])
                if br.return_date and (br.return_date - br.borrow_date).days > 20:
                    # mark as overdue fine scenario; actual fine logic occurs on return view but seeding intent only
                    pass

        # Requests
        for i in range(1, 21):
            member = random.choice(members)
            Request.objects.create(
                member=member,
                item_type=random.choice(['Book', 'ResearchPaper', 'Pyq']),
                title=f"Requested Item {i}",
                author=random_name(),
                notes="Please acquire this soon."
            )

        # Feedback
        for i in range(1, 21):
            member = random.choice(members)
            Feedback.objects.create(
                member=member,
                message=f"Feedback {i}: Great collection, please add more {random.choice(['AI', 'DB', 'OS'])} books."
            )

        self.stdout.write(self.style.SUCCESS("Demo data seeded."))


