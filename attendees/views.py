from django.shortcuts import render, redirect
from .forms import AttendeeForm
from .models import Attendee


def register(request):
    if request.method == "POST":
        form = AttendeeForm(request.POST, request.FILES)
        if form.is_valid():
            attendee = form.save()
            return redirect("payment", attendee_id=attendee.id)
    else:
        form = AttendeeForm()

    return render(request, "attendees/register.html", {"form": form})


def payment(request, attendee_id):
    attendee = Attendee.objects.get(id=attendee_id)
    return render(request, "attendees/payment.html", {"attendee": attendee})


def check_status(request):
    attendee = None
    error = ""

    if request.method == "POST":
        registration_number = request.POST.get("registration_number", "").strip().upper()

        if registration_number.startswith("CCC-2026-"):
            number_part = registration_number.replace("CCC-2026-", "")

            if number_part.isdigit():
                attendee_id = int(number_part)
                attendee = Attendee.objects.filter(id=attendee_id).first()

        if attendee is None:
            error = "Registration number not found. Please check and try again."

    return render(
        request,
        "attendees/check_status.html",
        {"attendee": attendee, "error": error},
    )
from django.contrib.admin.views.decorators import staff_member_required


@staff_member_required
def dashboard(request):
    total = Attendee.objects.count()
    paid = Attendee.objects.filter(payment_status="Paid").count()
    pending = Attendee.objects.filter(payment_status="Pending").count()
    rejected = Attendee.objects.filter(payment_status="Rejected").count()

    expected_amount = total * 2000
    confirmed_amount = paid * 2000

    return render(
        request,
        "attendees/dashboard.html",
        {
            "total": total,
            "paid": paid,
            "pending": pending,
            "rejected": rejected,
            "expected_amount": expected_amount,
            "confirmed_amount": confirmed_amount,
        },
    )