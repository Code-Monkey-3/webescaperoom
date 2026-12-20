from flask import Flask, render_template, request, session, abort
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

SECRET_CODE = "-227Ab0Av1Be2Bl0Ka1Lo2So0Ab1Av2Be0Bl1Ka2Lo0So1Ab2Av02355"

VIDEOS = {
    "cover-1": {
        "title": "Again - Noah Cyrus | Acoustic Cover by Medley of Musings",
        "duration": "2:52",
        "views": "1.2K views",
        "uploaded": "3 days ago",
        "video_file": "again.mp4",
        "short_desc": "Hope you enjoy my cover of \"Again\" by Noah Cyrus... 🖤",
        "full_desc": "💮🪻🪻🪻🪻 💮💮🪻🪻🪻 🪻🪻💮💮💮 💮🪻💮🪻💮🪻 🪻🪻🪻🪻🪻 💮🪻💮🪻💮🪻 🪻🪻🪻🪻🪻 💮🪻💮🪻💮🪻 💮🪻🪻🪻🪻 🪻🪻🪻💮💮💮 💮💮💮💮💮 🪻🪻🪻🪻🪻 🪻🪻🪻🪻🪻 🪻🪻🪻🪻🪻 🪻💮💮🪻💮 🪻💮💮💮 🪻💮 🪻🪻💮💮💮 🪻💮🪻 🪻🪻 🪻🪻 💮🪻🪻🪻 💮💮💮💮 🪻💮 🪻💮💮🪻 💮🪻🪻🪻 💮💮",
        "chapters": [{"start": 0, "title": ""}

        ],
        "transcript": [

        ],
    },
    "cover-2": {
        "title": "Houdini - Dua Lipa | Cover by Medley of Musings",
        "duration": "3:11",
        "views": "894 views",
        "uploaded": "1 week ago",
        "video_file": "houdini.mp4",
        "short_desc": "Hope you enjoy my cover of \"Houdini\" by Dua Lipa! 🪄",
        "full_desc": "If you enjoyed this cover, please like, comment, and subscribe for more music!",
        "chapters": [
{"start": 0, "title": ""},
    {"start": 64, "title": "Section at 1:04"},
    {"start": 72, "title": "Section at 1:12"},
    {"start": 137, "title": "Section at 2:17"},
        ],
        "transcript": [
        ],
    },
    "cover-3": {
        "title": "Hope Ur Ok - Olivia Rodrigo | Acoustic Cover by Medley of Musings",
        "duration": "3:05",
        "views": "2.4K views",
        "uploaded": "2 week ago",
        "video_file": "hopeurok.mp4",
        "short_desc": "Hope you enjoy my cover of \"Hope Ur Ok\" by Olivia Rodrigo! 💌",
        "full_desc": "If you enjoyed this cover, please like, comment, and subscribe for more music!",
        "chapters": [
{"start": 0, "title": ""}
        ],
        "transcript": [
            {"time": 12, "label": "0:12", "text": "http://127.0.0.1:5000/W3khLjiDIb3H."},
        ],
    },
    "cover-4": {
        "title": "She Gets the Flowers - Beth McCarthy | Cover by Medley of Musings",
        "duration": "3:44",
        "views": "531 views",
        "uploaded": "3 weeks ago",
        "video_file": "again.mp4",
        "short_desc": "Hope you enjoy my cover of \"She Gets the Flowers\" by Beth McCarthy! 🌸",
        "full_desc": """If you enjoyed this cover, please like, comment, and subscribe for more music!""",
        "chapters": [{"start": 0, "title": ""}],
        "transcript": [],
    },
}


@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        session["attempts"] = session.get("attempts", 0) + 1
        user_guess = request.form.get("code", "").strip()

        if user_guess == SECRET_CODE:
            attempts = session["attempts"]
            session["attempts"] = 0
            return render_template(
                "result.html",
                correct=True,
                attempts=attempts
            )
        else:
            return render_template(
                "result.html",
                correct=False,
                attempts=session["attempts"]
            )

    return render_template("form.html")

@app.route("/B7AR3qQ5ayw4")
def main_func():
    return render_template("sufadsf.html",file_name = "Main",
                           mycode = """
public class Main {
   public static void main(String[] args) {
       int a = Part1.NUM;
       Part2 b = new Part2(Part3.ITEMS);
       String c = Part1.doSomething(Part3.NUMS);
       System.out.println(c+b+a);
   }
}
""")
@app.route("/W3khLjiDIb3H")
def part1func():
    return render_template("sufadsf.html",file_name = "Main",
                           mycode = """
public class Part1{
   public static final int NUM = 2355;
   public static String doSomething(int[] a){
       for (int i = 0, f = 0, n = 1, t; i < a.length; i++){
           a[i] += (int) (f * Math.pow(-1,i));
           t = f + n;
           f = n;
           n = t;
       }
       int s = 0;
       for (int i: a){
           s+=i;
       }
       return (""+s);
   }
}
""")
@app.route("/BN7KMMJHNXJI")
def part2_func():
    return render_template("sufadsf.html",file_name = "Part2",
                           mycode = """
public class Part2 {
   private final String[] items;


   public Part2(String[] items) {
       this.items = items;
   }
   @Override
   public String toString() {
       int val = items.length;
       String strval = "" + val;
       for (int i = 0; i < 16; i++) {
           val = (val * 18 + i) % 03;
           strval += items[i%items.length].substring(0,2) + val;
       }
       return strval;
   }
}
                           """)

@app.route("/K8mP3xR9vL2q")
def part3a():
    return render_template("sufadsf.html", file_name="Part3a",
                           mycode="""
public class Part3a {
   public static int[] numbers() {
       int[] result = new int[10];
       double amplitude = 100.0;
       double k = 5.0;
       for (int i = 0; i < result.length; i++) {
           double theta = (2 * Math.PI * i) / result.length;
           double r = amplitude * Math.cos(k * theta);
           result[i] = (int) r;
       }
       return result;
   }
}
    """)

@app.route("/104112217")
def fileforens():
    return render_template("scratch.html")

@app.route("/NqVj8xH8PeP2")
def docsthingymajigger():
    return render_template("docsthing.html")

@app.route("/video/<video_id>")
def watch_video(video_id):
    video = VIDEOS.get(video_id)
    if not video:
        abort(404)
    return render_template("ytvid.html", **video)


@app.route("/")
def short():
    return render_template("ytshort.html")

@app.route("/testing")
def testing():
    return render_template("channel.html", videos=VIDEOS)

if __name__ == "__main__":
    app.run(debug=True)