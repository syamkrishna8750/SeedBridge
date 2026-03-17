from datetime import datetime
from urllib import request

from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User, Group
from django.shortcuts import render, redirect
from django.utils.timezone import now

from myapp.models import *


# Create your views here.
def home(request):
    return render(request,'home.html')

def login_get(request):
    return render(request,'login.html')


def login_post(request):
    username = request.POST['username']
    password = request.POST['password']

    ob = authenticate(request, username=username, password=password)
    if ob is not None:
        if ob.groups.filter(name='Admin').exists():
            login(request, ob)
            return redirect('/myapp/home_get/')
        elif ob.groups.filter(name='expert').exists():
            login(request, ob)
            return redirect('/myapp/home_expert/')
        elif ob.groups.filter(name='User').exists():
            a=user_table.objects.get(LOGIN__id=ob.id,status='accepted')
            if a is not None:
                login(request, ob)
                return redirect('/myapp/home_user/')
            else:
                messages.error(request, 'User not found')
        elif ob.groups.filter(name='Investor').exists():
            obb=investor_table.objects.get(LOGIN__id=ob.id,status='accepted')

            if obb is not None:

                login(request, ob)
                return redirect('/myapp/homeinvestor/')
            else:
                messages.error(request, 'User not found')
                return redirect('/myapp/login_get/')

        else:
            messages.error(request, 'invalid username or password')
            return redirect('/myapp/login_get/')
    else:
        messages.error(request, 'invalid username or password')
        return redirect('/myapp/login_get/')


def home_get(request):
    return render(request,'admin/admin_home.html')

def add_expert_get(request):
    return render(request,'add_expert.html')

def add_expert_post(request):
    name = request.POST['name']
    photo=request.FILES['photo']
    phone = request.POST['phone']
    email = request.POST['email']
    username = request.POST['username']
    password = request.POST['password']

    user=User.objects.create_user(username=username,password=password,email=email)
    user.save()
    user.groups.add(Group.objects.get(name='Expert'))

    a=expert_table()
    a.name=name
    a.photo=photo
    a.phone=phone
    a.email=email
    a.LOGIN=user
    a.save()
    return redirect('/myapp/view_expert_get/')

def edit_expert_get(request,id):
    request.session['eid'] = id
    a=expert_table.objects.get(id=id)
    return render(request,'edit_expert.html',{"data":a})

def edit_expert_post(request):
    name = request.POST['name']

    phone = request.POST['phone']
    email = request.POST['email']
    a=expert_table.objects.get(id=request.session['eid'])
    a.name=name
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        a.photo=photo
    a.phone=phone
    a.email=email
    a.save()
    return redirect('/myapp/view_expert_get/')

def delete_expert_get(request,id):
    a=expert_table.objects.get(id=id)
    a.delete()
    return redirect('/myapp/view_expert_get/')


def view_complaint(request):
    complaints = complaint_table.objects.all()
    sender_map = {u.LOGIN_id: u.name for u in user_table.objects.all()}

    for c in complaints:
        c.sender_name = sender_map.get(c.LOGIN_id, c.LOGIN.username)

    return render(request, 'view_complaint.html', {"data": complaints})

def send_reply_complaint(request,id):
    request.session['cid'] = id
    return render(request,'send_reply.html')

def send_complaint_reply_post(request):
    reply=request.POST['reply']
    a=complaint_table.objects.get(id=request.session['cid'])
    a.reply=reply
    a.save()
    return redirect('/myapp/view_complaint/')



def verify_investor(request):
    a=investor_table.objects.all()
    return render(request,'verify_investor.html',{"data":a})

def accept_investor(request,id):
    a=investor_table.objects.get(id=id)
    a.status='accepted'
    a.save()
    return redirect('/myapp/verify_investor/')
def reject_investor(request,id):
    a=investor_table.objects.get(id=id)
    a.status='rejected'
    a.save()
    return redirect('/myapp/verify_investor/')
def verify_user(request):
    a=user_table.objects.all()
    return render(request,'verify_user.html',{"data":a})

def accept_user(request,id):
    a=user_table.objects.get(id=id)
    a.status='accepted'
    a.save()
    return redirect('/myapp/verify_user/')
def reject_user(request,id):
    a=user_table.objects.get(id=id)
    a.status='rejected'
    a.save()
    return redirect('/myapp/verify_user/')

def view_expert(request):
    a=expert_table.objects.all()
    return render(request,'view_expert.html',{"data":a})

def view_feedback(request):
    a=feedback_table.objects.all()
    return render(request,'view_feedback.html',{"data":a})

def view_ideas(request):
    a=user_ideas.objects.all()
    return render(request,'view_startupidea.html',{"data":a})

#expert
from django.db.models import Count, Q


def home_expert(request):
    # Get the expert object linked to current user
    expert = expert_table.objects.get(LOGIN__id=request.user.id)

    # Calculate real-time counts
    startup_count = startup_table.objects.filter(EXPERT=expert).count()
    # Count doubts where reply is still 'pending' or empty
    pending_doubts = doubt_table.objects.filter(EXPERT=expert, reply='pending').count()
    notification_count = notification_table.objects.filter(EXPERT=expert).count()

    context = {
        'startup_count': startup_count,
        'doubt_count': pending_doubts,
        'notif_count': notification_count,
        'expert_name': expert.name  # Assuming your model has a name field
    }
    return render(request, 'expert/home_expert.html', context)

def expertdashboard(request):
    return render(request, 'expert/expert_dashboard.html', {
        'user': request.user
    })
def view_startup_get(request):
    a=startup_table.objects.all()
    return render(request,'expert/view_startup.html',{"data":a})

def view_scheme_get(request):
    a=scheme_table.objects.all()
    return render(request,'expert/view_scheme.html',{"data":a})

def view_doubt_get(request):
    a=doubt_table.objects.filter(EXPERT__LOGIN__id=request.user.id)
    return render(request,'expert/view_doubt.html',{"data":a})

def ReplyDoubtPost(request):
    doubt_id=request.POST['doubt_id']
    reply=request.POST['reply_text']
    ob=doubt_table.objects.get(id=doubt_id)
    ob.reply=reply
    ob.save()
    return redirect('/myapp/view_doubt_get/')

def send_reply_get(request):
    a=doubt_table.objects.get(id=request.session['cid'])
    a.reply=request.POST['reply']
    a.save()
    return render(request,'send_reply.html',{"data":a})

def send_reply_post(request):
    a=doubt_table.objects.get(id=request.session['cid'])
    a.reply=request.POST['reply']
    a.save()
    return redirect('/myapp/view_doubt_get/')

def ExpertViewNotification(request):
    a=notification_table.objects.all()
    return render(request,'expert/view_notifications.html',{"data":a})

def send_notification_get(request):
    return render(request,'expert/send_notification.html',)

def sendnotificationpost(request):
    notification_table(
        EXPERT=expert_table.objects.get(LOGIN__id=request.user.id),
        notification=request.POST['notification'],
        details=request.POST['detail'],
        date=datetime.now(),
    ).save()
    return redirect('/myapp/ExpertViewNotification/')

def delete_notification(request,id):
    notification_table.objects.get(id=id).delete()
    return redirect('/myapp/ExpertViewNotification/')

def add_startup_get(request):
    return render(request,'expert/add_startup.html')

def AddStartupPost(request):
    startup_table(
        EXPERT=expert_table.objects.get(LOGIN__id=request.user.id),
        ideas=request.POST['ideas'],
        details=request.POST['details'],
        date=datetime.now(),
    ).save()
    return redirect('/myapp/view_startup_get/')

def delete_startup(request,id):
    startup_table.objects.get(id=id).delete()
    return redirect('/myapp/view_startup_get/')

def delete_scheme(request,id):
    scheme_table.objects.get(id=id).delete()
    return redirect('/myapp/view_scheme_get/')

def edit_startup_get(request,id):
    return render(request,'edit_startup_get.html')

def add_scheme_get(request):
    return render(request,'expert/add_scheme.html')

def AddSchemePost(request):
    scheme_table(
        EXPERT=expert_table.objects.get(LOGIN__id=request.user.id),
        title=request.POST['title'],
        details=request.POST['details'],
        date=datetime.now(),
    ).save()
    return redirect('/myapp/view_scheme_get/')

def edit_scheme_get(request,id):
    return render(request,'edit_scheme_get.html',)

def expertview_startup(request):
    a = user_table.objects.all()
    return render(request,'expert/view_startupers.html',{"data":a})

def expertview_Investor(request):
    a = investor_table.objects.all()
    return render(request,'expert/view_investors.html',{"data":a})




#investor


def InvestorRegister(request):
    if request.method == 'POST':
        name=request.POST['name']
        photo=request.FILES['photo']
        qualification=request.POST['qualification']
        industry=request.POST['industry']
        proof=request.FILES['proof']
        phone=request.POST['phone']
        place=request.POST['place']
        post=request.POST['post']
        pin=request.POST['pin']
        description=request.POST['description']
        username=request.POST['username']
        password=request.POST['password']
        ob=investor_table()
        ob.name=name
        ob.photo=photo
        ob.qualification=qualification
        ob.industry=industry
        ob.proof=proof
        ob.phone=phone
        ob.place=place
        ob.post=post
        ob.pin=pin
        ob.description=description
        user=User.objects.create_user(username=username,password=password)
        user.save()
        user.groups.add(Group.objects.get(name='Investor'))
        ob.LOGIN=user
        ob.status='pending'
        ob.save()
        return redirect('/myapp/login_get/')
    return render(request,'investor/investor_register.html')

def homeinvestor(request):
    return render(request,'investor/investor_home.html', {
        'username': request.user.username
    })
def investordashboard(request):
    return render(request, 'investor/investor_dashboard.html', {
        'username': request.user.username
    })
def investordetail(request):
    return render(request,'investor/investor_detail.html')

def viewoffer(request,id):
    request.session['uid'] = id
    a = investorsoffer_table.objects.filter(USER__id=id)
    return render(request,'investor/view_offer.html',{'data':a})

def sendoffer(request):
    return render(request,'investor/send_offer.html')

def sendofferpost(request):
    title=request.POST['title']
    details=request.POST['details']
    proposal=request.FILES['proposal']
    date=request.POST['date']

    a = investorsoffer_table.objects.get(id=request.session['uid'])
    a.title=title
    a.details=details
    a.proposal=proposal
    a.date=date
    a.status='pending'
    a.INVESTOR=investor_table.objects.get(LOGIN__id=request.user.id)
    a.USER=user_table.objects.get(id=request.session['uid'])
    a.save()
    a=request.session['uid']
    return redirect(f'/myapp/viewoffer/{a}')

def viewstartup_request(request):
    a = requestinvestors_table.objects.filter(INVESTOR__LOGIN__id=request.user.id)
    return render(request,'investor/view_request.html',{'data':a})


def accept_request(request,id):
    a=requestinvestors_table.objects.get(id=id)
    a.status='Accepted'
    a.save()
    return redirect('/myapp/viewstartup_request/')

def reject_request(request,id):
    a=requestinvestors_table.objects.get(id=id)
    a.status='Rejected'
    a.save()
    return redirect('/myapp/viewstartup_request/')




def investor_send_complaint(request):
    return render(request,'investor/send_complaint.html')

def investor_sendcomplaintpost(request):
    complaint_table(
        LOGIN=User.objects.get(id=request.user.id),
        complaint=request.POST['complaint'],
        reply='pending',
        date=datetime.now(),
    ).save()
    return redirect('/myapp/viewreply_investor/')

def viewreply_investor(request):
    a=complaint_table.objects.filter(LOGIN_id=request.user.id)
    return render(request,'investor/view_reply.html',{"data":a})

def investorviewfeedback(request):
    a=feedback_table.objects.filter(INVESTOR__LOGIN_id=request.user.id)
    return render(request,'investor/view_feedback.html',{"data":a})

def viewprofile(request):
    a=investor_table.objects.get(LOGIN__id=request.user.id)
    return render(request,'investor/view_profile.html',{"data":a})

def editprofile(request):
    a=investor_table.objects.get(LOGIN__id=request.user.id)
    return render(request,'investor/edit_profile.html',{"data":a})

def editprofile_post(request):
    name=request.POST['name']

    qualification=request.POST['qualification']
    industry=request.POST['industry']

    place=request.POST['place']
    post=request.POST['post']
    pin=request.POST['pin']
    a=investor_table.objects.get(LOGIN__id=request.user.id)
    a.name=name
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        a.photo=photo
    a.qualification=qualification
    a.industry=industry
    if 'proof' in request.FILES:
        proof = request.FILES['proof']
        a.proof=proof
    a.place=place
    a.post=post
    a.pin=pin
    a.save()
    return redirect('/myapp/viewprofile/')

def investorview_expert(request):
    a = expert_table.objects.all()
    return render(request,'investor/view_expert.html',{"data":a})

def investorview_startup(request):
    a = user_table.objects.all()
    return render(request,'investor/view_startup.html',{"data":a})



#######invsetors can recommend users based on skill


from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def cosine_similarity_between_sentences(sent1: str, sent2: str) -> float:
    """
    Calculate cosine similarity between two sentences using TF-IDF.
    Returns value between 0 and 1
    """

    if not isinstance(sent1, str) or not isinstance(sent2, str):
        return 0

    if not sent1.strip() or not sent2.strip():
        return 0

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform([sent1, sent2])

    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return float(similarity_matrix[0][0])


from django.shortcuts import render
from .models import *
from django.contrib.auth.models import User


def viewrecommendation_get(request):

    # get logged investor
    investor = investor_table.objects.get(LOGIN_id=request.user.id)

    # investor requirement text
    investor_text = investor.description + " " + investor.industry

    users = user_table.objects.all()

    similarity_list = []

    for user in users:

        skills = user_skill.objects.filter(USER=user)

        skill_text = []

        for s in skills:
            skill_text.append(s.skill)

        skill_text = " ".join(skill_text)

        if skill_text.strip() == "":
            continue

        similarity = cosine_similarity_between_sentences(
            investor_text,
            skill_text
        )

        similarity_list.append({
            "userid": user.id,
            "similarity": similarity
        })

    # sort by highest similarity
    similarity_list.sort(key=lambda x: x["similarity"], reverse=True)

    recommended_ids = []

    for item in similarity_list:
        if item["similarity"] > 0.2:
            recommended_ids.append(item["userid"])

    recommended_users = user_table.objects.filter(id__in=recommended_ids)

    return render(
        request,
        "investor/viewrecommended_startup.html",
        {"data": recommended_users}
    )





#user
def userRegister(request):
    if request.method == 'POST':
        name=request.POST['name']
        dob=request.POST['dob']
        gender=request.POST['gender']
        photo=request.FILES['photo']
        email=request.POST['email']
        proof=request.FILES['proof']
        phone=request.POST['phone']
        place=request.POST['place']
        post=request.POST['post']
        pin=request.POST['pin']
        username=request.POST['username']
        password=request.POST['password']
        ob=user_table()
        ob.name=name
        ob.dob=dob
        ob.gender=gender
        ob.photo=photo
        ob.email=email
        ob.proof=proof
        ob.phone=phone
        ob.place=place
        ob.post=post
        ob.pin=pin
        user=User.objects.create_user(username=username,password=password)
        user.save()
        user.groups.add(Group.objects.get(name='User'))
        ob.LOGIN=user
        ob.status='pending'
        ob.save()
        return redirect('/myapp/login_get/')
    return render(request,'user/user_register.html')


def home_user(request):
    return render(request,'user/user_home.html',{'user_name': request.user.username})

def userdashboard(request):
    return render(request,'user/user_dashboard.html',
                  {'user_name': request.user.username,
    'now': now()}

                  )
    return redirect('/myapp/login_get/')



def viewscheme(request):
    a=scheme_table.objects.all()
    return render(request,'user/view_scheme.html',{"data":a})

def viewNotification(request):
    a =notification_table.objects.all()
    return render(request,'user/view_notification.html',{"data":a})

def viewideas(request):
    a =user_ideas.objects.filter(USER__LOGIN_id=request.user.id)
    return render(request,'user/view_idea.html',{"data":a})

def addideas(request):
    return render(request,'user/add_idea.html')

def addideapost(request):
    ideas = request.POST['idea']
    details = request.POST['details']

    a=user_ideas()
    a.USER=user_table.objects.get(LOGIN__id=request.user.id)
    a.idea=ideas
    a.details=details
    a.date=datetime.now()
    a.save()
    return redirect('/myapp/viewideas/')

def editideas(request,id):
    request.session['cid'] = id
    a=user_ideas.objects.get(id=id)
    return render(request,'user/edit_idea.html',{"data":a})


def editideapost(request,id):
    ideas = request.POST['idea']
    details = request.POST['details']
    a=user_ideas.objects.get(id=request.session['cid'])
    a.idea=ideas
    a.USER=user_table.objects.get(LOGIN__id=request.user.id)
    a.details=details
    a.save()
    return redirect('/myapp/viewideas/')


def deleteidea(request,id):
    user_ideas.objects.get(id=id).delete()
    return redirect('/myapp/viewideas/')

#def user_view_expert(request):
    ab=expert_table.objects.all()
    return render(request,'user/view_expert.html',{'data':ab})

def viewdoubts(request,id):
    request.session['eid']=id
    a=doubt_table.objects.filter(USER__LOGIN__id=request.user.id,EXPERT__id=id)
    return render(request,'user/view_doubt.html',{"data":a})


def user_ask_doubt(request):
    return render(request,'user/ask_doubt.html')


def user_ask_doubt_post(request):
    EXPERT=request.session['eid']
    doubt=request.POST['doubt']

    ab=doubt_table()
    ab.EXPERT_id=EXPERT
    ab.USER=user_table.objects.get(LOGIN__id=request.user.id)
    ab.doubt=doubt
    ab.date=datetime.now()
    ab.reply="pending"
    ab.save()
    return redirect(f'/myapp/viewdoubts/{EXPERT}')



from django.db.models import Avg
from .models import investor_table, feedback_table


def viewinvestor(request):
    a = investor_table.objects.filter(status='accepted').annotate(
        avg_rating=Avg('feedback_table__rating')
    )

    return render(request, 'user/view_investor.html', {"data": a})
def sendfeedback(request,id):
    request.session['eid']=id
    return render(request,'user/send_feedback.html')

def sendfeedbackpost(request):
    inid=request.session['eid']
    feedback=request.POST['feedback']
    rating=request.POST['rating']
    a=feedback_table()
    a.feedback=feedback
    a.rating=rating
    a.date=datetime.now()
    a.USER=user_table.objects.get(LOGIN__id=request.user.id)
    a.INVESTOR_id=inid
    a.save()

    return redirect('/myapp/viewinvestor/')


def viewfeedback(request,):
    a=feedback_table.objects.all()
    return render(request,'user/view_feedback.html')



def sendcomplaint(request):
    return render(request,'user/send_complaint.html')

def sendcomplaintpost(request):
    complaint_table(
        LOGIN=User.objects.get(id=request.user.id),
        complaint=request.POST['complaint'],
        reply='pending',
        date=datetime.now(),
    ).save()
    return redirect('/myapp/view_reply/')


def view_reply(request):
    a=complaint_table.objects.filter(LOGIN_id=request.user)
    return render(request,'user/view_reply.html',{"data":a})

def add_skill(request):
    return render(request,'user/add_skill.html')

def addskillpost(request):
    skill=request.POST['skill']
    details=request.POST['details']

    a=user_skill()
    a.USER=user_table.objects.get(LOGIN__id=request.user.id)
    a.skill=skill
    a.details=details
    a.save()
    return redirect('/myapp/view_skill/')


def edit_skill(request,id):
    request.session['id'] = id
    a=user_skill.objects.get(id=id)
    return render(request,'user/edit_skill.html',{"data":a})

def editskillpost(request):
    skill=request.POST['skill']
    details=request.POST['details']
    a=user_skill.objects.get(id=request.session['id'])
    a.skill=skill
    a.details=details
    a.USER=user_table.objects.get(LOGIN__id=request.user.id)
    a.save()
    return redirect('/myapp/view_skill/')

def deleteskill(request,id):
    user_skill.objects.get(id=id).delete()
    return redirect('/myapp/view_skill/')

def view_skill(request):
    a = user_skill.objects.filter(USER__LOGIN_id=request.user.id)
    return render(request,'user/view_skill.html',{"data":a})

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def cosine_similarity_between_sentences(sent1: str, sent2: str) -> float:
    """
    Calculate cosine similarity between two sentences using TF-IDF.
    Returns a value between 0 (no similarity) and 1 (identical).
    """
    # Validate inputs
    if not isinstance(sent1, str) or not isinstance(sent2, str):
        raise ValueError("Both inputs must be strings.")
    if not sent1.strip() or not sent2.strip():
        raise ValueError("Sentences cannot be empty.")

    # Create TF-IDF vectors for the sentences
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform([sent1, sent2])

    # Compute cosine similarity (matrix is symmetric)
    similarity_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    return float(similarity_matrix[0][0])



def view_recommendation_get(request):
    a = user_skill.objects.filter(USER__LOGIN_id=request.user.id)
    txt_skils=[]
    for i in a:
        txt_skils.append(i.skill)
    txt_skils=' '.join(txt_skils)
    obinv=investor_table.objects.all()
    simlist=[]
    for i in obinv:
        txt2=i.description
        sim=cosine_similarity_between_sentences(txt2, txt_skils)
        simlist.append({"id":i.id,"sim":sim})
    simlist.sort(key=lambda x: x["sim"])
    resids=[]

    for i in simlist:
        if i["sim"]>0.2:
            resids.append(i["id"])
    rec_list=investor_table.objects.filter(id__in=resids)

    return render(request,'user/viewrecommended_investor.html',{"data":rec_list})












def send_request(request,id):
    return render(request,'user/send_request.html',{'id':id})

from datetime import datetime

def send_requestpost(request,id):

    title = request.POST['title']
    details = request.POST['details']
    file = request.FILES['file']

    a = requestinvestors_table()
    a.title = title
    a.details = details
    a.file = file
    a.date = datetime.now().date()

    a.USER = user_table.objects.get(LOGIN__id=request.user.id)
    a.INVESTOR = investor_table.objects.get(id=id)

    a.status = "pending"

    a.save()

    return redirect('/myapp/viewrequest_status/')


def viewrequest_status(request):
    a = requestinvestors_table.objects.filter(USER__LOGIN__id=request.user.id)
    return render(request,'user/viewrequest_status.html',{'data':a})





def view_offers(request):
    a=investorsoffer_table.objects.filter(USER__LOGIN__id=request.user.id)
    return render(request,'user/view_offers.html',{"data":a})


def acceptoffer_request(request,id):
    a=investorsoffer_table.objects.get(id=id)
    a.status='Accepted'
    a.save()
    return redirect('/myapp/view_offers/')

def rejectoffer_request(request,id):
    a=investorsoffer_table.objects.get(id=id)
    a.status='Rejected'
    a.save()
    return redirect('/myapp/view_offers/')



import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import google.generativeai as genai

# configure Gemini API
genai.configure(api_key="AIzaSyCHvggF_F5s4bkm9AfQAYgZDYlgkyP22Zo")

model = genai.GenerativeModel("gemini-pro")


def home_chatbot(request):
    return render(request, "chat.html")


from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import google.generativeai as genai
import json
import time

# Optional: pause briefly to avoid rate limit
time.sleep(6)

# Configure Gemini API once
GOOGLE_API_KEY = 'YOUR_API_KEY_HERE'
genai.configure(api_key='AIzaSyCRA12uhEMg91CQJH3EuvqW27699be71Q8')
model = genai.GenerativeModel("gemini-2.5"
                              "-flash")

def chatbot(request):
    return render(request,"user/chatbot.html")

@csrf_exempt
def chatbot_response(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_input = data.get('message', '').strip()

            if not user_input:
                return JsonResponse({'reply': "Please type something to chat."})

            # Create a conversational prompt
            prompt = (
                f"You are a friendly and knowledgeable AI assistant. "
                f"Respond naturally and helpfully to this message:\n\n"
                f"User: {user_input}\nAI:"
            )

            # Generate response
            response = model.generate_content(prompt)

            return JsonResponse({'reply': response.text.strip()})

        except Exception as e:
            return JsonResponse({'reply': f"Error: {str(e)}"})

    return JsonResponse({'reply': "Invalid request method."})


def chat_with_user(request, rid, rname):
    return render(request, 'chat.html', {'receiver_id': rid, 'receiver_name': rname})


def chat_api(request):
    if request.method == 'POST':
        # 1. SEND MESSAGE LOGIC
        if 'message' in request.POST:
            sid = request.POST.get('sender_id')
            rid = request.POST.get('receiver_id')
            msg = request.POST.get('message')

            ChatTable.objects.create(
                SENDER_id=sid,
                RECEIVER_id=rid,
                message=msg
            )
            return JsonResponse({'status': 'ok'})

        # 2. VIEW MESSAGE LOGIC
        else:
            sid = request.POST.get('sender_id')
            rid = request.POST.get('receiver_id')

            chats = ChatTable.objects.filter(
                (Q(SENDER_id=sid) & Q(RECEIVER_id=rid)) |
                (Q(SENDER_id=rid) & Q(RECEIVER_id=sid))
            ).order_by('date', 'time')

            # Update unread messages
            chats.filter(RECEIVER_id=sid).update(is_read=True)

            data = [{
                'sid': str(c.SENDER.id),
                'msg': c.message,
                'time': c.time.strftime("%I:%M %p")
            } for c in chats]

            return JsonResponse({'status': 'ok', 'data': data})

    return JsonResponse({'status': 'error'})

def userviewexpert(request):
    a=expert_table.objects.all()
    return render(request, 'user/view_expert.html',{"data":a})




############ FORGOT PASS API

import os
import random
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from email.mime.image import MIMEImage
from django.conf import settings

import random
from django.core.mail import send_mail
from django.conf import settings


def forgot_password_send_otp(request):
    if request.method == "POST":
        email = request.POST.get('email')
        is_app = request.POST.get('lid')

        try:
            user = User.objects.get(email=email)
            otp = random.randint(100000, 999999)

            request.session['reset_otp'] = otp
            request.session['reset_email'] = email

            subject = 'Seed bridge Security Authorization'
            html_content = render_to_string('email.html', {'otp': otp})
            text_content = strip_tags(html_content)
            msg = EmailMultiAlternatives(subject, text_content, settings.EMAIL_HOST_USER, [email])
            msg.attach_alternative(html_content, "text/html")

            img_path = os.path.join(settings.BASE_DIR, 'static/images/logo.png')
            if os.path.exists(img_path):
                with open(img_path, 'rb') as f:
                    logo_img = MIMEImage(f.read())
                    logo_img.add_header('Content-ID', '<logo_cid>')
                    msg.attach(logo_img)

            msg.send()

            if is_app:
                return JsonResponse({'status': 'ok', 'otp': str(otp)})  # Send OTP back to App

            messages.success(request, "OTP sent to your email.")
            return render(request, 'verify_otp.html')

        except User.DoesNotExist:
            if is_app: return JsonResponse({'status': 'error', 'msg': 'User not found'})
            messages.error(request, "Identity not found.")
        except Exception as e:
            if is_app: return JsonResponse({'status': 'error', 'msg': str(e)})
            messages.error(request, "Connection Error. Check SMTP.")

    return render(request, 'forgot_password_request.html')


def verify_otp_and_reset(request):
    if request.method == "POST":
        entered_otp = request.POST.get('otp')
        new_pass = request.POST.get('new_password')
        is_app = request.POST.get('lid')

        email = request.POST.get('email') if is_app else request.session.get('reset_email')
        saved_otp = request.POST.get('saved_otp') if is_app else request.session.get('reset_otp')

        if str(entered_otp) == str(saved_otp):
            user = User.objects.get(email=email)
            user.set_password(new_pass)
            user.save()

            if is_app:
                return JsonResponse({'status': 'ok'})

            if 'reset_otp' in request.session: del request.session['reset_otp']
            messages.success(request, "Password reset successfully.")
            return redirect('/myapp/login_get/')
        else:
            if is_app: return JsonResponse({'status': 'error', 'msg': 'Invalid OTP'})
            messages.error(request, "Invalid OTP code.")
            return render(request, 'verify_otp.html')

