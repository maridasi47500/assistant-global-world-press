from flask import Flask, render_template, request, session, redirect
import os
from mytranslator import Mytranslator
import datetime
from yourappdb import query_db, get_db
from mynews import Mynews
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    news = query_db('select * from news')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html",news=news, users=user, one_user=one_user, the_title="my title")

@app.route("/conversation/<contact1>/<contact2>")
def conversation_contact(contact1, contact2):
    user = query_db('select mycontact.*, language.name languagename, language.short_name from mycontact left join language on language.id = mycontact.language_id where mycontact.id in (?, ?)', [contact1, contact2])
    allmymessages = query_db('select message.*, mycontactno1.name as contact1name, mycontactno2.name as contact2name, languageno1.name as fromlanguage, languageno2.short_name as tolanguage_short, languageno2.name as tolanguage from message left outer join mycontact mycontactno2 on mycontactno2.id = message.mycontact2_id left outer join mycontact mycontactno1 on mycontactno1.id = message.mycontact1_id left outer join language languageno2 on languageno2.id = mycontactno2.language_id left outer join language languageno1 on languageno1.id = mycontactno1.language_id where (mycontactno1.id = ? and mycontactno2.id = ?) or (mycontactno2.id = ? and mycontactno1.id = ?)', [contact1, contact2, contact1, contact2])
    allmessages=[]
    for x in allmymessages:
        y=dict(x)
        y["translation"]=Mytranslator(x["tolanguage_short"]).translate(x["content"])
        allmessages.append(y)
    news = query_db('select * from news')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("allmessages.html",news=news, users=user, one_user=one_user, the_title="my title", allmessages=allmessages)

@app.route("/add_one_country", methods=["GET","POST"])
def add_one_country():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into country (name) values (:name)",hey)
        user = query_db('select * from country')

        return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")


    user = query_db('select * from country')
    one_user = query_db("select * from country limit 1", one=True)
    return render_template("countryform.html", countrys=user, one_user=one_user, the_title="add new country")

@app.route("/add_one_city", methods=["GET","POST"])
def add_one_city():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into city (name) values (:name)",hey)
        user = query_db('select * from city')

        return render_template("cityform.html", citys=user, one_user=one_user, the_title="add new city")


    user = query_db('select * from city')
    one_user = query_db("select * from city limit 1", one=True)
    return render_template("cityform.html", citys=user, one_user=one_user, the_title="add new city")

@app.route("/add_one_location", methods=["GET","POST"])
def add_one_location():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescity= query_db("select * from city")

        touslescountry= query_db("select * from country")

        one_user = query_db("insert into location (name,lat,lon,city_id,country_id) values (:name,:lat,:lon,:city_id,:country_id)",hey)
        user = query_db('select * from location')

        return render_template("locationform.html", locations=user, one_user=one_user, the_title="add new location", touslescity=touslescity, touslescountry=touslescountry)


    touslescity= query_db("select * from city")

    touslescountry= query_db("select * from country")

    user = query_db('select * from location')
    one_user = query_db("select * from location limit 1", one=True)
    return render_template("locationform.html", locations=user, one_user=one_user, the_title="add new location", touslescity=touslescity, touslescountry=touslescountry)
@app.route("/downloadarticles", methods=["GET","POST"])
def downloadnews():
    x=Mynews().wow()
    for y in x:
        hey={'title': x[y]['title'], 'url': x[y]['url'], 'created_at': datetime.datetime.now().strftime("%I:%M%p on %B %d, %Y")} 
        print(hey)
        one_user = query_db("insert into news (title,url,created_at) values (:title,:url,:created_at)",hey)



    return redirect("/")

@app.route("/add_one_language", methods=["GET","POST"])
def add_one_language():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into language (name,short_name) values (:name,:short_name)",hey)
        user = query_db('select * from language')

        return render_template("languageform.html", languages=user, one_user=one_user, the_title="add new language")


    user = query_db('select * from language')
    one_user = query_db("select * from language limit 1", one=True)
    return render_template("languageform.html", languages=user, one_user=one_user, the_title="add new language")

@app.route("/add_one_mycontact", methods=["GET","POST"])
def add_one_mycontact():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        tousleslocation= query_db("select * from location")

        tousleslanguage= query_db("select * from language")

        one_user = query_db("insert into mycontact (keywords,name,phone,country_id,location_id,email,language_id,username,password) values (:keywords,:name,:phone,:country_id,:location_id,:email,:language_id,:username,:password)",hey)
        user = query_db('select * from mycontact')

        return render_template("mycontactform.html", mycontacts=user, one_user=one_user, the_title="add new mycontact", touslescountry=touslescountry, tousleslocation=tousleslocation, tousleslanguage=tousleslanguage)


    touslescountry= query_db("select * from country")

    tousleslocation= query_db("select * from location")

    tousleslanguage= query_db("select * from language")

    user = query_db('select * from mycontact')
    one_user = query_db("select * from mycontact limit 1", one=True)
    return render_template("mycontactform.html", mycontacts=user, one_user=one_user, the_title="add new mycontact", touslescountry=touslescountry, tousleslocation=tousleslocation, tousleslanguage=tousleslanguage)

@app.route("/add_one_message", methods=["GET","POST"])
def add_one_message():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into message (mycontact1_id,mycontact2_id,content) values (:mycontact1_id,:mycontact2_id,:content)",hey)
        mycontacts = query_db('select * from mycontact')
        user = query_db('select message.*, contactno1.name as contactno1name, contactno2.name as contactno2name from message left outer join mycontact contactno2 on contactno2.id = message.mycontact2_id left outer join mycontact contactno1 on contactno1.id = message.mycontact1_id group by message.mycontact1_id, message.mycontact2_id ')

        return render_template("messageform.html", messages=user, one_user=one_user, the_title="add new message", mycontacts=mycontacts)

    user = query_db('select message.*, contactno1.name as contactno1name, contactno2.name as contactno2name from message left outer join mycontact contactno2 on contactno2.id = message.mycontact2_id left outer join mycontact contactno1 on contactno1.id = message.mycontact1_id group by message.mycontact1_id, message.mycontact2_id ')

    mycontacts = query_db('select * from mycontact')
    one_user = query_db("select * from message limit 1", one=True)
    return render_template("messageform.html", messages=user, one_user=one_user, the_title="add new message", mycontacts=mycontacts)

@app.route("/add_one_post", methods=["GET","POST"])
def add_one_post():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesmycontact= query_db("select * from mycontact")

        one_user = query_db("insert into post (mycontact_id,title,content) values (:mycontact_id,:title,:content)",hey)
        user = query_db('select * from post')

        return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post", touslesmycontact=touslesmycontact)


    touslesmycontact= query_db("select * from mycontact")

    user = query_db('select * from post')
    one_user = query_db("select * from post limit 1", one=True)
    return render_template("postform.html", posts=user, one_user=one_user, the_title="add new post", touslesmycontact=touslesmycontact)

@app.route("/add_one_comment", methods=["GET","POST"])
def add_one_comment():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into comment (post_id,mycontact_id,content) values (:post_id,:mycontact_id,:content)",hey)
        user = query_db('select * from comment')

        return render_template("commentform.html", comments=user, one_user=one_user, the_title="add new comment")


    user = query_db('select * from comment')
    one_user = query_db("select * from comment limit 1", one=True)
    return render_template("commentform.html", comments=user, one_user=one_user, the_title="add new comment")

@app.route("/add_one_news", methods=["GET","POST"])
def add_one_news():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        one_user = query_db("insert into news (title,url,created_at) values (:title,:url,:created_at)",hey)
        user = query_db('select * from news')

        return render_template("newsform.html", newss=user, one_user=one_user, the_title="add new news")


    user = query_db('select * from news')
    one_user = query_db("select * from news limit 1", one=True)
    return render_template("newsform.html", newss=user, one_user=one_user, the_title="add new news")

