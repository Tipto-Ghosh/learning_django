from django.http import HttpResponse
from django.template import loader
from .models import Member



def members(request):
    members = Member.objects.all().values().order_by('firstname')
    template = loader.get_template('all_members.html')
    context = {
        'members': members,
    }
    return HttpResponse(template.render(context, request))


def member_details(request, member_id):
    member = Member.objects.get(id=member_id)
    template = loader.get_template('member_details.html')
    context = {
        'member': member,
    }
    return HttpResponse(template.render(context, request))

def main(request):
    template = loader.get_template('main.html')
    return HttpResponse(template.render(request=request))


