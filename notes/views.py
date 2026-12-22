from django.shortcuts import get_object_or_404, redirect, render
from .forms import NoteForm
from .models import Note


def note_list(request):
    """Display all sticky notes ordered with the most recently edited first.

    :param request: The incoming HTTP request.
    :return: Rendered HTML page listing all notes.
    """
    # Order by -updated_at so recently edited notes appear at the top of the board.
    notes = Note.objects.all().order_by('-updated_at')
    return render(request, 'notes/note_list.html', {'notes': notes})


def note_detail(request, pk):
    """Display the details of a single sticky note.

    :param request: The incoming HTTP request.
    :param pk: Primary key of the Note to display.
    :return: Rendered HTML page showing the note's details.
    """
    note = get_object_or_404(Note, pk=pk)
    return render(request, 'notes/note_detail.html', {'note': note})


def note_create(request):
    """Create a new sticky note.

    :param request: The incoming HTTP request (GET displays form, POST saves note).
    :return: Redirect to note list on valid POST, or rendered form template.
    """
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm()
    return render(request, 'notes/note_form.html', {'form': form})


def note_update(request, pk):
    """Edit an existing sticky note identified by its primary key.

    :param request: The incoming HTTP request (GET displays form, POST saves changes).
    :param pk: Primary key of the Note to update.
    :return: Redirect to note detail on valid POST, or rendered form template.
    """
    note = get_object_or_404(Note, pk=pk)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note_detail', pk=note.pk)
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/note_form.html', {'form': form, 'note': note})


def note_delete(request, pk):
    """Delete a sticky note after explicit POST confirmation.

    :param request: The incoming HTTP request (GET shows confirmation, POST deletes).
    :param pk: Primary key of the Note to delete.
    :return: Redirect to note list on POST, or rendered confirmation template.
    """
    note = get_object_or_404(Note, pk=pk)
    # Require POST so notes cannot be accidentally deleted via GET requests or links.
    if request.method == 'POST':
        note.delete()
        return redirect('note_list')
    return render(request, 'notes/note_confirm_delete.html', {'note': note})