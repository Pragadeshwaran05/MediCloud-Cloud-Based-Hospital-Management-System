from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime

from doctors.models import Doctor
from patients.models import Patient
from .models import Appointment


@login_required
def book_appointment(request, doctor_id):

    doctor = get_object_or_404(Doctor, id=doctor_id)

    # Get the logged-in patient's profile
    patient = get_object_or_404(Patient, user=request.user)

    if request.method == "POST":

        appointment_date = request.POST.get("appointment_date")
        appointment_time = request.POST.get("appointment_time")
        reason = request.POST.get("reason")

        # Prevent past date booking
        if appointment_date:
            selected_date = datetime.strptime(
                appointment_date,
                "%Y-%m-%d"
            ).date()

            if selected_date < timezone.localdate():
                messages.error(
                    request,
                    "You cannot book an appointment for a past date."
                )

                return render(
                    request,
                    "appointments/book_appointment.html",
                    {"doctor": doctor}
                )

        # Save appointment
        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            reason=reason,
        )

        messages.success(
            request,
            "Your appointment has been booked successfully!"
        )

        return redirect("appointments:my_appointments")

    return render(
        request,
        "appointments/book_appointment.html",
        {"doctor": doctor}
    )

@login_required
def my_appointments(request):
    patient = get_object_or_404(Patient, user=request.user)

    appointments = Appointment.objects.filter(
        patient=patient
    ).order_by("-appointment_date", "-appointment_time")

    return render(
        request,
        "appointments/my_appointments.html",
        {
            "appointments": appointments
        }
    )

@login_required
def cancel_appointment(request, appointment_id):

    patient = get_object_or_404(Patient, user=request.user)

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        patient=patient
    )

    if request.method == "POST":

        if appointment.status == "pending":
            appointment.status = "cancelled"
            appointment.save()

            messages.success(
                request,
                "Appointment cancelled successfully."
            )
        else:
            messages.error(
                request,
                "This appointment cannot be cancelled."
            )

    return redirect("appointments:my_appointments")