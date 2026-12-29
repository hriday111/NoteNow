from django.shortcuts import render

from notes.models import Note


def note_list(request):
    notes = Note.objects.all().order_by("-date_created")  # type: ignore
    return render(request, "notes/note_list.html", {"notes": notes})
