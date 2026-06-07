from django.shortcuts import render
from django.http import HttpResponse , HttpResponseNotFound , HttpResponseRedirect
from django.urls import reverse
from django.template.loader import render_to_string

# Create your views here.
monthly_challenges = {
        "january": "january",
        "february": "february",
        "march": "march",
        "april": "april",
        "may": "may",
        "june": "june",
        "july": "july",
        "august": "august",
        "september": "september",
        "october": "october",
        "november": "november",
        "december": None
    }

def index(request):
    list_items = ""
    months = list(monthly_challenges.keys())
    return render(request,"challenges/index.html" ,
                  {"months":months })
    # for month in months:
    #     capitalized_month = month.capitalize()
    #     month_path = reverse("month-challenge", args=[month])
    #     list_items += f"<li><a href=\"{month_path}\">{capitalized_month}</a></li>"
    #
    # # "<li><a href="...">January</a></li><li><a href="...">February</a></li>"
    #
    # response_data = f"<ul>{list_items}</ul>"
    # return HttpResponse(response_data)

def monthly_challenge_by_number(request , month):
    months = list(monthly_challenges.keys())
    forward_month = months[month-1]
    redirect_url = reverse("month-challenge",args = [forward_month])
    #/month-challenge/january --> args is the list of extra params
    # which we are required to pass with our actual string.
    return HttpResponseRedirect(redirect_url)

def monthly_challenge(request , month):
    try:
        challenge_text = monthly_challenges[month]
        #response_data = f"<h1>{challenge_text.capitalize()}</h1>"
        return render(request, "challenges/challenge.html" ,
                         {"text": challenge_text, "month" : month} )
    except:
        response_data = render_to_string("404.html")
        return HttpResponseNotFound(response_data)


