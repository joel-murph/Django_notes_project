from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Note

@login_required
def notes_list(request):
    notes = Note.objects.filter(user=request.user)
    return render(request, 'notes/list.html', {'notes': notes})


@login_required
def add_note(request):
    if request.method == "POST":
        Note.objects.create(
            user=request.user,
            title=request.POST['title'],
            content=request.POST['content']
        )
        return redirect('notes_list')
    return render(request, 'notes/add.html')


@login_required
def edit_note(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)

    if request.method == "POST":
        note.title = request.POST['title']
        note.content = request.POST['content']
        note.save()
        return redirect('notes_list')

    return render(request, 'notes/edit.html', {'note': note})


@login_required
def delete_note(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    note.delete()
    return redirect('notes_list')
