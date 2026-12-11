from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "1000-days-secret-key"

QUESTIONS = [
    {
        "question": "ချစ်ချစ်တို့ ပထမဆုံး အတူသွားခဲ့တဲ့ နေရာက ဘယ်နေရာလဲ?",
        "options": ["Café လေးတစ်ခု", "ပန်းခြံ ", "ရုပ်ရှင်ရုံ", "Ocean"],
        "answer": "Ocean",
        "memory_note": "အဲဒီနေ့က ချစ်ချစ်တို့ နည်းနည်းစိတ်လှုပ်ရှားနေခဲ့‌‌ပေမဲ့ ပုံရိုက်ရင်း mwahလိုက်တာအမှတ်ရသေးလား🙊 ❤️"
    },
    {
        "question": " ချစ်ချစ်တို့ အများဆုံး အတူစားဖြစ်တဲ့ အစားအစာက ဘာလဲ",
        "options": ["ဟော့ပေါ့ / မာလာရှမ်းကော", "ကြက်ကြော်", "ခေါက်ဆွဲ / ထမင်းသုပ်", "Bubble Tea & Snacks"],
        "answer": "ကြက်ကြော်",
        "memory_note": "အတူတူ စားရင်း စကားတွေ အများကြီး ပြောခဲ့ပြီး kiss‌ တွေခနခနခိုး‌ပေးခဲ့ရတဲ့ အချိန်လေးတွေပေါ့🙊"
    },
    {
        "question": "ချစ်ချစ် စိတ်ညစ်နေတဲ့အခါ ကိုကို အမြဲလုပ်ပေးတတ်တဲ့ အရာက ဘာလဲ?",
        "options": ["နားထောင်ပေးပြီး နှစ်သိမ့်ပေးတာ", "မုန့်ဝယ်ကျွေးတာ", "ပျော်အောင် စနောက်တာ", "အကုန်လုံး ပါတယ်"],
        "answer": "အကုန်လုံး ပါတယ်",
        "memory_note": "ဘယ်လို အခြေအနေမျိုးမှာပဲဖြစ်ဖြစ် ကိုကို့ဘေးမှာ အမြဲရှိနေချင်ပါတယ်🥺"
    },
    {
        "question": "ဒီနေ့ဟာ ချစ်ချစ် တွဲလာတာ ဘယ်နှစ်ရက်မြောက်နေ့လဲ?",
        "options": ["ရက် 500 ပြည့်", "ရက် 777 ပြည့်", "ရက် 1000 ပြည့်", "ရက် 1200 ပြည့်"],
        "answer": "ရက် 1000 ပြည့်",
        "memory_note": "Happy 1000th Day! ရက် ၁၀၀၀ ပြည့်ပြီနော်ကိုကို🤭 🎉"
    }
]


@app.route("/")
def index():
    session["current_q"] = 0
    session["score"] = 0
    session["feedback"] = None
    return redirect(url_for("quiz"))


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    q_index = session.get("current_q", 0)

    if q_index >= len(QUESTIONS):
        return redirect(url_for("result"))

    current_question = QUESTIONS[q_index]
    feedback = session.pop("feedback", None)

    if request.method == "POST":
        selected = request.form.get("option")
        is_correct = (selected == current_question["answer"].strip())

        if is_correct:
            session["score"] = session.get("score", 0) + 1

        session["feedback"] = {
            "selected": selected,
            "is_correct": is_correct,
            "correct_answer": current_question["answer"],
            "memory_note": current_question["memory_note"],
            "is_last": (q_index + 1 >= len(QUESTIONS))
        }
        session["current_q"] = q_index + 1
        return redirect(url_for("quiz"))

    return render_template(
        "index.html",
        question=current_question,
        q_number=q_index + 1,
        total_q=len(QUESTIONS),
        feedback=feedback
    )


@app.route("/result")
def result():
    score = session.get("score", 0)
    total = len(QUESTIONS)
    return render_template("result.html", score=score, total=total)


if __name__ == "__main__":
    app.run(debug=True)