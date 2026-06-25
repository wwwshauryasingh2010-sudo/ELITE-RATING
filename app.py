from form import reg
from flask import Flask , flash , render_template , redirect,request ,url_for


app=Flask(__name__)
app.config["SECRET_KEY"]="mysecret"




@app.route("/",methods=["POST","GET"])
def home () :
    form=reg()
    if form.validate_on_submit() :
        name=form.name.data
        email=form.email.data
        password=form.password.data
        flash("you had loged in successfully")
        return redirect(url_for("page1"))
    return render_template("main.html",form=form)

@app.route("/page1",methods=["POST","GET"])
def page1 ():
    if request.method=="POST" :
        rating=int(request.form.get("rating"))
        if rating > 4 :
            flash(f"thanks for this much rating {rating}")
        elif rating<3 :
            flash("sorry for dissapointment we are really sorry for that behaviour")
        else :
            flash("some thing went wrong")
        review=request.form.get("review")
        return redirect(url_for("welcome",rat=rating, rew=review))
    return render_template("page.html")

@app.route("/welcome")
def welcome():
    rat = request.args.get("rat", type=int)
    rew = request.args.get("rew")

    return render_template("welcome.html", rat=rat, rew=rew)