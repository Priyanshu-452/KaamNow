
// KaamNow JavaScript
document.addEventListener("DOMContentLoaded", function () {
    console.log("KaamNow website loaded successfully.");
});

// ACCEPT JOB
function acceptJob() {
    alert("Job accepted successfully!");
}

// REJECT JOB
function rejectJob() {
    alert("Job rejected.");
}

// BOOK WORKER
function bookWorker() {
    alert("Worker booking request sent successfully!");
}

// PAYMENT
function makePayment() {
    alert("Payment successful!");
}

// LOGOUT
function logout() {
    alert("You have been logged out.");
    window.location.href = "/";
}

// SHOW LOCATION
function showLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function (position) {
                alert(
                    "Your location:\nLatitude: " +
                    position.coords.latitude +
                    "\nLongitude: " +
                    position.coords.longitude
                );
            },
            function () {
                alert("Unable to get your location.");
            }
        );
    } else {
        alert("Location is not supported by this browser.");
    }
}

// KAAMNOW AI CHATBOT
document.addEventListener("DOMContentLoaded", function () {
    const toggleButton = document.getElementById("chatbot-toggle");
    const closeButton = document.getElementById("chatbot-close");
    const chatbotBox = document.getElementById("chatbot-box");
    const sendButton = document.getElementById("chatbot-send");
    const input = document.getElementById("chatbot-input");
    const messages = document.getElementById("chatbot-messages");

    if (!toggleButton || !closeButton || !chatbotBox ||
        !sendButton || !input || !messages) {
        return;
    }

    let chatHistory = [];

    // AUTO SCROLL TO LATEST MESSAGE
    function scrollToBottom() {
        setTimeout(function () {
            messages.scrollTop = messages.scrollHeight;

            if (messages.lastElementChild) {
                messages.lastElementChild.scrollIntoView({
                    behavior: "smooth",
                    block: "end"
                });
            }
        }, 100);
    }

    // OPEN CHATBOT
    toggleButton.addEventListener("click", function () {
        chatbotBox.style.display = "flex";
        toggleButton.style.display = "none";
        scrollToBottom();
    });

    // CLOSE CHATBOT
    closeButton.addEventListener("click", function () {
        chatbotBox.style.display = "none";
        toggleButton.style.display = "block";
    });

    // SEND MESSAGE
    async function sendMessage() {
        const userMessage = input.value.trim();

        if (userMessage === "") {
            return;
        }

        const userDiv = document.createElement("div");
        userDiv.className = "user-message";
        userDiv.textContent = userMessage;
        messages.appendChild(userDiv);

        input.value = "";

        const loadingDiv = document.createElement("div");
        loadingDiv.className = "bot-message";
        loadingDiv.textContent = "Typing...";
        messages.appendChild(loadingDiv);

        scrollToBottom();

        try {
            const response = await fetch("/chatbot-api/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    message: userMessage,
                    history: chatHistory
                })
            });

            const data = await response.json();

            loadingDiv.remove();

            if (!response.ok) {
                throw new Error(data.error || "Something went wrong.");
            }

            const botDiv = document.createElement("div");
            botDiv.className = "bot-message";
            botDiv.textContent = data.response;
            messages.appendChild(botDiv);

            chatHistory.push(
                { role: "user", content: userMessage },
                { role: "assistant", content: data.response }
            );

            scrollToBottom();

        } catch (error) {
            loadingDiv.textContent = "Error: " + error.message;
            scrollToBottom();
        }
    }

    sendButton.addEventListener("click", sendMessage);

    input.addEventListener("keypress", function (event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    });
});

// KAAMNOW LANGUAGE SYSTEM
const translations = {
    en: {
        home: "Home",
        about: "About",
        register: "Register",
        login: "Login",
        dashboard: "Dashboard",
        bookings: "Bookings",
        chat: "Chat",
        jobs: "Jobs",
        available_jobs: "Available Jobs",
        my_jobs: "My Jobs",
        earnings: "Earnings",
        availability: "Availability",
        profile: "Profile",
        users: "Users",
        workers: "Workers",
        complaints: "Complaints",
        website: "Website",

        chatbot_title: "KaamNow AI Assistant",
        chatbot_welcome: "Hello! Welcome to KaamNow. How can I help you?",
        chatbot_placeholder: "Ask something...",
        send: "Send",

        hero_title: "Find Trusted Workers Near You",
        hero_description: "KaamNow connects customers with nearby workers according to work requirement, location, budget and preferred time.",
        find_worker: "Find a Worker",

        services_title: "Our Services",
        plumber: "Plumber",
        plumber_desc: "Find nearby plumbers for your work.",
        electrician: "Electrician",
        electrician_desc: "Book skilled electricians near you.",
        carpenter: "Carpenter",
        carpenter_desc: "Find experienced carpenters.",
        painter: "Painter",
        painter_desc: "Hire painters for your requirements.",

        how_title: "How It Works",
        step1_title: "1. Register",
        step1_desc: "Create your KaamNow account.",
        step2_title: "2. Find Worker",
        step2_desc: "Select your required service.",
        step3_title: "3. Book",
        step3_desc: "Choose a worker and book the service.",
        step4_title: "4. Complete Work",
        step4_desc: "Get your work completed safely.",

        about_title: "About KaamNow",
        about_p1: "KaamNow is an on-demand labour and service platform.",
        about_p2: "We connect customers with skilled workers.",
        about_p3: "Customers can find workers according to their requirements.",
        about_p4: "Our goal is to make local services easy and convenient.",

        login_title: "Login",
        signup_title: "Create Account",
        fullname: "Full Name",
        name: "Name",
        email: "Email",
        mobile: "Mobile",
        password: "Password",
        register_as: "Register As",
        select_account: "Select Account Type",
        customer: "Customer",
        worker: "Worker",
        signup_button: "Sign Up",
        no_account: "Don't have an account?",
        already_account: "Already have an account?",
        fullname_placeholder: "Enter your full name",
        email_placeholder: "Enter your email",
        mobile_placeholder: "Enter your mobile number",
        password_placeholder: "Enter your password",
        create_password_placeholder: "Create password",

        customer_dashboard: "Customer Dashboard",
        customer_dashboard_desc: "Manage your services and bookings.",
        find_worker_desc: "Find skilled workers near you.",
        my_bookings: "My Bookings",
        my_bookings_desc: "View your current bookings.",
        booking_history: "Booking History",
        chat_desc: "Communicate with workers.",
        open_chat: "Open Chat",
        home_desc: "Return to the home page.",
        go_home: "Go Home",

        available_workers: "Available Workers",
        work_skill: "Work Skill",
        location: "Location",
        search_worker: "Search Worker",
        skill: "Skill",
        experience: "Experience",
        rate: "Rate",
        available: "Available",
        book_worker: "Book Worker",
        no_workers_found: "No Workers Found",
        no_matching_worker: "No matching workers found.",
        no_workers_currently: "No workers are currently available.",
        skill_placeholder: "Enter required skill",
        location_placeholder: "Enter your location",

        worker_details: "Worker Details",
        work_required: "Work Required",
        work_location: "Work Location",
        booking_date: "Booking Date",
        booking_time: "Booking Time",
        budget: "Budget",
        number_of_workers: "Number of Workers",
        confirm_booking: "Confirm Booking",
        worker_not_selected: "Worker Not Selected",
        select_worker_message: "Please select a worker first.",
        work_placeholder: "Enter required work",
        work_location_placeholder: "Enter work location",
        budget_placeholder: "Enter your budget",
        date: "Date",
        time: "Time",
        workers_required: "Workers Required",
        status: "Status",

        my_booking_history: "My Booking History",
        accepted: "Accepted",
        paid: "Paid",
        pending: "Pending",
        rejected: "Rejected",
        pay_now: "Pay Now",
        payment: "Payment",
        payment_completed: "Payment Completed",
        no_bookings: "No Bookings Found",
        booking_history_message: "Your booking history will appear here.",

        make_payment: "Make Payment",
        work: "Work",
        amount: "Amount",
        payment_method: "Payment Method",
        select_payment_method: "Select Payment Method",
        online_payment: "Online Payment",
        cash: "Cash",
        upi_id: "UPI ID",
        example: "Example",
        card_details: "Card Details",
        you_selected: "You Selected",
        cash_payment: "Cash Payment",
        cash_payment_message: "Please pay the worker directly in cash.",
        pay: "Pay",
        booking_not_found: "Booking Not Found",
        valid_booking_message: "Please select a valid booking.",
        upi_placeholder: "Enter UPI ID",
        card_number_placeholder: "Enter card number",
        card_name_placeholder: "Enter card holder name",
        expiry_placeholder: "MM/YY",
        cvv_placeholder: "Enter CVV",

        review_worker: "Review Worker",
        rating: "Rating",
        select_rating: "Select Rating",
        excellent: "Excellent",
        very_good: "Very Good",
        good: "Good",
        average: "Average",
        poor: "Poor",
        your_review: "Your Review",
        submit_review: "Submit Review",
        review_placeholder: "Write your review here...",

        worker_dashboard: "Worker Dashboard",
        welcome: "Welcome",
        worker_welcome: "Welcome to your worker dashboard.",
        available_jobs_desc: "View available work requests.",
        view_jobs: "View Jobs",
        my_jobs_desc: "View your assigned jobs.",
        earnings_desc: "Check your total earnings.",
        view_earnings: "View Earnings",
        availability_desc: "Manage your availability.",
        manage_availability: "Manage Availability",
        profile_desc: "View your profile details.",
        view_profile: "View Profile",
        logout: "Logout",

        worker_registration: "Worker Registration",
        select_skill: "Select Skill",
        select_work: "Select Work",
        labour: "Labour",
        cleaner: "Cleaner",
        experience_placeholder: "Enter experience",
        rate_placeholder: "Enter your rate",
        already_registered: "Already Registered?",

        worker_profile: "Worker Profile",
        offline: "Offline",
        worker_profile_not_found: "Worker Profile Not Found",
        complete_registration_message: "Please complete your worker registration.",

        view_job_details: "View Job Details",
        accept_job: "Accept Job",
        reject_job: "Reject Job",
        no_jobs_available: "No Jobs Available",
        no_jobs_message: "There are currently no available jobs.",

        no_jobs_found: "No Jobs Found",
        assigned_jobs_message: "Your assigned jobs will appear here.",

        availability_status: "Availability Status",
        online: "Online",
        current_location: "Current Location",
        available_from: "Available From",
        available_until: "Available Until",
        available_days: "Available Days",
        monday: "Monday",
        tuesday: "Tuesday",
        wednesday: "Wednesday",
        thursday: "Thursday",
        friday: "Friday",
        saturday: "Saturday",
        sunday: "Sunday",
        save_availability: "Save Availability",
        current_location_placeholder: "Enter your current location",

        my_earnings: "My Earnings",
        total_earnings: "Total Earnings",
        completed_jobs: "Completed Jobs",
        this_month: "This Month",
        earnings_history: "Earnings History",
        earnings_message: "Your earnings details will appear here.",

        job_details: "Job Details",
        job_not_found: "Job Not Found",
        job_not_found_message: "The requested job details are not available.",
        back_to_available_jobs: "Back to Available Jobs",

        chat_welcome: "Welcome! You can communicate with the worker here.",
        message: "Message",
        type_message_placeholder: "Type your message",
        send_message: "Send Message",

        my_profile: "My Profile",
        account_type: "Account Type",
        profile_not_available: "Profile Not Available",
        login_to_view_profile: "Please login to view your profile.",

        notifications: "Notifications",
        welcome_to_kaamnow: "Welcome to KaamNow",
        notifications_appear: "Your notifications will appear here.",
        booking_updates: "Booking Updates",
        booking_updates_message: "You will receive booking updates here.",

        admin_dashboard: "Admin Dashboard",
        admin_dashboard_desc: "Manage KaamNow users, workers and bookings.",
        manage_customers: "Manage registered customers.",
        manage_workers: "Manage registered workers.",
        manage_bookings: "Manage customer bookings.",
        manage_complaints: "Manage customer complaints.",
        view_users: "View Users",
        view_workers: "View Workers",
        view_bookings: "View Bookings",
        view_complaints: "View Complaints",
        admin_footer: "© 2026 KaamNow Admin",

        registered_customers: "Registered Customers",
        id: "ID",
        full_name: "Full Name",
        no_customers_found: "No Customers Found",
        no_customer_registered: "No customer has registered yet.",

        registered_workers: "Registered Workers",
        no_worker_registered: "No worker has completed registration yet.",

        all_bookings: "All Bookings",
        no_bookings_found: "No Bookings Found",
        no_bookings_message: "There are currently no bookings in the system.",

        no_complaints_found: "No Complaints Found",
        complaint_management_message: "Complaint management will be available here.",

        years: "Years",
        price: "Price",
        day: "Day",
        away: "Away",
        footer: "© 2026 KaamNow. All Rights Reserved."
    },

    hi: {
        home: "होम",
        about: "हमारे बारे में",
        register: "रजिस्टर करें",
        login: "लॉगिन",
        dashboard: "डैशबोर्ड",
        bookings: "बुकिंग",
        chat: "चैट",
        jobs: "काम",
        available_jobs: "उपलब्ध काम",
        my_jobs: "मेरे काम",
        earnings: "कमाई",
        availability: "उपलब्धता",
        profile: "प्रोफाइल",
        users: "यूजर्स",
        workers: "कामगार",
        complaints: "शिकायतें",
        website: "वेबसाइट",

        chatbot_title: "KaamNow AI सहायक",
        chatbot_welcome: "नमस्ते! KaamNow में आपका स्वागत है। मैं आपकी क्या मदद कर सकता हूँ?",
        chatbot_placeholder: "कुछ पूछें...",
        send: "भेजें",

        hero_title: "अपने आस-पास भरोसेमंद कामगार खोजें",
        hero_description: "KaamNow ग्राहकों को उनकी काम की जरूरत, स्थान, बजट और पसंदीदा समय के अनुसार नजदीकी कामगारों से जोड़ता है।",
        find_worker: "कामगार खोजें",

        services_title: "हमारी सेवाएँ",
        plumber: "प्लंबर",
        plumber_desc: "अपने काम के लिए नजदीकी प्लंबर खोजें।",
        electrician: "इलेक्ट्रीशियन",
        electrician_desc: "अपने पास कुशल इलेक्ट्रीशियन बुक करें।",
        carpenter: "बढ़ई",
        carpenter_desc: "अनुभवी बढ़ई खोजें।",
        painter: "पेंटर",
        painter_desc: "अपने काम के लिए पेंटर बुक करें।",

        how_title: "यह कैसे काम करता है",
        step1_title: "1. रजिस्टर करें",
        step1_desc: "अपना KaamNow अकाउंट बनाएं।",
        step2_title: "2. कामगार खोजें",
        step2_desc: "अपनी जरूरत की सेवा चुनें।",
        step3_title: "3. बुक करें",
        step3_desc: "कामगार चुनें और सेवा बुक करें।",
        step4_title: "4. काम पूरा करें",
        step4_desc: "अपना काम सुरक्षित रूप से पूरा करवाएं।",

        about_title: "KaamNow के बारे में",
        about_p1: "KaamNow एक ऑन-डिमांड श्रमिक और सेवा प्लेटफॉर्म है।",
        about_p2: "हम ग्राहकों को कुशल कामगारों से जोड़ते हैं।",
        about_p3: "ग्राहक अपनी जरूरत के अनुसार कामगार खोज सकते हैं।",
        about_p4: "हमारा उद्देश्य स्थानीय सेवाओं को आसान और सुविधाजनक बनाना है।",

        login_title: "लॉगिन",
        signup_title: "अकाउंट बनाएं",
        fullname: "पूरा नाम",
        name: "नाम",
        email: "ईमेल",
        mobile: "मोबाइल",
        password: "पासवर्ड",
        register_as: "किस रूप में रजिस्टर करें",
        select_account: "अकाउंट का प्रकार चुनें",
        customer: "ग्राहक",
        worker: "कामगार",
        signup_button: "साइन अप करें",
        no_account: "क्या आपका अकाउंट नहीं है?",
        already_account: "क्या आपका पहले से अकाउंट है?",
        fullname_placeholder: "अपना पूरा नाम लिखें",
        email_placeholder: "अपना ईमेल लिखें",
        mobile_placeholder: "अपना मोबाइल नंबर लिखें",
        password_placeholder: "अपना पासवर्ड लिखें",
        create_password_placeholder: "पासवर्ड बनाएं",

        customer_dashboard: "ग्राहक डैशबोर्ड",
        customer_dashboard_desc: "अपनी सेवाओं और बुकिंग को मैनेज करें।",
        find_worker_desc: "अपने आस-पास कुशल कामगार खोजें।",
        my_bookings: "मेरी बुकिंग",
        my_bookings_desc: "अपनी मौजूदा बुकिंग देखें।",
        booking_history: "बुकिंग इतिहास",
        chat_desc: "कामगारों से बातचीत करें।",
        open_chat: "चैट खोलें",
        home_desc: "होम पेज पर वापस जाएं।",
        go_home: "होम पर जाएं",

        available_workers: "उपलब्ध कामगार",
        work_skill: "काम का कौशल",
        location: "स्थान",
        search_worker: "कामगार खोजें",
        skill: "कौशल",
        experience: "अनुभव",
        rate: "दर",
        available: "उपलब्ध",
        book_worker: "कामगार बुक करें",
        no_workers_found: "कोई कामगार नहीं मिला",
        no_matching_worker: "आपकी जरूरत के अनुसार कोई कामगार नहीं मिला।",
        no_workers_currently: "अभी कोई कामगार उपलब्ध नहीं है।",
        skill_placeholder: "जरूरी कौशल लिखें",
        location_placeholder: "अपना स्थान लिखें",

        worker_details: "कामगार की जानकारी",
        work_required: "कौन सा काम करवाना है",
        work_location: "काम का स्थान",
        booking_date: "बुकिंग की तारीख",
        booking_time: "बुकिंग का समय",
        budget: "बजट",
        number_of_workers: "कामगारों की संख्या",
        confirm_booking: "बुकिंग कन्फर्म करें",
        worker_not_selected: "कामगार नहीं चुना गया",
        select_worker_message: "कृपया पहले एक कामगार चुनें।",
        work_placeholder: "जरूरी काम लिखें",
        work_location_placeholder: "काम का स्थान लिखें",
        budget_placeholder: "अपना बजट लिखें",
        date: "तारीख",
        time: "समय",
        workers_required: "जरूरी कामगार",
        status: "स्थिति",

        my_booking_history: "मेरी बुकिंग का इतिहास",
        accepted: "स्वीकार की गई",
        paid: "भुगतान हो गया",
        pending: "लंबित",
        rejected: "अस्वीकार की गई",
        pay_now: "अभी भुगतान करें",
        payment: "भुगतान",
        payment_completed: "भुगतान पूरा हुआ",
        no_bookings: "कोई बुकिंग नहीं मिली",
        booking_history_message: "आपकी बुकिंग का इतिहास यहां दिखाई देगा।",

        make_payment: "भुगतान करें",
        work: "काम",
        amount: "राशि",
        payment_method: "भुगतान का तरीका",
        select_payment_method: "भुगतान का तरीका चुनें",
        online_payment: "ऑनलाइन भुगतान",
        cash: "नकद",
        upi_id: "UPI ID",
        example: "उदाहरण",
        card_details: "कार्ड की जानकारी",
        you_selected: "आपने चुना",
        cash_payment: "नकद भुगतान",
        cash_payment_message: "कृपया कामगार को सीधे नकद भुगतान करें।",
        pay: "भुगतान करें",
        booking_not_found: "बुकिंग नहीं मिली",
        valid_booking_message: "कृपया सही बुकिंग चुनें।",
        upi_placeholder: "UPI ID लिखें",
        card_number_placeholder: "कार्ड नंबर लिखें",
        card_name_placeholder: "कार्ड धारक का नाम लिखें",
        expiry_placeholder: "MM/YY",
        cvv_placeholder: "CVV लिखें",

        review_worker: "कामगार को रेटिंग दें",
        rating: "रेटिंग",
        select_rating: "रेटिंग चुनें",
        excellent: "बहुत शानदार",
        very_good: "बहुत अच्छा",
        good: "अच्छा",
        average: "औसत",
        poor: "खराब",
        your_review: "आपकी समीक्षा",
        submit_review: "समीक्षा जमा करें",
        review_placeholder: "यहां अपनी समीक्षा लिखें...",

        worker_dashboard: "कामगार डैशबोर्ड",
        welcome: "स्वागत है",
        worker_welcome: "आपके कामगार डैशबोर्ड में आपका स्वागत है।",
        available_jobs_desc: "उपलब्ध काम के अनुरोध देखें।",
        view_jobs: "काम देखें",
        my_jobs_desc: "आपको दिए गए काम देखें।",
        earnings_desc: "अपनी कुल कमाई देखें।",
        view_earnings: "कमाई देखें",
        availability_desc: "अपनी उपलब्धता मैनेज करें।",
        manage_availability: "उपलब्धता मैनेज करें",
        profile_desc: "अपनी प्रोफाइल की जानकारी देखें।",
        view_profile: "प्रोफाइल देखें",
        logout: "लॉगआउट",

        worker_registration: "कामगार रजिस्ट्रेशन",
        select_skill: "कौशल चुनें",
        select_work: "काम चुनें",
        labour: "मजदूर",
        cleaner: "सफाई कर्मचारी",
        experience_placeholder: "अपना अनुभव लिखें",
        rate_placeholder: "अपनी दर लिखें",
        already_registered: "क्या पहले से रजिस्टर हैं?",

        worker_profile: "कामगार प्रोफाइल",
        offline: "ऑफलाइन",
        worker_profile_not_found: "कामगार प्रोफाइल नहीं मिली",
        complete_registration_message: "कृपया अपना कामगार रजिस्ट्रेशन पूरा करें।",

        view_job_details: "काम की जानकारी देखें",
        accept_job: "काम स्वीकार करें",
        reject_job: "काम अस्वीकार करें",
        no_jobs_available: "कोई काम उपलब्ध नहीं है",
        no_jobs_message: "फिलहाल कोई काम उपलब्ध नहीं है।",

        no_jobs_found: "कोई काम नहीं मिला",
        assigned_jobs_message: "आपको दिए गए काम यहां दिखाई देंगे।",

        availability_status: "उपलब्धता की स्थिति",
        online: "ऑनलाइन",
        current_location: "वर्तमान स्थान",
        available_from: "इस समय से उपलब्ध",
        available_until: "इस समय तक उपलब्ध",
        available_days: "उपलब्ध दिन",
        monday: "सोमवार",
        tuesday: "मंगलवार",
        wednesday: "बुधवार",
        thursday: "गुरुवार",
        friday: "शुक्रवार",
        saturday: "शनिवार",
        sunday: "रविवार",
        save_availability: "उपलब्धता सेव करें",
        current_location_placeholder: "अपना वर्तमान स्थान लिखें",

        my_earnings: "मेरी कमाई",
        total_earnings: "कुल कमाई",
        completed_jobs: "पूरे किए गए काम",
        this_month: "इस महीने",
        earnings_history: "कमाई का इतिहास",
        earnings_message: "आपकी कमाई की जानकारी यहां दिखाई देगी।",

        job_details: "काम की जानकारी",
        job_not_found: "काम नहीं मिला",
        job_not_found_message: "मांगे गए काम की जानकारी उपलब्ध नहीं है।",
        back_to_available_jobs: "उपलब्ध काम पर वापस जाएं",

        chat_welcome: "स्वागत है! आप यहां कामगार से बातचीत कर सकते हैं।",
        message: "संदेश",
        type_message_placeholder: "अपना संदेश लिखें",
        send_message: "संदेश भेजें",

        my_profile: "मेरी प्रोफाइल",
        account_type: "अकाउंट का प्रकार",
        profile_not_available: "प्रोफाइल उपलब्ध नहीं है",
        login_to_view_profile: "अपनी प्रोफाइल देखने के लिए कृपया लॉगिन करें।",

        notifications: "सूचनाएं",
        welcome_to_kaamnow: "KaamNow में आपका स्वागत है",
        notifications_appear: "आपकी सूचनाएं यहां दिखाई देंगी।",
        booking_updates: "बुकिंग अपडेट",
        booking_updates_message: "आपको बुकिंग से जुड़े अपडेट यहां मिलेंगे।",

        admin_dashboard: "एडमिन डैशबोर्ड",
        admin_dashboard_desc: "KaamNow के यूजर्स, कामगारों और बुकिंग को मैनेज करें।",
        manage_customers: "रजिस्टर्ड ग्राहकों को मैनेज करें।",
        manage_workers: "रजिस्टर्ड कामगारों को मैनेज करें।",
        manage_bookings: "ग्राहकों की बुकिंग मैनेज करें।",
        manage_complaints: "ग्राहकों की शिकायतें मैनेज करें।",
        view_users: "यूजर्स देखें",
        view_workers: "कामगार देखें",
        view_bookings: "बुकिंग देखें",
        view_complaints: "शिकायतें देखें",
        admin_footer: "© 2026 KaamNow एडमिन",

        registered_customers: "रजिस्टर्ड ग्राहक",
        id: "आईडी",
        full_name: "पूरा नाम",
        no_customers_found: "कोई ग्राहक नहीं मिला",
        no_customer_registered: "अभी तक किसी ग्राहक ने रजिस्ट्रेशन नहीं किया है।",

        registered_workers: "रजिस्टर्ड कामगार",
        no_worker_registered: "अभी तक किसी कामगार ने रजिस्ट्रेशन पूरा नहीं किया है।",
        all_bookings: "सभी बुकिंग",
        no_bookings_found: "कोई बुकिंग नहीं मिली",
        no_bookings_message: "फिलहाल सिस्टम में कोई बुकिंग नहीं है।",
        no_complaints_found: "कोई शिकायत नहीं मिली",
        complaint_management_message: "शिकायतों को मैनेज करने की सुविधा यहां उपलब्ध होगी।",
        years: "वर्ष",
        price: "कीमत",
        day: "दिन",
        away: "दूर",
        footer: "© 2026 KaamNow. सर्वाधिकार सुरक्षित।"
    }
};

// CHANGE LANGUAGE
function changeLanguage(language) {

    if (!translations[language]) return;

    document.querySelectorAll("[data-i18n]").forEach(function(element) {
        const key = element.getAttribute("data-i18n");

        if (Object.prototype.hasOwnProperty.call(translations[language], key)) {
            element.textContent = translations[language][key];
        }
    });

    document.querySelectorAll("[data-i18n-placeholder]").forEach(function(element) {
        const key = element.getAttribute("data-i18n-placeholder");

        if (Object.prototype.hasOwnProperty.call(translations[language], key)) {
            element.placeholder = translations[language][key];
        }
    });

    document.documentElement.lang = language;
    localStorage.setItem("kaamnow_language", language);
}

// LOAD SAVED LANGUAGE
document.addEventListener("DOMContentLoaded", function() {
    const languageSelector = document.getElementById("language-selector");
    const savedLanguage = localStorage.getItem("kaamnow_language") || "en";

    if (languageSelector) {
        languageSelector.value = savedLanguage;

        languageSelector.addEventListener("change", function() {
            changeLanguage(this.value);
        });
    }

    changeLanguage(savedLanguage);
});
