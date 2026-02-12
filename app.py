
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "winter-olympic-secret"  # later you can change this

ASCII_HEADER = r'''                                                                             
        mm##MM              ++MM++                mm@@                        
     mm::    ::mm        :##::  ..####        mm@@..  ..@@::                                       
   ++            mm     ##         ++##     mm++          @@-                                
  ::              --.. ##             ##   @@              @@:                               
 mm                mm ##              +++  ++               @@                              
 mm             --mmmmmm::            ::mmmmmm::            --                                
  mm            ## ++  ##          ++++@@..  @@--mm        @@                                 
    mm       -- mm     #++        mm ##      @@ ++       MM                                
       mmmm@@MM#          @@####mmMM           @@@@@@@@m 
            @@:          ::#     ##:           ##:                   
            ##:           :##    @@            @@:     
             ##           ##      ##           ##
              MMm       mMM        MMm       mMM
                mm###::mm             mm@@::##
'''

MEDALS = {
    "gold": r'''
             _______________
            |@@@@|     |####|
            |@@@@|     |####|
            |@@@@|     |####|
            \@@@@|     |####/
             \@@@|     |###/
              `@@|_____|##'
                   (O)
                ...--...
              .'  * * *  `.
             :  *       *  :
            : ~    1ST    ~ :
            : ~   GOLD    ~ :
             :  *       *  :
              `.  * * *  .'
                `-.....-''',
    "silver": r'''
             _______________
            |@@@@|     |####|
            |@@@@|     |####|
            |@@@@|     |####|
            \@@@@|     |####/
             \@@@|     |###/
              `@@|_____|##'
                   (O)
                ...--...
              .'  * * *  `.
             :  *       *  :
            : ~    2ND    ~ :
            : ~   SILVER  ~ :
             :  *       *  :
              `.  * * *  .'
                `-.....-''',
    "bronze": r'''
             _______________
            |@@@@|     |####|
            |@@@@|     |####|
            |@@@@|     |####|
            \@@@@|     |####/
             \@@@|     |###/
              `@@|_____|##'
                   (O)
                ...--...
              .'  * * *  `.
             :  *       *  :
            : ~    3RD    ~ :
            : ~   BRONZE  ~ :
             :  *       *  :
              `.  * * *  .'
                `-.....-'''
}

def norm(s: str) -> str:
    return (s or "").strip().lower()

@app.route("/", methods=["GET", "POST"])
def start():
    session.clear()
    if request.method == "POST":
        choice = norm(request.form.get("choice"))
        if choice == "wait":
            return redirect(url_for("shuttle"))
        else:
            session["title"] = "Eliminated ❌"
            session["text"] = "While skiing you have a freak accident.\nYour Olympic debut ends before it began."
            session["art"] = ""
            return redirect(url_for("ending"))

    return render_template(
        "page.html",
        header=ASCII_HEADER,
        title="Welcome to the XXV Olympic Winter Games (Milano–Cortina)",
        text="You job today is to win gold for Team USA!\n\n"
             "It is event day, but oh no—your alarm never went off!!!\n"
             "You have two options: wait for the next shuttle, or ski down the mountain to your event.",
        options=[("Wait", "Wait for the shuttle"), ("Ski", "Ski down the mountain")],
        art=""
    )

@app.route("/shuttle", methods=["GET", "POST"])
def shuttle():
    if request.method == "POST":
        choice = norm(request.form.get("choice"))
        if choice == "rest":
            return redirect(url_for("arena"))
        else:
            session["title"] = "Off Podium ❄️"
            session["text"] = "While stretching you pull a muscle.\nYou continue to the competition but your performance falls short.\nMaybe next Games!"
            session["art"] = ""
            return redirect(url_for("ending"))

    return render_template(
        "page.html",
        header=ASCII_HEADER,
        title="On the Shuttle",
        text="The shuttle shortly arrives and you are off to the arena.\n\n"
             "Do you use this time to rest and conserve energy or stretch and warm up?",
        options=[("Rest", "Rest and conserve energy"), ("Stretch", "Stretch and warm up")],
        art=""
    )

@app.route("/arena", methods=["GET", "POST"])
def arena():
    if request.method == "POST":
        choice = norm(request.form.get("choice"))
        if choice == "complex":
            session["title"] = "Silver Medal 🥈"
            session["text"] = "You up your routine, but your opponent is in your head the whole time.\nYou take home SILVER!"
            session["art"] = MEDALS["silver"]
        elif choice == "classic":
            session["title"] = "Bronze Medal 🥉"
            session["text"] = "The routine is good—just not great.\nYou leave with BRONZE."
            session["art"] = MEDALS["bronze"]
        elif choice == "steal":
            session["title"] = "Gold Medal 🥇"
            session["text"] = "You not only stole your opponent’s thunder, you stole the GOLD medal!!\nYou will go down as a Team USA legend!"
            session["art"] = MEDALS["gold"]
        else:
            session["title"] = "Disqualified ❌"
            session["text"] = "That choice wasn’t valid.\nOfficials remove you from the start list.\nGame Over."
            session["art"] = ""
        return redirect(url_for("ending"))

    return render_template(
        "page.html",
        header=ASCII_HEADER,
        title="At the Arena",
        text="You arrive at the arena, well rested and ready to go.\n"
             "On the bus you overhear your competitor is performing a never-done trick in competition!!\n\n"
             "Do you make your routine more complex (but practiced), stick with your classic, or try their trick first?",
        options=[("Complex", "Complex (harder, practiced)"),
                 ("Classic", "Classic (safe)"),
                 ("Steal", "Steal (try their trick first)")],
        art=""
    )

@app.route("/ending", methods=["GET", "POST"])
def ending():
    if request.method == "POST":
        return redirect(url_for("start"))

    return render_template(
        "page.html",
        header=ASCII_HEADER,
        title=session.get("title", "The End"),
        text=session.get("text", ""),
        options=[("Restart", "Play again")],
        art=session.get("art", "")
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)
