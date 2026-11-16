from django.shortcuts import render
from .models import TeamMember


def team_list(request):
    team_members = TeamMember.objects.all().order_by("full_name")  # ordered alphabetically
    return render(request, "labond_team/team_list.html", {"team_members": team_members})
    