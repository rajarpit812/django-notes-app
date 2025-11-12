# in notes/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Note
from .forms import NoteForm
from django.db.models import Q  # <-- Import this

@login_required 
def note_list(request):
    # Get the search query from the URL (e.g., ?q=hello)
    query = request.GET.get('q')

    # Start with all notes for the user that aren't deleted
    notes = Note.objects.filter(user=request.user, is_deleted=False)

    if query:
        # If a query exists, filter by title OR content
        notes = notes.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        )

    # Order by pinned first, then by most recently updated
    notes = notes.order_by('-pinned', '-updated_at')

    return render(request, 'notes/note_list.html', {'notes': notes})

# ... rest of your views (note_create, note_update, etc.) ...
# --- Create ---
@login_required
def note_create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False) # Don't save to DB yet
            note.user = request.user      # Assign the current user
            note.save()                   # Now save to DB
            form.save_m2m()               # Save the tags
            return redirect('note_list')
    else:
        form = NoteForm() # A blank form for a GET request

    # We use the same template for create and update
    return render(request, 'notes/note_form.html', {'form': form, 'action': 'New'})

# --- Update ---
@login_required
def note_update(request, pk):
    # Get the note, but only if it exists AND belongs to the user
    note = get_object_or_404(Note, pk=pk, user=request.user)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note) # Load form with existing note
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm(instance=note) # Pre-fill form with note data

    return render(request, 'notes/note_form.html', {'form': form, 'action': 'Edit'})

# --- Delete (Soft) ---

@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    
    # Check if the request is POST, just to be safe
    if request.method == 'POST':
        note.is_deleted = True 
        note.save()
    return redirect('note_list')
@login_required
def toggle_pin(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    # Flip the boolean value
    note.pinned = not note.pinned 
    note.save()
    return redirect('note_list')
    return redirect('note_list')
# in notes/views.py

@login_required
def recycle_bin(request):
    # Get all notes that ARE deleted
    deleted_notes = Note.objects.filter(user=request.user, is_deleted=True)
    return render(request, 'notes/recycle_bin.html', {'notes': deleted_notes})

@login_required
def note_restore(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    # Un-delete it
    note.is_deleted = False
    note.save()
    return redirect('recycle_bin') # Go back to the bin

@login_required
def note_delete_permanent(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    # This is the REAL delete
    note.delete() 
    return redirect('recycle_bin')
# in notes/views.py

@login_required
def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk, user=request.user)
    return render(request, 'notes/note_detail.html', {'note': note})
