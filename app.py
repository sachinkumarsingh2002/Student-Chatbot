from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def chatbot_response(message):
    message = message.lower()

    # Greeting
    if "hello" in message or "hi" in message or "hey" in message:
        return "Hello! How can I help you today?"

    # Admission
    elif "admission" in message or "apply" in message:
        return "For admission information, please contact the college admission office."

    # Fees
    elif "fee" in message or "fees" in message:
        return "For fee details, please visit the college accounts office or student portal."

    # Attendance
    elif "attendance" in message:
        return "Students should maintain at least 75% attendance."

    # Exams
    elif "exam" in message or "examination" in message:
        return "For exam dates and schedules, please check the examination section or student portal."

    # Timetable
    elif "timetable" in message or "time table" in message:
        return "You can find the latest timetable on the college notice board or student portal."

    # Library
    elif "library" in message:
        return "The library is available to students during college working hours."

    # Scholarship
    elif "scholarship" in message:
        return "For scholarship information, contact the student welfare or scholarship department."

    # Courses
    elif "course" in message or "courses" in message:
        return "Please check the college website or academic department for available courses."

    # Contact
    elif "contact" in message or "phone" in message:
        return "You can contact the college office during working hours for assistance."

    # Hostel
    elif "hostel" in message:
        return "For hostel admission and room availability, please contact the hostel office."

    # Transport / Bus
    elif "transport" in message or "bus" in message:
        return "For college bus routes and timings, contact the transport department."

    # Placement / Jobs
    elif "placement" in message or "job" in message or "jobs" in message:
        return "For placement information, please contact the placement cell."

    # Results
    elif "result" in message or "results" in message:
        return "You can check your examination results through the student portal."

    # Principal
    elif "principal" in message:
        return "For appointments with the principal, please contact the college office."

    # Department
    elif "department" in message:
        return "Please contact your respective academic department for department-specific information."

    # Leave
    elif "leave" in message:
        return "For leave applications, please contact your department or class coordinator."

    # ID Card
    elif "id card" in message or "identity card" in message:
        return "For a new or replacement ID card, please contact the college office."

    # Certificate
    elif "certificate" in message:
        return "For certificates, please contact the college administration office."

    # Events
    elif "event" in message or "events" in message:
        return "Please check the college notice board or student portal for upcoming events."

    # Thank you
    elif "thank" in message or "thanks" in message:
        return "You're welcome! Have a great day."

    # Goodbye
    elif "bye" in message or "goodbye" in message:
        return "Goodbye! All the best with your studies."

    # Unknown question
    else:
        return "Sorry, I don't understand your question. Please ask about admission, fees, attendance, exams, timetable, library, scholarships, courses, hostel, transport, placement, results, principal, department, leave, ID card, certificates, or events."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    response = chatbot_response(user_message)

    return jsonify({"response": response})


if __name__ == "__main__":
    app.run(debug=True)