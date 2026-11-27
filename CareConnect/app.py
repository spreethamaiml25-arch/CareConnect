from datetime import date, datetime

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


# ---------------------------------------------------------------
# Sample (demonstration) medicine data. NOT real pharmacy stock.
# In Milestone 6 this will move into the SQLite database.
# ---------------------------------------------------------------
MEDICINES = [
    {"id": 1,  "name": "Paracetamol",     "strength": "500 mg",  "price": 25.00,  "stock": 120},
    {"id": 2,  "name": "Ibuprofen",       "strength": "400 mg",  "price": 40.00,  "stock": 85},
    {"id": 3,  "name": "Amoxicillin",     "strength": "250 mg",  "price": 95.00,  "stock": 14},
    {"id": 4,  "name": "Cetirizine",      "strength": "10 mg",   "price": 30.00,  "stock": 200},
    {"id": 5,  "name": "Azithromycin",    "strength": "500 mg",  "price": 120.00, "stock": 0},
    {"id": 6,  "name": "Pantoprazole",    "strength": "40 mg",   "price": 70.00,  "stock": 60},
    {"id": 7,  "name": "Metformin",       "strength": "500 mg",  "price": 45.00,  "stock": 9},
    {"id": 8,  "name": "Amlodipine",      "strength": "5 mg",    "price": 55.00,  "stock": 75},
    {"id": 9,  "name": "Omeprazole",      "strength": "20 mg",   "price": 50.00,  "stock": 0},
    {"id": 10, "name": "Vitamin C",       "strength": "500 mg",  "price": 35.00,  "stock": 150},
    {"id": 11, "name": "Cough Syrup",     "strength": "100 ml",  "price": 85.00,  "stock": 18},
    {"id": 12, "name": "ORS Powder",      "strength": "21.8 g",  "price": 20.00,  "stock": 300},
    {"id": 13, "name": "Diclofenac Gel",  "strength": "30 g",    "price": 110.00, "stock": 42},
    {"id": 14, "name": "Loratadine",      "strength": "10 mg",   "price": 38.00,  "stock": 0},
    {"id": 15, "name": "Aspirin",         "strength": "75 mg",   "price": 18.00,  "stock": 95},
]


def get_status(stock):
    """Turn a stock number into a status label and a CSS color class."""
    if stock == 0:
        return "Out of Stock", "out"
    elif stock <= 20:
        return "Low Stock", "low"
    else:
        return "In Stock", "in"


# Add a status to every medicine once, when the app starts
for med in MEDICINES:
    med["status"], med["status_class"] = get_status(med["stock"])


# ---------------------------------------------------------------
# Sample (demonstration) pharmacy data. All fictional.
# Distances are made-up values from a fictional demo location.
# The medicine names here must match the names in MEDICINES above.
# In Milestone 6 this will move into the SQLite database.
# ---------------------------------------------------------------
PHARMACIES = [
    {"id": 1, "name": "Sunrise Medicals", "address": "88 Station Road, Example Park",
     "distance": 3.1, "phone": "080-5550-0104", "is_open": True,
     "medicines": ["Ibuprofen", "Azithromycin", "Loratadine", "Paracetamol", "ORS Powder", "Metformin"]},

    {"id": 2, "name": "MediCare Plus", "address": "12 Lakeview Road, Demo Nagar",
     "distance": 0.8, "phone": "080-5550-0101", "is_open": True,
     "medicines": ["Paracetamol", "Ibuprofen", "Cetirizine", "ORS Powder", "Vitamin C", "Aspirin"]},

    {"id": 3, "name": "WellCare Drugstore", "address": "21 Temple Avenue, Mock Heights",
     "distance": 4.6, "phone": "080-5550-0105", "is_open": True,
     "medicines": ["Pantoprazole", "Amlodipine", "Cough Syrup", "Diclofenac Gel", "Vitamin C", "Aspirin"]},

    {"id": 4, "name": "HealthFirst Pharmacy", "address": "45 Garden Street, Sample Colony",
     "distance": 1.5, "phone": "080-5550-0102", "is_open": True,
     "medicines": ["Paracetamol", "Amoxicillin", "Pantoprazole", "Metformin", "Amlodipine", "Cough Syrup"]},

    {"id": 5, "name": "City Pharma Point", "address": "3 Park Lane, Dummy Town",
     "distance": 5.4, "phone": "080-5550-0106", "is_open": False,
     "medicines": ["Paracetamol", "Amoxicillin", "Ibuprofen", "Cetirizine", "Omeprazole"]},

    {"id": 6, "name": "GreenLeaf Chemist", "address": "7 Market Cross, Test Layout",
     "distance": 2.3, "phone": "080-5550-0103", "is_open": False,
     "medicines": ["Cetirizine", "Omeprazole", "Vitamin C", "Diclofenac Gel", "Aspirin"]},
]

# Add a status label to every pharmacy once, when the app starts
for pharmacy in PHARMACIES:
    if pharmacy["is_open"]:
        pharmacy["status"], pharmacy["status_class"] = "Open Now", "in"
    else:
        pharmacy["status"], pharmacy["status_class"] = "Closed", "out"


# ---------------------------------------------------------------
# Sample (demonstration) hospital data. All fictional.
# Bed numbers and "last updated" times are made up.
# NOT real hospital information and NOT for emergency decisions.
# In Milestone 6 this will move into the SQLite database.
# ---------------------------------------------------------------
HOSPITALS = [
    {"id": 1, "name": "Lakeview General Hospital", "address": "100 Lakeview Road, Demo Nagar",
     "area": "Demo Nagar", "icu_beds": 4, "general_beds": 32, "emergency": True,
     "phone": "080-5551-0201", "last_updated": "27 Nov 2026, 10:30 AM"},

    {"id": 2, "name": "Sunrise Multispeciality Hospital", "address": "56 Station Road, Example Park",
     "area": "Example Park", "icu_beds": 0, "general_beds": 12, "emergency": True,
     "phone": "080-5551-0202", "last_updated": "27 Nov 2026, 09:45 AM"},

    {"id": 3, "name": "GreenLeaf Care Centre", "address": "14 Garden Street, Sample Colony",
     "area": "Sample Colony", "icu_beds": 2, "general_beds": 3, "emergency": False,
     "phone": "080-5551-0203", "last_updated": "27 Nov 2026, 11:15 AM"},

    {"id": 4, "name": "City Heart & Trauma Institute", "address": "9 Park Lane, Mock Heights",
     "area": "Mock Heights", "icu_beds": 7, "general_beds": 48, "emergency": True,
     "phone": "080-5551-0204", "last_updated": "27 Nov 2026, 08:20 AM"},

    {"id": 5, "name": "Riverside Community Hospital", "address": "33 Temple Avenue, Demo Nagar",
     "area": "Demo Nagar", "icu_beds": 0, "general_beds": 0, "emergency": False,
     "phone": "080-5551-0205", "last_updated": "26 Nov 2026, 06:00 PM"},

    {"id": 6, "name": "Hillview Children's Hospital", "address": "71 Market Cross, Sample Colony",
     "area": "Sample Colony", "icu_beds": 3, "general_beds": 20, "emergency": True,
     "phone": "080-5551-0206", "last_updated": "27 Nov 2026, 10:05 AM"},
]


def get_hospital_status(icu_beds, general_beds):
    """Turn bed numbers into an overall status label and a CSS color class."""
    if icu_beds == 0 and general_beds == 0:
        return "Full", "out"
    elif icu_beds == 0 or general_beds <= 5:
        return "Limited", "low"
    else:
        return "Available", "in"


# Add a status to every hospital once, when the app starts
for hospital in HOSPITALS:
    hospital["status"], hospital["status_class"] = get_hospital_status(
        hospital["icu_beds"], hospital["general_beds"]
    )


# ---------------------------------------------------------------
# Sample (demonstration) wellness services. All fictional.
# Clinics, locations and prices are made up.
# In Milestone 6 this will move into the SQLite database.
# ---------------------------------------------------------------
SERVICES = [
    {"id": 1, "name": "Physiotherapy Session", "category": "Physiotherapy",
     "description": "Targeted exercises and hands-on therapy to help recovery from injuries, muscle pain and stiffness.",
     "provider": "Lakeview Physio Clinic", "location": "12 Lakeview Road, Demo Nagar",
     "duration": 45, "price": 600, "icon": "fa-person-walking"},

    {"id": 2, "name": "Chiropractic Spine Check", "category": "Chiropractic",
     "description": "A spine and joint assessment with gentle adjustments to ease back and neck discomfort.",
     "provider": "SpineWell Chiropractic", "location": "30 Garden Street, Sample Colony",
     "duration": 30, "price": 800, "icon": "fa-bone"},

    {"id": 3, "name": "Wellness Consultation", "category": "Consultation",
     "description": "A one-to-one chat about sleep, stress, activity and daily habits, with a simple wellness plan.",
     "provider": "HolisticLife Wellness Centre", "location": "5 Station Road, Example Park",
     "duration": 30, "price": 500, "icon": "fa-user-doctor"},

    {"id": 4, "name": "Deep Tissue Massage", "category": "Massage",
     "description": "A firm massage that works on deep muscle knots and long-term tension in the back and shoulders.",
     "provider": "Serene Touch Spa", "location": "18 Park Lane, Mock Heights",
     "duration": 60, "price": 1200, "icon": "fa-hands"},

    {"id": 5, "name": "Relaxation Massage", "category": "Relaxation",
     "description": "A calming full-body massage with soft pressure to reduce stress and help you unwind.",
     "provider": "Serene Touch Spa", "location": "18 Park Lane, Mock Heights",
     "duration": 45, "price": 900, "icon": "fa-spa"},

    {"id": 6, "name": "Posture Correction Therapy", "category": "Chiropractic",
     "description": "Exercises and alignment guidance for people who sit for long hours at a desk or computer.",
     "provider": "SpineWell Chiropractic", "location": "30 Garden Street, Sample Colony",
     "duration": 40, "price": 700, "icon": "fa-person"},
]

# Time slots shown in the booking form
TIME_SLOTS = ["09:00 AM", "10:00 AM", "11:00 AM", "12:00 PM",
              "02:00 PM", "03:00 PM", "04:00 PM", "05:00 PM"]

# Submitted appointments are kept in this list for now (lost on restart).
# In Milestone 6 they will be stored permanently in SQLite.
APPOINTMENTS = []


def find_service(service_id):
    """Return the service with this id, or None if it doesn't exist."""
    try:
        service_id = int(service_id)
    except (TypeError, ValueError):
        return None
    for service in SERVICES:
        if service["id"] == service_id:
            return service
    return None


@app.route("/")
def index():
    return render_template("index.html")


# The homepage search bar sends the user to the right page.
@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "medicines")

    pages = {
        "medicines": "medicines",
        "pharmacies": "pharmacies",
        "hospitals": "hospitals",
    }
    # If the category is unknown, fall back to medicines
    endpoint = pages.get(category, "medicines")
    return redirect(url_for(endpoint, q=query))


# ---- Milestone 2: Medicine inventory ----

@app.route("/medicines")
def medicines():
    # Read what the user typed/selected (from the URL)
    query = request.args.get("q", "").strip()
    availability = request.args.get("availability", "all")
    sort = request.args.get("sort", "default")

    results = MEDICINES

    # 1. Search by name (ignores upper/lower case)
    if query:
        results = [m for m in results if query.lower() in m["name"].lower()]

    # 2. Filter by availability
    if availability == "in_stock":
        results = [m for m in results if m["status"] == "In Stock"]
    elif availability == "low_stock":
        results = [m for m in results if m["status"] == "Low Stock"]
    elif availability == "out_of_stock":
        results = [m for m in results if m["status"] == "Out of Stock"]

    # 3. Sort by price
    if sort == "price_low":
        results = sorted(results, key=lambda m: m["price"])
    elif sort == "price_high":
        results = sorted(results, key=lambda m: m["price"], reverse=True)

    return render_template(
        "medicines.html",
        medicines=results,
        total=len(MEDICINES),
        query=query,
        availability=availability,
        sort=sort,
    )


# ---- Milestone 3: Nearby pharmacies ----

@app.route("/pharmacies")
def pharmacies():
    # Read what the user typed/selected (from the URL)
    query = request.args.get("q", "").strip()
    medicine = request.args.get("medicine", "all")
    sort = request.args.get("sort", "default")

    results = PHARMACIES

    # 1. Search by pharmacy name (ignores upper/lower case)
    if query:
        results = [p for p in results if query.lower() in p["name"].lower()]

    # 2. Keep only pharmacies that have the chosen medicine
    if medicine != "all":
        results = [p for p in results if medicine in p["medicines"]]

    # 3. Sort by distance (nearest first)
    if sort == "distance":
        results = sorted(results, key=lambda p: p["distance"])

    # Names for the medicine dropdown, in A-Z order
    medicine_names = sorted(m["name"] for m in MEDICINES)

    return render_template(
        "pharmacies.html",
        pharmacies=results,
        total=len(PHARMACIES),
        medicine_names=medicine_names,
        query=query,
        medicine=medicine,
        sort=sort,
    )


# ---- Milestone 4: Hospital availability ----

@app.route("/hospitals")
def hospitals():
    # Read what the user typed/selected (from the URL)
    query = request.args.get("q", "").strip()
    availability = request.args.get("availability", "all")
    area = request.args.get("area", "all")

    results = HOSPITALS

    # 1. Search by hospital name (ignores upper/lower case)
    if query:
        results = [h for h in results if query.lower() in h["name"].lower()]

    # 2. Filter by availability
    if availability == "icu":
        results = [h for h in results if h["icu_beds"] > 0]
    elif availability == "general":
        results = [h for h in results if h["general_beds"] > 0]
    elif availability == "emergency":
        results = [h for h in results if h["emergency"]]
    elif availability == "full":
        results = [h for h in results if h["status"] == "Full"]

    # 3. Filter by area
    if area != "all":
        results = [h for h in results if h["area"] == area]

    # Areas for the dropdown, A-Z, with no repeats
    areas = sorted(set(h["area"] for h in HOSPITALS))

    return render_template(
        "hospitals.html",
        hospitals=results,
        total=len(HOSPITALS),
        areas=areas,
        query=query,
        availability=availability,
        area=area,
    )


# ---- Milestone 5: Wellness services and appointments ----

@app.route("/wellness")
def wellness():
    return render_template("wellness.html", services=SERVICES)


@app.route("/appointments", methods=["GET", "POST"])
def appointments():
    errors = []

    # Empty form. If we came from a "Book appointment" button,
    # the service id is in the URL, so that service is pre-selected.
    form = {"name": "", "phone": "", "service": request.args.get("service", ""),
            "date": "", "time": ""}

    if request.method == "POST":
        # Read what the user typed into the form
        form = {
            "name": request.form.get("name", "").strip(),
            "phone": request.form.get("phone", "").strip(),
            "service": request.form.get("service", ""),
            "date": request.form.get("date", "").strip(),
            "time": request.form.get("time", ""),
        }

        # ---- Validation: collect every problem in the errors list ----
        if len(form["name"]) < 2:
            errors.append("Please enter your full name (at least 2 characters).")

        if not (form["phone"].isdigit() and len(form["phone"]) == 10):
            errors.append("Phone number must be exactly 10 digits.")

        service = find_service(form["service"])
        if service is None:
            errors.append("Please select a service.")

        chosen_date = None
        try:
            chosen_date = datetime.strptime(form["date"], "%Y-%m-%d").date()
        except ValueError:
            errors.append("Please choose a valid date.")
        else:
            if chosen_date < date.today():
                errors.append("The appointment date cannot be in the past.")

        if form["time"] not in TIME_SLOTS:
            errors.append("Please choose a time slot.")

        # ---- No problems: save the appointment ----
        if not errors:
            new_id = len(APPOINTMENTS) + 1
            appointment = {
                "id": new_id,
                "reference": "CC-" + str(new_id).zfill(4),
                "name": form["name"],
                "phone": form["phone"],
                "service_id": service["id"],
                "service_name": service["name"],
                "date": form["date"],
                "date_display": chosen_date.strftime("%d %b %Y"),
                "time": form["time"],
                "status": "Pending",
            }
            APPOINTMENTS.append(appointment)

            # Redirect so refreshing the page doesn't book it twice
            return redirect(url_for("appointments", booked=new_id))

    # If we were just redirected after booking, find that appointment
    confirmation = None
    booked = request.args.get("booked", "")
    if booked.isdigit():
        for a in APPOINTMENTS:
            if a["id"] == int(booked):
                confirmation = a

    return render_template(
        "appointments.html",
        services=SERVICES,
        time_slots=TIME_SLOTS,
        form=form,
        errors=errors,
        confirmation=confirmation,
        today=date.today().isoformat(),
    )


# ---- Placeholder pages (each will be replaced in a later milestone) ----

@app.route("/admin")
def admin():
    return render_template("coming_soon.html", title="Admin Dashboard",
                           milestone=7, icon="fa-user-shield")


# Friendly error page instead of a raw error
@app.errorhandler(404)
def page_not_found(error):
    return render_template("coming_soon.html", title="Page not found",
                           milestone=None, icon="fa-circle-question"), 404


if __name__ == "__main__":
    app.run(debug=True)