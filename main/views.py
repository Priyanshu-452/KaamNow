from ml.recommendation import recommend_workers
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from main.chatbot_service import get_chatbot_response
from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password
from datetime import datetime
from django.utils import timezone
from decimal import Decimal, InvalidOperation

from .models import User, Customer, Worker, Booking

def home(request):
    return render(request,"home.html")

def about(request):
    return render(request,"about.html")

def signup(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")
        account_type = request.POST.get("account_type")

        if User.objects.filter(email=email).exists():
            return render(request,"signup.html",{"error":"Email already registered."})

        user = User.objects.create(
            fullname=fullname,
            email=email,
            mobile=mobile,
            password=make_password(password),
            account_type=account_type
        )

        request.session["user_id"] = user.id

        if account_type == "Worker":
            return redirect("worker_registration")

        if account_type == "Customer":
            Customer.objects.get_or_create(user=user)
            return redirect("customer_dashboard")

        return redirect("home")

    return render(request,"signup.html")

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = User.objects.filter(email=email).first()

        if user and check_password(password,user.password):
            request.session["user_id"] = user.id

            if user.account_type == "Worker":
                return redirect("worker_dashboard")

            return redirect("customer_dashboard")

        return render(request,"login.html",{"error":"Invalid email or password."})

    return render(request,"login.html")

def logout_view(request):
    request.session.flush()
    return redirect("home")

def worker_registration(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("signup")

    user = User.objects.filter(id=user_id).first()

    if not user:
        return redirect("signup")

    if request.method == "POST":
        skill = request.POST.get("skill")
        experience = request.POST.get("experience")
        location = request.POST.get("location")
        rate = request.POST.get("rate")

        Worker.objects.update_or_create(
            user=user,
            defaults={
                "skill": skill,
                "experience": experience,
                "location": location,
                "rate": rate if rate else 0
            }
        )

        return redirect("worker_dashboard")

    return render(request,"worker-registration.html")

def customer_dashboard(request):
    user_id = request.session.get("user_id")
    user = None

    if user_id:
        user = User.objects.filter(id=user_id).first()

    return render(request,"customer-dashboard.html",{"user": user})

def worker_dashboard(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    user = User.objects.filter(id=user_id).first()
    worker = Worker.objects.filter(user_id=user_id).first()

    return render(request,"worker-dashboard.html",{"user": user,"worker": worker})

def worker_profile(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    user = User.objects.filter(id=user_id).first()

    if not user:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    return render(request,"worker-profile.html",{"user": user,"worker": worker})

def profile(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    user = User.objects.filter(id=user_id).first()

    if not user:
        return redirect("login")

    worker = Worker.objects.filter(user=user).first()

    return render(request,"profile.html",{"user": user,"worker": worker})


def find_worker(request):

    workers = Worker.objects.select_related("user").filter(
        available=True
    )

    skill = request.GET.get("skill", "").strip()
    location = request.GET.get("location", "").strip()
    budget = request.GET.get("budget", "").strip()

    if skill and budget:

        recommended = recommend_workers(
            skill,
            location,
            float(budget)
        )

        recommended_names = recommended["name"].tolist()

        workers = workers.filter(
            user__fullname__in=recommended_names
        )

        workers = sorted(
            workers,
            key=lambda worker: recommended_names.index(
                worker.user.fullname
            )
        )

    else:

        if skill:
            workers = workers.filter(skill__icontains=skill)

        if location:
            workers = workers.filter(location__icontains=location)

    return render(
        request,
        "find-worker.html",
        {
            "workers": workers,
            "skill": skill,
            "location": location,
            "budget": budget
        }
    )

def worker_details(request):
    worker_id = request.GET.get("worker_id")
    worker = None

    if worker_id:
        worker = Worker.objects.filter(id=worker_id).select_related("user").first()

    return render(request,"worker-details.html",{"worker": worker})

def admin_dashboard(request):
    total_users = User.objects.count()
    total_workers = Worker.objects.count()
    total_bookings = Booking.objects.count()

    return render(request,"admin-dashboard.html",{"total_users": total_users,"total_workers": total_workers,"total_bookings": total_bookings})

def admin_users(request):
    users = User.objects.filter(account_type="Customer").order_by("-id")
    return render(request,"admin-users.html",{"users": users})

def admin_workers(request):
    workers = Worker.objects.select_related("user").all().order_by("-id")
    return render(request,"admin-workers.html",{"workers": workers})

def admin_bookings(request):
    bookings = Booking.objects.select_related("customer","worker","worker__user").all().order_by("-id")
    return render(request,"admin-bookings.html",{"bookings": bookings})

def admin_complaints(request):
    return render(request,"admin-complaints.html")

def availability(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return redirect("worker_registration")

    if request.method == "POST":
        status = request.POST.get("status")
        location = request.POST.get("location")

        if status == "Online":
            worker.available = True
        else:
            worker.available = False

        if location:
            worker.location = location

        worker.save()
        return redirect("worker_dashboard")

    return render(request,"availability.html",{"worker": worker})

def available_jobs(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return redirect("worker_registration")

    bookings = Booking.objects.filter(
        worker=worker,
        status__in=["Pending", "Paid", "Accepted"]
    ).select_related("customer").order_by("-id")

    return render(
        request,
        "available-jobs.html",
        {
            "bookings": bookings,
            "worker": worker
        }
    )
def accept_job(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return redirect("worker_registration")

    if request.method == "POST":
        booking_id = request.POST.get("booking_id")

        booking_obj = Booking.objects.filter(
            id=booking_id,
            worker=worker,
            status__in=["Pending", "Paid", "Accepted"]
        ).first()

        if booking_obj:
            booking_obj.status = "Accepted"
            booking_obj.save(update_fields=["status"])
    return redirect("available_jobs")
def reject_job(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return redirect("worker_registration")

    if request.method == "POST":
        booking_id = request.POST.get("booking_id")

        booking_obj = Booking.objects.filter(
            id=booking_id,
            worker=worker,
            status__in=["Pending", "Paid", "Accepted"]
        ).first()

        if booking_obj:
            booking_obj.status = "Rejected"
            booking_obj.save(update_fields=["status"])

    return redirect("available_jobs")
def job_details(request):
    booking_id = request.GET.get("booking_id")
    booking_obj = None

    if booking_id:
        booking_obj = Booking.objects.filter(id=booking_id).select_related("customer","worker","worker__user").first()

    return render(request,"job-details.html",{"booking": booking_obj})

def booking(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    if request.method == "POST":
        worker_id = request.POST.get("worker_id")
        worker = Worker.objects.filter(id=worker_id).select_related("user").first()

        if not worker:
            return render(request,"booking.html",{"error": "Worker not found."})

        work = request.POST.get("work")
        location = request.POST.get("location")
        booking_date = request.POST.get("booking_date")
        booking_time = request.POST.get("booking_time")
        budget = request.POST.get("budget")
        workers_required = request.POST.get("workers_required") or 1

        try:
            booking_date = datetime.strptime(booking_date,"%Y-%m-%d").date()
        except (ValueError,TypeError):
            return render(request,"booking.html",{"worker": worker,"error": "Please select a valid booking date."})

        booking_obj = Booking.objects.create(
            customer_id=user_id,
            worker=worker,
            work=work,
            location=location,
            booking_date=booking_date,
            booking_time=booking_time,
            budget=budget,
            workers_required=workers_required,
            status="Pending"
        )

        request.session["payment_booking_id"] = booking_obj.id
        return redirect("payment")

    worker_id = request.GET.get("worker_id")
    worker = None

    if worker_id:
        worker = Worker.objects.filter(id=worker_id).select_related("user").first()

    return render(request,"booking.html",{"worker": worker})

def booking_history(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    bookings = Booking.objects.filter(customer_id=user_id).select_related("worker","worker__user").order_by("-id")

    return render(request,"booking-history.html",{"bookings": bookings})

def my_jobs(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return redirect("worker_registration")

    bookings = Booking.objects.filter(
        worker=worker,
        status__in=["Paid", "Accepted", "In Progress", "Completed"]
    ).select_related("customer").order_by("-id")

    return render(
        request,
        "my-jobs.html",
        {
            "bookings": bookings,
            "worker": worker
        }
    )

# =========================
# START WORKER JOURNEY
# =========================

def start_journey(request):

    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return redirect("worker_registration")

    if request.method == "POST":

        booking_id = request.POST.get("booking_id")

        booking_obj = Booking.objects.filter(
            id=booking_id,
            worker=worker,
            status__in=["Paid", "Accepted"]
        ).first()

        if booking_obj:

            booking_obj.journey_started = True
            booking_obj.journey_started_at = timezone.now()
            booking_obj.status = "In Progress"

            booking_obj.save()

        else:
            print("Booking not found or status is not valid.")

    return redirect("my_jobs")
# =========================
# UPDATE WORKER LIVE LOCATION
# =========================

def update_worker_location(request):

    if request.method != "POST":
        return JsonResponse({
            "error": "Only POST method is allowed."
        }, status=405)

    user_id = request.session.get("user_id")

    if not user_id:
        return JsonResponse({
            "error": "Please login."
        }, status=401)

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return JsonResponse({
            "error": "Worker not found."
        }, status=404)

    try:
        data = json.loads(request.body)

        booking_id = data.get("booking_id")
        latitude = Decimal(str(data.get("latitude")))
        longitude = Decimal(str(data.get("longitude")))

        if not (-90 <= latitude <= 90):
            raise ValueError("Invalid latitude.")

        if not (-180 <= longitude <= 180):
            raise ValueError("Invalid longitude.")

    except (ValueError, TypeError, InvalidOperation, json.JSONDecodeError):
        return JsonResponse({
            "error": "Invalid location data."
        }, status=400)

    booking_obj = Booking.objects.filter(
        id=booking_id,
        worker=worker,
        journey_started=True,
        status="In Progress"
    ).first()

    if not booking_obj:
        return JsonResponse({
            "error": "Active journey not found."
        }, status=404)

    booking_obj.worker_latitude = latitude
    booking_obj.worker_longitude = longitude
    booking_obj.last_location_update = timezone.now()

    booking_obj.save(update_fields=[
        "worker_latitude",
        "worker_longitude",
        "last_location_update"
    ])

    return JsonResponse({
        "success": True,
        "message": "Location updated successfully."
    })  
# =========================
# GET WORKER LIVE LOCATION
# =========================

def get_worker_location(request):

    user_id = request.session.get("user_id")

    if not user_id:
        return JsonResponse({"error": "Please login."}, status=401)

    booking_id = request.GET.get("booking_id")

    booking_obj = Booking.objects.filter(
        id=booking_id,
        customer_id=user_id,
        status="In Progress",
        journey_started=True
    ).first()

    if not booking_obj:
        return JsonResponse({"error": "Active booking not found."}, status=404)

    if booking_obj.worker_latitude is None or booking_obj.worker_longitude is None:
        return JsonResponse({"error": "Worker location not available yet."}, status=404)

    return JsonResponse({
        "success": True,
        "latitude": float(booking_obj.worker_latitude),
        "longitude": float(booking_obj.worker_longitude),
        "last_updated": booking_obj.last_location_update.isoformat()
        if booking_obj.last_location_update else None
    })    
# =========================
# COMPLETE JOB
# =========================

def complete_job(request):

    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()

    if not worker:
        return redirect("worker_registration")

    if request.method == "POST":

        booking_id = request.POST.get("booking_id")

        booking_obj = Booking.objects.filter(
            id=booking_id,
            worker=worker,
            status="In Progress"
        ).first()

        if booking_obj:
            booking_obj.status = "Completed"
            booking_obj.journey_started = False

            booking_obj.save(update_fields=[
                "status",
                "journey_started"
            ])

    return redirect("my_jobs")
    
def chat(request):
    return render(request,"chat.html")

def notifications(request):
    return render(request,"notifications.html")

def review(request):
    if request.method == "POST":
        return redirect("booking_history")

    return render(request,"review.html")

def payment(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    booking_id = request.GET.get("booking_id")

    if not booking_id:
        booking_id = request.session.get("payment_booking_id")

    if not booking_id:
        return redirect("booking_history")

    booking_obj = Booking.objects.filter(
        id=booking_id,
        customer_id=user_id
    ).select_related("worker","worker__user").first()

    if not booking_obj:
        return redirect("booking_history")

    if request.method == "POST":
        booking_obj.status = "Paid"
        booking_obj.save(update_fields=["status"])
        request.session.pop("payment_booking_id",None)
        return redirect("booking_history")

    return render(request,"payment.html",{"booking": booking_obj})

def earnings(request):
    user_id = request.session.get("user_id")

    if not user_id:
        return redirect("login")

    worker = Worker.objects.filter(user_id=user_id).first()
    total_earnings = 0
    completed_jobs = 0

    if worker:
        completed_bookings = Booking.objects.filter(worker=worker,status="Completed")
        completed_jobs = completed_bookings.count()

        for job in completed_bookings:
            if job.budget:
                total_earnings += job.budget

    return render(request,"earnings.html",{"worker": worker,"total_earnings": total_earnings,"completed_jobs": completed_jobs})
    

@csrf_exempt
def chatbot_api(request):

    if request.method == "POST":

        try:
            data = json.loads(request.body)

            user_message = data.get("message", "")
            history = data.get("history", [])
            if not isinstance(history, list):
                return JsonResponse({
                   "error": "Invalid chat history."
                }, status=400)

            if not isinstance(user_message, str) or not user_message.strip():
                return JsonResponse({
                    "error": "Message cannot be empty."
                }, status=400)

            response = get_chatbot_response(
                user_message,
                history
            )

            return JsonResponse({
                "response": response
            })

        except Exception as e:
            return JsonResponse({
                "error": str(e)
            }, status=500)

    return JsonResponse({
        "error": "Only POST method is allowed."
    }, status=405)
    