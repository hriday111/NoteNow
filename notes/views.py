from django.shortcuts import get_object_or_404, render

from notes.models import Note


def note_list(request):
    notes = Note.objects.all().order_by("-date_created")  # type: ignore
    return render(request, "notes/note_list.html", {"notes": notes})


def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/note_detail.html", {"note": note})
